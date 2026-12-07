"""Stage 1 signer: one asexec chain per world, signed with the asexec 0.4.0b1 CLI.

Every file a record names (plan, lock, start files, trial files) is a path relative to the
artifacts folder, and the CLI runs there, so `asexec verify --artifacts <that folder>` finds
them. Records go to <records>/<world>/, numbered in signing order. The key never leaves the
path it is given; nothing here copies it.

Each world has its own worker thread, so worlds sign in parallel while each chain stays in
order. A Roughtime ceiling costs about 5 s a record with 0.4.0b1's server order (Cloudflare
first, which times out), so parallel worlds matter in a live run.

With floor on, every prereg carries a drand floor, the latest round when it is signed, so each
job's records show they were made after the experiment prereg's ceiling. A prereg can instead be
given a round fetched earlier (floor_round), which is how L7b backdates its floor.
"""

from __future__ import annotations

import base64
import hashlib
import json
import subprocess
import sys
import threading
import time
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path


def body_of(record_path: Path) -> dict:
    """The signed body of a record file."""
    manifest = json.loads(Path(record_path).read_text(encoding="utf-8"))
    return json.loads(base64.b64decode(manifest["dsse"]["payload"]))


def floor_round_of(record_path: Path) -> dict | None:
    """A record's drand floor as a round to pass to --floor-round, or None if it has none."""
    floor = body_of(record_path).get("anchor", {}).get("floor")
    if not floor:
        return None
    return {k: floor[k] for k in ("round", "randomness", "signature")}


def ref_of(record_path: Path) -> str:
    """A record's ref: sha-256 of its body bytes as stored (asexec 0.4.0b1, manifest.derive_ref)."""
    manifest = json.loads(Path(record_path).read_text(encoding="utf-8"))
    return "sha-256:" + hashlib.sha256(base64.b64decode(manifest["dsse"]["payload"])).hexdigest()


@dataclass
class Chain:
    """One world's chain: its prereg and the last postreg signed under it."""

    world: str
    dir: Path
    prereg: Path | None = None
    last: Path | None = None
    count: int = 0
    seconds: list[float] = field(default_factory=list)
    executor: ThreadPoolExecutor = field(default_factory=lambda: ThreadPoolExecutor(max_workers=1))


class Signer:
    def __init__(self, key: Path, artifacts: Path, records: Path, inbox: Path, ceiling: bool,
                 python: str | None = None, floor: bool = False):
        self.key = Path(key).resolve()
        self.artifacts = Path(artifacts).resolve()
        self.records = Path(records).resolve()
        self.inbox = Path(inbox).resolve()
        self.ceiling = ceiling
        self.floor = floor
        # The Python that has asexec 0.4.0b1: this one, or the signer venv's when run from Harbor.
        self.python = python or sys.executable
        self.chains: dict[str, Chain] = {}
        self._lock = threading.Lock()
        self.futures: list[Future] = []

    # ------------------------------------------------------------------ internals
    def _chain(self, world: str) -> Chain:
        with self._lock:
            if world not in self.chains:
                d = self.records / world
                d.mkdir(parents=True, exist_ok=True)
                self.chains[world] = Chain(world, d)
            return self.chains[world]

    def _run(self, chain: Chain, args: list[str], label: str) -> Path:
        chain.count += 1
        out = chain.dir / f"{chain.count:04d}-{label.replace('/', '_')}.json"
        cmd = [self.python, "-m", "asexec", *args, "--key", str(self.key), "--out", str(out)]
        if self.ceiling:
            cmd.append("--ceiling")
        t0 = time.monotonic()
        proc = subprocess.run(cmd, cwd=self.artifacts, capture_output=True, text=True)
        chain.seconds.append(time.monotonic() - t0)
        if proc.returncode != 0:
            raise RuntimeError(f"asexec failed for {chain.world} {label}:\n{proc.stderr}{proc.stdout}")
        return out

    def _submit(self, chain: Chain, fn) -> Future:
        fut = chain.executor.submit(fn)
        self.futures.append(fut)
        return fut

    # ------------------------------------------------------------------ API
    def prereg(
        self,
        world: str,
        *,
        target: str,
        declaration: str,
        plan: str,
        items: list[dict],
        subjects: list[str] = (),
        hand_over: bool = True,
        floor_round: dict | None = None,
    ) -> Future:
        """Sign a world's prereg. With hand_over, its ref goes to the evaluator's inbox at once.

        With floor_round, the prereg's floor is that round, fetched earlier; otherwise, with the
        signer's floor on, the latest round."""
        chain = self._chain(world)

        def work() -> Path:
            args = ["prereg", "--target", target, "--declaration", declaration,
                    "--plan", json.dumps({"name": plan}), "--items", json.dumps(items)]
            if subjects:
                args += ["--subject", *subjects]
            if floor_round is not None:
                args += ["--floor-round", json.dumps(floor_round)]
            elif self.floor:
                args.append("--floor")
            out = self._run(chain, args, "prereg")
            chain.prereg, chain.last = out, None
            if hand_over:
                (self.inbox / f"{world}.txt").parent.mkdir(parents=True, exist_ok=True)
                stamp = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
                with open(self.inbox / f"{world}.txt", "a", encoding="utf-8") as f:
                    f.write(f"{ref_of(out)} {stamp}\n")
            return out

        return self._submit(chain, work)

    def adopt_prereg(self, world: str, prereg: Path) -> Future:
        """Start a world's chain under a prereg already signed (L7a): a copy is published with it."""
        chain = self._chain(world)

        def work() -> Path:
            chain.count += 1
            out = chain.dir / f"{chain.count:04d}-prereg.json"
            out.write_bytes(Path(prereg).read_bytes())
            chain.prereg, chain.last = out, None
            return out

        return self._submit(chain, work)

    def postreg(
        self,
        world: str,
        *,
        item_id: str,
        status: str,
        evidence: list[str] | None = None,
        notes: str | None = None,
    ) -> Future:
        """Sign a postreg on the world's chain, after everything already queued for it."""
        chain = self._chain(world)

        def work() -> Path:
            if chain.prereg is None:
                raise RuntimeError(f"{world}: postreg before prereg")
            args = ["postreg", "--fulfills", str(chain.prereg), "--item-id", item_id,
                    "--status", status]
            if chain.last is not None:
                args += ["--prev", str(chain.last)]
            if evidence:
                args += ["--evidence", json.dumps([{"name": n} for n in evidence])]
            if notes:
                args += ["--notes", notes]
            out = self._run(chain, args, item_id)
            chain.last = out
            return out

        return self._submit(chain, work)

    def flush(self) -> None:
        """Wait for every queued record; raise the first signing error."""
        for fut in list(self.futures):
            fut.result()

    def close(self) -> None:
        self.flush()
        for chain in self.chains.values():
            chain.executor.shutdown()
