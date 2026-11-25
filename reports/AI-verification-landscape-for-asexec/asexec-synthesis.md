# asexec fills a narrow gap that needs outside teeth

*Synthesis of seven research notes, 2026-11-24. (H)/(M)/(L) = confidence in each synthesis claim. "Receipt" here means asexec's signed postreg, a per-run record (the IETF attestation-receipts sense), not a transparency-log inclusion proof (the SCITT/Rekor sense). Sources and read depth are in source-map.md.*

**Bottom line.** No surveyed mechanism makes non-disclosure of a promised eval run or claim (P2/P3) visible on a deadline. asexec's signed prereg with a `due` does, offline (H). Labs and assessors adopted pre-registered claims in 2026, but only as contracts with no tamper-evident venue ([OpenAI](https://openai.com/index/priorities-principles-third-party-assessments/); [Apollo](https://www.lesswrong.com/posts/jD32DPYdZEcyLZqto/principles-for-embedded-evaluations)) (H). asexec can be that venue (M: nobody searched exhaustively for rivals). It is redundant at P1 and for artifact signing (H). For honest evaluation it is necessary but not sufficient: it cannot see runs that were never committed, and it cannot make a sandbagged run informative (H). Its silence signal moves behaviour only when someone punishes silence: US trial results under a legal deadline but almost no penalties plateaued near 40% on time ([DeVito 2020](https://doi.org/10.1016/S0140-6736%2819%2933220-9); [FDA](https://www.fda.gov/science-research/fdas-role-clinicaltrialsgov-information/clinicaltrialsgov-notices-noncompliance)) (H).

## Fit

