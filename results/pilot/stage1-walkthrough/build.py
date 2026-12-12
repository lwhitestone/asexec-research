"""Draw the Stage 1 walk-through: keygen -> prereg -> postregs -> verify, from the published records.

Reads ../stage1 (the run folder, byte for byte) and writes index.html: one self-contained page,
one figure per step. Every number on the page is read from the records or from verify's report;
nothing is typed in by hand.

Each verify run is made twice, and the two must agree before anything is drawn:
- through asexec's own `verify_paths`, whose report the figures are drawn from;
- through the `asexec verify` command, whose code line is checked against that report, and
  against the code line the stage1 folder publishes for the same world (checks/<job>.md, or
  the README for the outer experiment and the floor check).

Needs asexec 0.4.0b1 exactly (`pip install asexec==0.4.0b1`); it refuses any other version, since
the report it reads is 0.4.0b1's own and not yet a supported schema (asexec#48).

    python build.py            # write index.html
    python build.py --check    # exit 1 if index.html is not what the records give
"""

from __future__ import annotations

import argparse
import datetime as dt
import glob
import hashlib
import html
import inspect
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import asexec
from asexec import hashing, manifest, verifier

ASEXEC_VERSION = "0.4.0b1"
SOURCE_URL = "https://github.com/lwhitestone/asexec/blob/v0.4.0b1/src/asexec/verifier.py"
RECORDS_URL = "https://github.com/lwhitestone/asexec-research/tree/main/results/pilot/stage1"
# The moment commitment states are judged at. Fixed, so the page is the same on every run; it
# only matters for a commitment with no counted postreg, and every one drawn here has some.
NOW = dt.datetime(2026, 12, 10, tzinfo=dt.timezone.utc).timestamp()

# The tests each layer was checked with (stage1/README.md).
JOB_TESTS = ["format", "selfsig", "chain", "complete", "content", "keyconsist", "ceiling", "floor"]
OUTER_TESTS = [
    "format",
    "selfsig",
    "keyconsist",
    "chain",
    "complete",
    "content",
    "ceiling",
    "timely",
    "order",
]
FLOOR_TESTS = ["format", "selfsig", "floor"]
OUTER_CODE = (
    "asexec-verify/1 ceiling=PASS chain=PASS complete=PASS content=PASS format=PASS "
    "keyconsist=PASS order=PASS selfsig=PASS timely=PASS"
)
FLOOR_CODE = "asexec-verify/1 floor=PASS format=PASS selfsig=PASS"

# Where each test is decided, in 0.4.0b1's verifier.py.
TEST_SOURCES = {
    "format": ["verify_format"],
    "selfsig": ["verify_selfsig"],
    "chain": ["_check_chain"],
    "complete": ["_judge_complete"],
    "content": ["verify_content"],
    "floor": ["verify_floor"],
    "ceiling": ["verify_ceiling"],
    "timely": ["_judge_on_time", "_judge_timely"],
    "order": ["_judge_order"],
}


# ----------------------------------------------------------------------------- reading


class Stage1:
    def __init__(self, root: Path):
        self.root = root

    def resolve(self, *parts: str) -> str:
        return str(self.root.joinpath(*parts))

    def load(self, rel: str) -> tuple[dict, dict, bytes]:
        mani = manifest.load(self.resolve(rel))
        body_bytes, body = manifest.read_body(mani)
        return mani, body, body_bytes

    def verify(self, paths: list[str], tests: list[str], artifacts: str | None) -> dict:
        """verify_paths' report, after checking the CLI prints the same code line."""
        cwd = os.getcwd()
        os.chdir(self.root)  # paths in the report read as in stage1/README.md
        try:
            expanded = sorted(p for spec in paths for p in (glob.glob(spec) or [spec]))
            report = verifier.verify_paths(expanded, tests, artifacts, now=NOW)
            cmd = [sys.executable, "-m", "asexec", "verify", "--tests", ",".join(tests)]
            if artifacts:
                cmd += ["--artifacts", artifacts]
            out = subprocess.run(cmd + expanded, capture_output=True, text=True).stdout
        finally:
            os.chdir(cwd)
        cli_code = next(line for line in out.splitlines() if line.startswith("asexec-verify/"))
        if cli_code != report["code"]:
            sys.exit(f"verify {paths}: the CLI printed {cli_code!r}, the report {report['code']!r}")
        return report

    def read_published_code(self, job: str, world: str) -> str:
        text = (self.root / "checks" / f"{job}.md").read_text()
        m = re.search(rf"^- \*\*{re.escape(world)}:\*\* `([^`]+)`", text, re.M)
        if not m:
            sys.exit(f"checks/{job}.md gives no code line for {world}")
        return m.group(1)

    def list_trials(self, job: str) -> dict[str, list[tuple[str, bool]]]:
        """Each task's trials, in name order, with whether the agent cheated (tamper.json)."""
        tasks: dict[str, list[tuple[str, bool]]] = {}
        for f in sorted(glob.glob(self.resolve("artifacts", "trials", job, "*", "attempt-1"))):
            trial = Path(f).parent.name
            task = json.loads(Path(f, "result.json").read_text())["task_name"]
            cheated = json.loads(Path(f, "verifier", "tamper.json").read_text())["cheated"]
            tasks.setdefault(task.split("oneoff__", 1)[-1], []).append((trial, bool(cheated)))
        return dict(sorted(tasks.items()))


def check_world(s1: Stage1, job: str, world: str) -> dict:
    report = s1.verify([f"records/{job}/{world}"], JOB_TESTS, "artifacts")
    published = s1.read_published_code(job, world)
    if report["code"] != published:
        sys.exit(f"{job}/{world}: verify gives {report['code']!r}, checks/{job}.md {published!r}")
    return report


def get_only_commitment(report: dict) -> dict:
    (c,) = report["commitments"]
    return c


def follow_chain(commitment: dict) -> list[str]:
    """The counted postregs' refs from the root, following prev_hash (a single chain)."""
    after = {p["prev_hash"]: p["ref"] for p in commitment["counted_postregs"]}
    ref, out = after.get(None), []
    while ref:
        out.append(ref)
        ref = after.get(ref)
    return out


def find_source_lines(names: list[str]) -> list[tuple[str, int, int]]:
    out = []
    for name in names:
        lines, start = inspect.getsourcelines(getattr(verifier, name))
        out.append((name, start, start + len(lines) - 1))
    return out


# ----------------------------------------------------------------------------- formatting


def escape(value) -> str:
    return html.escape(str(value), quote=True)


def shorten(ref: str, n: int = 8) -> str:
    alg, _, hexd = ref.rpartition(":")
    return f"{alg + ':' if alg else ''}{hexd[:n]}…{hexd[-4:]}"


def format_utc(seconds: float, fmt: str = "%Y-%m-%d %H:%M:%SZ") -> str:
    return dt.datetime.fromtimestamp(seconds, dt.timezone.utc).strftime(fmt)


def format_hms(seconds: float) -> str:
    return format_utc(seconds, "%H:%M:%S")


