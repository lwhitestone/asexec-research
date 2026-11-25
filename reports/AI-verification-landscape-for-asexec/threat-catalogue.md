# Adversary behaviours, and which ones asexec actually stops

asexec reliably stops record-level cheating by anyone who commits: tampering, backdating, key substitution, chain forks, dropped items, silence and lateness. It is weakest at the two edges the literature calls decisive. The first is the edge before commitment: acting first, grinding randomness, never committing, and using throwaway keys. The second is content validity: sandbagging, eval awareness, leakage and fabricated metrics. Assessor-side and collusive threats are mostly out of scope. The exception is the assessor's own publication promise, which asexec can make visible. Status reflects 0.4.0b1 as described in the design note (no tests were run).

**Status legend**
- **Addresses:** a 0.4.0b1 verify test fails when the behaviour occurs among the provided files. Most tests are opt-in.
- **Partial:** the behaviour is visible or expressible, but some route around it remains.
- **Open:** in scope, but nothing enforces it yet. Either the roadmap targets it (M1 or 0.4.0), or it is an acknowledged gap with no milestone (T35).
- **Out of scope (design):** deliberately left to other tools or institutions.

Source flags as in source-map.md: (snippet), (secondary), (mirror), (abstract), (preprint).

## Developer: timing

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T1 | Act before committing: run first, pre-register after (PARKing; late registration) | [Al-Durra et al.](https://doi.org/10.1136/bmj.m982); [Mathieu et al.](https://doi.org/10.1001/jama.2009.1242); [Abrams et al.](https://doi.org/10.1093/ej/ueaf120) | Partial | `order` proves the prereg existed before the postreg's drand floor. It bounds the run only if the run consumed that round, so run-then-rerun-once passes |
| T2 | Exploratory private testing before any commitment (Arena private variants) | [Leaderboard Illusion](https://arxiv.org/abs/2504.20879); [Thomas et al.](https://arxiv.org/abs/2606.27687) (snippet) | Out of scope (design) | Pre-commitment exploration is invisible to any prereg scheme. "Preregister for the next model" is the only design found that defeats it |
| T3 | Backdate a commitment | [RFC 3161](https://datatracker.ietf.org/doc/rfc3161/); [IETF receipts draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html) | Addresses | `ceiling` under a pinned Roughtime key; the format has no self-asserted time field |
| T4 | Precompute a record before its stated time | [drand](https://docs.drand.love/about/) | Addresses | `floor`: the drand BLS signature could not exist earlier |
| T5 | Commit with no meaningful gap before acting (10b5-1-style timing abuse) | [Jagolinzer](https://doi.org/10.1287/mnsc.1080.0928) (abstract); [SEC 2022-222](https://www.sec.gov/news/press-release/2022-222) | Partial | `order` checks strict precedence, not a minimum interval. A gap rule could be a relying party's policy |

## Developer: selection and denominators

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T6 | Best-of-N: test many variants, publish the best, retract the rest | [Leaderboard Illusion](https://arxiv.org/abs/2504.20879); [Meta Llama 4 post](https://ai.meta.com/blog/llama-4-multimodal-intelligence/) | Partial | Inside a commitment, `complete` exposes dropped items. Uncommitted variants stay invisible |
| T7 | Re-run until lucky; grind seeds or beacon rounds | [Madaan et al.](https://arxiv.org/abs/2406.10229) (abstract); [Miller](https://arxiv.org/abs/2411.00640); [Choi et al.](https://arxiv.org/abs/2307.00682) (snippet) | Open (M1) | The signer picks the drand round. Extra postregs for one item "neither help nor fail it". Per-repetition accounting is undecided |
| T8 | Drop unfavourable items inside a commitment | [Chan et al.](https://doi.org/10.1001/jama.291.20.2457); [COMPare](https://doi.org/10.1186/s13063-019-3173-2) | Addresses | `complete` fails when any listed item lacks a counted postreg (an on-time one if `due` is set) |
| T9 | Add undeclared outcomes after results | [COMPare](https://doi.org/10.1186/s13063-019-3173-2); [van den Akker et al.](https://doi.org/10.31222/osf.io/nf6mq) (preprint) | Partial | Additions live inside evidence documents, which verify never parses |
| T10 | Report on a convenient task subset (e.g. 477 of 500) | [Epoch SWE-bench Verified](https://epoch.ai/benchmarks/swe-bench-verified) | Partial | A digest of the task list fixes the subset before the run. Whether it is the whole benchmark is content |
| T11 | File drawer: commit many, reveal some | [Turner et al.](https://doi.org/10.1056/NEJMsa065779); asexec README | Out of scope (design) | Verify sees only the files it is given. The per-key public index is deferred to "Later" |
| T12 | Never commit at all (analogue of an undeclared cluster) | [Six Layers](https://arxiv.org/abs/2507.15916); [Harack et al.](https://aigi.ox.ac.uk/wp-content/uploads/2025/07/Verification_for_International_AI_Governance.pdf) | Out of scope (design) | The PRD rejects compelling participation. The teeth must come from relying parties discounting uncommitted claims |
| T13 | Commit under throwaway or unannounced keys | [Sigstore security model](https://docs.sigstore.dev/about/security/) | Open (0.4.0) | `signer`/`--trusted-keys` are planned for 0.4.0 and absent from 0.4.0b1 |
| T14 | Selective scope or commissioning: commit only what looks good; audit the most visible system | [Frontier AI Auditing](https://arxiv.org/abs/2601.11699); [Anderson et al.](https://doi.org/10.1056/NEJMsa1409364) (abstract) | Out of scope (design) | Scope is the committer's choice. A narrow scope is visible but not judged |
| T15 | Scope gaming through applicability claims ("not a frontier model"; compute thresholds) | [TechCrunch on GPT-4.1](https://techcrunch.com/2025/04/15/openai-ships-gpt-4-1-without-a-safety-report) (secondary); [Carnegie](https://carnegieendowment.org/research/2026/11/trust-but-verify-implementing-frontier-ai-policy-in-california-and-beyond) | Out of scope (design) | Applicability is a legal question, not a property of the record |

## Developer: redefinition after the fact

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T16 | Silent amendment or outcome switching: redefine the plan after results | [Ramagopalan et al.](https://doi.org/10.12688/f1000research.3784.1); [Jones et al.](https://doi.org/10.1186/s12916-015-0520-3) | Partial | A replacement prereg gets a new ref, and the old commitment shows elapsed. A post-run re-issue fails `order` if anchored. With no `supersedes` link, amendment and abandonment look alike |
| T17 | Edit a published record | asexec VERIFICATION.md | Addresses | `selfsig` |
| T18 | Reinterpret ambiguous decision rules after results (the "ambiguous wording" defence) | [Fortune, Feb 2026](https://fortune.com/2026/02/10/openai-violated-californias-ai-safety-law-gpt-5-3-codex-ai-model-watchdog-claims/) (secondary) | Partial | The plan digest fixes the wording at time T; the ambiguity itself is content |
| T19 | Vague or under-specified plan | [Brodeur et al.](https://doi.org/10.31222/osf.io/uxf39) (preprint); [Mathieu et al.](https://doi.org/10.1001/jama.2009.1242) | Out of scope (design) | A digest proves the plan unchanged, not specific |
| T20 | Quietly edit public frameworks or commitments | [Silent Revision](https://arxiv.org/abs/2609.08789) (abstract, preprint); [TechCrunch](https://techcrunch.com/2025/03/05/anthropic-quietly-removes-biden-era-ai-policy-commitments-from-its-website) (secondary) | Partial | Versions are expressible as a chained postreg series (P4); M3 `origin: extracted` lets outsiders sign snapshots. asexec does not diff them |
| T21 | Leave deviations from the plan undisclosed | [Claesen et al.](https://doi.org/10.1098/rsos.211037) | Partial | `status`/`notes` can carry deviations, but there is no deviation field and nothing forces disclosure |

## Developer: non-disclosure and delay

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T22 | Silence: never publish after the due date | [Turner et al.](https://doi.org/10.1056/NEJMsa065779); [PauseAI UK letter](https://pauseai.uk/campaigns/dear-sir-demis-2025) | Addresses | The `elapsed-no-postreg` state is always rendered for provided preregs |
| T23 | Publish late | [DeVito 2020](https://doi.org/10.1016/S0140-6736%2819%2933220-9); [TechCrunch on xAI](https://techcrunch.com/2025/05/13/xais-promised-safety-report-is-mia/) (secondary) | Addresses | `timely` (ceiling ≤ due). A late postreg still reads "fulfilled", so verifiers must request `timely` |
| T24 | Keep commitments open-ended (no deadline) | asexec VERIFICATION.md | Partial | `no-due` is rendered visibly but never fails |
| T25 | Tail truncation: drop the last postregs of a chain | asexec README | Partial | Caught only by `complete` when items are listed; `final` is deferred to 0.7.0+ |
| T26 | Stretch remediation or disclosure-delay windows | [CoP M3.5](https://code-of-practice.ai/?section=safety-security) (mirror); [OpenAI principles](https://openai.com/index/priorities-principles-third-party-assessments/) | Addresses, if a `due` was committed | `timely`; without a `due` the delay is invisible |
| T27 | Contingent release: narrow the audience after bad results | [AEF-1 4.3](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf) | Partial | A public `due` exposes non-release; who received the results is content |
| T28 | Redact to hide unfavourable findings | [AEF-1 4.6](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf); [SB 53 §22757.12(f)](https://california.public.law/codes/business_and_professions_code_section_22757.12) (mirror) | Partial | A digest of the unredacted text binds it for a later check; whether a redaction was justified is content |
| T29 | Disclose only to a regulator or under NDA | [AI Act Art. 55(3)](https://artificialintelligenceact.eu/article/55/) (mirror); [METR GPT-5](https://metr.org/evaluations/gpt-5-report/) (snippet) | Partial | A digest-only postreg makes timing public. Confirming the digest needs the recipient's own record (M3 design) |
| T30 | Claim a false status ("reported", "blocked") | asexec VERIFICATION.md | Out of scope (design) | `status` is "the signer's word" |
| T31 | Withhold in-scope evidence from the assessor on IP or security grounds | [Apollo thread](https://threadreaderapp.com/thread/2122359108066304415) | Partial | The assessor can post `blocked` with reasons before the due date. Under the M3 design the lab cannot block that postreg |
| T32 | Quietly fix failures found in an audit | [Manheim et al.](https://arxiv.org/abs/2404.13060) | Partial | Every item committed up front still needs a postreg; failures never listed can be dropped |

## Developer: identity and equivocation

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T33 | Repudiate one's own key ("it was stolen") | [Sigstore security model](https://docs.sigstore.dev/about/security/); [IETF receipts draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html) | Partial | A ceiling shows the key signed before any later theft claim. There are no rotation or revocation records, and the domain binding is point-in-time and networked |
| T34 | Re-sign someone else's body under a new key | asexec VERIFICATION.md | Addresses | `keyconsist` plus the matching rules; the ceiling nonce binds the public key |
| T35 | Show different commitment sets to different assessors (split view) | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [C2SP](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md) (snippet) | Open | Not detected, because there is no log or per-key index. An external log or witness quorum can stay pluggable |
| T36 | Fork the postreg chain | asexec VERIFICATION.md | Addresses | `chain` fails on forks, gaps and multiple roots |
| T37 | Post conflicting statuses for one item | asexec verifier.py | Partial | They are shown but do not fail |
| T38 | Honest failure (crash, lost key) read as concealment | [Cankaya, System Overview](https://techgov.intelligence.org/research/a-system-overview-for-near-term-low-trust-ai-compute-verification); [DeVito 2020](https://doi.org/10.1016/S0140-6736%2819%2933220-9) | Partial | `blocked`/`excluded` let honest parties explain while the key survives. A lost key leaves its commitments unfulfillable |

## Developer and model: validity of what was disclosed

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T39 | Fabricate or alter reported metrics | [South et al.](https://arxiv.org/abs/2402.02675) (abstract); [Attestable Audits](https://arxiv.org/abs/2506.23706) (abstract) | Out of scope (design) | Content truth. A zk proof or TEE quote can ride as `evidence` |
| T40 | Evaluate a different model or configuration than the one deployed | [Meta Llama 4 post](https://ai.meta.com/blog/llama-4-multimodal-intelligence/); [Scher & Thiergart](https://arxiv.org/abs/2506.15867) | Partial | `target`/subjects can name the model; that the model ran stays "asserted" |
| T41 | Sandbagging, by the developer or the model | [van der Weij et al.](https://arxiv.org/abs/2406.07358) (abstract); [UK AISI](https://www.aisi.gov.uk/blog/auditing-games-for-sandbagging-detection) | Out of scope (design) | Honest disclosure of an uninformative run |
| T42 | Evaluation awareness | [Apollo/OpenAI](https://www.apolloresearch.ai/research/stress-testing-anti-scheming-training); [Needham et al.](https://arxiv.org/abs/2505.23836) (snippet; contested) | Out of scope (design) | Same as T41 |
| T43 | Contamination, answer leakage, training on evaluator data | [Cursor](https://cursor.com/blog/reward-hacking-coding-benchmarks) (vendor); [GDM double-blind](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/) | Out of scope (design) | Image and harness digests can be committed; validity is not checked |
| T44 | Reward hacking against the scorer | [METR o3 report](https://metr.org/evaluations/openai-o3-report/) | Out of scope (design) | Content |
| T45 | Under-elicit; squeeze evaluator time; allow black-box access only | [AEF-1 1.4](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf); [Casper et al.](https://arxiv.org/abs/2401.14446) (abstract) | Out of scope (design) | Access terms can be declared in the plan but are not tested |
| T46 | Safety case built under confirmation bias | [Buhl et al.](https://arxiv.org/abs/2410.21572) | Out of scope (design) | Judgement of argument quality belongs to claim-assessment tools |
| T47 | Spoof a proof of training | [Fang et al.](https://arxiv.org/abs/2208.03567) (abstract) | Out of scope (design) | Hardware or training verification |
| T48 | Prove a guardrail ran while undermining it | [Proof-of-Guardrail](https://arxiv.org/abs/2603.05786) (abstract) | Out of scope (design) | The same "valid proof is not efficacy" risk applies to asexec's PASS (see T60) |

## Developer: control over assessors

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T49 | Pre-publication veto or editing of assessor reports | [Outsider Oversight](https://arxiv.org/abs/2206.04737); [OpenAI, Nov 2025](https://openai.com/index/strengthening-safety-with-external-testing) | Partial | The assessor's own `due` makes a blocked publication visible; asexec cannot override a contract |
| T50 | Opinion shopping: switch to a lenient assessor | [17 CFR 229.304](https://www.law.cornell.edu/cfr/text/17/229.304); [Frontier AI Auditing](https://arxiv.org/abs/2601.11699) | Partial | An abandoned public engagement shows `elapsed-no-postreg`; uncommitted engagements stay invisible |
| T51 | Narrow the scope through "mutual agreement" | [OpenAI principles](https://openai.com/index/priorities-principles-third-party-assessments/); [CIO](https://cio.com/article/4225761/openais-new-priorities-for-third-party-assessments-are-a-fine-start-but-they-lack-teeth.html) (snippet) | Partial | A public prereg exposes the scope before results; adequacy is content |
| T52 | Restrictive NDAs; retaliation against researchers or staff | [Safe Harbor](https://arxiv.org/abs/2403.04893) (abstract); [SF Standard](https://sfstandard.com/2026/10/17/who-watching-ai-companies-handpicked-berkeley-safety-groups/) (secondary) | Out of scope (design) | Legal and institutional |
| T53 | Withhold a lab signature to block the assessor's report | asexec ROADMAP (M3) | Addresses by design (M3, planned) | The lab run record is a separate record kind and never a postreg under the assessor's commitment |

## Assessor

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T54 | Self-censor or not publish, to keep access or revenue | [Frontier AI Auditing](https://arxiv.org/abs/2601.11699); [Outsider Oversight](https://arxiv.org/abs/2206.04737) | Partial | An assessor prereg with a `due` makes non-publication visible; the motive stays unseen |
| T55 | Contingent pay, equity, revolving door, non-audit cross-selling | [AEF-1 2.1–2.5](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf); [15 U.S.C. 78j-1](https://www.law.cornell.edu/uscode/text/15/78j-1) | Out of scope (design) | Can be disclosed in plan content; not tested |
| T56 | Leave engagements unreported | [Outsider Oversight](https://arxiv.org/abs/2206.04737) | Partial | Only committed engagements are visible; the per-key index is deferred |
| T57 | Pick metrics or sampling (best-of-N, pass@k) after seeing results | [AEF-1 3.2](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf); [Leech et al.](https://arxiv.org/abs/2407.12220) (abstract) | Partial | The plan digest fixes the metrics; whether they were fixed before access depends on the anchors and on `order` |
| T58 | Publish its own report late | [AEF-1 4.5](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf) | Addresses | `timely` |
| T59 | Checkbox audits, incompetence, leaking client data | [Manheim et al.](https://arxiv.org/abs/2404.13060); [UK DSIT roadmap](https://www.gov.uk/government/publications/trusted-third-party-ai-assurance-roadmap/trusted-third-party-ai-assurance-roadmap) | Out of scope (design) | Accreditation and quality control |
| T60 | Over-claim: present a PASS verify code as "claim verified" (expectations gap) | [Frontier AI Auditing](https://arxiv.org/abs/2601.11699); [Proof-of-Guardrail](https://arxiv.org/abs/2603.05786) (abstract) | Partial | Trust tiers and "not a certificate" wording mitigate it. asexec itself creates this risk |
| T61 | Forge a verify code | asexec README | Out of scope (design) | "Reproduce it": the code summarises a computation |

## Collusion between developer and assessor

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T62 | Cooperative audit: the target shapes scope and messaging, and the assessor lends its name | [Outsider Oversight](https://arxiv.org/abs/2206.04737) | Partial | The scope is public if committed; capture is not detectable |
| T63 | Agree a pass-friendly scope (bilateral pre-registration) | [Apollo principles](https://www.lesswrong.com/posts/jD32DPYdZEcyLZqto/principles-for-embedded-evaluations); [OpenAI principles](https://openai.com/index/priorities-principles-third-party-assessments/) | Partial | Public commitment before access, plus planned `presented_by`/`origin`, expose it; adequacy is not judged |
| T64 | Jointly sign a false record | asexec registry proposal (residual) | Out of scope (design) | Two signatures add attribution, not truth; the time anchors still bind |
| T65 | A single dominant evaluator; shared blind spots | [Brookings](https://www.brookings.edu/articles/in-ai-evaluation-access-is-not-evidence/) | Out of scope (design) | Ecosystem structure |

## Infrastructure and ecosystem

| ID | Behaviour / evasion | Sources | asexec status | Reasoning |
|---|---|---|---|---|
| T66 | A time witness lies or is compromised | [Roughtime draft-19](https://datatracker.ietf.org/doc/draft-ietf-ntp-roughtime/) (snippet); [RFC 3161](https://datatracker.ietf.org/doc/rfc3161/) | Partial | Keys are pinned, but a single response is trusted; interop is proven for one server only; k-of-n cosigners are deferred |
| T67 | Randomness beacon bias or prediction | [drand](https://docs.drand.love/about/) | Addresses | Threshold BLS on a pinned chain (League of Entropy trust) |
| T68 | Regulator non-enforcement (11 notices of noncompliance and 0 civil penalties in about 5.5 years) | [FDA NON page](https://www.fda.gov/science-research/fdas-role-clinicaltrialsgov-information/clinicaltrialsgov-notices-noncompliance) | Out of scope (design) | asexec makes misses cheap to detect; sanctions are external |
| T69 | Public records leak metadata to attackers | [Scheitle et al.](https://arxiv.org/abs/1809.08325) (abstract) | Partial | Pseudonymous keys and digests limit leakage, but `target`, `due` and `declaration` are public |
| T70 | Federal preemption chills the state deadlines that supply the teeth | [EO 14365](https://www.govinfo.gov/content/pkg/FR-2025-12-16/html/2025-23092.htm) (snippet) | Out of scope (design) | Policy environment |

## Tally

| Status | Count | Where it clusters |
|---|---|---|
| Addresses | 12 of 70 (incl. T26, conditional on a `due`, and T53, planned for M3) | Record tampering, time anchors, chain, items, silence, lateness |
| Partial | 31 | Pre-commitment timing, amendments, redaction, confidential channels, assessor control |
| Open | 3 (T7, T13, T35) | Randomness, throwaway keys, split views. T7 and T13 are M1/0.4.0 targets; T35 has no milestone yet |
| Out of scope (design) | 24 | Content validity, never committing, institutions |
