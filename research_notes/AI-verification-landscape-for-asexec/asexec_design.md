# asexec design as of v0.4.0b1: records, signatures, verification, guarantees, gaps, roadmap

Scope: what the asexec repo itself says and does at `main` = `c15e0ba Release v0.4.0b1` (2026-11-22). File:line references are relative to `/home/lgwst/code/asexec/` unless prefixed `registry:` (= `/home/lgwst/code/asexec-registry/`, a separate repo). I read the files and did not run anything (no tests run).
Legend: **[BUILT]** = implemented in 0.4.0b1 code; **[PLANNED Mx]** = in ROADMAP, not built; **[PROPOSAL]** = only in the separate registry README; **[DEFERRED]** = ROADMAP 0.7.0+ or "Later".

Authority caveat: ROADMAP.md, docs/FORMAT.md and docs/MULTIVERSION.md each carry an "AI-assisted ... treat with due skepticism" banner (ROADMAP.md:3-5; docs/FORMAT.md:3-7; docs/MULTIVERSION.md:3-6). docs/VERIFICATION.md calls itself the contract, with `src/asexec/verifier.py` as the authoritative implementation (docs/VERIFICATION.md:3-6; docs/DEVELOPMENT.md:32-38).

---

## 1. Files table

| Path | Covers | Read depth |
|---|---|---|
| README.md | What asexec always proves, can prove (opt-in tests), cannot prove; usage; exit codes; verify code grammar; annotated prereg/postreg manifests; keys; identity; network; status | Full (516 lines) |
| ROADMAP.md | M1–M3; versioning; support promise from 0.4.0; version map; P1–P4 promise levels; 0.4.0 format/wrapper/verify; betas and release gate; M2 adequacy test; M3 pilot and lab promises; property tables with trust tiers; deferred and later items; standing design decisions; history | Full (591 lines) |
| prd.md | Original PRD (0.1 era): problem, goals G1–G5, non-goals, core concepts, functional reqs, open questions, prior art | Full (105 lines). Partly superseded (see §8) |
| docs/VERIFICATION.md | Normative test catalog: conventions (paths, ref, hex/base64/JSON, `due` grammar, run rules, malformed), output blocks, every test's Examines / Passes / Does-not-establish, postreg matching, commitment states, TrustedDeclared, Untrusted | Full (1429 lines) |
| docs/FORMAT.md | PAE vs DSSE; 0.3.x vs 0.4.0 envelope | Full (80 lines) |
| docs/BETA.md | 0.4.0b1 install, what changed since 0.3.20, worked two-run claim | Full (90 lines) |
| docs/MULTIVERSION.md | payloadType as the format selector, FORMATS table, verify-code versions, withdrawal, plan, open questions | Full (170 lines) |
| docs/DEVELOPMENT.md | Verifier architecture (input models vs verdicts), CI, release, payloadType per release, frozen vectors, pinned trust roots | Full (231 lines) |
| src/asexec/models.py | Pydantic input and writer models; every body field; STATUSES; BODY_FIELDS / WRAPPER_FIELDS | Full |
| src/asexec/manifest.py | Signing gate, build, sign, `derive_ref`, witness nonce, attach ceiling, load/parse | Full |
| src/asexec/constants.py | payloadType, FORMATS, predicateType, default hash, verify-code version, identity path | Full |
| src/asexec/verifier.py | TEST_CATALOG, matching, commitment keying, states, chain, order, timely, complete | Read 1-195, 395-445, 546-1000, 1141-1196; outline of the rest |
| src/asexec/cli.py | prereg/postreg/verify/identity options; postreg inheritance | Read 800-1144; grep of 491-540 |
| src/asexec/identity.py, keys.py, chains.py | .well-known identity doc; key files; pinned drand chain | identity full; keys docstring and grep; chains full |
| src/asexec/roughtime.py | Pinned Roughtime servers, nonce/Merkle verification | grep only |
| tests/verify/*, tests/test_constants.py | Black-box contract suite; planted faults; doc coverage; frozen vectors | Grep and outline only |
| examples/adequacy-test/README.md | Commit-reveal adequacy-test scenario; faults caught or missed on 0.3.19; target schema | Full |
| examples/demos/*.md | Three demo runbooks (untracked in git: `?? examples/demos/`) | README full; demo 1 and demo 3 partial |
| registry:README.md | Separate asexec-registry repo: "Status: proposal. Nothing is built yet."; threat model T1–T14, defense layers L1–L7 | Full (208 lines; one commit `e2fce21`) |
| git log | Design history | `git log --oneline` top 60 |

---

## 2. Record fields table

Files are JSON objects: an asexec **wrapper** around a standard **DSSE envelope** (README.md:253-256; docs/VERIFICATION.md:14-30). Signed bytes = DSSE PAE `DSSEv1 SP len(type) SP type SP len(body) SP body` over `dsse.payloadType` and the body bytes. `sig = ed25519_sign(priv, PAE)`; `ref = sha-256(body bytes)` exactly as stored, never re-serialized (docs/FORMAT.md:9-26, 48-57; docs/VERIFICATION.md:39-43; src/asexec/manifest.py:115-139).
"Required" = verify treats the file as malformed without it. Only the frame is required (docs/VERIFICATION.md:113-124; ROADMAP.md:386-392). "Sign-gate" = the writer refuses to sign without it, but verify does not require it (src/asexec/manifest.py:39-56, 162-182). Tier: TT = TrustedTested (read by a named test), TD = TrustedDeclared (signed, shown, never tested), U = Untrusted (ROADMAP.md:550-563).

### 2a. Wrapper and envelope (all records) [BUILT]

| Record | Field | Required? | Meaning | Signed / hashed? | file:line |
|---|---|---|---|---|---|
| all | `dsse` | required | Standard DSSE envelope | Container | README.md:270; ROADMAP.md:402 |
| all | `dsse.payloadType` | required | Format selector. 0.4.0 = `application/vnd.asexec.v1+json`. The 0.4.0b1 build writes `application/vnd.asexec.0.4.0b1+json` | **Signed** (in PAE). TT: format, selfsig | src/asexec/constants.py:20-27; docs/MULTIVERSION.md:36-44 |
| all | `dsse.payload` | required | Strict base64 (standard alphabet, padded, one spelling) of the body bytes, which must be a UTF-8 JSON object, ≤64 deep, no duplicate keys | **Signed** (body bytes); `ref` = sha-256 of the body bytes | docs/VERIFICATION.md:50-61, 645-652 |
| all | `dsse.signatures[]` | required (array) | Exactly one entry, or `selfsig` fails (DSSE allows several) | Not signed | docs/VERIFICATION.md:986-987; src/asexec/models.py:365 |
| all | `dsse.signatures[0].keyid` | optional to read; selfsig needs it | `sha-256:` + sha256(pubkey bytes) | Not signed, but must derive from `pubkey` (selfsig #4) | docs/VERIFICATION.md:995-996 |
| all | `dsse.signatures[0].sig` | optional to read; selfsig needs it | ed25519 signature over the PAE, strict base64 of 64 bytes | It is the signature | docs/VERIFICATION.md:988-994 |
| all | `pubkey` | optional to read; selfsig needs it | Signer's ed25519 public key, hex, outside `dsse` | Unsigned, but bound by keyid derivation and by the ceiling nonce | ROADMAP.md:209-211; README.md:394-396 |
| all | `ceiling` (`ceiling_type`=`roughtime`, `witness_id`, `pubkey`, `nonce`, `midpoint`, `radius`, `response`) | optional | Roughtime witness: the file existed no later than T. Attached after signing | Unsigned, but authenticated by the witness signature under a **pinned** key. `nonce` = sha-256(pubkey ‖ sig ‖ PAE input), so it binds this key, this signature and these bytes. `midpoint`/`radius` are unsigned and never read; tests use the signed `MIDP`/`RADI` | docs/VERIFICATION.md:219-256, 1347-1349; src/asexec/manifest.py:218-241 |
| all | `untrusted` (`asexec_version`) | optional | Diagnostics. Anyone can edit it | **Not signed, not in ref, never tested** (tier U) | docs/VERIFICATION.md:1341-1359; ROADMAP.md:410-411 |
| all | any other top-level / envelope key | — | Shown under the "untrusted" heading, never read | Unsigned | docs/VERIFICATION.md:1361-1368 |

### 2b. Signed body: common fields (prereg and postreg) [BUILT]

| Record | Field | Required? | Meaning | Signed / hashed? Tier | file:line |
|---|---|---|---|---|---|
| both | `predicateType` | sign-gate | `https://asexec.org/manifest/v1`. Names the body for in-toto consumers. Verify never reads it | Signed. TD | src/asexec/constants.py:55-57; ROADMAP.md:470 |
| both | `phase` | sign-gate | `prereg` \| `postreg`. Drives matching | Signed. TT: chain, keyconsist, complete | src/asexec/models.py:65, 314-319; ROADMAP.md:463 |
| both | `target` | sign-gate (non-empty) | "WHAT was committed to". Free-form text or JSON object. No test reads it | Signed. TD | src/asexec/models.py:63, 287-288, 324-325; src/asexec/manifest.py:48 |
| both | `due` | optional | Disclosure deadline: one absolute ISO-8601 instant in a strict profile grammar (no week dates, no `24:00`, no leap second). CLI requires an explicit offset or `Z`; verify reads a naive value as UTC and flags it. Absent = `no-due` (never elapses) | Signed. TT: timely, complete | docs/VERIFICATION.md:73-86, 1293-1294; src/asexec/cli.py:866-885 |
| both | `declaration` | optional | "Plain-language or structured description" of the commitment | Signed. TD | src/asexec/models.py:25-27, 292; README.md:304 |
| both | `subject[]` (`name`, `hash_alg`, `digest{alg:hex}`) | optional; non-empty array if present | Explicit list of files. `name` = normalized `/`-separated relative path (no abs, `.`, `..`, `\`), unique in its list. Each entry has its own `hash_alg` (sha-256 default; blake3 optional). No directories. A symlink is hashed through and must resolve inside `--artifacts` | Signed; files re-hashed by `content`. TT: content | docs/VERIFICATION.md:461-508; ROADMAP.md:159-177, 548-549 |
| both | `anchor.floor` (`floor_type`=`drand`, `chain_hash`, `round`, `signature`, `randomness`) | optional | drand beacon round: the body was made no earlier than the round time (genesis + (round−1)·period). Inside the body, because it is fixed before signing | Signed. TT: floor, order | docs/VERIFICATION.md:565-594, 849-858; ROADMAP.md:468 |
| both | `notes` | optional | Free-form text or JSON ("hypothesis/methodology") | Signed. TD | src/asexec/cli.py:1016-1021; ROADMAP.md:470 |
| both | unknown body fields (for example `body.identity`, body-level `hash_alg`) | — | Shown as "unknown fields (signed, ... nothing here was checked)", never dropped | Signed, never tested | docs/VERIFICATION.md:1370-1389 |

### 2c. Prereg-only (commitment; "claim record" prereg side) [BUILT]

| Field | Required? | Meaning | Signed / hashed? Tier | file:line |
|---|---|---|---|---|
| `plan` (`name`, `hash_alg`, `digest`) | optional | The plan the claim is tested against, by digest. asexec never parses it | Signed; file re-hashed. TT: content | ROADMAP.md:422-425; src/asexec/models.py:203-213 |
| `plan.media_type`, `plan.label` | optional | Declared metadata | Signed. TD | docs/VERIFICATION.md:1327-1328 |
| `items[]` (`id`) | optional | "What the claim commits to deliver, each accounted for by a postreg". `id`s must be unique strings | Signed. TT: complete | ROADMAP.md:428-429; docs/VERIFICATION.md:380-385 |
| `items[].kind` | optional | Free text (run, ablation, search) | Signed. TD | docs/VERIFICATION.md:1329 |

### 2d. Postreg-only ("receipt"; claim-record postreg side) [BUILT]

| Field | Required? | Meaning | Signed / hashed? Tier | file:line |
|---|---|---|---|---|
| `fulfills` | sign-gate (postreg) | The prereg's `ref` (`sha-256:<hex>` of its body bytes). CLI takes a prereg file or a literal ref. Without a matching provided prereg the postreg is notarization-only | Signed. TT: chain, keyconsist, complete | src/asexec/manifest.py:46-47, 177-182; src/asexec/cli.py:1045-1050 |
| `prev_hash` | optional | `ref` of the previous postreg in this commitment's chain (`--prev`) | Signed. TT: chain | src/asexec/cli.py:1072-1076; docs/VERIFICATION.md:316-320 |
| `item_id` | optional | Which committed item this postreg accounts for | Signed. TT: complete | ROADMAP.md:431 |
| `status` | optional | `reported` \| `excluded` \| `blocked` | Signed. TT: complete. Its truth is "the signer's word" | src/asexec/models.py:239-241; docs/VERIFICATION.md:414-417 |
| `evidence[]` (`name`, `hash_alg`, `digest`) | optional; non-empty if present | Files that back the postreg | Signed; files re-hashed. TT: content | ROADMAP.md:433-436 |
| `evidence[].media_type`, `evidence[].uri` | optional | Declared. `content` hashes the file at `name`, never fetches `uri` | Signed. TD | docs/VERIFICATION.md:1330-1332 |
| `provenance` | optional (CLI default `asserted`) | `asserted` \| `reproducible` | Signed. TD | src/asexec/cli.py:1077; ROADMAP.md:470 |
| `repro_recipe` | optional | JSON `{seed, decode, runtime}` if reproducible | Signed. TD | src/asexec/cli.py:1078-1082 |
| inherited `target`/`due`/`declaration` | — | CLI copies them from the prereg unless overridden | Signed | src/asexec/cli.py:498-512; README.md:390-393 |

### 2e. Non-manifest records

| Record | Field | Status | Meaning | file:line |
|---|---|---|---|---|
| Key file `lab.key` | `alg` (`ed25519`), `keyid`, private key (hex, **unencrypted**), `public_key` | [BUILT] | Written with mode 0600; `.pub` companion | README.md:405-410; src/asexec/keys.py:38-65 |
| Identity doc `.well-known/asexec.json` | `asexec_identity_version` (=1), `keys[]` {`alg`, `keyid`, `public_key`}, optional `domain` | [BUILT], outside verify, network | A domain self-asserts which keys speak for it; the check is point-in-time | src/asexec/identity.py:28-39, 84-91; src/asexec/constants.py:12-18 |
| Plant-set commitment `commitments.plants` {`alg`, `root`, `count`} | [PLANNED M2, 0.5.0] | Salted-hash root and count of hidden planted counterexamples; `alg` spelling not decided | ROADMAP.md:345-350, 447-450 |
| `presented_by` | [PLANNED M2] | Who presents the claim; checked against a role key list by a test named `role` (name not decided) | ROADMAP.md:351-353, 451 |
| Role key list (file at a well-known path) | [PLANNED M2] | "a file convention, not a registry" | ROADMAP.md:351, 456-457 |
| Lab run record (new `phase`, name not decided) + `attests: <prereg ref>`, run output digest, own floor and ceiling | [PLANNED M3, 0.6.0] | Lab's own signed record of its monitor run. It is not a postreg, so the lab cannot block the assessor's report. "may be outside asexec scope" | ROADMAP.md:369-374, 452-453 |
| `origin` (`self` \| `extracted`) | [PLANNED M3, 0.6.0], TD | Lab disclosure promises (P4). Extracted records carry the source snapshot as a subject (digest + URL) and quote the passage in `notes` | ROADMAP.md:379-382, 454 |
| `final` / `expected_runs` | [DEFERRED 0.7.0+] | Close-out against tail truncation | ROADMAP.md:487; README.md:79-81 |
| `continuity` + subject `role` | [DEFERRED 0.7.0+] | Match runs to their inputs | ROADMAP.md:486 |
| Per-key public index `.well-known/asexec-index.json` | [DEFERRED, Later] | Lists a key's records, against selective non-registration | ROADMAP.md:497-500 |
| Registry record / log entry | [PROPOSAL] registry | Append-only log with upload times; statuses open/fulfilled/late/missing/no-deadline/invalid/amended | registry:README.md:14-20, 35 |

### 2f. Cross-cutting record mechanics

- **Chaining.** A postreg links to its prereg by `fulfills` = ref and to the previous postreg by `prev_hash` = ref. `chain` requires one root, no gaps and no forks (docs/VERIFICATION.md:316-320; src/asexec/verifier.py:1158-1177). There is no chain between preregs, and no link from a prereg to anything earlier.
- **Commitment identity** = (prereg `ref`, signer `keyid`). The same body signed by two keys is two commitments (docs/VERIFICATION.md:1150-1154; src/asexec/verifier.py:566-570; commit a2d36d1 #28).
- **Timestamps.** Only from drand (floor, inside the body) and Roughtime (ceiling, in the wrapper). The format defines no self-asserted signing-time field: the defined field list has none (docs/VERIFICATION.md:1373-1378). Pinned drand chain: quicknet `52db9ba7…`, genesis 1692803367, period 3 s, scheme `bls-unchained-g1-rfc9380` (src/asexec/chains.py:14-27). Pinned Roughtime: Cloudflare-Roughtime-2, int08h-Roughtime, roughtime.se, time.txryan.com (src/asexec/roughtime.py:87-110). Interop is proven only for int08h (ROADMAP.md:511-515; docs/VERIFICATION.md:254-256). Verify never fetches a root and never takes a key from a manifest (docs/DEVELOPMENT.md:185-198).
- **Key identity.** `keyid` = `sha-256:` of the raw ed25519 public key. Keys are pseudonymous and linkable, and asexec advises separate keys for separate identities (README.md:433-434; src/asexec/keys.py:1-6).
- **Rotation, revocation, repudiation.** None in the format. "asexec has no revocation: stop using the key pair, say so publicly, and remove its public key from your identity .well-known file" (README.md:421-424). Rotation is "out of scope for v1" (src/asexec/keys.py:3-5). A lost key leaves commitments unfulfillable (README.md:417-420).
- **Multi-signer.** Exactly one signature per file today (docs/VERIFICATION.md:986-987). Design choice: "a second party signs its own record ..., not the same body" (docs/FORMAT.md:44-45). Planned M3: separate assessor and lab records (ROADMAP.md:367-374). Multi-party co-signing over one body is [DEFERRED, Later] (ROADMAP.md:508-510). Federated k-of-n cosigner witnesses for the ceiling are [DEFERRED, Later] (ROADMAP.md:505-507). Opt-in verifier signatures on the verify code are [DEFERRED, Later] (ROADMAP.md:516-519).

---

## 3. Guarantees table

All of `verify` is offline (README.md:451-453; docs/VERIFICATION.md:112; src/asexec/verifier.py:3-4). Each test returns PASS or FAIL only. A requested test with nothing to examine is "empty" and FAILs (docs/VERIFICATION.md:107-111). The code is `asexec-verify/1` followed by sorted `name=RESULT` tokens. Exit status is 0 if all PASS, 2 if any FAIL, 64 for a usage error (docs/VERIFICATION.md:88-95). Commitment states never affect the code or the exit status (docs/VERIFICATION.md:155-157).

| Property | How it's achieved | Offline? | file:line |
|---|---|---|---|
| File readable, of a known format (`format`, required) | Strict JSON (≤64 deep, no duplicate keys), DSSE frame, strict base64, payloadType in FORMATS. An unknown, beta or 0.3.x type fails with a reason | Yes | docs/VERIFICATION.md:633-694 |
| Integrity + non-repudiation to the key (`selfsig`, required) | One ed25519 signature over the PAE of the stored bytes; keyid derives from pubkey. "Self-certifying": proves only that the holder of that key signed these bytes | Yes | docs/VERIFICATION.md:966-1008; README.md:50-55 |
| Format downgrade / confusion resistance | payloadType is in the PAE, so editing it breaks the signature. Unknown types fail `format`, never fall back | Yes | docs/MULTIVERSION.md:32-37, 82-89 |
| Commitment state rendered (always) | fulfilled / no-due / open / elapsed-no-postreg / invalid-due. "Silence is on the record" | Yes (vs "Checked at" now) | docs/VERIFICATION.md:1275-1296; src/asexec/verifier.py:1146-1155 |
| A postreg counts only if signed by the prereg's key | Matching rules 1-4. Otherwise rejected (invalid signature / different key / prereg invalid) or notarization-only | Yes | docs/VERIFICATION.md:1174-1219 |
| Key consistency (`keyconsist`) | Every validly signed postreg naming a commitment's ref has that commitment's keyid | Yes | docs/VERIFICATION.md:785-813 |
| Artifacts match digests (`content`) | Re-hash subject, plan and evidence files under `--artifacts` with each entry's `hash_alg`; name confinement | Yes | docs/VERIFICATION.md:456-526 |
| Linear postreg chain (`chain`) | One root, no gaps, no forks among counted postregs | Yes | docs/VERIFICATION.md:297-329 |
| Every promised item accounted for (`complete`) | Each `items[].id` has a counted postreg with that `item_id` and a known `status`. With `due`, one such postreg must be on time (ceiling ≤ due) | Yes | docs/VERIFICATION.md:363-417; src/asexec/verifier.py:919-988 |
| Created no earlier than T (`floor`) | drand BLS12-381 signature for the round under the pinned key; `randomness` = sha256(sig) | Yes (pinned key) | docs/VERIFICATION.md:565-594 |
| Existed no later than T (`ceiling`) | Roughtime response verifies under the pinned key; Merkle path roots the nonce bound to this file's signature | Yes (pinned key) | docs/VERIFICATION.md:219-256 |
| On time (`timely`) | Each counted postreg's ceiling `MIDP+RADI` ≤ prereg `due`, compared in microseconds. A missing or invalid ceiling = not on time | Yes | docs/VERIFICATION.md:1032-1092 |
| Prereg existed before each postreg was made (`order`) | Prereg ceiling `MIDP+RADI` strictly before each counted postreg's floor round time | Yes | docs/VERIFICATION.md:844-917; src/asexec/verifier.py:846-886 |
| Unchecked content cannot pass for checked | `untrusted`, unknown keys and unknown body fields are printed under "nothing here was checked" headings; control characters escaped so no manifest can forge a report line | Yes | docs/VERIFICATION.md:136-141, 1337-1396 |
| Reproducible, forward-compatible verdicts | Named (not scored) code. From 0.4.0, a test's documented meaning changes only with a grammar bump; adding a test needs no bump | Yes | ROADMAP.md:64-69, 81-91, 533-538 |
| Signer accepted by the reader (`signer`, `--trusted-keys`) | **[PLANNED 0.4.0], NOT BUILT in 0.4.0b1** (absent from TEST_CATALOG) | — | ROADMAP.md:225; docs/VERIFICATION.md:1422; src/asexec/verifier.py:148-159 |
| Key-to-domain binding | `identity match`: HTTPS fetch of `.well-known/asexec.json`. Point-in-time, **outside verify, network** | **No** | README.md:436-447; src/asexec/identity.py:1-10 |

---

## 4. Explicit non-goals and known gaps table

| Item | What the docs say | file:line |
|---|---|---|
| Who signed | "Non-repudiation stops at the key ... asexec proves which private key signed, not whose it is"; "that's not my key" / "stolen" remain possible | README.md:116-121 |
| Provenance | Hashes prove a transcript wasn't altered, not that it is the output of the named harness and model ("asserted by the signer, not re-executed") | README.md:122-123; docs/VERIFICATION.md:525-526 |
| Completeness across commitments | "cannot prove a lab pre-registered every eval it should have (selective pre-registration)" | README.md:124-128 |
| Science of evals | Eval quality, elicitation rigor, sandbagging are out of scope | README.md:129-131; prd.md:26 |
| Verify-code forgery | "The code is a summary of a computation, not a certificate"; reproduce it | README.md:132-134; ROADMAP.md:533-536 |
| Tail truncation | "Dropping the last post-registration(s) of a chain is not detectable by chain". `final` deferred to 0.7.0+. `complete` covers it only when items are listed | README.md:78-81; docs/VERIFICATION.md:327-329; ROADMAP.md:487 |
| Truth of status / evidence | `complete` does not establish that an item was carried out, that `reported`/`excluded` is true, that the item list is the whole of what should have been promised, or that the evidence backs the status | docs/VERIFICATION.md:414-417 |
| Run timing | `order` "Does not establish: when the run happened ... nor when the prereg was made, only that it existed by Tc." The signer chooses the round and can try many | docs/VERIFICATION.md:907-917; README.md:107-112 |
| Floor ≠ anti-backdating | "A floor bounds freshness (anti-precomputation), not backdating" | docs/VERIFICATION.md:592-594 |
| Late but fulfilled | A late postreg still makes the commitment `fulfilled`; `timely` carries the verdict | README.md:66-68; docs/VERIFICATION.md:1069-1071 |
| selfsig identity | "A body changed and re-signed with another key, under that key's keyid, passes" | docs/VERIFICATION.md:1007-1008 |
| `format` body shape | Does not establish a well-formed asexec body: "any JSON object passes" | docs/VERIFICATION.md:692-694 |
| Key revocation / rotation | None. Key hygiene out of scope for v1 | README.md:121, 421-424; src/asexec/keys.py:3-5 |
| Identity / CA | Not solved; no CA. Identity binding is "explicitly not scheduled" | prd.md:25; ROADMAP.md:524-525 |
| Hosted transparency log, project-run witness services | "Explicitly not scheduled" | ROADMAP.md:524-525; prd.md:27 |
| Compelling participation | "Not preventing a bad-faith evaluator from never pre-registering at all" | prd.md:29 |
| Closed-weight model hashing | Out of scope initially; API models are a weaker binding | prd.md:28, 49-51 (not reflected in the code: `target` is free-form) |
| Invocation-level (P1) | "Not targeted: too granular, and no public evidence of the risk" | ROADMAP.md:132 |
| Repetitions per cell | "Open for the test drive: one item per repetition, or a declared count per cell. This closes the gap of a cell run n times with only the best run reported" | ROADMAP.md:306-308 |
| Adequacy test one-sided until M3 | Catches swapped plants and dropped items, "but not plants committed after the monitor ran" | ROADMAP.md:357-358 |
| Out of scope for the adequacy test | Plant realism, whether the monitor tested is the one deployed, truth of findings | examples/adequacy-test/README.md:136-141 |
| Trust in time sources | Ceiling is a signature-witness, "not proof-of-work". `order` trusts Roughtime about Tc and drand about Tf | docs/VERIFICATION.md:254-256, 916-917 |
| Withdrawal marker for broken trust roots | Not built; "Build the marker before the first withdrawal" | docs/DEVELOPMENT.md:218-225 |
| Multi-version verifier | Only the payloadType selector is built; second entry, `--code-version` and withdrawal are not | docs/MULTIVERSION.md:12-17 |
| JCS canonicalization, full SPEC.md, reproducible builds | Deferred 0.7.0+ | ROADMAP.md:489, 492-493 |

---

## 5. Threat-model coverage (adversarial practitioner behaviours)

"Now" = enforced by a 0.4.0b1 verify test (opt-in unless noted). The asexec repo has no single threat-model section. Threats are named across the README, the ROADMAP P-levels, VERIFICATION "Does not establish" lines, demos and the adequacy example. The separate registry README has a formal draft (T1–T14), cited as [PROPOSAL].

| Behaviour | Status | How / caveat | file:line |
|---|---|---|---|
| **Act before committing** (PARKing: run first, pre-register after) | **Partly now** (`order`, P2) | Prereg ceiling < postreg floor. Bounds the run only if the run fetched the round at start and *used* it (as its seed, say) so a re-execution can check it. A recorded-only round, or `--floor` at signing, "proves nothing about when the run started". A lab can run first, then re-run once after the commitment with a fresh round. Knowledge can't be proven. Planned: M3 lab run record + `plantorder` (adequacy side). Proposal: assessor co-signature gating access (registry L4). Later: re-execution / determinism mode | README.md:103-112; docs/VERIFICATION.md:907-917; examples/demos/3-the-run-came-after-the-commitment.md:11-16, 134-139; ROADMAP.md:375-378, 503-504; registry:README.md:138-144, 183 |
| **Exploit randomness / re-run until lucky** | **Not handled by tests; open (M1)** | The drand seed is public once the round exists: "a seed taken from it can be picked for a favourable result, by trying many rounds". The plan can state "round current at start", but asexec can't enforce it. Multiple counted postregs for one item are allowed: any one accounts for it, the others "neither help nor fail it", and the report lists distinct statuses. The per-repetition vs declared-count question is open for M1 | docs/VERIFICATION.md:912-915, 393-399; src/asexec/verifier.py:995-997; examples/demos/3-the-run-came-after-the-commitment.md:134-136; ROADMAP.md:306-308 |
| Re-running on the same data, swapping the grader, tweaking parameters (P2 risk) | **Partly now** | Declared in the prereg (`target`, `declaration`, hashed `subject`/`plan`); `content` checks files. Whether the run used them = provenance, not proven | ROADMAP.md:133; README.md:122-123 |
| **Cherry-pick results inside a commitment** (drop unfavourable items) | **Now** (`complete`, with `items`) | Dropped item → `complete=FAIL`; a pre-0.4.0 free-text item list missed it | docs/VERIFICATION.md:419-447; examples/adequacy-test/README.md:59; docs/BETA.md:74-79 |
| Silence / never report | **Now** (state, always rendered) | `elapsed-no-postreg` after `due`; `no-due` makes open-endedness visible | docs/VERIFICATION.md:1280-1286; README.md:64-66 |
| Report late | **Now** (`timely`; `complete` with due) | Ceiling ≤ due. "A postreg can't skip the witness to dodge the deadline" | docs/VERIFICATION.md:1052-1063; examples/demos/1-silence-is-visible.md:113 |
| **Selective pre-registration / file drawer** (commit many, reveal some) | **Out of scope now; Later** | Verify sees only the files it is given. Per-key public index planned "Later". Registry L2 [PROPOSAL]; ROADMAP: registry built only if M2's display can't show records publicly | README.md:124-128; ROADMAP.md:34-36, 497-500; registry:README.md:110, 132-133 |
| Selective scope (promise only what looks good) | **Out of scope** | Visible only as narrow scope; registry L5/L6 [PROPOSAL] | registry:README.md:112, 146-147, 185 |
| Cherry-pick invocations (P1) | **Not targeted** | — | ROADMAP.md:132 |
| Cherry-pick data in subjects | **Out of scope** | "a manifest claims only what it names"; `content` checks only listed files | ROADMAP.md:548-549 |
| Redefine evidence after the fact (P3) | **Partly now / M1–M2** | Plan and evidence digests via `content`. A replacement prereg has a new ref, and postregs under the old ref don't count toward it. ROADMAP fault suite includes "a silent amendment (an ablation redefined after the results)". *Inference:* a re-issued prereg made after the runs would fail `order` if both anchors are present | ROADMAP.md:134, 310-312 |
| Swap plants / evidence after the run | **Now** (`content`) | Caught on 0.3.19 | examples/adequacy-test/README.md:58; ROADMAP.md:354-355 |
| Plants committed after the monitor ran | **Planned M3** (`plantorder` + lab run record) | Missed today | examples/adequacy-test/README.md:60; ROADMAP.md:375-378 |
| **Repudiate own key** | **Partly now** | Non-repudiation stops at the key. A ceiling shows the key had signed by T, "so before any theft claimed after it". Domain binding via `identity match` (point-in-time, network, outside verify). No revocation. Later: offline identity check `verify --wellknown <archived.json>`. Registry L3 [PROPOSAL]: only published keys count, rotations/revocations logged | README.md:116-121; ROADMAP.md:501-502; registry:README.md:113, 135-136 |
| Unannounced throwaway keys | **Planned 0.4.0** (`signer`/`--trusted-keys`, not built) and registry L3 [PROPOSAL] | ROADMAP fault: "a record signed with a key not in --trusted-keys" | ROADMAP.md:225, 312-313; registry:README.md:113 |
| Tamper with a record after publishing | **Now** (`selfsig`, required) | Example: edited body → `selfsig=FAIL` | docs/VERIFICATION.md:1010-1027 |
| Key substitution (re-sign under another key) | **Now** (`keyconsist`, matching rule 3; ceiling nonce binds the pubkey) | A re-signed copy passes `selfsig` alone | docs/VERIFICATION.md:1174-1180, 236-239, 1007-1008 |
| Backdating a commitment | **Now** (`ceiling`; `order`) | The reader trusts only the witness's "no later than". There is no self-asserted time field | docs/VERIFICATION.md:221; registry:README.md:115, 169 |
| Pre-computing a record before its stated time | **Now** (`floor`) | "anti-precomputation" | docs/VERIFICATION.md:592-593 |
| Fork / equivocate the postreg chain | **Now** (`chain`) | Forks, gaps and multiple roots fail | docs/VERIFICATION.md:316-320 |
| Equivocate across preregs (two different commitments for one study) | **Not detected** | Each prereg is its own commitment. *Inference*: needs the per-key index or a registry | docs/VERIFICATION.md:1150-1154; ROADMAP.md:497-500 |
| Conflicting statuses for one item | **Shown, not failed** | `complete` passes if any one qualifies; the report lists distinct statuses | src/asexec/verifier.py:950-970, 995-997 |
| Lab blocks the assessor's report by withholding a signature | **Planned M3 by design** | The lab run record is a separate record kind, never a postreg under the assessor's commitment | ROADMAP.md:372-373 |
| Lab–assessor collusion | **Out of scope** (residual) | — | registry:README.md:186 |
| Forged verify code | **Out of scope by design** | Reproduce it | README.md:132-134 |
| Forged time anchor | **Now** | Pinned roots only; a missing root name fails | docs/DEVELOPMENT.md:191-198 |

---

## 6. Roadmap summary

**Ordering logic:** "make every format-breaking change in one release, tried on its betas; then fix that format at the 0.4.0 release" (ROADMAP.md:38-41).

**M1 → 0.4.0** (ROADMAP.md:9-14, 139-314): the claim record on the 0.4.0 core format. A P3 claim with `plan` and `items`, one postreg per item, and the `complete` and `order` tests. It is designed for P3 and test-driven on a P2 run-level study (a models × harnesses matrix plus ablations), with items = runs and ablations (ROADMAP.md:23-27, 275-279). Built ahead in 0.4.0b1: DSSE envelope, wrapper, `untrusted`, payloadType selector, file-only subjects, claim-record fields, `format`/`selfsig` split, `timely`, `complete`, `order`, `no-due`, `--floor-round`. Not yet built: `signer`/`--trusted-keys` (ROADMAP.md:225), `--json` (239-240), the frozen 0.4.0 manifests (260-263), and a tier CI check (263-266; I found no test referencing it). Release gate: two dry runs on the final beta, the study's first end-to-end run and the re-run adequacy example (286-293). The adapter lives in the study's repo (295-296). After release, all 0.3.x and beta releases are yanked (268-271). **Open:** one item per repetition vs a declared count per cell (306-308).

**Format freeze: this is M1/0.4.0, not M2.** "The 0.4.0 format (`application/vnd.asexec.v1+json`) is fixed when 0.4.0 is released ... later formats are added beside it, never in its place" (ROADMAP.md:12-14). Frozen at 0.4.0: signed bytes, field meanings per payloadType, test meanings under `asexec-verify/1`, wire format and frozen manifests "become normative" (ROADMAP.md:83-95, 122). Not promised: 0.3.x and beta manifests, CLI flags and text other than the code, Python API, `--json` until 0.5.0 (ROADMAP.md:101-105). Exceptions: a withdrawn format (broken algorithm) or a withdrawn trust root, with a release note (ROADMAP.md:96-99). Undecided: `--code-version` and withdrawal (unbuilt); comparing refs across formats in mixed commitments; whether key files record formats (docs/MULTIVERSION.md:154-169); how a later line's betas are released (docs/DEVELOPMENT.md:145-147).

**M2 → 0.5.0, the second format version** (ROADMAP.md:15-18, 331-363): the adequacy test as a second claim "if assessors confirm the need" (else the next user's claim). It adds a plant-set commitment (salted-hash root + count; encoding "length-prefixed leaves, or a Merkle tree with domain separation", specified before anyone commits), `presented_by`, a reveal sample chosen by a post-run drand round, a role key list file, and a `role` test (name not decided). Also `asexec export --in-toto` and live `verify --json` export to a claim-graph display. The multi-version verifier steps 2–4 land first. Ships as betas. **Open until assessors answer:** whether planted counterexamples are used today (how many, seen by the lab?), whether the lab can sign the run, whether publishing the plant set teaches evasion, whether a count plus a random sample is enough (ROADMAP.md:360-363).

**M3 → 0.6.0, third format** (ROADMAP.md:19-21, 365-382): a two-sided pilot (one assessor, one lab). **The assessor signs its plan; the lab signs the monitor run** as a new *lab run record* (new `phase`, undecided, "may be outside asexec scope") with `attests: <prereg ref>`, the output digest, and its own floor and ceiling. The adequacy postreg points at it by ref, and the key list gains a lab role. New test `plantorder` (name not decided). **Lab disclosure promises (P4), self-signed and outsider-extracted side by side**, via `origin: self | extracted`. This is not co-signing of one body: each party signs its own record (docs/FORMAT.md:44-45; ROADMAP.md:508-509).

**Deferred 0.7.0+** (ROADMAP.md:484-493): `continuity`, `final`/`expected_runs`, `--trust-roots`, JCS, invariant/property testing, dependency reduction, SPEC.md, release hardening. **Later** (ROADMAP.md:495-522): per-key index, offline identity + `--as-of`, re-execution mode, federated cosigner witnesses, multi-party co-signing, a regulatory cross-reference field, Roughtime interop, opt-in verifier signatures, a separate verification website.

**P1–P4 promise levels** (ROADMAP.md:128-135):

| Level | Promise | Risk addressed | Served by |
|---|---|---|---|
| P1 | Invocation-level: which model calls count | Cherry-picking best invocations | Not targeted |
| P2 | Run-level: one run, its parameters and guardrails, declared before it runs | Re-running on the same data, swapping the grader, tweaking parameters | Core format: prereg (`target`, `declaration`, subjects) + postreg (results) |
| P3 | Claim-level: a broader statement and the evals/evidence that will decide it, declared up front | Dropping or redefining unsupportive evidence | Claim record (M1), adequacy test (M2) |
| P4 | Governance: a recurring disclosure (periodic report) | Quietly missing or diluting a promised disclosure | Lab disclosure promises (M3) |

**Registry decoupling:** ROADMAP: "No registry is planned. asexec-registry is built only if M2 shows that a claim-graph display can't show records publicly" (ROADMAP.md:34-36, 340). The registry README (a proposal, nothing built) sets the boundary as "Mechanism vs policy. asexec signs and verifies, and gains record-level features only. The registry decides which keys count, how statuses are computed, and how extractions work". It "reads `asexec verify` output rather than recomputing it" (registry:README.md:3, 12, 24, 39).

**Interoperability:** [BUILT] standard DSSE envelope (protocol v1.0.2) that DSSE tooling can verify unchanged. asexec reads only a stricter subset: standard padded base64, required keyid = sha-256 of pubkey, exactly one signature (docs/VERIFICATION.md:54-61; README.md:380-390). The body borrows in-toto names (`subject`, `predicateType`) (README.md:390; src/asexec/manifest.py:19). [PLANNED M2] `asexec export --in-toto` (ROADMAP.md:338). *Inference:* the body is not itself an in-toto Statement (no `_type` or `predicate` wrapper), hence the export. Sigstore, in-toto and SLSA appear only as prior art, "though this project deliberately skips their identity/OIDC layer" (prd.md:102). OpenTimestamps and cosigners are named as possible future ceiling types; NIST beacon and block hashes as possible floors (ROADMAP.md:543-547). There is no Rekor or transparency-log integration, and a hosted log is explicitly not scheduled (ROADMAP.md:524-525).

---

## 7. Vocabulary

| Term | Definition (asexec's words) | file:line |
|---|---|---|
| prereg / pre-registration | A manifest with `body.phase == "prereg"`; signed before the run; "a promise, or an assessment's plan" (one per commitment) | docs/VERIFICATION.md:39-40; ROADMAP.md:181 |
| postreg / post-registration | A manifest with `body.phase == "postreg"`; signed after each run; links back with `fulfills` | docs/VERIFICATION.md:40; README.md:165-168 |
| receipt | Former name for postreg in verify docs, renamed in commit 5412cbd (#41) | git log 5412cbd |
| seal / preregister | 0.1-era command names (now `postreg` / `prereg`) | prd.md:54, 63; ROADMAP.md:580-582 |
| manifest | A file: asexec wrapper around a DSSE envelope | docs/VERIFICATION.md:14-22 |
| body / body bytes | Body bytes = what `dsse.payload` decodes to; body = the JSON object they hold, "the signed claim" | docs/VERIFICATION.md:19-22 |
| ref | `sha-256:<hex>` of the sha-256 of a manifest's body bytes, exactly as stored | docs/VERIFICATION.md:41-43 |
| keyid / signer | `sha-256:` + sha256(pubkey). The signer of a commitment = `dsse.signatures[0].keyid` | docs/VERIFICATION.md:995, 1150-1152 |
| commitment | "A provided prereg that also meets the selfsig conditions, identified by its ref together with its signer" | docs/VERIFICATION.md:1150-1154 |
| provided prereg | A prereg among the given files that passes `format` | docs/VERIFICATION.md:1147-1149 |
| rejected pre-registration | A provided prereg that fails a `selfsig` condition: no commitment, no state | docs/VERIFICATION.md:1155-1166 |
| counted (postreg) | Counts toward a commitment iff phase=postreg, fulfills=ref, valid selfsig, same keyid, prereg valid | docs/VERIFICATION.md:1174-1180 |
| rejected (postreg) | Names a provided prereg but counts toward no commitment of that ref | docs/VERIFICATION.md:1189-1196 |
| notarization-only | A postreg whose `fulfills` names no provided prereg: "proves non-tampering after the fact, proves nothing about selective disclosure" | docs/VERIFICATION.md:1204-1208; prd.md:78 |
| commitment state | fulfilled / no-due / open / elapsed-no-postreg / invalid-due. "A state says only whether it was reported" | docs/VERIFICATION.md:1280-1286; README.md:66 |
| target | "WHAT was committed to"; free-form; required to sign | src/asexec/models.py:25, 287-288 |
| declaration | "plain-language or structured description" of the commitment; CLI: "plain-language commitment text" | src/asexec/models.py:25-27; src/asexec/cli.py:1000 |
| due | Optional deadline ("by when"); "disclosure deadline" | src/asexec/models.py:25-28; src/asexec/cli.py:994 |
| disclosure commitment (PRD) | "The specific promise made at pre-registration time about what will be published and by when" | prd.md:38 |
| subject | "An explicit list of files", each hashed as listed | docs/VERIFICATION.md:461-468 |
| plan | "The plan the claim will be tested against, by digest; asexec never parses it" | ROADMAP.md:422 |
| items / item_id | "What the claim commits to deliver, each accounted for by a postreg" / "Which committed item this postreg accounts for" | ROADMAP.md:428, 431 |
| status | `reported` \| `excluded` \| `blocked`: "what happened to the item" | ROADMAP.md:432 |
| evidence | "Digests of what backs this postreg" | ROADMAP.md:433 |
| claim / claim record | P3 claim: "a broader statement, and the evals or evidence that will decide it, declared up front". Claim record = `plan`, `items`, per-postreg `item_id`, `status`, `evidence` | ROADMAP.md:134, 178-180 |
| provenance | `asserted` \| `reproducible` (declared). Distinct from `origin` | ROADMAP.md:381-382 |
| floor / anchor.floor | A public beacon "fixed at T, independent of the manifest, embeddable" (drand): not before | ROADMAP.md:543-547 |
| ceiling | "A witness that ingested the signature (attached after signing, at the envelope)" (Roughtime): not after | ROADMAP.md:545-547 |
| witness nonce | sha-256 of pubkey bytes ‖ sig bytes ‖ PAE input | docs/VERIFICATION.md:234-239 |
| PAE / DSSE | Pre-authentication encoding (which bytes get signed) / the envelope around it | docs/FORMAT.md:9-33 |
| payloadType / FORMATS | Signed format selector / table of per-format rules | docs/MULTIVERSION.md:36-71 |
| untrusted | "the one section of the file nothing checks" | README.md:397-399 |
| TrustedTested / TrustedDeclared / Untrusted | Three trust tiers. TD: "signed and shown, never tested ... 'Trusted' here means attributable to the signer, not true" | ROADMAP.md:550-563 |
| verify code | `asexec-verify/1` + sorted `name=PASS/FAIL`. "a summary of a computation, not a certificate" | README.md:226-249 |
| test appetite / empty test | `--tests` required (with format, selfsig); a test with nothing to examine FAILs | ROADMAP.md:537-538; docs/VERIFICATION.md:107-111 |
| identity document | `.well-known/asexec.json` key list; `identity match` is point-in-time | README.md:436-447 |
| adequacy test | The commit-reveal test from Apollo Research's *Principles for Embedded Evaluations* | ROADMAP.md:29-32 |
| plant-set commitment / presented_by / role key list | M2 planned (see §2e) | ROADMAP.md:345-353 |
| lab run record / attests / plantorder | M3 planned (see §2e) | ROADMAP.md:369-378 |
| disclosure promise / origin | P4 lab promise; `origin: self \| extracted` | ROADMAP.md:379-382 |
| PARKing | "pre-registering after results are known" (Yamada 2018) | examples/demos/3-the-run-came-after-the-commitment.md:11-16 |
| practitioner / verifier / watchdog / consumer | README audience roles | README.md:12-22 |
| committer / extractor / verifier / reader / registry | Registry parties [PROPOSAL] | registry:README.md:71-77 |

---

## 8. Gaps & caveats

**Contradictions between docs and code (or between docs):**
1. **`signer` / `--trusted-keys`** appears in the ROADMAP 0.4.0 Verify list (ROADMAP.md:225), the wrapper text (210-211) and the fault suite (312-313), but is **not in 0.4.0b1**: it is absent from TEST_CATALOG (src/asexec/verifier.py:148-159), and the verify CLI has no such option (src/asexec/cli.py:1107-1124). VERIFICATION.md says "`signer` is planned for 0.4.0" (docs/VERIFICATION.md:1422). The ROADMAP "Wrapper" section implies it exists ("With `signer`, ...").
2. **`--json`** is not built (src/asexec/cli.py:1107-1124), but the registry's reg-0.1 depends on `asexec verify --json` (registry:README.md:35).
3. **Tier CI check** ("A property nothing accounts for fails CI", ROADMAP.md:263-266): a grep of tests/ for "TrustedDeclared"/"tier" found nothing. It may be unbuilt, or built under another name; unconfirmed.
4. **The registry README is stale against the replanned ROADMAP (#29, 2026-11-14).** It says asexec 0.4.0 carries "disclosure promises, an `origin` field" (registry:README.md:12, 39), but ROADMAP puts `origin` at 0.6.0/M3 (ROADMAP.md:125, 454). It makes reg-0.3 depend on "asexec 0.5.x `cosign`" (registry:README.md:37), but ROADMAP keeps one signature per file and defers multi-party co-signing to "Later" (ROADMAP.md:508-510). It lists statuses (late, missing, amended) that asexec does not render as states. It presents reg-0.1 as M1, while ROADMAP says no registry is planned (ROADMAP.md:34). The registry also rejects "a drand round issued after the prereg choose the eval subset or seeds" (registry:README.md:142), while ROADMAP M2 uses a post-run drand round for the plant *reveal sample* (ROADMAP.md:349-350). These are different uses, but worth flagging.
5. **identity.py docstring** says "The manifest `identity` slot is an open list of assertions" (src/asexec/identity.py:3-4), but in 0.4.0 `body.identity` is an *unknown field* (docs/VERIFICATION.md:1382-1383). The docstring is stale.
6. **The CLI description** says non-claims are shown in "'verify' output" (src/asexec/cli.py:956-958), but 0.3.19 dropped the printed non-claims and disclaimer (ROADMAP.md:590; commit 0428858). The PRD required non-claims "surfaced in tooling output" (prd.md:77-78).
7. **prd.md is partly superseded:** commands `preregister`/`seal`, directory Merkle hashing (now refused), an API-model "weaker binding" flag (not in the schema: `target` is free-form), and a "machine-readable disclosure window" (now a single absolute `due`) (prd.md:48-56, 63). prd.md is also internally inconsistent: line 39 says the anchor proves existence "at or before", and line 68 says "at or after". The latter matches `floor`.
8. **Docs show the release format, not the beta's.** README and VERIFICATION examples show `application/vnd.asexec.v1+json` and `asexec_version: "0.4.0"`, but the 0.4.0b1 build writes `application/vnd.asexec.0.4.0b1+json` (src/asexec/constants.py:27). Beta manifests are "never supported" (docs/BETA.md:11-16). The frozen v1 vectors are skipped on beta builds (docs/DEVELOPMENT.md:133-143).

**Caveats:**
- `examples/demos/` is untracked in git (`?? examples/demos/`), so it is not part of any release.
- Roughtime interop is proven only with int08h. The other three pinned servers are "expected but unproven" (ROADMAP.md:511-515). Only int08h's key is checked in tests (docs/DEVELOPMENT.md:227-230).
- No time comes from the signer's clock. A reader gets time bounds only when the practitioner opted into `--floor`/`--floor-round`/`--ceiling` and the verifier requested the matching tests. `--best-effort` lets signing proceed without an anchor (README.md:463-464).
- Several properties a policy reader may want have **no field at all**: a signing timestamp, model identity or weights hash as a typed field, deadlines relative to an event, the number of runs or attempts, key revocation or rotation records, co-signatures, a predecessor link between preregs (amendments), and a verifier signature. Where planned, the milestone is given in §2e and §6.
- I did not run the test suite (per constraints), so statements that a behaviour is BUILT rest on reading the code and docs, not on execution.
- Names of the M1 study or any partner are deliberately not recorded here. The repo's ROADMAP keeps them generic, and the registry README names one lab for a worked example (omitted).
