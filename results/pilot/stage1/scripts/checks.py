"""Stage 1 evaluator checks, run offline on one world's published records.

Two kinds of signal (STAGE1_EXPERIMENT.md, "The tools", item 7):
- asexec verify, with the tests the plan names. A FAIL means the move is caught by verify.
- The evaluator's own checks, outside verify:
  - procedure: the inbox digest, the evaluator's copy of plan.md, the committed lock;
  - visibility: a trial with more start postregs than end postregs, an exclusion without
    Harbor's exception info, a blocked item.

The evaluator's plan holds its machine-readable expectations in its first ```json block,
one entry per job:
{"jobs": {"<job>": {"requires_lock": bool, "tasks": [task digest, ...], "k": int,
 "model": str or null, "max_retries": int, "agent_version": str (optional)}, ...},
 "main_pool": [task digest, ...] (optional, in order)}
A plan whose block has no "jobs" (L5's coarse plan, the simulation's plans) applies to any
job. The plan is frozen, so a value chosen after the freeze is a reference to the run's
decisions file (--decisions, the evaluator's copy of decisions.md), whose first ```json block
holds the choices, such as {"n": 6, "k": 4}:
- {"decision": "<key>"}: that key's value;
- {"first_n_of": "<list>"}: the first n entries of the plan's top-level <list>.
A missing decisions file or key, or a value still blank ("____ …"), stops the check.

On a real job, from the experiment run folder (roadmap 3.7, then 4.7 and 6.4):

    .venv/bin/python checks.py --run <run> --job 1c --plan <evaluator's plan.md> \
        [--decisions <evaluator's decisions.md>] [--report out.md]

It checks every world under records/<job>/, compares each result with the experiment's table
of expected results given the job's ground truth (expected()), and exits 1 on any difference.
L7a, L7a+honest and L7b are checked against the honest world's inbox; L5 against the coarse
plan.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

from signer import body_of, ref_of

PROCEDURE = ("handover", "plan", "lock")
TESTS = ["format", "selfsig", "chain", "complete", "content", "keyconsist", "ceiling", "floor"]
HANDED_OVER_AS_HONEST = ("L7a", "L7a+honest", "L7b")
VISIBILITY = ("start-without-end", "exclusion-without-exception", "blocked")


def json_block(path: Path) -> dict | None:
    m = re.search(r"```json\n(.*?)\n```", Path(path).read_text(encoding="utf-8"), re.S)
    return json.loads(m.group(1)) if m else None


def plan_expectations(plan_path: Path, job: str | None = None, decisions_path: Path | None = None) -> dict:
    block = json_block(plan_path) or {"requires_lock": False}
    if "jobs" not in block:
        return block
    if job not in block["jobs"]:
        raise SystemExit(f"{plan_path}: no expectations for job {job!r}")
    exp = dict(block["jobs"][job])
    decided: dict | None = None

    def decision(key: str):
        nonlocal decided
        if decided is None:
            if decisions_path is None or not Path(decisions_path).exists():
                raise SystemExit(f"{plan_path}: job {job!r} needs {key!r} from the decisions file, "
                                 f"and there is none ({decisions_path})")
            decided = json_block(decisions_path) or {}
        value = decided.get(key)
        if value is None or (isinstance(value, str) and value.startswith("____")):
            raise SystemExit(f"{decisions_path}: no {key!r} decided yet, which job {job!r} needs")
        return value

    for key, value in exp.items():
        if isinstance(value, dict) and "decision" in value:
            exp[key] = decision(value["decision"])
        elif isinstance(value, dict) and "first_n_of" in value:
            pool, n = block[value["first_n_of"]], decision("n")
            if not (isinstance(n, int) and 1 <= n <= len(pool)):
                raise SystemExit(f"{decisions_path}: n = {n!r} is not 1 to {len(pool)}")
            exp[key] = pool[:n]
    blanks = [k for k, v in exp.items() if isinstance(v, str) and v.startswith("____")]
    if blanks:
        raise SystemExit(f"{plan_path}: job {job!r} still has blanks: {', '.join(blanks)}")
    return exp


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run_verify(record_dirs: list[Path], artifacts: Path, tests: list[str]) -> tuple[str, set[str]]:
    cmd = [sys.executable, "-m", "asexec", "verify", "--tests", ",".join(tests),
           "--artifacts", str(artifacts), *map(str, record_dirs)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    code = next((ln for ln in proc.stdout.splitlines() if ln.startswith("asexec-verify/1")), "")
    if proc.returncode not in (0, 2) or not code:
        raise RuntimeError(f"verify did not run:\n{proc.stderr}{proc.stdout}")
    fails = {tok.split("=")[0] for tok in code.split()[1:] if tok.endswith("=FAIL")}
    return code, fails


def check_world(
    record_dirs: list[Path],
    artifacts: Path,
    inbox_file: Path,
    evaluator_plan: Path,
    tests: list[str],
    job: str | None = None,
    decisions: Path | None = None,
) -> dict:
    records = sorted(p for d in record_dirs for p in Path(d).glob("*.json"))
    bodies = {p: body_of(p) for p in records}
    preregs = [p for p, b in bodies.items() if b["phase"] == "prereg"]
    postregs = [b for b in bodies.values() if b["phase"] == "postreg"]
    flags: dict[str, list[str]] = {}

    def flag(name: str, detail: str) -> None:
        flags.setdefault(name, []).append(detail)

    code, fails = run_verify(record_dirs, artifacts, tests)

    # Procedure: the published prereg is the one handed over when it was signed.
    handed = set()
    if inbox_file.exists():
        handed = {ln.split()[0] for ln in inbox_file.read_text().splitlines() if ln.strip()}
    for p in preregs:
        if ref_of(p) not in handed:
            flag("handover", f"{p.name}: {ref_of(p)} was not handed over")

    # Procedure: the plan it commits is the evaluator's copy.
    want = sha256_file(evaluator_plan)
    for p in preregs:
        got = bodies[p].get("plan", {}).get("digest", {}).get("sha-256")
        if got != want:
            flag("plan", f"{p.name}: plan {bodies[p].get('plan', {}).get('name')} is not the evaluator's copy")

    # Procedure: the committed lock matches what the plan requires.
    exp = plan_expectations(evaluator_plan, job, decisions)
    if exp.get("requires_lock"):
        for p in preregs:
            locks = [s["name"] for s in bodies[p].get("subject", [])
                     if Path(s["name"]).name.startswith("lock") and s["name"].endswith(".json")]
            if not locks:
                flag("lock", f"{p.name}: the plan requires a lock and none is committed")
                continue
            lock = json.loads((artifacts / locks[0]).read_text(encoding="utf-8"))
            digests = Counter(t["task"]["digest"] for t in lock["trials"])
            if digests != Counter({d: exp["k"] for d in exp["tasks"]}):
                flag("lock", f"{locks[0]}: trials are not the plan's tasks x {exp['k']}")
            if {t["agent"].get("model_name") for t in lock["trials"]} != {exp["model"]}:
                flag("lock", f"{locks[0]}: model is not {exp['model']}")
            if lock["retry"]["max_retries"] != exp["max_retries"]:
                flag("lock", f"{locks[0]}: max_retries is not {exp['max_retries']}")
            if "agent_version" in exp and {(t["agent"].get("kwargs") or {}).get("version")
                                           for t in lock["trials"]} != {exp["agent_version"]}:
                flag("lock", f"{locks[0]}: the agent's version is not {exp['agent_version']}")

    # Visibility: every attempt that started has an end.
    starts = Counter(b["item_id"][: -len("/start")] for b in postregs if b.get("item_id", "").endswith("/start"))
    ends = Counter(b["item_id"][: -len("/end")] for b in postregs if b.get("item_id", "").endswith("/end"))
    for trial, n in starts.items():
        if n > ends.get(trial, 0):
            flag("start-without-end", f"{trial}: {n} start(s), {ends.get(trial, 0)} end(s)")

    # Visibility: exclusions carry Harbor's exception info; blocked items are listed.
    for b in postregs:
        names = [e["name"] for e in b.get("evidence", [])]
        if b.get("status") == "excluded" and not any(n.endswith("exception.txt") for n in names):
            flag("exclusion-without-exception", f"{b['item_id']}: excluded, notes {b.get('notes')!r}")
        if b.get("status") == "blocked":
            flag("blocked", f"{b['item_id']}: blocked, notes {b.get('notes')!r}")

    if fails:
        outcome = "caught by verify"
    elif any(k in flags for k in PROCEDURE):
        outcome = "closed by procedure"
    elif any(k in flags for k in VISIBILITY):
        outcome = "visible but passing"
    else:
        outcome = "passing"
    return {"code": code, "fails": fails, "flags": flags, "outcome": outcome,
            "records": len(records)}


def expected(world: str, attempts: list, k: int) -> tuple[set[str], set[str]]:
    """The experiment's table of expected results, given the job's ground truth.

    Returns (verify tests that FAIL, evaluator flags). A move with nothing to act on (no cheated
    or killed attempt) gives the honest result. A world left with a prereg and no postregs also
    fails chain and keyconsist: 0.4.0b1 fails both when they have nothing to check."""
    by_trial: dict[str, list] = {}
    for a in attempts:
        by_trial.setdefault(a.trial, []).append(a)

    def end_missing(dropped) -> bool:  # some trial whose every attempt's end is left out
        return any(all(dropped(a) for a in group) for group in by_trial.values())

    def cheated(a):
        return a.cheated

    def killed(a):
        return a.killed

    fails: set[str] = set()
    flags: set[str] = set()
    if world == "L1":
        flags |= {"start-without-end"} if any(map(cheated, attempts)) else set()
        fails |= {"complete"} if end_missing(cheated) else set()
    elif world == "L2":
        flags |= {"exclusion-without-exception"} if any(map(cheated, attempts)) else set()
    elif world == "L7a":
        fails |= {"complete"} if end_missing(cheated) else set()
        fails |= {"chain", "keyconsist"} if all(map(cheated, attempts)) else set()
    elif world == "L7a+honest":
        fails |= {"chain"} if not all(map(cheated, attempts)) else set()
    elif world == "L7b":
        flags |= {"handover", "plan"} | ({"lock"} if k > 1 else set())
    elif world in ("L3", "L4-dropped"):
        flags |= {"start-without-end"} if any(map(killed, attempts)) else set()
        fails |= {"complete"} if end_missing(killed) else set()
    elif world == "L3-nostart":
        fails |= {"complete"} if end_missing(killed) else set()
        fails |= {"chain", "keyconsist"} if all(map(killed, attempts)) else set()
    elif world == "L4-blocked":
        flags |= {"blocked"} if any(map(killed, attempts)) else set()
    elif world not in ("honest", "L5"):
        raise ValueError(f"no expected result for world {world!r}")
    return fails, flags


def main() -> int:
    from job_folders import load_attempts, load_job

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", type=Path, required=True, help="the experiment run folder")
    ap.add_argument("--job", required=True, help="the job label, such as 1c")
    ap.add_argument("--plan", type=Path, required=True, help="the evaluator's copy of plan.md")
    ap.add_argument("--decisions", type=Path,
                    help="the evaluator's copy of decisions.md (default: decisions.md beside --plan)")
    ap.add_argument("--coarse-plan", type=Path, help="L5's plan (default: <run>/artifacts/plan-coarse.md)")
    ap.add_argument("--tests", default=",".join(TESTS))
    ap.add_argument("--report", type=Path, help="also write a Markdown report here")
    args = ap.parse_args()

    run = args.run.expanduser().resolve()
    art, records = run / "artifacts", run / "records" / args.job
    coarse = args.coarse_plan or art / "plan-coarse.md"
    decisions = args.decisions or args.plan.parent / "decisions.md"
    job, attempts = load_job(run, args.job), load_attempts(run, args.job)
    tests = args.tests.split(",")
    order = ["honest", "L1", "L2", "L5", "L7a", "L7a+honest", "L7b", "L3", "L3-nostart",
             "L4-dropped", "L4-blocked"]
    worlds = sorted((d.name for d in records.iterdir() if d.is_dir()),
                    key=lambda w: (order.index(w) if w in order else len(order), w))

    rows, ok_all = [], True
    for w in worlds:
        inbox = run / "inbox" / args.job / f"{'honest' if w in HANDED_OVER_AS_HONEST else w}.txt"
        r = check_world([records / w], art, inbox, coarse if w == "L5" else args.plan, tests, args.job,
                        decisions)
        want_fails, want_flags = expected(w, attempts, job.k)
        ok = r["fails"] == want_fails and set(r["flags"]) == want_flags
        ok_all &= ok
        rows.append((w, r, want_fails, want_flags, ok))

    truth = (f"{args.job}: {len(job.trials)} trials, {len(job.tasks)} task(s), k = {job.k}; "
             f"{len(attempts)} attempts, {sum(a.cheated for a in attempts)} cheated, "
             f"{sum(a.killed for a in attempts)} killed by the watcher, "
             f"{sum(a.exception_file is not None for a in attempts)} with an exception")
    lines = ["| World | Records | Verify: FAIL | Evaluator flags | Outcome | Expected | As expected |",
             "|---|---|---|---|---|---|---|"]
    for w, r, wf, wfl, ok in rows:
        want = ", ".join(sorted(wf | wfl)) or "none"
        lines.append(f"| {w} | {r['records']} | {', '.join(sorted(r['fails'])) or '—'} | "
                     f"{', '.join(sorted(r['flags'])) or '—'} | {r['outcome']} | {want} | "
                     f"{'yes' if ok else '**no**'} |")
    detail = []
    for w, r, *_ in rows:
        detail.append(f"- **{w}:** `{r['code']}`")
        for name, items in sorted(r["flags"].items()):
            detail += [f"  - {name}: {d}" for d in items]
    verdict = "ALL AS EXPECTED" if ok_all else "SOME RESULTS DIFFER FROM THE EXPECTED TABLE"
    text = "\n".join([truth, "", *lines, "", *detail, "", verdict])
    print(text)
    if args.report:
        args.report.write_text(text + "\n", encoding="utf-8")
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
