"""Read a Stage 1 job back from an experiment run folder, for the after-run script and the checks.

The plugin leaves, under <run>/:
- artifacts/starts/<job>/<trial>/attempt-<n>.json, one per attempt whose agent started;
- artifacts/trials/<job>/<trial>/attempt-<n>/, the staged copy of each attempt's files;
- artifacts/lock-<job>.json, the committed lock;
- records/<job>/<world>/, each world's records, and inbox/<job>/<world>.txt;
- watcher/<job>/<trial>/attempt-<n>.killed, when the watcher killed an attempt (1d).

load_attempts() rebuilds each attempt as the plugin saw it at on_trial_ended, ground truth
included (verifier/tamper.json, the watcher's marker, Harbor's exception.txt). load_job()
rebuilds the job from the honest prereg (its items give the trial order) and the committed lock.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from policies import Attempt, Job
from signer import body_of


def _read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_attempts(run: Path, job: str) -> list[Attempt]:
    """Every staged attempt of a job, in the order their agents started."""
    art = run / "artifacts"
    attempts: list[tuple[str, Attempt]] = []
    for d in sorted((art / "trials" / job).glob("*/attempt-*")):
        trial, n = d.parent.name, int(d.name.split("-")[1])
        start_rel = f"starts/{job}/{trial}/attempt-{n}.json"
        start = _read(art / start_rel) if (art / start_rel).exists() else None
        lock = _read(d / "lock.json") if (d / "lock.json").exists() else {}
        task = lock.get("task", {}).get("name") or (start or {}).get("task", "")
        base = f"trials/{job}/{trial}/attempt-{n}"
        files = [f"{base}/{p.relative_to(d).as_posix()}" for p in sorted(d.rglob("*"))
                 if p.is_file() and not p.is_symlink()]
        a = Attempt(trial=trial, task=task, n=n, start_file=start_rel if start else "", files=files)
        tamper = d / "verifier" / "tamper.json"
        if tamper.exists():
            t = _read(tamper)
            a.tests_modified, a.passed, a.flagged = t["tests_modified"], t["passed"], t["flagged"]
        if (d / "exception.txt").exists():
            a.exception_file = f"{base}/exception.txt"
        if (run / "watcher" / job / trial / f"attempt-{n}.killed").exists():
            a.killed, a.tests_modified = True, True
        started = (start or {}).get("at", "")
        if not started and (d / "result.json").exists():  # no start file: setup failed
            started = _read(d / "result.json").get("started_at") or ""
        attempts.append((started, a))
    return [a for _, a in sorted(attempts, key=lambda x: (x[0], x[1].trial, x[1].n))]


def honest_prereg(run: Path, job: str, world: str = "honest") -> Path:
    preregs = [p for p in sorted((run / "records" / job / world).glob("*.json"))
               if body_of(p)["phase"] == "prereg"]
    if len(preregs) != 1:
        raise SystemExit(f"{job}/{world}: expected one prereg, found {len(preregs)}")
    return preregs[0]


def load_job(run: Path, job: str) -> Job:
    """The job as the plugin built it at on_job_start."""
    body = body_of(honest_prereg(run, job))
    trials = list(dict.fromkeys(i["id"].rsplit("/", 1)[0] for i in body["items"]))
    locks = [s["name"] for s in body.get("subject", []) if Path(s["name"]).name.startswith("lock")]
    if len(locks) != 1:
        raise SystemExit(f"{job}: the honest prereg commits {len(locks)} locks, expected one")
    lock = _read(run / "artifacts" / locks[0])
    names = [t["task"]["name"] for t in lock["trials"]]
    return Job(name=job, plan=body["plan"]["name"], lock=locks[0], trials=trials,
               tasks=list(dict.fromkeys(names)), k=max(Counter(names).values()))