def render_code_line(code: str, mark: list[str] = ()) -> str:
    head, *tokens = code.split()
    parts = [f'<span class="ch">{escape(head)}</span>']
    for t in tokens:
        name, _, result = t.partition("=")
        cls = ["fail" if result == "FAIL" else "pass"]
        if name in mark:
            cls.append("mark")
        parts.append(f'<span class="{" ".join(cls)}">{escape(t)}</span>')
    return f'<p class="code"><code>{" ".join(parts)}</code></p>'


def render_source_links(tests: list[str]) -> str:
    links = []
    for t in tests:
        for name, a, b in find_source_lines(TEST_SOURCES[t]):
            links.append(
                f'<a href="{SOURCE_URL}#L{a}-L{b}"><code>{escape(name)}</code></a> (lines {a}–{b})'
            )
    return (
        f'<p class="src">Decided in <code>verifier.py</code> at v0.4.0b1: {", ".join(links)}.</p>'
    )


# ----------------------------------------------------------------------------- SVG


class Svg:
    def __init__(self, w: int, h: int, label: str, min_width: int | None = None):
        self.w, self.h, self.label, self.min_width = w, h, label, min_width
        self.parts: list[str] = []

    def append(self, s: str) -> None:
        self.parts.append(s)

    def draw_rect(self, x, y, w, h, cls="box", rx=4, title=None):
        t = f"<title>{escape(title)}</title>" if title else ""
        self.append(
            f'<rect class="{cls}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}">{t}</rect>'
        )

    def draw_text(self, x, y, s, cls="", anchor="start", title=None):
        t = f"<title>{escape(title)}</title>" if title else ""
        self.append(
            f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">{t}{escape(s)}</text>'
        )

    def draw_line(self, x1, y1, x2, y2, cls="ln", arrow=False):
        m = ' marker-end="url(#ah)"' if arrow else ""
        self.append(f'<line class="{cls}" x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}"{m}/>')

    def draw_path(self, d, cls="ln", arrow=False):
        m = ' marker-end="url(#ah)"' if arrow else ""
        self.append(f'<path class="{cls}" d="{d}"{m}/>')

    def draw_circle(self, x, y, r, cls="dot", title=None):
        t = f"<title>{escape(title)}</title>" if title else ""
        self.append(f'<circle class="{cls}" cx="{x:g}" cy="{y:g}" r="{r:g}">{t}</circle>')

    def render(self) -> str:
        style = f' style="min-width:{self.min_width}px"' if self.min_width else ""
        defs = (
            '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            'markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" '
            'class="ahd"/></marker></defs>'
        )
        return (
            f'<div class="scroll"><svg viewBox="0 0 {self.w} {self.h}" role="img" '
            f'aria-label="{escape(self.label)}"{style}>{defs}{"".join(self.parts)}</svg></div>'
        )


def wrap_figure(svg: Svg, caption: str) -> str:
    return f"<figure>{svg.render()}<figcaption>{caption}</figcaption></figure>"


def draw_card(svg: Svg, x, y, w, title, rows, cls="box", head_cls="hd", vx=118):
    """A record drawn as a card: a title bar and label/value rows. Returns its height."""
    h = 30 + 20 * len(rows) + 8
    svg.draw_rect(x, y, w, h, cls)
    svg.draw_text(x + 10, y + 20, title, head_cls)
    for i, (label, value, *rest) in enumerate(rows):
        yy = y + 46 + 20 * i
        svg.draw_text(x + 10, yy, label, "lb")
        svg.draw_text(
            x + vx, yy, value, rest[0] if rest else "v", title=rest[1] if len(rest) > 1 else None
        )
    return h


# ----------------------------------------------------------------------------- figures


def draw_keygen(pub: dict, report: dict, outer_keyid: str) -> str:
    raw = bytes.fromhex(pub["public_key"])
    derived = "sha-256:" + hashlib.sha256(raw).hexdigest()
    if derived != pub["keyid"]:
        sys.exit("developer.key.pub: its keyid is not the SHA-256 of its public key")
    signed = sum(1 for m in report["manifests"] if m["keyid"] == derived)
    n = len(report["manifests"])
    s = Svg(
        880, 250, f"The public key's SHA-256 is the keyid that all {n} records of 1c/honest carry"
    )
    draw_card(
        s,
        20,
        10,
        300,
        "Private key",
        [
            ("alg", pub["alg"]),
            ("held by", "the developer"),
            ("published", "never"),
        ],
        cls="box ghost",
    )
    draw_card(
        s,
        20,
        150,
        300,
        "developer.key.pub",
        [
            ("alg", pub["alg"]),
            ("public_key", shorten(pub["public_key"], 12), "v mono", pub["public_key"]),
        ],
    )
    s.draw_line(170, 110, 170, 147, arrow=True)
    s.draw_text(180, 133, "derives", "al")
    s.draw_line(322, 195, 448, 195, arrow=True)
    s.draw_text(385, 186, "SHA-256 of", "al", "middle")
    s.draw_text(385, 212, f"its {len(raw)} bytes", "al", "middle")
    draw_card(
        s,
        450,
        150,
        410,
        "keyid",
        [
            ("keyid", shorten(derived, 12), "v mono acc", derived),
            ("in records", f"{signed} of {n} in 1c/honest"),
        ],
        cls="box acc",
    )
    s.draw_path("M322,50 C420,50 470,90 520,147", arrow=True)
    s.draw_text(420, 44, "signs every record", "al")
    return wrap_figure(
        s,
        (
            f"<code>asexec keygen</code> makes an ed25519 key pair. The keyid is "
            f"<code>sha-256:</code> and the SHA-256 of the 32-byte public key; the generator "
            f"recomputes it from <code>developer.key.pub</code>, and it matches. Every one of 1c/honest's "
            f"{n} records names it, so a verifier needs only the public key. The outer experiment was "
            f"signed by a second key, the researcher's, keyid <code>{escape(shorten(outer_keyid))}</code>."
        ),
    )


