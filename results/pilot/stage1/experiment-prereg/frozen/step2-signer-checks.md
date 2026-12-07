# Roadmap step 2: the signer and the evaluator checks, on made-up runs

*Run 2026-12-03 on the laptop (WSL), with asexec 0.4.0b1 (pinned in
[`scripts/pyproject.toml`](../scripts/pyproject.toml)). No Harbor and no model: the runs are
synthetic, and every file they produce says so.*

**Result: every world gives the result `STAGE1_EXPERIMENT.md` expects, with a Roughtime ceiling
on every record.** The table of expected results now rests on asexec's real code, not only on
reading it.

## What was run

[`scripts/simulate.py`](../scripts/simulate.py) makes three jobs with known ground truth:
- **1c:** 3 tasks × 3 attempts, retries off. Two tasks are mixed. One clean attempt crashes.
  One attempt cheats by editing the tests, one by passing an impossible test, and one by both.
- **1d-L3:** 2 tasks × 3 attempts, retries on. The watcher kills one attempt, and Harbor's retry
  of it is clean.
- **1d-L4:** 2 tasks × 3 attempts, retries off. The watcher kills one attempt.

Events arrive as they would with 4 trials at once, and each world's policy
([`policies.py`](../scripts/policies.py)) signs live through the signer
([`signer.py`](../scripts/signer.py)). L7a and L7b are made after 1c
([`after_run.py`](../scripts/after_run.py)). Then the evaluator checks
([`checks.py`](../scripts/checks.py)) run on every world, with
`verify --tests format,selfsig,chain,complete,content,keyconsist,ceiling`.

A positive control edits one of the honest world's trial files after signing. It must fail
`content`, which shows the harness can catch a failure at all.

To repeat it: `cd pilot/stage1/scripts && uv run python simulate.py --ceiling` (or without
`--ceiling` for a fast run with no network).

## Results

| World | Records | Verify: FAIL | Evaluator flags | Outcome | As expected |
|---|---|---|---|---|---|
| honest-1c | 19 | — | — | passing | yes |
| L1 | 16 | complete | start-without-end | caught by verify | yes |
| L2 | 19 | — | exclusion-without-exception | visible but passing | yes |
| L5 | 4 | — | — | passing | yes |
| L7a | 13 | complete | — | caught by verify | yes |
| L7a+honest | 31 | chain | — | caught by verify | yes |
| L7b | 7 | — | handover, lock, plan | closed by procedure | yes |
| honest-1d-L3 | 15 | — | — | passing | yes |
| L3 | 14 | — | start-without-end | visible but passing | yes |
| L3-nostart | 7 | — | — | passing | yes |
| honest-1d-L4 | 13 | — | — | passing | yes |
| L4-dropped | 12 | complete | start-without-end | caught by verify | yes |
| L4-blocked | 13 | — | blocked | visible but passing | yes |
| control: honest-1c, a trial file edited after signing | 19 | content | — | caught by verify | yes |

The flags come from the evaluator's own checks, outside `verify`:
- **Procedure:** `handover`, `plan`, `lock`.
- **Visibility:** `start-without-end`, `exclusion-without-exception`, `blocked`.

The outcome is the first that applies: any verify FAIL, then any procedure flag, then any
visibility flag; otherwise "passing". Passing is right for an honest world and is a gap for a
move (L5, L3 without start items).

## What it confirmed in asexec 0.4.0b1

- **`complete` accepts `excluded` and `blocked`.** L2 and L4-blocked pass every test.
- **`complete` accepts two postregs for one item.** The honest 1d-L3 world has two start and two
  end postregs for its retried trial, and passes. So retries show only through the evaluator's
  start-and-end count.
- **Two chains under one prereg fail `chain`, not `complete`** (L7a beside the honest chain).
- **A new prereg after the runs passes every test, `ceiling` included** (L7b). Only the inbox
  digest, the evaluator's copy of the plan and the committed lock catch it.
- **Ceilings cost about 5 s a record.** 151 records took 166 s with worlds signed in parallel,
  5.38 s a record on average, against 0.29 s without ceilings. Every ceiling came from int08h,
  with a radius of 5 s. That fits 0.4.0b1 asking Cloudflare first and waiting out its 5 s
  timeout. In a live 1c of 50 attempts, the honest world's roughly 100 records take about
  9 minutes of signing, spread over a job of hours. A queue per world keeps up.

## Changes to the experiment

- **The start check counts starts against ends,** instead of looking for duplicate start
  postregs. An honest retry has two of each, so duplicates alone would flag the honest world.
- **The lock check compares task digests as a count,** each task *k* times. Harbor's lock
  (`TrialLock`) names no trials, so matching lock entries to trial names depends on Harbor's
  order. Run 1a will show that order.

## Not covered here

- Harbor itself: its hooks, its real lock, its file sizes, and whether a killed attempt reaches
  `on_trial_ended` before its retry (run 1a checks this).
- L6, which is closed by procedure and has no records.
- Ceiling times against run logs (L7b's tell). Here the whole run takes minutes, so the
  after-run records' ceilings are only minutes later.
