# Research portfolio: open threads

*Started 2026-12-01. Each thread lists the question, why it is worth the time, how it maps onto asexec (ROADMAP refs are to `asexec/ROADMAP.md` at v0.4.0b1), the first concrete step, and sources. Threads are ranked by value for the time they cost. (H)/(M)/(L) = confidence.*

**Origin of this batch.** Feedback from Afnan (BlueDot Technical Project sprint): asexec could help research replication by "freezing" the state of an experiment, eval or AI execution and "playing it back" later. Prompted by OpenAI, [How we detect frontier model misalignment](https://openai.com/index/how-we-detect-frontier-model-misalignment/) (29 Oct 2026), METR's companion post [Red-teaming OpenAI's agent monitoring](https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/) (22 Oct 2026, updated 29 Oct), and NeurIPS 2026 reproducibility material.

## Ranking at a glance

| # | Thread | Value | Cost | Time-sensitive? |
|---|---|---|---|---|
| R1 | Replication records that point at the original run | High | Low (a design decision) | **Yes: decide before the v1 freeze** |
| R2 | Replay the two METR monitor red-team engagements as asexec records | High | Medium | No, but it feeds R5 |
| R3 | Adversarial agents against `verify` (plant swap, tuning to leaked plants, best-of-N) | High | Medium | Fits current robustness work |
| R4 | "Freeze bundle": what a replayable record must bind, and where replay fails | Medium | Low–medium | No |
| R5 | Assessor interviews (METR/Redwood staff), led with the R2 encoding | High | Low per call | After R2 |
| R6 | MLRC / TMLR reproducibility track as a low-stakes adoption venue | Medium | Low to scope | MLRC runs at NeurIPS, 6–13 Dec 2026 |
| R7 | Primary-source check of the catalogue's weakest rows | High (the catalogue is cited) | Low | Before citing the catalogue as authoritative |
| R8 | Outside evidence for the open 0.4.0 design questions | High | Medium | **Yes: Q1 (best of N) needs an answer before the freeze** |
| — | Parked: persona critics, drand-sampled unflagged traffic, "qualifying findings" | Low | — | — |

---

## R1. Replication records that point at the original run (H on the mechanism, M on demand)

**Question.** Can a replicator sign their own prereg that names the original record's `ref` as what they are replicating, so that "original → replication(s)" becomes a verifiable chain, including replications that were committed and never reported?

**Why it is fruitful.** This is the cheapest way to turn Afnan's idea into something asexec actually proves. asexec cannot replay anything, but it can make replication *attempts* visible on a deadline, exactly as it does for original runs. That converts the replication literature's file-drawer problem (failed replications that never surface) into the P2/P3 gap asexec already fills. It also gives asexec a second constituency outside frontier-lab assurance.

**Mapping.** The synthesis already flags the blocking question: *"Cross-format refs: may a later record `fulfills` or `supersedes` a v1 ref? Decide now"* (asexec-synthesis.md, "Fields the frozen format must express"). A `replicates: <ref>` link has the same shape. If cross-format refs are allowed, replication can wait until 0.5.0+; if not, any v1 record is a dead end for replication.

**First step.** Add "replication" as a third use case to the cross-format-refs decision in the asexec repo, next to `fulfills` and `supersedes`, and write it down before 0.4.0 freezes `v1`. No new field is needed in v1 if cross-format refs are allowed.

**Open sub-questions.**
- Does a replicator need the original's `content` (the preimages) to replicate? Usually yes, which makes it an access question, not a format question (see R4).
- Should a replication's verify output show the original's verdict alongside its own? (A display question; keep it out of the format.)

## R2. Replay the two METR monitor red-team engagements as asexec records (H that they exist and are public; M on how much fits)

**Question.** If the OpenAI (Jul–Aug 2026) and Anthropic (Mar 2026) engagements had been run with asexec, what would each party's records have contained, and what would `verify` have shown?

**Why it is fruitful.** It is the real-world format-fit test the ROADMAP's M2 gate asks for, built from real events rather than a pitch. The public facts map closely onto the record:

| Public fact (METR post unless noted) | asexec mapping |
|---|---|
| "We agreed upfront with OpenAI that we would only publish a relatively brief and high-level public post"; OpenAI may redact "in its sole discretion"; METR lacked a "unilateral right to describe such redactions" | Publication scope in the signed plan; the AEF-1 4.2/4.3 hooks in the synthesis |
| 61-page internal report to OpenAI; 38-page OpenAI-redacted version to METR/Redwood leadership | Digest-only receipts: each version existed by a date, without disclosure |
| Scope: the monitoring system "as it existed on and before July 21st"; exercise 21 Jul–11 Aug | Plan fields plus `floor`/`ceiling` anchors |
| OpenAI: "Most of these have now been patched; one remaining fix is still in progress." METR: "We have not evaluated these claims." | A lab-side promise with `due`, unverified by the assessor; M3 lab promises |
| **METR's post was revised after OpenAI feedback.** It originally said all vulnerabilities affecting the production safeguards stack had been patched; it now says most were patched and one fix is in progress (METR's update log) | A ceilinged digest of the original post would fix the first wording. A good, honest example: METR did log the change, which is what asexec makes automatic |

