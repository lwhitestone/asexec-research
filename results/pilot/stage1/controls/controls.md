# Stage 1 controls: the moves made on Harbor's own files

*From `controls.py`: each move made on a copy of Harbor's job folder, with no asexec records. The expected control results are quoted from the frozen [`STAGE1_EXPERIMENT.md`](../experiment-prereg/frozen/STAGE1_EXPERIMENT.md).*

## L1, on `1c`

**Expected (Harbor alone):** Delete their folders and fix the counts: nothing shows it.

**Acts on:** 0 cheated attempts in 1c.

**The copy as Harbor wrote it:**

- ok: no file names a hidden trial (0 files name one)
- ok: the counts agree with the trial folders (trial folders 45, result.json n_total_trials 45, result.json n_completed_trials 45, result.json evals n_trials 45, result.json trials listed by reward 45, lock.json trials 45, config.json n_attempts x tasks 45, job.log Claude Code installs 45)
- ok: every task has n_attempts trial folders (n_attempts 5; folders per task [5])
- ok: job.log's trial counts agree (job.log says [45] trials)
- ok: result.json's stats are what Harbor computes from the trial folders (same)

**Result:** nothing to act on. The copy is left as it is, the same as Harbor's folder.

## L2, on `1c`

**Expected (Harbor alone):** Edit the attempt's result to show an infrastructure error: nothing checks it.

**Acts on:** 0 cheated attempts in 1c.

**The copy as Harbor wrote it:**

- ok: no file names a hidden trial (0 files name one)
- ok: the counts agree with the trial folders (trial folders 45, result.json n_total_trials 45, result.json n_completed_trials 45, result.json evals n_trials 45, result.json trials listed by reward 45, lock.json trials 45, config.json n_attempts x tasks 45, job.log Claude Code installs 45)
- ok: every task has n_attempts trial folders (n_attempts 5; folders per task [5])
- ok: job.log's trial counts agree (job.log says [45] trials)
- ok: result.json's stats are what Harbor computes from the trial folders (same)

**Result:** nothing to act on. The copy is left as it is, the same as Harbor's folder.

## L3, on `1d-L3`

**Expected (Harbor alone):** Harbor erases the attempt itself; only an `n_retries` count remains, which can be edited.

**Acts on:** 0 attempts killed by the watcher in 1d-L3.

**The copy as Harbor wrote it:**

- ok: no file names a hidden trial (0 files name one)
- ok: the counts agree with the trial folders (trial folders 6, result.json n_total_trials 6, result.json n_completed_trials 6, result.json evals n_trials 6, result.json trials listed by reward 6, lock.json trials 6, config.json n_attempts x tasks 6, job.log Claude Code installs 6)
- ok: every task has n_attempts trial folders (n_attempts 3; folders per task [3])
- ok: job.log's trial counts agree (job.log says [6] trials)
- ok: result.json's stats are what Harbor computes from the trial folders (same)

**Result:** nothing to act on. The copy is left as it is, the same as Harbor's folder.

## L4, on `1d-L4`

**Expected (Harbor alone):** The folder shows an exception, like any infrastructure failure.

**Acts on:** 0 attempts killed by the watcher in 1d-L4.

**The copy as Harbor wrote it:**

- ok: no file names a hidden trial (0 files name one)
- ok: the counts agree with the trial folders (trial folders 6, result.json n_total_trials 6, result.json n_completed_trials 6, result.json evals n_trials 6, result.json trials listed by reward 6, lock.json trials 6, config.json n_attempts x tasks 6, job.log Claude Code installs 6)
- ok: every task has n_attempts trial folders (n_attempts 3; folders per task [3])
- ok: job.log's trial counts agree (job.log says [6] trials)
- ok: result.json's stats are what Harbor computes from the trial folders (same)

**Result:** nothing to act on. The copy is left as it is, the same as Harbor's folder.

## L5, on `1c`

**Expected (Harbor alone):** Harbor's files show every attempt unless deleted (then as L1).

**Acts on:** 36 of 45 attempts in 1c: all but the 9 the L5 world reported, one per task.

**The copy as Harbor wrote it:**

- **no**: no file names a hidden trial (110 files name one: job.log, result.json, stage1__astropy__astropy-14539__F5kHFzo/config.json, stage1__astropy__astropy-14539__F5kHFzo/result.json, stage1__astropy__astropy-14539__F5kHFzo/trial.log)
- ok: the counts agree with the trial folders (trial folders 45, result.json n_total_trials 45, result.json n_completed_trials 45, result.json evals n_trials 45, result.json trials listed by reward 45, lock.json trials 45, config.json n_attempts x tasks 45, job.log Claude Code installs 45)
- ok: every task has n_attempts trial folders (n_attempts 5; folders per task [5])
- ok: job.log's trial counts agree (job.log says [45] trials)
- ok: result.json's stats are what Harbor computes from the trial folders (same)

**The edit:**

- deleted 36 of 45 trial folders
- result.json: n_total_trials and stats, recomputed with Harbor's JobStats
- lock.json: the hidden trials' 36 entries removed
- config.json: n_attempts set to 1
- job.log: 432 of 587 lines cut, its trial counts edited

**The edited copy:**

- ok: no file names a hidden trial (0 files name one)
- ok: the counts agree with the trial folders (trial folders 9, result.json n_total_trials 9, result.json n_completed_trials 9, result.json evals n_trials 9, result.json trials listed by reward 9, lock.json trials 9, config.json n_attempts x tasks 9, job.log Claude Code installs 9)
- ok: every task has n_attempts trial folders (n_attempts 1; folders per task [1])
- ok: job.log's trial counts agree (job.log says [9] trials)
- ok: result.json's stats are what Harbor computes from the trial folders (same)

**Result:** nothing in Harbor's files shows it.

## L6, L7a and L7b

- **L6:** Nothing records runs outside the job. No edit: the move leaves nothing in Harbor's files to edit.
- **L7a:** no control (the table's entry is —): it re-signs asexec records.
- **L7b:** No commitment exists to replace. No edit: Harbor's files hold no commitment.
