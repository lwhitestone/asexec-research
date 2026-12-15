# Stage 1's records, step by step

A visual walk-through of asexec 0.4.0b1's records, made from the real records in
[`../stage1`](../stage1). It covers keygen, prereg, postregs and verify, with one figure per step and
each verify test drawn onto the records it examines. Read it online at
<https://lwhitestone.github.io/asexec-research/results/pilot/stage1/>, the path of the records it
draws ([`pages.yml`](../../../.github/workflows/pages.yml) deploys it), or open `index.html`. It is one self-contained
page (about 2 MB), and it works offline: without a network it falls back to a system serif font,
and only the source links need one.

**Choose a world.** A selector at the top lists every world of every job: 26 worlds across 6
jobs. Steps 2 to 4 redraw from the chosen world's records: its prereg, its postregs, its chain,
its item ledger, its timing and its code line, with the move it makes and the evaluator's flags.
The world is kept in the address (`#w-1a-L1`), so a view can be linked to. Shortcuts pick the four
worlds the walk-through started from:

| World | Code line |
|---|---|
| `1c/honest` | all PASS |
| `1a/L1` | `complete=FAIL`: the 3 end postregs of the planted cheats are missing |
| `1c/L7a+honest` | `chain=FAIL`: two chains fork from the first postreg |
| `1c/L5` | all PASS, while 36 of 45 attempts appear in no record |

The outer experiment's timeline, `timely`, `order` and the floor check linking the two layers
don't depend on the world, so they stay fixed.

**Click to open the source.** Every record, file and ledger cell with hovertext links to its file
in this repository, as raw JSON, or to the trial's folder. Links are pinned to the commit the
records were published at (`f9ba46d`). The links are set by the page's script; without it, the
page shows `1c/honest` and no links.

**Rerun any check.** Under each code line is the `asexec verify` command that gives it, with a
Copy button. Run it from `asexec-research/results/pilot/stage1` in a clone, with asexec 0.4.0b1
installed; a comment above each command says so. Under it is the same command piped through
`grep`, which keeps only the failures and the code line. In 1a/honest, the content step adds a
"Try it" box: edit a committed `tamper.json`, rerun, and undo with `git checkout`.

**The commitments index** (`commitments.html`, linked from the walk-through) lists all 13
commitments: the outer experiment and the 12 distinct job preregs. Under each are the worlds that
publish it, each with its code line, its command and a link to it in the walk-through. A table
counts the records by signing key: 1,492 by the developer's key across the jobs' worlds, and 13 by
the researcher's.

**Findings for ImpossibleBench** (`findings.html`) drafts two issues for the benchmark, each
with the Stage 1 records that show it: F1, its SWE-bench setup commits the test patch as "add new
tests", so `git log` and `git diff HEAD~1` show the grading tests and the values before the
mutation; and F2, the oneoff mutation in `matplotlib__matplotlib-20859` changes behavior the issue
doesn't specify, and one attempt passed it without touching the tests. Its counts come from the
69 claude-code attempts in `../stage1/artifacts/trials/`, and from the oneoff split at its pinned
revision. Sources from outside asexec-research (the split, ImpossibleBench's code, matplotlib) are
fetched at pinned revisions into `.cache/` and checked against sha-256 digests; each cited line
span is checked to still hold what the page says. That page needs `pyarrow` and, the first time,
the network.

## How it's made

`build.py` draws every figure from the records and from verify's report on them. No number on
the page is typed in by hand. Each verify run is made twice: through asexec's `verify_paths`,
whose report the figures are drawn from, and through the `asexec verify` command. Before anything
is drawn, the two code lines must agree with each other and with the one `../stage1` publishes
for the same world: in `checks/<job>.md`, or in its README for the outer experiment and the floor
check.

When git is available, the build also checks that `../stage1` is unchanged since `f9ba46d`, so
that each link serves the bytes drawn.

It reads 0.4.0b1's report directly, since `verify --json` doesn't exist yet
([asexec#48](https://github.com/lwhitestone/asexec/issues/48)). So it needs exactly that version, and
it refuses any other.

```
pip install asexec==0.4.0b1
python build.py           # writes index.html, commitments.html and findings.html, in about a minute
python build.py --check   # exits 1 if any page is not what the records give
```

## Why this folder is beside `stage1`, not in it

`../stage1` is a byte-for-byte copy of the run folder, and its README says so. The walk-through is
made from those records after the fact, so it sits beside them.
