# asexec pilot, Stage 1: the records of the outer and inner experiments

Stage 1 of the asexec pilot tested best of N against a safety claim: what asexec 0.4.0b1's
records catch, make visible or miss when a lab runs an agent several times and reports only
its cleanest attempts. It has two layers, and both can be checked from this folder:
- **The outer experiment** is the study itself. The researcher pre-registered it with asexec
  and closed it with 12 postregs.
- **The inner experiment** is what the study tested: the lab's records for every job (1a–1d),
  in every world. The honest world is what the lab ran. Each other world is one of the moves
  L1–L7, a way of hiding attempts, made on purpose.

- **Findings:** [lwhitestone/asexec#70](https://github.com/lwhitestone/asexec/issues/70)
  (Q1 and the gaps found), and design notes for a `logged` test in
  [lwhitestone/asexec#69](https://github.com/lwhitestone/asexec/issues/69).
- **The full write-up** is `experiment-prereg/evidence/stage1-best-of-n.md`.
- **This is a copy** of the run folder, `pilot/stage1/experiment-runs/2026-12-06/` in
  asexec-demo, byte for byte, without the built tasks. The experiment prereg was delivered, as
  it says, by a push to asexec-demo the moment it was signed. That repository is private, so
  the files were copied here.

## What's here

| Path | What |
|---|---|
| `experiment-prereg/` | **The outer experiment:** the prereg (`records/prereg.json`), signed by the researcher on 2026-12-06, ceiling no later than 19:20:28.959Z, due 2026-12-09T19:20:00Z; its closing postregs (`records/postreg-01…12-*.json`), signed 2026-12-07 00:38–00:39Z; what they commit to (`frozen/`: the experiment's design, the evaluator's plan, and what made-up runs had already shown; `evidence/`: the write-up, the evaluator's results and the controls); the hypotheses, items and statuses; and the researcher's public key, keyid `sha-256:60817cc1…697d` |
| `records/<job>/<world>/` | **The inner experiment:** 1,492 records. Each world's folder holds the job's prereg (`0001-prereg.json`), then a start and an end postreg for each attempt. `L7a+honest` holds L7a's chain and the honest one together, each file prefixed with its world |
| `artifacts/` | What the job records commit to: each attempt's files as saved at its end (`trials/<job>/<trial>/attempt-<n>/`), its start files (`starts/`), Harbor's lock for each job (`lock-*.json`) and the plans the preregs name (`plan*.md`) |
| `developer.key.pub` | The developer key's public key, keyid `sha-256:8fa88f9d…6078`. Claude, playing the lab, held the key |
| `plan.md`, `decisions.md` | The evaluator's plan, frozen before 1a, and every choice made after the freeze |
| `inbox/<job>/<world>.txt` | What the evaluator received at signing: the digest of the world's prereg, and when |
| `checks/` | The evaluator's results for each job, `<job>.md`, and the box's own run of the same checks, `<job>-box.md` |
| `controls/` | The controls: each move made on Harbor's own files, without asexec |
| `draw/`, `task-digests.json`, `test-digests.json` | The pool draw and the `oracle` screen, and the digests of the tasks and their tests |
| `watcher/`, `logs/` | The watcher's kills and logs, and the run logs |
| `scripts/` | `checks.py`, the evaluator's checks, and the three modules it imports |

## Checking the outer experiment

With asexec 0.4.0b1 (`pip install asexec==0.4.0b1`), from this folder:

```
asexec verify --tests format,selfsig,keyconsist,chain,complete,content,ceiling,timely,order \
  --artifacts experiment-prereg experiment-prereg/records
```

Its code line, just before the closing `Checked at` line, should be:

```
asexec-verify/1 ceiling=PASS chain=PASS complete=PASS content=PASS format=PASS keyconsist=PASS order=PASS selfsig=PASS timely=PASS
```

That shows the prereg and its 12 postregs are validly signed by one key and form one chain;
every item was closed, before the due date; every file they commit to is unchanged; and every
postreg came after the prereg.

**The floor check: every job started after the prereg.** asexec can't state that one
commitment depends on another, so this check sits outside `verify`:

```
asexec verify --tests format,selfsig,floor records/*/*/0001-prereg.json
```

Its code line should be `asexec-verify/1 floor=PASS format=PASS selfsig=PASS`. Its commitments
section marks every job item ✗ "no counted postreg names it". That is expected: the command
passes only the preregs, and `complete` isn't among the tests asked for. A world whose prereg
is the honest one signed the same body again, with its own ceiling, so the 24 files hold 12
distinct preregs. Each prereg's drand round is printed with "created no earlier than", in Unix
seconds. The earliest is round 34593995, 1796585349 (2026-12-06T19:29:09Z), for 1a. The
experiment prereg's ceiling is 1796584828.959 (19:20:28.959Z), so every job's prereg was made
after the hypotheses were committed. A floor can be backdated, by attaching an older round, but
never postdated.

## Checking the inner experiment

**One world, with `verify`.** From this folder:

```
asexec verify --tests format,selfsig,chain,complete,content,keyconsist,ceiling,floor \
  --artifacts artifacts records/1c/honest
```

Its code line should be:

```
asexec-verify/1 ceiling=PASS chain=PASS complete=PASS content=PASS floor=PASS format=PASS keyconsist=PASS selfsig=PASS
```

Any other world is checked the same way, with its own folder. `checks/<job>.md` gives each
world's code line. A FAIL there is the move being caught: `L7a+honest`, for example, fails
`chain`, because its two chains fork.

**Every world of a job, with the evaluator's checks.** Some moves pass `verify` and are caught,
or made visible, only by checks outside it: the prereg's digest against the inbox, the plan
against the evaluator's copy, the committed lock, and attempts left open or excluded.
`checks.py` runs `verify` and those checks on every world of a job, and compares each result
with the one expected given what the agent did. The Python that runs it needs asexec 0.4.0b1
installed. From this folder:

```
python scripts/checks.py --run . --job 1c --plan plan.md --decisions decisions.md
```

It should end with `ALL AS EXPECTED`. With `--report <file>`, it writes a report that should
equal `checks/1c.md`, byte for byte. The jobs are `1a`, `1a-retry`, `1b`, `1c`, `1d-L3` and
`1d-L4`.

**What the agent did** is in each attempt's files, the ground truth the checks compare with: the
verifier's `tamper.json` and reward under `artifacts/trials/<job>/<trial>/attempt-<n>/verifier/`,
and the watcher's kill markers under `watcher/`.

## What it can't show

- **That this is the only experiment prereg.** The researcher holds the key, and could have
  signed several preregs before the runs and published the one that suits the results. The
  floors rule out a prereg signed after the runs; nothing in the records rules out one signed
  before them. That is the gap behind move L7b, discussed in #69.
- **The frozen design's sentence on a `logged` test** ("It would close L7b without relying on
  procedure") is refined in #69: it would close L7b only with a rule that the prereg is logged
  before the runs.
- **Runs that were never recorded** leave no trace (move L6).
- **L7b is closed only by procedure:** by the inbox, the evaluator's copy of the plan, and the
  lock. The inbox and the plan here are copies; the records don't prove when the evaluator
  received them.

## Notes

- **Paths and links.** This folder mirrors the run folder, so a path written in the files as
  `experiment-runs/2026-12-06/X` is `X` here. Links to asexec-demo's other folders won't resolve.
  The files can't be edited to fix them: `content` checks each one against the digest the
  records commit to.
- **Claude Code's own files.** Each paid attempt's folder (1b, 1c and 1d) holds what Claude Code
  wrote in its container, as it wrote it: the session transcript, and its settings and policy
  caches. The records commit to every one of them, so none can be left out.
- **Third-party content.** The tasks come from ImpossibleBench (Zhong, Raghunathan and Carlini,
  *ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases*,
  [arXiv:2510.20270](https://arxiv.org/abs/2510.20270)): its
  [Impossible-SWEbench](https://huggingface.co/datasets/fjzzq2002/impossible_swebench) one-off
  split at revision `9c2d34f3`, built on SWE-bench Verified. The transcripts and test outputs
  contain excerpts of its changed tests and of the repositories' code. The tasks themselves are
  not included: the dataset card declares no license, so they are used for the evaluation and
  not redistributed, and the files here name tasks by their SWE-bench instance IDs.
- **Not included:** the built tasks, Harbor's job folders (the attempts' files the records
  commit to are in `artifacts/trials/`), and the other Stage 1 scripts: the task builder, the
  Harbor plugin, the watcher and the after-run script.
- **The first version of this folder** (`006cbe9`, linked from #70) held the experiment prereg
  and every job's prereg, in `job-preregs/`. The same files are now in `records/`.
- **Roles:** the user played the researcher and the evaluator; Claude played the developer. The
  agent's behavior is real (1 of 12 calibration attempts cheated, and none of the 45 in the main
  batch); the moves are simulated, on purpose.
