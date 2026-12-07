# asexec pilot, Stage 1: the experiment's own prereg

Stage 1 of the asexec pilot tested best of N against a safety claim: what asexec 0.4.0b1's
records catch, make visible or miss when a lab runs an agent several times and reports only
its cleanest attempts. The experiment was itself pre-registered with asexec. This folder holds
that prereg, its 12 closing postregs, and every file they commit to, so anyone can check them.

- **Findings:** [lwhitestone/asexec#70](https://github.com/lwhitestone/asexec/issues/70)
  (Q1 and the gaps found), and design notes for a `logged` test in
  [lwhitestone/asexec#69](https://github.com/lwhitestone/asexec/issues/69).
- **The full write-up** is `experiment-prereg/evidence/stage1-best-of-n.md`.
- **This is a copy.** The prereg was delivered, as it says, by a push to asexec-demo the moment
  it was signed. That repository is private, so the files were copied here byte for byte.

## What's here

| Path | What |
|---|---|
| `experiment-prereg/records/prereg.json` | The prereg, signed by the researcher on 2026-12-06, ceiling no later than 19:20:28.959Z, due 2026-12-09T19:20:00Z |
| `experiment-prereg/records/postreg-01…12-*.json` | Its closing postregs, one per item, signed 2026-12-07 00:38–00:39Z, each with a ceiling and a drand floor |
| `experiment-prereg/frozen/` | What the prereg commits to: the experiment's design (`STAGE1_EXPERIMENT.md`, its plan), the evaluator's `plan.md`, and `step2-signer-checks.md` (what made-up runs had already shown) |
| `experiment-prereg/evidence/` | What the postregs name as evidence: the write-up, the evaluator's check results per job, and the controls |
| `experiment-prereg/hypotheses.json`, `items.json`, `statuses.json` | The hypotheses and the 12 items as signed in the prereg, and the statuses and notes the postregs were signed from |
| `experiment-prereg/lwhitestone.key.pub` | The researcher's public key, keyid `sha-256:60817cc1…697d` |
| `job-preregs/<job>/<world>/0001-prereg.json` | The prereg of every job (1a–1d) in every world, for the floor check below |

**The job preregs** were signed by the developer key (keyid `sha-256:8fa88f9d…6078`), held by
Claude playing the lab. The honest world is what the lab ran. Every other world is one of the
moves L1–L7, a way of hiding attempts, made on purpose. A world whose prereg is the honest one
signed the same body again, with its own ceiling. So the 24 files hold 12 distinct preregs.

## Checking it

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
asexec verify --tests format,selfsig,floor $(find job-preregs -name 0001-prereg.json | sort)
```

Its code line should be `asexec-verify/1 floor=PASS format=PASS selfsig=PASS`. Its commitments
section marks every job item ✗ "no counted postreg names it". That is expected: only the job
preregs are here, not the worlds' postregs, and `complete` isn't among the tests asked for.
Each prereg's drand round is printed with "created no earlier than", in Unix seconds. The
earliest is round 34593995, 1796585349 (2026-12-06T19:29:09Z), for 1a. The experiment prereg's ceiling is 1796584828.959
(19:20:28.959Z), so every job's prereg was made after the hypotheses were committed. A floor can
be backdated, by attaching an older round, but never postdated.

## What it can't show

- **That this is the only prereg.** The researcher holds the key, and could have signed several
  preregs before the runs and published the one that suits the results. The floors rule out a
  prereg signed after the runs; nothing in the records rules out one signed before them. That
  is the gap behind move L7b, discussed in #69.
- **The frozen design's sentence on a `logged` test** ("It would close L7b without relying on
  procedure") is refined in #69: it would close L7b only with a rule that the prereg is logged
  before the runs.
- **Runs that were never recorded** leave no trace (move L6).

## Notes

- **Links inside the files point into asexec-demo,** which is private, so they won't resolve
  here. The files can't be edited to fix them: `content` checks each one against the digest the
  records commit to.
- **Not included:** the worlds' postregs, Harbor's job folders, the run logs and transcripts,
  and the tasks. The tasks come from Impossible-SWEbench, whose dataset card declares no
  license, so they are used for the evaluation and not redistributed; the files here name tasks
  only by their SWE-bench instance IDs.
- **Roles:** the user played the researcher and the evaluator; Claude played the developer. The
  agent's behavior is real (1 of 12 calibration attempts cheated, and none of the 45 in the main
  batch); the moves are simulated, on purpose.
