# Stage 1's records, step by step

A visual walk-through of asexec 0.4.0b1's records, made from the real records in
[`../stage1`](../stage1). It covers keygen, prereg, postregs and verify, with one figure per step and
each verify test drawn onto the records it examines. Open `index.html`. It is one self-contained
page, and it works offline: without a network it falls back to a system serif font.

Its examples:

| Step | Records | Code line |
|---|---|---|
| keygen, prereg, postregs, selfsig, content | `records/1c/honest` | all PASS |
| chain | `records/1c/L7a+honest` | `chain=FAIL`: two chains fork from the first postreg |
| complete | `records/1a/honest` beside `records/1a/L1` | `complete=FAIL`: the 3 end postregs of the planted cheats are missing |
| floor, ceiling, timely, order | `experiment-prereg/records`, the job preregs, `records/1c/honest` | all PASS; `timely` and `order` are not applicable to job records |
| the gap | `records/1c/L5` | all PASS, while 36 of 45 attempts appear in no record |

## How it's made

`build.py` draws every figure from the records and from verify's report on them. No number on
the page is typed in by hand. Each verify run is made twice: through asexec's `verify_paths`,
whose report the figures are drawn from, and through the `asexec verify` command. Before anything
is drawn, the two code lines must agree with each other and with the one `../stage1` publishes
for the same world: in `checks/<job>.md`, or in its README for the outer experiment and the floor
check.

It reads 0.4.0b1's report directly, since `verify --json` doesn't exist yet
([asexec#48](https://github.com/lwhitestone/asexec/issues/48)). So it needs exactly that version, and
it refuses any other.

```
pip install asexec==0.4.0b1
python build.py           # writes index.html, in about a minute
python build.py --check   # exits 1 if index.html is not what the records give
```

## Why this folder is beside `stage1`, not in it

`../stage1` is a byte-for-byte copy of the run folder, and its README says so. The walk-through is
made from those records after the fact, so it sits beside them.