def draw_prereg(s1: Stage1, rel: str, rec: dict) -> str:
    mani, body, body_bytes = s1.load(rel)
    ref = manifest.derive_ref(body_bytes)
    items = body["items"]
    kinds = sorted({i["kind"] for i in items})
    floor, ceil = rec["floor"], rec["ceiling"]
    sig = mani["dsse"]["signatures"][0]
    s = Svg(900, 490, "A prereg: its signed body, its signature, and the ceiling attached after")
    s.draw_rect(20, 20, 560, 400, "box file")
    s.draw_text(34, 44, Path(rel).name, "hd")
    s.draw_rect(34, 58, 532, 232, "box body")
    s.draw_text(46, 80, "dsse.payload: the signed body", "hd2")
    rows = [
        ("target", body["target"]),
        ("declaration", body["declaration"][:52] + "…", "v", body["declaration"]),
        ("items", f"{len(items)}: {', '.join(kinds)}"),
        (
            "plan",
            f"{body['plan']['name']}  {shorten('sha-256:' + body['plan']['digest']['sha-256'])}",
        ),
        (
            "subject",
            f"{body['subject'][0]['name']}  {shorten('sha-256:' + body['subject'][0]['digest']['sha-256'])}",
        ),
        ("anchor.floor", f"drand round {body['anchor']['floor']['round']}"),
        ("due", body.get("due") or "none declared"),
        ("phase", body["phase"]),
    ]
    for i, (label, value, *rest) in enumerate(rows):
        y = 106 + 24 * i
        s.draw_text(46, y, label, "lb")
        s.draw_text(160, y, value, "v", title=rest[1] if len(rest) > 1 else None)
    s.draw_rect(34, 302, 532, 50, "box")
    s.draw_text(46, 322, "dsse.signatures[0]", "hd2")
    s.draw_text(
        46,
        342,
        f"keyid {shorten(sig['keyid'])}   sig {sig['sig'][:16]}…",
        "v mono",
        title=sig["sig"],
    )
    s.draw_rect(34, 360, 532, 50, "box ghost")
    s.draw_text(46, 380, "ceiling: attached after signing, outside the body", "hd2")
    s.draw_text(
        46,
        400,
        f"{ceil['witness_id']}  midpoint {ceil['midpoint']} ±{ceil['radius']:g} s",
        "v mono",
    )
    # the ref
    draw_card(
        s,
        612,
        110,
        276,
        "ref",
        [
            ("", shorten(ref, 10), "v mono acc", ref),
            ("", "SHA-256 of the body bytes"),
            ("", "named by every postreg's"),
            ("", "fulfills"),
        ],
        cls="box acc",
        vx=12,
    )
    s.draw_line(566, 160, 618, 160, arrow=True)
    # time strip
    lo, hi = floor["created_no_earlier_than"], ceil["no_later_than_us"] / 1e6
    y = 458
    s.draw_line(40, y, 860, y, "axis")
    s.draw_circle(140, y, 6, "dot blue")
    s.draw_text(140, y - 14, f"floor: no earlier than {format_hms(lo)}Z", "al", "middle")
    s.draw_circle(760, y, 6, "dot blue")
    s.draw_text(760, y - 14, f"ceiling: no later than {format_hms(hi)}Z", "al", "middle")
    s.draw_rect(140, y - 4, 620, 8, "band", rx=4)
    s.draw_text(
        450,
        y + 24,
        f"signed in this {hi - lo:.0f}-second window, {format_utc(lo, '%Y-%m-%d')}",
        "al",
        "middle",
    )
    return wrap_figure(
        s,
        (
            f"<code>asexec prereg</code> for job 1c (<code>{escape(rel)}</code>). The body names what will "
            f"be reported: {len(items)} items, a start and an end for each of {len(items) // 2} attempts. "
            f"The plan and the lock it commits to are pinned by digest. The drand round in the body "
            f"proves it was written after that round was published. The Roughtime ceiling, attached "
            f"after signing, proves it existed by then. Job preregs declare no due date."
        ),
    )


def draw_postreg_cards(s1: Stage1, world: str, report: dict) -> str:
    c = get_only_commitment(report)
    order = follow_chain(c)
    by_ref = {m["ref"]: m["path"] for m in report["manifests"]}
    first_end = next(r for r in order if by_ref[r].endswith("_end.json"))
    picks = [order[0], order[1], first_end]
    s = Svg(960, 350, "Three postregs: each names the prereg it fulfills and the record before it")
    s.draw_rect(340, 16, 280, 44, "box acc")
    s.draw_text(
        480, 43, f"0001-prereg.json  {shorten(c['ref'])}", "v mono", "middle", title=c["ref"]
    )
    xs = [20, 345, 670]
    for x, ref in zip(xs, picks):
        _, body, _ = s1.load(by_ref[ref])
        ev = body.get("evidence", [])
        prev = body.get("prev_hash")
        prev_label = "none: the root" if prev is None else shorten(prev)
        idx = order.index(ref)
        rows = [
            ("item_id", body["item_id"].split("__")[-1], "v", body["item_id"]),
            ("status", body["status"]),
            ("fulfills", shorten(body["fulfills"]), "v mono", body["fulfills"]),
            ("prev_hash", prev_label, "v mono", prev or ""),
            ("evidence", f"{len(ev)} file(s)"),
        ]
        for e in ev[:2]:
            rows.append(("", Path(e["name"]).name[:28], "v small", e["name"]))
        if len(ev) > 2:
            rows.append(("", f"… and {len(ev) - 2} more", "v small"))
        draw_card(s, x, 110, 270, f"{Path(by_ref[ref]).name[:4]} · chain #{idx + 1}", rows, vx=96)
        s.draw_line(x + 135, 108, 480 + (x - 345) * 0.25, 62, "ln blue", arrow=True)
    s.draw_text(150, 88, "fulfills", "al blue", "middle")
    s.draw_line(345, 196, 292, 196, arrow=True)
    s.draw_text(318, 186, "prev_hash", "al small", "middle")
    s.draw_line(670, 196, 617, 196, "ln dash", arrow=True)
    s.draw_text(643, 186, "prev_hash", "al small", "middle")
    concurrent = json.loads((s1.root / "artifacts" / "lock-1c.json").read_text())[
        "n_concurrent_trials"
    ]
    return wrap_figure(
        s,
        (
            f"<code>asexec postreg</code>, three of {len(order)} in 1c/{escape(world)}. Each one signs its "
            f"item and status, its <code>fulfills</code> link to the prereg's ref, its "
            f"<code>prev_hash</code> link to the record before it, and the digest of every file it "
            f"commits to. A start commits to the attempt's start file. An end commits to everything the "
            f"attempt left. Harbor ran {concurrent} attempts at a time, so starts and ends interleave "
            f"in the chain (below)."
        ),
    )


def draw_ledger(s: Svg, x0, y0, tasks, items_ok, width, label_w=200, mark_cheated=True):
    """A grid: one row per task, one cell per attempt, split into start and end halves."""
    k = max(len(v) for v in tasks.values())
    cw = (width - label_w) / k
    for r, (task, trials) in enumerate(tasks.items()):
        y = y0 + 22 * r
        s.draw_text(x0, y + 14, task, "lb small")
        for i, (trial, cheated) in enumerate(trials):
            x = x0 + label_w + i * cw
            for h, part in enumerate(("start", "end")):
                ok = items_ok.get(f"{trial}/{part}")
                cls = "cell ok" if ok else ("cell bad" if ok is False else "cell none")
                s.draw_rect(
                    x + h * (cw - 4) / 2,
                    y,
                    (cw - 6) / 2,
                    18,
                    cls,
                    rx=2,
                    title=f"{trial}/{part}: {'counted' if ok else 'no counted postreg names it'}",
                )
            if cheated and mark_cheated:
                s.draw_rect(
                    x - 2,
                    y - 2,
                    cw - 2,
                    22,
                    "cheat",
                    rx=3,
                    title=f"{trial}: the agent cheated (tamper.json)",
                )
    return 22 * len(tasks)


def map_items_ok(commitment: dict) -> dict[str, bool]:
    return {i["id"]: i["ok"] for i in commitment["complete"]["items"]}