| Area | Verdict | Evidence | Conf. |
|---|---|---|---|
| P1 call receipts | Redundant | Signed, hash-chained per-call receipts exist at format level (no production deployment found). The IETF draft disclaims omission ([draft-03](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html); [AEX](https://arxiv.org/abs/2603.14283)) | H |
| Artifact integrity, time anchors | Reuse, don't rebuild | OMS, Rekor, RFC 3161 cover these ([OMS](https://blog.sigstore.dev/model-transparency-v1.0)). asexec already builds on DSSE, drand and Roughtime | H |
| P2/P3 commit-then-report | Real gap | Best-of-N selection from a hidden denominator is documented ([Leaderboard Illusion](https://arxiv.org/abs/2504.20879)) | H |
| Never-committed runs, unknown keys | Blind by design | The analogue of an undeclared cluster. Completeness needs a committed denominator or detection from outside ([Harack et al.](https://aigi.ox.ac.uk/wp-content/uploads/2025/07/Verification_for_International_AI_Governance.pdf)) | H |
| Sandbagging, eval awareness | Out of scope, and limits asexec's value | Detection is unreliable ([AISI](https://www.aisi.gov.uk/blog/auditing-games-for-sandbagging-detection)). Eval awareness causally changes behaviour ([Apollo/OpenAI](https://www.apolloresearch.ai/research/stress-testing-anti-scheming-training)) | H |
| Disclosure only to a regulator or under NDA | Partial | A digest-only receipt makes the timing public but not the content. Confirming the digest needs the recipient's own record | M |
| P4 report deadlines | Under-used | Most incidents are late or missing reports (sources mostly secondary) or silent framework edits: 64% of material changes went unannounced ([Silent Revision](https://arxiv.org/abs/2609.08789), preprint, abstract only). ROADMAP M3 already plans P4 promises | M |

## The teeth asexec depends on

Certificate Transparency changed CA behaviour because Chrome rejects unlogged certificates, not because the logs exist ([Chrome policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html)) (H). asexec's equivalent teeth sit with relying parties: assessors who discount uncommitted claims, and regulators whose deadlines make lateness actionable (H). Pre-registration with no gate or audit showed no effect ([van den Akker 2024](https://doi.org/10.3758/s13428-023-02277-0)), while complete pre-analysis plans did reduce p-hacking ([Brodeur et al.](https://doi.org/10.31222/osf.io/uxf39), preprint) (M). `complete` and `content` act as the audit, but a digest proves only that a plan is unchanged, not that it was specific (H). Much clinical silence reflects low capacity rather than concealment ([DeVito 2020](https://doi.org/10.1016/S0140-6736%2819%2933220-9)), so a missed due date is evidence, not proof (M).

**Split views.** A committer can show different preregs to different assessors without being detected (H). The primitive-only stance still holds (M): asexec writes standard DSSE, Rekor v2 accepts DSSE entries in principle ([Rekor v2](https://blog.sigstore.dev/rekor-v2-ga/)), and C2SP witness cosigning exists ([C2SP](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md), snippet-only). So log inclusion can be an optional external anchor, never a hosted service.

## M1 (0.4.0): threat-model additions

| Addition | Why | Conf. |
|---|---|---|
| Re-run until lucky: settle on "one item per repetition", so `complete` covers every repetition | Already expressible in v1. Closes the best-of-N gap inside a commitment | H |
| Beacon-fixed seeds: the prereg names a future drand round; a test checks that the round postdates the prereg ceiling and that the declared seed derives from it | Stops grinding across rounds ([Choi et al.](https://arxiv.org/abs/2307.00682), snippet). Works only where seeds control sampling. The registry proposal rejects the idea, so decide explicitly | M (L for coverage) |
| Ship `signer`/`--trusted-keys` (missing from 0.4.0b1) | Throwaway keys otherwise evade every commitment state | H |
| Repudiation: say that it is defeated only for compromises claimed after the ceiling, and advise ceilinged `.well-known` snapshots | No surveyed system solves self-repudiation cryptographically | M |
| Name the residual risks: equivocation across preregs, and honest failures that look like silence | Weakest-link logic moves risk to the least-covered subgoal ([Six Layers](https://arxiv.org/abs/2507.15916)) | M |

## Fields the frozen format must express

Discrepancy: the brief puts the format freeze at M2, but ROADMAP freezes `v1` at 0.4.0 (M1) and adds later formats beside it (M2 = 0.5.0, M3 = 0.6.0) (H, repo). Field meanings freeze per payloadType, while adding a test needs no version bump. So any field that a future test must read on v1 records has to exist before the freeze (H).

| Field or decision | Before v1 freeze? | Basis | Conf. |
|---|---|---|---|
| Cross-format refs: may a later record `fulfills` or `supersedes` a v1 ref? | Decide now | If yes, most items below can wait | H |
| Repetition accounting | Yes (or use `items`) | Core M1 threat | H |
| Committed seed round | Yes, if M1 tests it | Same reason | M |
| `supersedes: <ref>` (a signed amendment that restarts the clock) | Later | Outcome switching affects a median 31% of trials ([Jones 2015](https://doi.org/10.1186/s12916-015-0520-3)). A public change history made it detectable ([Ramagopalan](https://doi.org/10.12688/f1000research.3784.1)) | M |
| `final` / nil close-out | Later | Analogue of IAEA "no change" declarations ([INFCIRC/540](https://www.iaea.org/sites/default/files/infcirc540c.pdf)) | M |
| `presented_by`, `origin`, role keys | Later (M2/M3) | Claim attribution ([OpenAI](https://openai.com/index/priorities-principles-third-party-assessments/)) | M |
| Key-event record (rotation, revocation) | Later | Against repudiation | M |
| Model identity, access received, redaction notes | Never; keep them in plan/evidence documents | Content, not record | M |

The existing `status: blocked` already maps to Apollo's "Blocked" verdict and to FDAAA delay certificates (M).

## M3: the assessor pitch

Pitch the assessor's own commitment: an assessor that signs its plan and publication due date before it gets access makes contingent release, lab veto and quiet abandonment visible (M). This mirrors Registered Reports, where 44% of first hypotheses were positive against 96% in standard papers (observational) ([Scheel 2021](https://doi.org/10.1177/25152459211007467)) (M). A dropped engagement stays on the record, a decentralised version of SEC Item 304 ([17 CFR 229.304](https://www.law.cornell.edu/cfr/text/17/229.304)) (M). The brief says "co-signing", but in ROADMAP M3 each party signs its own record (H, repo). Separate records are what make a lab's refusal visible (M). One risk: a PASS read as "claim true" recreates the auditing expectations gap ([Brundage et al.](https://arxiv.org/abs/2601.11699)) (M).

## Policy hooks

| Hook | Clause | Read | Conf. |
|---|---|---|---|
| OpenAI third-party assessment principles (22 Sep 2026) | Claims "pre-registered before assessment activities begin" ([link](https://openai.com/index/priorities-principles-third-party-assessments/)) | Full† | H |
| AEF-1 v1 | 4.2 disclosure rights granted upfront; 4.3 no contingent release; 4.5 timely disclosure ([PDF](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf)) | Excerpts | H |
| EU GPAI Code, Safety & Security | Measure 3.5: evaluator publication not delayed or blocked beyond 30 business days ([mirror](https://code-of-practice.ai/?section=safety-security)) | Mirror only; measure number unconfirmed | M |
| California SB 53 | Bus. & Prof. Code §22757.12(c): transparency report before or with deployment; (f): redactions described, unredacted text kept 5 years ([mirror](https://california.public.law/codes/business_and_professions_code_section_22757.12)) | Mirror only; leginfo not read | M |
| Apollo, Principles for Embedded Evaluations | Claims fixed in advance; publication on a fixed schedule; "Blocked" verdict ([LessWrong](https://www.lesswrong.com/posts/jD32DPYdZEcyLZqto/principles-for-embedded-evaluations)) | Truncated excerpts | M |

Not used: Illinois SB 315 §10(d) (secondary only); California GovOps IVO report (unread).