**Correction to the paste that prompted this.** The note said OpenAI "has patched every flaw that affected its production safeguards". That was METR's *original* wording; the current wording on both pages is "most … one remaining fix is still in progress." Use the current wording and cite the revision. (H, both pages read on 2026-12-01 via fetch.)

**First step.** Fetch [METR's Anthropic engagement post](https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/) (not yet read), then write both engagements as example manifests under `asexec/examples/` with a table of what was expressible, what was content-only, and what had no slot. Note what is missing from the public versions because of the publication agreement: that gap is itself a finding.

## R3. Adversarial agents against `verify` (H that there is a right answer)

**Question.** Does `verify` catch each of these, and what does each attack cost?
1. A simulated assessor swaps plants after seeing results.
2. A lab tunes its monitor to plants that leaked.
3. A practitioner runs best-of-N and reports one run.

**Why it is fruitful.** Each one has a ground truth, so the result is a pass or a fail, not an opinion. It extends the planted-fault suite (`tests/verify/*`) and current robustness work.

**Motivating example (H, verbatim).** OpenAI: *"We believe that some of Sol's advantage comes from the fact that we optimized the monitoring prompt for it."* Because the prompt was tuned for one model, nobody can separate the model's share of the detection gap from the prompt's. Committing the plant set (and the prompt) before tuning, which is the M2 `commitments.plants` design, is meant to prevent that confound.

**Testbed candidates.** OpenAI's "OAI-repo Sabotage v2" and "Sneaky Sandbox Escape" simulations link to `deploymentsafety.openai.com/gpt-6-astra/…`. **Whether they are released is unknown** (the article does not say; pages not yet fetched). If they are, they would make realistic Harbor tasks for the adequacy-test dry run.

**First step.** Write attacks 1 and 3 as planted-fault cases against 0.4.0b1. Attack 2 needs M2 `plants`, so specify it as a target test.

## R4. The "freeze bundle": what replay needs and where it fails (M)

**Question.** To let someone else "play back" a run, what must the record bind by digest, and which kinds of run cannot be replayed at all?

**What asexec already has.** Subjects with digests (model, harness image, task list, transcripts), `provenance: asserted | reproducible`, and `repro_recipe` (seed, decode, runtime). In the ROADMAP's Later list: **Re-execution / determinism mode** ("must degrade gracefully for legitimately non-deterministic evals"), `--as-of` for reproducible state rendering, and opt-in verifier signatures "so a published result shows who reproduced it."

**Where "play back" breaks.**
- **API models drift behind fixed names.** Providers change serving stacks behind version-pinned endpoints, and monitoring for that is rare ([Log Probability Tracking of LLM APIs](https://arxiv.org/abs/2512.03816)). A digest proves *what* was used, not that it can still be obtained. asexec can make drift **detectable** (a replication whose outputs differ from the committed digests), not prevent it.
- **Non-determinism.** Seeds stabilise but do not guarantee ([LLMR vignette](https://ftp.fau.de/cran/web/packages/LLMR/vignettes/reproducibility-and-cost.html)). Replay should compare distributions, which is content, not record.
- **Retention.** A digest without a retained preimage is a dead pointer. Who keeps the bundle, and under what access terms, decides whether replay is possible. The deep dive found access terms to be the binding constraint.
- **Labs replay internally already.** OpenAI replays recorded incidents (including the Hugging Face episode) against new monitors. That is replay *by the owner*. What asexec adds is proof that the replayed bundle is the one committed at the time.

**First step.** Write a short "replayable record" profile: which subjects are required for `provenance: reproducible` to mean something, with one worked Harbor example. Keep re-execution itself in Later.

## R5. Assessor interviews, led with their own engagement (H on the method)

The METR and Redwood staff who ran these engagements are now the best people to interview for the M2 gate ("if assessors confirm"). Bring the R2 encoding: reacting to a record of their own work costs them far less time than reacting to a pitch. Questions: do adequacy tests use planted counterexamples today, and does the lab see them first? What would a publication agreement allow them to commit to publicly (a digest? a due date?)? Would they sign a replication record (R1) for someone else's result?

## R6. Reproducibility venues as a low-stakes adoption path (M)

**Why.** Reproducibility is now an official NeurIPS track: [MLRC 2026](https://blog.neurips.cc/2026/05/04/mlrc-2026-reproducibility-as-an-official-track-at-neurips/) takes papers with a TMLR reproducibility certification, and its [call](https://neurips.cc/Conferences/2026/CallForReproducibility) explicitly includes replicability and stress-testing of evaluation benchmarks. Reproduction packages already ship checkpoints and run logs (e.g. [this anonymous NeurIPS 2026 package](https://huggingface.co/nips2026-reviewer-artifacts/nips2026-artifacts-3894)), but nothing records *when* the plan was fixed or which attempts went unreported. That is R1 and R4 in an audience with fewer access constraints than frontier labs.

**Caveat.** These are researchers, not adversaries. The value there is provenance and a visible file drawer, not tamper resistance, so pitch it that way. This does not replace the M2/M3 assessor path.

**First step.** Skim the MLRC 2026 accepted papers ([blog](https://blog.neurips.cc/?p=1795)) for any that report a failed or partial replication of an eval result, and check whether a committed prereg would have changed the story. Watch for talks at NeurIPS (Sydney, 6–13 Dec 2026).

---

## Catalogue review (proposed, not merged; added 2026-12-01)

Source: a review of `AI-verification-landscape-for-asexec/verification-questions.md` against the asexec ROADMAP and docs/VERIFICATION.md. The design decisions belong in the asexec repo. This section keeps only what the research side has to gather.

**Counts re-checked against the file (H).** There are 119 rows: 16 Yes, 37 Partial, 65 No and 1 Open (B9). The review's figures match. In practice the Yes rows reduce to three checks, and only on items someone committed: fixed before the run (`content` + `order`), every item accounted for (`complete`), and arrived on time (`due` + `timely`).

**Overclaims to fix (Q7 cleanup).**

| Row(s) | Overclaim | Note |
|---|---|---|
| B8, C1 | Best of N is covered "within a commitment" | Only if each repetition is its own item |
| F1, C7 | A report published before deployment | `due` is chosen by the developer and never compared with the actual release date |
| E16 | Cooling-off period | `order` checks which came first, not a minimum gap. The row already says so, but it should not count toward coverage |
| E1 | Rated Yes | The FDAAA limb ("within 21 days of first enrolment") is a deadline relative to an outside event, not a minimum gap. `order` can't see enrolment, so the row is Partial at best. *This differs slightly from the review, which groups E1 with E16 as a minimum-gap problem* |
| All F-section Yes | Rated Yes | Each depends on the prover choosing to commit. The rating should carry "if committed", as F1 does |

## R7. Primary-source check of the catalogue's weakest rows (H that it's needed)

| Row(s) | What it rests on now | Primary source to find |
|---|---|---|
| F1, F2, policy hooks | SB 53 via the california.public.law mirror | leginfo.legislature.ca.gov text of Bus. & Prof. Code §22757.12 (subsections (b), (c), (f)) |
| C15, C16 | Fortune coverage (Sep and Feb 2026) | The watchdog's own filing or letter that Fortune reports, plus OpenAI's framework text for the tier rule in question |
| F2 | GovOps report on independent verification organisations (never read) | The California GovOps report itself |
| F8 | Illinois SB 315 §10(d), only through METR's notes | ilga.gov bill text and its current status (enacted or pending) |
| Policy hooks | EU GPAI Code Measure 3.5 via a mirror; number unconfirmed | The Commission's published Code of Practice, Safety & Security chapter |

**First step.** Fetch the five primary texts, then update source-map.md read depths and drop the "(mirror)"/"(secondary)" flags only where the primary text agrees.

## R8. Outside evidence for the open 0.4.0 design questions (M)

These are design questions, but each one is better answered with evidence of how practitioners and other registries already handle the case.

| Q | Design question | Research to gather | Analogues to read |
|---|---|---|---|
| 1 | Best of N: one item per repetition, or `items[].count` per cell | How evals actually report repetition: epochs and resamples in Inspect, pass@k, METR's run counts, K-resample reporting ([Miller 2024](https://arxiv.org/abs/2411.00640), already in the catalogue as C4). Is the natural unit the run, the cell (task × config) or the sample? | Clinical "planned vs. actual enrolment" fields on ClinicalTrials.gov, which declare a count and report against it |
| 2, 4 | Pull `items[].due` and `final` into the 0.4.0 betas, and ship `final` together with a declared count? | Does any assessor or regulator today need per-item deadlines or an explicit close-out? (Feeds R5 interview questions.) | IAEA INFCIRC/540 Art. 3 "no change" statements (already cited, A21); FDAAA per-outcome results deadlines |
| 3 | Should `closed` be a separate state from `fulfilled`? | How registries tell "finished as planned" from "stopped" | ClinicalTrials.gov statuses (Completed / Terminated / Withdrawn, with a reason field); SEC 10b5-1 plan termination disclosures (follows on from E16) |
| 5 | How to test `supersedes`, and whether to reuse `order` | How amendments restart clocks or stay visible elsewhere | ClinicalTrials.gov record history ([Ramagopalan](https://doi.org/10.12688/f1000research.3784.1), already cited); OSF prereg amendment ("transparent changes") practice; Registered Reports Stage 1 amendment rules |
| 6 | Is a seed proof worth anything without re-execution? | **Probably yes, when the seed picks *which items are examined* rather than driving model sampling.** Anyone can recompute the selection from a public beacon without re-running the model | **Risk-limiting election audits**, which draw their sample from a public dice-roll seed so anyone can recompute it; drand-seeded audit sampling; Cankaya's random challenges (A13) |

**Thread worth pulling from Q6.** Risk-limiting audits are an established case of "public randomness picks the sample, anyone can check the pick, nobody has to redo the whole count." That may move part of the grinding defense out of "needs re-execution" and into something `verify` can check offline: a beacon-derived *selection* of tasks or plants. (L until read; it ties in with M2 `plants` and R3.)

---

## Parked

| Idea | Why parked |
|---|---|
| **Persona critics** grounded in Apollo, METR or OpenAI principles | Low trust: LLM-simulated users may capture the direction of human responses but not their size or variability. Use their output only as interview hypotheses for R5. **Label it, and never count it as user feedback** under the standing rule for adding tests |
| A drand-selected version of OpenAI's random 5% of unflagged traffic | P1 production traffic, where asexec is redundant (synthesis, "Fit" table) |
| OpenAI's promise to share "qualifying findings" ("qualifying" is undefined) | P4. At most an M3 promise extracted by an outsider |

## Still unverified

- Whether the OpenAI simulations (Sabotage v2, Sneaky Sandbox Escape) are released publicly.
- The contents of METR's March 2026 Anthropic engagement post.
- OpenAI's [misalignment reporting framework](https://openai.com/index/model-misalignment-reporting-framework/) (not read).