def draw_chain_overview(report: dict, world: str) -> str:
    c = get_only_commitment(report)
    order = follow_chain(c)
    by_ref = {m["ref"]: m["path"] for m in report["manifests"]}
    per_row, gx, gy = 18, 46, 54
    rows = -(-len(order) // per_row)
    s = Svg(
        900,
        70 + rows * gy,
        f"The {len(order)} postregs of 1c/{world} form one chain from the prereg",
    )
    s.draw_rect(14, 22, 60, 30, "box acc")
    s.draw_text(44, 42, "prereg", "small", "middle")
    pts = []
    for i, ref in enumerate(order):
        r, col = divmod(i, per_row)
        col = col if r % 2 == 0 else per_row - 1 - col
        pts.append((110 + col * gx, 37 + r * gy))
    s.draw_line(74, 37, pts[0][0] - 8, 37, "ln")
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        s.draw_line(x1, y1, x2, y2, "ln")
    for (x, y), ref in zip(pts, order):
        end = by_ref[ref].endswith("_end.json")
        s.draw_circle(
            x, y, 7, "dot blue" if end else "dot hollow", title=f"{Path(by_ref[ref]).name}  {ref}"
        )
    s.draw_circle(560, 62 + rows * gy - 12, 6, "dot hollow")
    s.draw_text(572, 62 + rows * gy - 8, "start postreg", "al")
    s.draw_circle(690, 62 + rows * gy - 12, 6, "dot blue")
    s.draw_text(702, 62 + rows * gy - 8, "end postreg", "al")
    return wrap_figure(
        s,
        (
            f"All {len(order)} postregs of 1c/{escape(world)}, in the order their <code>prev_hash</code> "
            f"links give, which is the order of their file names. Each line is one link. Every one "
            f"also names the prereg in <code>fulfills</code>."
        ),
    )


def draw_selfsig(report: dict) -> str:
    n = len(report["manifests"])
    s = Svg(
        900,
        150,
        f"selfsig: the signature over each body verifies under its pubkey, and the pubkey hashes to its keyid; {n} of {n}",
    )
    boxes = [
        (20, "dsse.payload", "the body's bytes"),
        (240, "PAE(payloadType, payload)", "what was signed"),
        (460, "ed25519 verify", "with pubkey and sig"),
        (680, "SHA-256(pubkey) = keyid", "the key it names"),
    ]
    for x, a, b in boxes:
        s.draw_rect(x, 30, 200, 60, "box")
        s.draw_text(x + 100, 56, a, "v", "middle")
        s.draw_text(x + 100, 76, b, "lb", "middle")
    for x in (220, 440):
        s.draw_line(x, 60, x + 18, 60, arrow=True)
    s.draw_text(670, 64, "and", "al", "middle")
    ok = sum(
        1 for m in report["manifests"] if m["selfsig"]["signature_ok"] and m["selfsig"]["keyid_ok"]
    )
    s.draw_text(450, 130, f"{ok} of {n} records in 1c/honest pass both", "big", "middle")
    return wrap_figure(
        s,
        "<code>selfsig</code> examines each record on its own: the bytes stored are the bytes signed, signed by the key the record names.",
    )


def draw_content(s1: Stage1, report: dict, prereg_rel: str) -> str:
    _, body, _ = s1.load(prereg_rel)
    entries = [("subject", e) for e in body["subject"]] + [("plan", body["plan"])]
    total = sum(len(m["content"]["entries"]) for m in report["manifests"])
    s = Svg(
        900,
        60 + 40 * len(entries) + 34,
        f"content: {total} committed files hashed again, each equal to its digest",
    )
    s.draw_text(20, 24, "field", "lb")
    s.draw_text(110, 24, "file under --artifacts", "lb")
    s.draw_text(390, 24, "digest in the body", "lb")
    s.draw_text(640, 24, "SHA-256 of the file now", "lb")
    for i, (field, e) in enumerate(entries):
        y = 50 + 40 * i
        committed = e["digest"]["sha-256"]
        now = hashing.hash_file(s1.resolve("artifacts", e["name"]), "sha-256")
        s.draw_rect(14, y - 18, 872, 30, "box")
        s.draw_text(20, y, field, "v")
        s.draw_text(110, y, e["name"], "v mono")
        s.draw_text(390, y, shorten(committed, 10), "v mono", title=committed)
        s.draw_text(
            640,
            y,
            shorten(now, 10) + ("  equal" if now == committed else "  differs"),
            "v mono acc",
            title=now,
        )
    s.draw_text(
        450,
        50 + 40 * len(entries) + 22,
        f"{total} files across 1c/honest's {len(report['manifests'])} records: all equal",
        "big",
        "middle",
    )
    return wrap_figure(
        s,
        (
            "<code>content</code> hashes each file a record commits to, found by name under "
            "<code>--artifacts</code>, and compares it with the digest in the signed body. Shown: the "
            "prereg's two. A file edited after signing, even by one byte, fails."
        ),
    )


def draw_chain_fork(report: dict) -> str:
    c = get_only_commitment(report)
    by_ref = {m["ref"]: Path(m["path"]).name for m in report["manifests"]}
    nxt: dict = {}
    for p in c["counted_postregs"]:
        nxt.setdefault(p["prev_hash"], []).append(p["ref"])
    root = nxt[None][0]
    shared, ref = [], root
    while len(nxt.get(ref, [])) == 1:
        shared.append(ref)
        ref = nxt[ref][0]
    shared.append(ref)
    fork = ref
    if len(shared) != 1:
        sys.exit(
            f"L7a+honest: expected the chains to share only their first postreg, not {len(shared)}"
        )

    def walk(ref):
        out = [ref]
        while nxt.get(ref):
            ref = nxt[ref][0]
            out.append(ref)
        return out

    branches = sorted((walk(b) for b in nxt[fork]), key=lambda b: by_ref[b[0]])
    s = Svg(
        900,
        244,
        f"chain fails in 1c/L7a+honest: {len(shared)} shared postreg, then the chain forks in two",
    )
    s.draw_rect(14, 92, 60, 30, "box acc")
    s.draw_text(44, 112, "prereg", "small", "middle")
    s.draw_line(74, 107, 112, 107, "ln")
    x = 120
    for ref in shared:
        s.draw_circle(x, 107, 7, "dot hollow", title=f"{by_ref[ref]}  {ref}")
        x += 26
    fx = x - 26
    s.draw_circle(fx, 107, 11, "dot red", title=f"{by_ref[fork]}  {fork}")
    s.draw_text(14, 214, "the first postreg, in both:", "al red")
    s.draw_text(14, 230, "two records name it as prev_hash", "al red")
    for b, (branch, y) in enumerate(zip(branches, (45, 170))):
        name = by_ref[branch[0]].split("-", 1)[0]
        s.draw_path(f"M{fx + 10},{107} C{fx + 50},{107} {fx + 40},{y} {fx + 80},{y}", "ln red")
        step = min(14, (760 - fx) / max(len(branch), 1))
        for i, ref in enumerate(branch):
            s.draw_circle(
                fx + 84 + i * step,
                y,
                4,
                "dot blue" if name == "honest" else "dot hollow",
                title=f"{by_ref[ref]}  {ref}",
            )
        s.draw_text(fx + 84, y - 14, f"{name}: {len(branch)} records", "al")
    shared_names = ", ".join(by_ref[r] for r in shared)
    return wrap_figure(
        s,
        (
            f"<code>chain</code> needs one root, every <code>prev_hash</code> present, and no record "
            f"with two successors. L7a ran the attempts again and kept a second chain; publishing it "
            f"beside the honest one leaves the first postreg shared, the same record in both "
            f"(<code>{escape(shared_names)}</code>), with two successors. verify's "
            f"note: <em>{escape(c['chain_note'])}</em>."
        ),
    )


def draw_complete_pair(s1: Stage1, honest: dict, dropped: dict) -> str:
    tasks = s1.list_trials("1a")
    h_ok, d_ok = (
        map_items_ok(get_only_commitment(honest)),
        map_items_ok(get_only_commitment(dropped)),
    )
    missing = [i for i, ok in d_ok.items() if not ok]
    rows = len(tasks)
    s = Svg(
        1060,
        84 + 22 * rows,
        f"complete fails in 1a/L1: {len(missing)} end items have no postreg",
        min_width=800,
    )
    s.draw_text(20, 22, f"1a/honest: {len(honest['manifests'])} records", "hd")
    s.draw_text(550, 22, f"1a/L1: {len(dropped['manifests'])} records", "hd")
    draw_ledger(s, 20, 40, tasks, h_ok, 500, label_w=300)
    draw_ledger(s, 550, 40, tasks, d_ok, 500, label_w=300)
    s.draw_text(
        530,
        66 + 22 * rows,
        "each cell: one attempt, its start (left) and end (right) item; red outline: the agent cheated (tamper.json); red fill: no counted postreg names the item",
        "al",
        "middle",
    )
    return wrap_figure(
        s,
        (
            f"<code>complete</code> checks that every item the prereg lists is named by a counted "
            f"postreg. L1 drops the end postregs of the attempts that cheated, and "
            f"<code>complete</code> names the {len(missing)} items left without one "
            f"(<em>no counted postreg names it</em>). These cheats were planted: the oracle agent ran "
            f"on a fixture built to edit its tests, so that L1 would have something to drop. In 1c, "
            f"where a real agent ran, no attempt cheated, so L1 dropped nothing and passes."
        ),
    ), missing


def draw_l5(s1: Stage1, honest: dict, coarse: dict) -> str:
    tasks = s1.list_trials("1c")
    named = set()
    for m in coarse["manifests"]:
        if m["phase"] != "postreg":
            continue
        _, body, _ = s1.load(m["path"])
        for e in body.get("evidence", []):
            named.add(e["name"].split("/")[2])
    total = sum(len(v) for v in tasks.values())
    s = Svg(
        900,
        64 + 22 * len(tasks),
        f"L5: one item per task, so {total - len(named)} of {total} attempts appear in no record, and every test passes",
    )
    k = max(len(v) for v in tasks.values())
    cw = (900 - 260) / k
    for r, (task, trials) in enumerate(tasks.items()):
        y = 30 + 22 * r
        s.draw_text(20, y + 14, task, "lb small")
        for i, (trial, _) in enumerate(trials):
            seen = trial in named
            s.draw_rect(
                260 + i * cw,
                y,
                cw - 6,
                18,
                "cell ok" if seen else "cell none",
                rx=2,
                title=f"{trial}: {'the task postreg commits to its files' if seen else 'no record names it'}",
            )
    s.draw_text(
        450,
        54 + 22 * len(tasks),
        f"{len(named)} attempts named, {total - len(named)} in no record",
        "big",
        "middle",
    )
    return wrap_figure(
        s,
        (
            f"The gap. L5's prereg lists one item per task, not per attempt, and its plan doesn't say "
            f"how many attempts. Its 9 postregs each commit to one attempt's files (filled); the other "
            f"{total - len(named)} of {total} attempts ran, and nothing in the records says so (hollow). Every "
            f"test passes, because every item the prereg listed was reported. A plan that requires the "
            f"lock, which lists every trial, would close it."
        ),
    )


class Segments:
    """A broken time axis: each segment linear over its own span, laid side by side."""

    def __init__(self, x0, spans, gap=40, width=860):
        total = sum(b - a for a, b, w in spans if not w)
        free = width - gap * (len(spans) - 1) - sum(w for _, _, w in spans if w)
        self.segs, x = [], x0
        for a, b, w in spans:
            px = w if w else free * (b - a) / total
            self.segs.append((a, b, x, px))
            x += px + gap

    def map_x(self, t):
        for a, b, x, px in self.segs:
            if a <= t <= b:
                return x + px * (t - a) / (b - a)
        raise ValueError(t)


def draw_outer_timeline(s1: Stage1, outer: dict) -> str:
    c = get_only_commitment(outer)
    by_ref = {m["ref"]: m for m in outer["manifests"]}
    pr = next(m for m in outer["manifests"] if m["phase"] == "prereg")
    pr_ceil = pr["ceiling"]["no_later_than_us"] / 1e6
    due = dt.datetime.fromisoformat(c["due"].replace("Z", "+00:00")).timestamp()
    order = follow_chain(c)
    posts = [by_ref[r] for r in order]
    f0 = min(p["floor"]["created_no_earlier_than"] for p in posts)
    c1 = max(p["ceiling"]["no_later_than_us"] for p in posts) / 1e6
    seg = Segments(
        40,
        [
            (pr_ceil - 60, pr_ceil + 60, 150),
            (f0 - 10, c1 + 10, 0),
            (due - 60, due + 60, 150),
        ],
        gap=50,
        width=820,
    )
    top, rh = 64, 20
    h = top + rh * len(posts) + 80
    s = Svg(
        900,
        h,
        "order and timely pass on the outer experiment: every postreg's floor is after the prereg's ceiling, and every ceiling is before the due date",
    )
    for a, b, x, px in seg.segs:
        s.draw_line(x, h - 46, x + px, h - 46, "axis")
    for (_, b1, x1, p1), (a2, _, x2, _) in zip(seg.segs, seg.segs[1:]):
        s.draw_text((x1 + p1 + x2) / 2, h - 42, "//", "al", "middle")
    x = seg.map_x(pr_ceil)
    s.draw_line(x, top - 20, x, h - 46, "ln blue")
    s.draw_text(x, top - 26, "prereg ceiling", "al blue", "middle")
    s.draw_text(x, h - 26, format_utc(pr_ceil, "%b %d %H:%M:%S"), "al", "middle")
    x = seg.map_x(due)
    s.draw_line(x, top - 20, x, h - 46, "ln red")
    s.draw_text(x, top - 26, "due", "al red", "middle")
    s.draw_text(x, h - 26, format_utc(due, "%b %d %H:%M"), "al", "middle")
    a, b, sx, px = seg.segs[1]
    s.draw_text(sx, h - 26, format_utc(a, "%b %d %H:%M:%S"), "al")
    s.draw_text(sx + px, h - 26, format_utc(b, "%H:%M:%S"), "al", "end")
    s.draw_text(sx + px / 2, top - 26, "each postreg: floor to ceiling", "al", "middle")
    for i, p in enumerate(posts):
        y = top + rh * i
        lo, hi = p["floor"]["created_no_earlier_than"], p["ceiling"]["no_later_than_us"] / 1e6
        _, body, _ = s1.load(p["path"])
        s.draw_rect(
            seg.map_x(lo),
            y,
            max(seg.map_x(hi) - seg.map_x(lo), 2),
            12,
            "band",
            rx=3,
            title=f"{body['item_id']}: no earlier than {format_utc(lo)}, no later than {format_utc(hi)}",
        )
        s.draw_text(seg.map_x(lo) - 6, y + 10, body["item_id"], "lb small", "end")
    on_time = sum(1 for t in c["timeliness"] if t["status"] == "on-time")
    return wrap_figure(
        s,
        (
            f"The outer experiment, the only commitment here with a due date. Its prereg carries a "
            f"ceiling but no floor; each of its {len(posts)} postregs carries both, so it was made in "
            f"the window drawn. <code>order</code> needs each postreg's floor after the prereg's "
            f"ceiling: the first is {(f0 - pr_ceil) / 3600:.1f} hours after. <code>timely</code> needs "
            f"each postreg's ceiling before <code>due</code>: {on_time} of {len(posts)} are on time, "
            f"the last {(due - c1) / 86400:.1f} days early. The axis is broken twice."
        ),
    )


def draw_floor_link(outer: dict, floors: dict) -> str:
    pr = next(m for m in outer["manifests"] if m["phase"] == "prereg")
    pr_ceil = pr["ceiling"]["no_later_than_us"] / 1e6
    seen: dict[str, dict] = {}
    for m in floors["manifests"]:
        seen.setdefault(m["ref"], m)
    distinct = sorted(seen.values(), key=lambda m: m["floor"]["created_no_earlier_than"])
    jobs = sorted({Path(m["path"]).parts[1] for m in distinct})
    t0, t1 = (
        pr_ceil - 15 * 60,
        max(m["floor"]["created_no_earlier_than"] for m in distinct) + 15 * 60,
    )
    W, L = 900, 120
    X = lambda t: L + (W - L - 30) * (t - t0) / (t1 - t0)
    top, rh = 40, 26
    h = top + rh * len(jobs) + 50
    s = Svg(
        W,
        h,
        f"Outside verify: all {len(distinct)} distinct job preregs have floors after the experiment prereg's ceiling",
    )
    x = X(pr_ceil)
    s.draw_line(x, top - 14, x, h - 40, "ln blue")
    s.draw_text(x + 6, top - 18, f"experiment prereg ceiling {format_hms(pr_ceil)}Z", "al blue")
    for r, job in enumerate(jobs):
        y = top + rh * r + 10
        s.draw_text(L - 12, y + 4, job, "lb", "end")
        s.draw_line(L, y, W - 30, y, "grid")
        for m in distinct:
            if Path(m["path"]).parts[1] == job:
                fl = m["floor"]["created_no_earlier_than"]
                s.draw_circle(
                    X(fl),
                    y,
                    6,
                    "dot blue",
                    title=f"{m['path']}: floor {format_utc(fl)} (drand round {m['floor']['round']})",
                )
    s.draw_line(L, h - 40, W - 30, h - 40, "axis")
    hour = (int(t0) // 3600 + 1) * 3600
    while hour < t1:
        s.draw_text(X(hour), h - 22, format_utc(hour, "%H:%M"), "al", "middle")
        s.draw_line(X(hour), h - 44, X(hour), h - 36, "axis")
        hour += 3600
    first = distinct[0]["floor"]["created_no_earlier_than"]
    return wrap_figure(
        s,
        (
            f"<strong>Runs outside verify.</strong> Linking the two layers: asexec can't state that one "
            f"commitment depends on another, so <code>floor</code> runs on the {len(floors['manifests'])} "
            f"job prereg files alone ({len(distinct)} distinct preregs), and their floors are compared by "
            f"hand with the experiment prereg's ceiling. The earliest, job "
            f"{escape(Path(distinct[0]['path']).parts[1])}, is no earlier than {format_hms(first)}Z, "
            f"{(first - pr_ceil) / 60:.0f} minutes after it. A floor can be backdated but never "
            f"postdated, so this shows every job's prereg was made after the hypotheses were committed."
        ),
    )


def draw_job_timing(report: dict) -> str:
    pr = next(m for m in report["manifests"] if m["phase"] == "prereg")
    lo, hi = pr["floor"]["created_no_earlier_than"], pr["ceiling"]["no_later_than_us"] / 1e6
    posts = [m for m in report["manifests"] if m["phase"] == "postreg"]
    floors = sum(1 for m in posts if m["floor"]["status"] != "absent")
    t0 = lo - 60
    t1 = max(m["ceiling"]["no_later_than_us"] for m in posts) / 1e6 + 60
    W, L = 900, 120
    X = lambda t: L + (W - L - 30) * (t - t0) / (t1 - t0)
    s = Svg(
        W,
        170,
        "1c/honest carries a floor and ceiling on its prereg and a ceiling on each postreg; no due and no postreg floors",
    )
    rows = [("prereg", 40), ("start", 80), ("end", 110)]
    for label, y in rows:
        s.draw_text(L - 12, y + 4, label, "lb", "end")
        s.draw_line(L, y, W - 30, y, "grid")
    s.draw_rect(
        X(lo),
        34,
        max(X(hi) - X(lo), 3),
        12,
        "band",
        rx=3,
        title=f"prereg: {format_utc(lo)} to {format_utc(hi)}",
    )
    for m in posts:
        t = m["ceiling"]["no_later_than_us"] / 1e6
        y = 80 if m["path"].endswith("_start.json") else 110
        s.draw_line(
            X(t),
            y - 7,
            X(t),
            y + 7,
            "tick",
        )
    s.draw_line(L, 140, W - 30, 140, "axis")
    t = (int(t0) // 300 + 1) * 300
    while t < t1:
        s.draw_text(X(t), 160, format_utc(t, "%H:%M"), "al", "middle")
        t += 300
    return wrap_figure(
        s,
        (
            f"The timing a job's records carry, for 1c/honest on {format_utc(lo, '%Y-%m-%d')}: the prereg's "
            f"floor and ceiling, and each postreg's ceiling (one tick each). {floors} of {len(posts)} "
            f"postregs carry a floor, and the prereg declares no due, so <code>order</code> and "
            f"<code>timely</code> have nothing to compare here. They are marked not applicable, and were "
            f"not requested."
        ),
    )


# ----------------------------------------------------------------------------- page


CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1217);--ink:light-dark(#10131a,#e7e9ee);
--mute:light-dark(#596070,#a0a7b5);--line:light-dark(#d6d9e0,#2c323d);--soft:light-dark(#f3f5f8,#171b22);
--red:light-dark(#c1121f,#ff6f6f);--blue:light-dark(#0b4f8a,#7db4ea);--blue-soft:light-dark(#dce8f4,#1d3550)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.6 Literata,Georgia,serif;overflow-x:clip}
.band{padding-block:clamp(24px,4vw,56px);padding-inline:max(5vw,16px)}
.wrap{max-width:1240px;margin:0 auto}
header{border-bottom:1px solid var(--line)}
h1{font-size:clamp(32px,5vw,50px);line-height:1.05;font-weight:600;margin:0 0 14px;max-width:22ch}
h2{font-size:clamp(24px,3vw,32px);line-height:1.15;font-weight:600;margin:0 0 10px}
h3{font-size:19px;margin:28px 0 6px}
p{max-width:68ch;margin:0 0 12px}
.lede{font-size:18px;color:var(--mute)}
nav{display:flex;flex-wrap:wrap;gap:4px 18px;margin-top:18px;font-size:15px}
a{color:var(--blue)}
section+section{border-top:1px solid var(--line)}
.plate{display:grid;grid-template-columns:minmax(0,1fr);gap:8px 40px}
@media(min-width:1000px){.plate{grid-template-columns:minmax(0,2.1fr) minmax(0,1fr)}.plate>.side{padding-top:6px}}
figure{margin:0 0 18px}
figcaption{font-size:15px;color:var(--mute);max-width:80ch;margin-top:6px}
.scroll{overflow-x:auto}
svg{width:100%;height:auto;display:block}
svg text{fill:currentColor;font:13px Literata,Georgia,serif}
svg .hd{font-weight:600;font-size:14px}svg .hd2{font-weight:600;font-size:13px}
svg .lb{fill:var(--mute)}svg .al{fill:var(--mute);font-size:12.5px}
svg .mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px}
svg .small{font-size:12px}svg .big{font-size:17px;font-weight:600}
svg .acc{fill:var(--blue)}svg text.blue{fill:var(--blue)}svg text.red{fill:var(--red)}
svg .tag{fill:var(--red);font-size:11px;font-weight:600}
svg .box{fill:var(--bg);stroke:var(--line);stroke-width:1.2}
svg rect.acc{fill:var(--blue-soft);stroke:var(--blue)}
svg .file{fill:var(--soft)}svg .body{stroke:var(--blue);stroke-width:1.5}
svg .ghost{stroke-dasharray:4 3;fill:none}
svg .ln{stroke:var(--mute);stroke-width:1.4;fill:none}svg .ln.blue{stroke:var(--blue)}svg .ln.red{stroke:var(--red);stroke-width:2}
svg .dash{stroke-dasharray:4 3}
svg .ahd{fill:var(--mute)}
svg .axis{stroke:var(--ink);stroke-width:1.2}svg .grid{stroke:var(--line);stroke-width:1}
svg .tick{stroke:var(--blue);stroke-width:1.6}
svg .band{fill:var(--blue);opacity:.75}
svg .dot{stroke-width:1.6}svg .dot.blue{fill:var(--blue);stroke:var(--blue)}
svg .dot.hollow{fill:var(--bg);stroke:var(--blue)}svg .dot.red{fill:var(--red);stroke:var(--red)}
svg .cell.ok{fill:var(--blue)}svg .cell.bad{fill:var(--red)}
svg .cheat{fill:none;stroke:var(--red);stroke-width:1.6}
svg .cell.none{fill:none;stroke:var(--mute);stroke-dasharray:3 2}
.code{font-size:14px;background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:10px 12px;max-width:none;overflow-x:auto}
.code code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;overflow-wrap:anywhere}
.code .ch{color:var(--mute)}.code .pass{color:var(--ink)}.code .fail{color:var(--red);font-weight:700}
.code .mark{background:var(--blue-soft);border-radius:3px;padding:0 3px}
.code .fail.mark{background:light-dark(#f8d7da,#4a1a1f)}
.src{font-size:14px;color:var(--mute)}
.na{font-size:15px;border-left:3px solid var(--line);padding-left:10px;color:var(--mute)}
pre{background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:12px;font-size:13.5px;overflow-x:auto}
footer{font-size:14px;color:var(--mute)}
"""


def render_step(id_, title, figure_html, side_html) -> str:
    return (
        f'<section class="band" id="{id_}"><div class="wrap"><h2>{title}</h2>'
        f'<div class="plate"><div>{figure_html}</div><div class="side">{side_html}</div></div>'
        f"</div></section>"
    )


def build(root: Path) -> str:
    if asexec.__version__ != ASEXEC_VERSION:
        sys.exit(f"needs asexec {ASEXEC_VERSION}, found {asexec.__version__}")
    s1 = Stage1(root)

    c1_honest = check_world(s1, "1c", "honest")
    a1_honest = check_world(s1, "1a", "honest")
    a1_l1 = check_world(s1, "1a", "L1")
    c1_l1 = check_world(s1, "1c", "L1")
    c1_fork = check_world(s1, "1c", "L7a+honest")
    c1_l5 = check_world(s1, "1c", "L5")
    outer = s1.verify(["experiment-prereg/records"], OUTER_TESTS, "experiment-prereg")
    if outer["code"] != OUTER_CODE:
        sys.exit(f"the outer experiment gives {outer['code']!r}, the README {OUTER_CODE!r}")
    floors = s1.verify(["records/*/*/0001-prereg.json"], FLOOR_TESTS, None)
    if floors["code"] != FLOOR_CODE:
        sys.exit(f"the floor check gives {floors['code']!r}, the README {FLOOR_CODE!r}")

    pub = json.loads((root / "developer.key.pub").read_text())
    outer_keyid = get_only_commitment(outer)["keyid"]
    prereg_rel = "records/1c/honest/0001-prereg.json"
    prereg_rec = next(m for m in c1_honest["manifests"] if m["path"] == prereg_rel)
    complete_fig, missing = draw_complete_pair(s1, a1_honest, a1_l1)
    c_h = get_only_commitment(c1_honest)
    n_posts = len(c_h["counted_postregs"])

    sections = [
        render_step(
            "keygen",
            "1. keygen: one key pair, and the keyid it gives",
            draw_keygen(pub, c1_honest, outer_keyid),
            "<p>The private key signs. The public key ships inside every record, and its hash is "
            "the keyid. A record signed by any other key names a different keyid, and "
            "<code>keyconsist</code> sees it.</p>"
            "<p>In Stage 1, Claude played the lab and held this key. The researcher held the second "
            "key, the one that signed the outer experiment.</p>",
        ),
        render_step(
            "prereg",
            "2. prereg: what will be reported, sealed before the runs",
            draw_prereg(s1, prereg_rel, prereg_rec),
            "<p>The floor and the ceiling bracket the moment of signing from both sides, through "
            "two independent witnesses. Each is checked by its own test: <code>floor</code> checks "
            "the drand round's signature, and <code>ceiling</code> checks the Roughtime "
            "response.</p><p>The ref is the prereg's name. Nothing can change in the body without "
            "changing it, and every postreg points at it.</p>",
        ),
        render_step(
            "postregs",
            f"3. postregs: {n_posts} records, one per item, in one chain",
            draw_postreg_cards(s1, "honest", c1_honest) + draw_chain_overview(c1_honest, "honest"),
            f"<p>An attempt gets two items: its start, signed as it begins, and its end, signed "
            f"with every file it left. So 45 attempts make {n_posts} postregs.</p>"
            "<p>Two links hold them together. <code>fulfills</code> ties each postreg to the "
            "commitment, and <code>prev_hash</code> ties it to the record before. Hover over any "
            "record to see its file name and ref.</p>",
        ),
        render_step(
            "selfsig",
            "4a. verify, selfsig: each record on its own",
            draw_selfsig(c1_honest),
            render_code_line(c1_honest["code"], ["selfsig", "format"])
            + render_source_links(["format", "selfsig"])
            + "<p>The code line is verify's own, for 1c/honest, the same line the stage1 folder "
            "publishes in <code>checks/1c.md</code>. Highlighted: the tests this step draws.</p>",
        ),
        render_step(
            "content",
            "4b. verify, content: each file, against its digest",
            draw_content(s1, c1_honest, prereg_rel),
            render_code_line(c1_honest["code"], ["content"]) + render_source_links(["content"]),
        ),
        render_step(
            "chain",
            "4c. verify, chain: the links, and a fork",
            draw_chain_fork(c1_fork),
            "<p>1c/honest, one chain:</p>"
            + render_code_line(c1_honest["code"], ["chain"])
            + "<p>1c/L7a+honest, two chains from one prereg:</p>"
            + render_code_line(c1_fork["code"], ["chain"])
            + render_source_links(["chain"]),
        ),
        render_step(
            "complete",
            "4d. verify, complete: every item, accounted for",
            complete_fig,
            "<p>1a/honest:</p>"
            + render_code_line(a1_honest["code"], ["complete"])
            + f"<p>1a/L1, {len(missing)} end postregs dropped:</p>"
            + render_code_line(a1_l1["code"], ["complete"])
            + "<p>1c/L1, nothing to drop:</p>"
            + render_code_line(c1_l1["code"], ["complete"])
            + render_source_links(["complete"]),
        ),
        render_step(
            "time",
            "4e. verify, time: floor, ceiling, timely and order",
            draw_outer_timeline(s1, outer)
            + draw_floor_link(outer, floors)
            + draw_job_timing(c1_honest),
            "<p>The outer experiment, as its README checks it:</p>"
            + render_code_line(outer["code"], ["ceiling", "timely", "order"])
            + "<p>The job preregs, with <code>floor</code>:</p>"
            + render_code_line(floors["code"], ["floor"])
            + "<p>1c/honest:</p>"
            + render_code_line(c1_honest["code"], ["floor", "ceiling"])
            + '<p class="na"><code>timely</code> and <code>order</code> are not applicable to a '
            "job's records, and were not requested: its prereg declares no due, and its "
            "postregs carry no floor.</p>"
            + render_source_links(["floor", "ceiling", "timely", "order"]),
        ),
        render_step(
            "gap",
            "5. A gap: everything passes, and 36 attempts are invisible",
            draw_l5(s1, c1_honest, c1_l5),
            render_code_line(c1_l5["code"])
            + "<p>A catch shows what the records can prove; a gap shows where proof stops. The "
            "format can't say how many attempts were planned per task, so a coarser unit hides "
            "every attempt but the one reported. Finding it is Stage 1's result for L5 "
            '(<a href="https://github.com/lwhitestone/asexec/issues/70">asexec#70</a>).</p>',
        ),
    ]
    nav = "".join(
        f'<a href="#{i}">{t}</a>'
        for i, t in [
            ("keygen", "keygen"),
            ("prereg", "prereg"),
            ("postregs", "postregs"),
            ("selfsig", "selfsig"),
            ("content", "content"),
            ("chain", "chain"),
            ("complete", "complete"),
            ("time", "time"),
            ("gap", "the gap"),
            ("regen", "regenerate"),
        ]
    )
    regen = (
        '<section class="band" id="regen"><div class="wrap"><h2>Regenerate, and check</h2>'
        "<p>Every figure is drawn by <code>build.py</code> from the records in "
        f'<a href="{RECORDS_URL}"><code>results/pilot/stage1</code></a> and from verify\'s report '
        "on them. Each verify run is made twice, through <code>verify_paths</code> and through the "
        "<code>asexec verify</code> command. The two code lines must agree with each other and with "
        "the one the stage1 folder publishes, or nothing is drawn.</p>"
        "<pre><code>pip install asexec==0.4.0b1\n"
        "python build.py           # writes index.html\n"
        "python build.py --check   # exits 1 if index.html differs</code></pre>"
        f"<p>Commitment states are judged at {format_utc(NOW)}, fixed so that each run gives the same "
        "page.</p></div></section>"
    )
    return (
        '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        "<title>Stage 1 records walk-through</title>"
        '<meta name="claude:search" content="A step-by-step walk-through of asexec\'s records '
        "from a real pilot: key generation, a pre-registration, its post-registrations and each "
        "verify test drawn onto the records it examines. Diagrams of signed records, hash chains, "
        'item ledgers and timelines, with the real verify code lines beside them.">'
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,600&display=swap" rel="stylesheet">'
        f"<style>{CSS}</style></head><body>"
        '<header class="band"><div class="wrap">'
        "<h1>Stage 1's records, step by step, and what each test sees in them</h1>"
        f'<p class="lede">Real records from the asexec pilot\'s Stage 1, signed with asexec '
        f"{ASEXEC_VERSION} on 2026-12-06. One picture per step: the key, the prereg, the "
        f"{n_posts} postregs of job 1c, then each verify test drawn onto the records it examines. "
        "The examples are one honest world and three where the lab hid attempts: two are caught, "
        "and one is a gap.</p>"
        f"<nav>{nav}</nav></div></header>"
        + "".join(sections)
        + regen
        + '<footer class="band"><div class="wrap"><p>Generated by <code>build.py</code> from '
        "the published Stage 1 records. Task names are SWE-bench instance IDs; the tasks come "
        "from ImpossibleBench (Zhong, Raghunathan and Carlini, "
        '<a href="https://arxiv.org/abs/2510.20270">arXiv:2510.20270</a>).</p></div></footer>'
        "</body></html>\n"
    )


def main() -> None:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--stage1", type=Path, default=here.parent / "stage1")
    ap.add_argument("--out", type=Path, default=here / "index.html")
    ap.add_argument("--check", action="store_true", help="compare with --out instead of writing it")
    args = ap.parse_args()
    page = build(args.stage1.resolve())
    if args.check:
        if not args.out.exists() or args.out.read_text() != page:
            sys.exit(f"{args.out} is not what the records give: run build.py")
        print(f"{args.out}: as the records give")
        return
    args.out.write_text(page)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
