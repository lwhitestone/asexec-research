# Translating policy verification vocabulary into asexec terms

Policy texts and asexec share several words with different meanings. The most dangerous are "verify", "receipt", "attestation", "safeguards", "provenance" and "witness". A pitch that uses them loosely will over-claim. The first table lists those traps. The second maps policy concepts onto asexec's mechanisms and grades the fit. asexec definitions follow the repo as of 0.4.0b1 (README, ROADMAP, docs/VERIFICATION.md). Fit: **Good** = the same idea; **Partial** = overlaps with stated limits; **None** = no asexec counterpart; **Gap** = a counterpart the literature suggests asexec lacks.

## 1. Same word, different meaning

| Term | Meaning in the literature | Meaning in asexec | How to use it |
|---|---|---|---|
| **Receipt** | **(a) Log inclusion proof.** A transparency service's signed proof that a statement was registered ([RFC 9943 SCITT](https://www.rfc-editor.org/rfc/rfc9943), snippet; Rekor returns an inclusion proof at upload, [Rekor v2](https://blog.sigstore.dev/rekor-v2-ga/)). **(b) Signed per-call or per-run record.** An issuer-signed record binding one request to its output or decision ([IETF draft-chueayen-attestation-receipts-03](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html); [AEX](https://arxiv.org/abs/2603.14283)) | Former name of the **postreg** (renamed in commit 5412cbd, #41): a signed per-run record, sense (b) at P2. asexec emits no log inclusion proofs. Its Roughtime ceiling is a time server's Merkle path, not a log entry | Say "postreg" in technical docs. In pitches, say "signed run record (receipt)" and never imply log inclusion |
| **Verify / verification** | Confirming that a claim is true ([Frontier AI Auditing](https://arxiv.org/abs/2601.11699)), or being able to detect non-compliance ([Wasil et al.](https://arxiv.org/abs/2408.16074)) | `asexec verify` checks format, signature, signer consistency, digests, chain, completeness of listed items and timing, against the given files only. The verify code is "a summary of a computation, not a certificate" | Never say a claim is "verified" by asexec. Say its disclosure record passed named tests |
| **Attestation** | in-toto: a signed, typed statement about artifacts ([in-toto](https://github.com/in-toto/attestation), snippet). TEE remote attestation: hardware evidence that measured code ran ([OpenMined](https://openmined.org/blog/secure-enclaves-for-ai-evaluation/)). zk "evaluation attestation" ([South et al.](https://arxiv.org/abs/2402.02675)). A lab formally confirming employee statements ([OpenAI, Nov 2026](https://openai.com/index/our-first-phase-of-embedded-assessments/)) | Every manifest is a signed statement whose body borrows in-toto names (`subject`, `predicateType`). Planned M3 lab run record with `attests: <prereg ref>` | asexec makes key attestations, not hardware attestations. A TEE quote can be carried as `evidence` |
| **Safeguards** | IAEA: the verification regime itself (accountancy, containment, inspections) ([IAEA Glossary 2022](https://www-pub.iaea.org/MTCD/Publications/PDF/PUB2003_web.pdf)). AI frameworks: risk mitigations (Safeguards Reports, [OpenAI PF v2](https://openai.com/index/updating-our-preparedness-framework/)) | No such term. ROADMAP's P2 mentions declared "guardrails" | Avoid the word, or name which sense is meant |
| **Provenance** | The origin and history of an artifact ([C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification); [SLSA](https://slsa.dev/spec/)) | The `provenance` field: `asserted` or `reproducible`, a signed but untested declaration (TrustedDeclared) | Not interchangeable. asexec does not prove that outputs came from the named model |
| **Manifest** | A prover's untrusted map of hash intervals to workloads ([Cankaya](https://techgov.intelligence.org/research/a-system-overview-for-near-term-low-trust-ai-compute-verification)). C2PA: assertions plus a claim signature bound to an asset | One record file: the asexec wrapper around a DSSE envelope | Context decides |
| **Witness** | A cosigner of log checkpoints that checks append-only consistency ([C2SP](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md), snippet) | The Roughtime server whose signed response is the `ceiling` | asexec's witness attests time, not log consistency |
| **Commitment** | A value fixed by hash before outcomes are known ([Choi et al.](https://arxiv.org/abs/2307.00682), snippet). In treaties: a declaration | A provided prereg that passes `selfsig`, identified by (prereg `ref`, signer `keyid`) | Fine to use, but cite the (ref, keyid) identity |
| **Confirmation** | FMF third-party function: checking that the developer's evals are accurate, complete and sound, through replication and methodology review ([FMF](https://www.frontiermodelforum.org/technical-reports/third-party-assessments/)). "Cooperative verification", where the prover demonstrates compliance ([Harack et al.](https://aigi.ox.ac.uk/wp-content/uploads/2025/07/Verification_for_International_AI_Governance.pdf)) | No equivalent. asexec confirms the record, not the eval | Say asexec "supplies the record that a confirmation assessment checks against" |
| **Declared** | Self-reported, preferably via confidentiality-preserving technology ([Six Layers](https://arxiv.org/abs/2507.15916)) | TrustedDeclared tier: "signed and shown, never tested"; trusted means attributable, not true | A close fit; reuse the policy word |
| **Assurance level** | AAL-1 to AAL-4, by depth of access and duration; lower levels catch errors, not fraud ([Frontier AI Auditing](https://arxiv.org/abs/2601.11699)) | None. The verify code is a named PASS/FAIL per test, not a level | Do not map test results to AALs |

## 2. Policy concept to asexec mechanism

### Declarations, completeness, accounting

| Policy / verification term | Source | asexec term | Fit | Note |
|---|---|---|---|---|
| Declaration | [Six Layers](https://arxiv.org/abs/2507.15916); [INFCIRC/540](https://www.iaea.org/sites/default/files/infcirc540c.pdf) | prereg | Good | asexec declarations are public and signed; treaty declarations are confidential |
| Correctness (declared use happened as declared) | [Six Layers](https://arxiv.org/abs/2507.15916) | postreg matches its commitment (`selfsig`, `keyconsist`, `content`) | Partial | Record correctness only, not run correctness |
| Completeness (nothing undeclared) | [Six Layers](https://arxiv.org/abs/2507.15916); [Harack et al.](https://aigi.ox.ac.uk/wp-content/uploads/2025/07/Verification_for_International_AI_Governance.pdf) | `complete` within one commitment | Partial | No completeness across commitments |
| Undeclared use or cluster | [Six Layers](https://arxiv.org/abs/2507.15916) | uncommitted run; unknown key | None | Blind by design |
| Honest but non-compliant | [Six Layers](https://arxiv.org/abs/2507.15916) | — | None | Content |
| Material unaccounted for (book minus physical inventory) | [IAEA Glossary](https://www-pub.iaea.org/MTCD/Publications/PDF/PUB2003_web.pdf) | listed items with no counted postreg; `elapsed-no-postreg` | Good (analogy) | Book = commitments; physical = postregs |
| Compute accounting / finite-input denominator | [Six Layers](https://arxiv.org/abs/2507.15916); [Harack et al.](https://aigi.ox.ac.uk/wp-content/uploads/2025/07/Verification_for_International_AI_Governance.pdf) | `items[]` | Partial | A denominator only for what is listed |
| "No change" declaration (nil return) | [INFCIRC/540 Art. 3](https://www.iaea.org/sites/default/files/infcirc540c.pdf) | — (`final` deferred to 0.7.0+) | Gap | An affirmative close-out would make completeness attributable |
| Procedural violation (refusal as a violation in itself) | [Six Layers](https://arxiv.org/abs/2507.15916) | missed `due` (commitment state) | Good (analogy) | Needs a relying party to treat it as one |
| Fault budget | [Cankaya](https://techgov.intelligence.org/research/a-system-overview-for-near-term-low-trust-ai-compute-verification) | `status: excluded` / `blocked` | Partial | No tolerated-rate concept |
| Hard-coded test (analysis fixed in advance) | [Six Layers](https://arxiv.org/abs/2507.15916) | named verify tests (`order`, `complete`, …) | Good | Test meanings frozen from 0.4.0 |
| Verification subgoal / weakest link | [Six Layers](https://arxiv.org/abs/2507.15916) | the requested test set | Partial | Residual risk sits in never committing |
| Covert adversary | [Cankaya](https://techgov.intelligence.org/research/a-system-overview-for-near-term-low-trust-ai-compute-verification) (after Aumann & Lindell) | a committed practitioner who withholds | Good | Caught with certainty once committed |

### Time, randomness, custody

| Policy / verification term | Source | asexec term | Fit | Note |
|---|---|---|---|---|
| Detection time / timely detection | [IAEA Glossary](https://www-pub.iaea.org/MTCD/Publications/PDF/PUB2003_web.pdf) | `due`; `timely` | Partial | `due` is absolute; policy deadlines are often relative to an event |
| Time-stamp token (proof that something existed by T) | [RFC 3161](https://datatracker.ietf.org/doc/rfc3161/) | `ceiling` (Roughtime) | Partial | Different protocol, same direction (not after T) |
| Randomness beacon | [drand](https://docs.drand.love/about/); [NIST beacons](https://csrc.nist.gov/projects/interoperable-randomness-beacons) (snippet) | `anchor.floor` (drand quicknet) | Good | Not before T |
| Coin-flip / jointly generated randomness for challenges | [Cankaya et al. 2026](https://arxiv.org/abs/2606.10724) (abstract) | M2 reveal sample chosen by a post-run drand round (planned) | Partial | — |
| Random challenge / preimage | [Cankaya](https://techgov.intelligence.org/research/a-system-overview-for-near-term-low-trust-ai-compute-verification) | `content` re-hash of provided files | Partial | The challenger cannot compel production of a file |
| Continuity of knowledge | [IAEA Glossary](https://www-pub.iaea.org/MTCD/Publications/PDF/PUB2003_web.pdf) | unbroken postreg chain under one key (`chain`) | Partial | The chain covers postregs only; there is no prereg-to-prereg link |
| Seal / tamper-evident | [IAEA Glossary](https://www-pub.iaea.org/MTCD/Publications/PDF/PUB2003_web.pdf); [Six Layers](https://arxiv.org/abs/2507.15916) | ed25519 signature (`selfsig`) | Good | — |
| Seed pre-commitment (Proof-of-Training-Data) | [Choi et al.](https://arxiv.org/abs/2307.00682) (snippet) | proposed: a prereg-committed future drand round | Gap | See asexec-synthesis.md, M1 |
| Complementary access / challenge inspection | [INFCIRC/540](https://www.iaea.org/sites/default/files/infcirc540c.pdf); [Wasil et al.](https://arxiv.org/abs/2408.16074) | — | None | Institutional |

### Logs, keys, identity

| Policy / verification term | Source | asexec term | Fit | Note |
|---|---|---|---|---|
| Transparency log; inclusion and consistency proofs | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/) | — (the registry proposal is decoupled; a hosted log is "explicitly not scheduled") | None | Can be plugged in externally (Rekor v2 accepts DSSE entries) |
| Split view / equivocation | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [Dahlberg et al.](https://arxiv.org/abs/1806.08817) (abstract) | `chain` (forks inside one commitment only) | Partial | Equivocation across preregs goes undetected |
| SCT / maximum merge delay (a promise to log by a deadline) | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/) | prereg `due` | Good (analogy) | — |
| Monitor (watches log contents) | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/) | watchdog or assessor reading commitments (README "watchdog" role) | Good | — |
| Non-repudiation | [Sigstore security model](https://docs.sigstore.dev/about/security/) | `selfsig`; "non-repudiation stops at the key" | Partial | — |
| Key transparency | [CONIKS](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara) (snippet) | `.well-known/asexec.json` plus `identity match` | Partial | Point-in-time, networked, outside verify; no history |
| Keyless signing / short-lived certificate | [Sigstore security model](https://docs.sigstore.dev/about/security/) | — | None | Long-lived pseudonymous keys by design |
| Audit trail | [Brundage et al. 2020](https://ar5iv.labs.arxiv.org/html/2004.07213) | postreg chain (`fulfills`, `prev_hash`) | Partial | — |

### Pre-registration (clinical, science, finance)

| Policy / verification term | Source | asexec term | Fit | Note |
|---|---|---|---|---|
| Prospective registration | [ICMJE](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/clinical-trial-registration.html) | prereg whose ceiling precedes the run; `order` | Partial | `order` bounds the postreg, not the run (see threat T1) |
| Retrospective (late) registration | [Al-Durra et al.](https://doi.org/10.1136/bmj.m982) (abstract) | prereg made after the run: fails `order` when both anchors are present | Partial | Anchors are opt-in |
| Results posted with no registration | — | notarization-only postreg | Good | Proves non-tampering after the fact, nothing about selection |
| Trial registration number (TRN) | [Al-Durra et al.](https://doi.org/10.1136/bmj.m982) | prereg `ref` cited in the publication | Good | — |
| Primary outcome / pre-analysis plan | [Mathieu et al.](https://doi.org/10.1001/jama.2009.1242); [Brodeur et al.](https://doi.org/10.31222/osf.io/uxf39) (preprint) | `plan` (digest) + `items` | Partial | A digest is not specificity |
| Outcome switching | [Jones et al.](https://doi.org/10.1186/s12916-015-0520-3) (abstract) | a new prereg with a new ref; no `supersedes` link | Gap | — |
| Deviation (disclosed or undisclosed) | [Claesen et al.](https://doi.org/10.1098/rsos.211037) (abstract) | `notes` / `status` | Gap | No deviation field |
| Results deadline (12 months; 1 year after trial end) | [42 CFR §11.44](https://www.ecfr.gov/current/title-42/chapter-I/subchapter-A/part-11); [EU CTR Art. 37](https://www.legislation.gov.uk/eur/2014/536/article/37) (UK copy) | `due` | Good | — |
| Delayed submission certification | [42 CFR §11.44(b)](https://www.ecfr.gov/current/title-42/chapter-I/subchapter-A/part-11) | postreg with `status: blocked` before `due` | Partial | No capped extension |
| Responsible party | [FDA NON page](https://www.fda.gov/science-research/fdas-role-clinicaltrialsgov-information/clinicaltrialsgov-notices-noncompliance) | signer (`keyid`) | Partial | A key is not a legal entity |
| Applicable clinical trial (scope rule) | [FDA 2026](https://www.fda.gov/news-events/press-announcements/fda-reminds-more-2200-sponsors-and-researchers-disclose-trial-results) | — | None | Scope is the committer's choice |
| Registered Report / in-principle acceptance | [Chambers & Tzavella](https://doi.org/10.1038/s41562-021-01193-7) (abstract) | assessor prereg that commits to publish whatever the result | Partial | No accepting party |
| Cooling-off period | [SEC 2022-222](https://www.sec.gov/news/press-release/2022-222) | gap between prereg ceiling and postreg floor (`order`) | Partial | No minimum gap enforced |

### Third-party assessment and frontier-AI policy

| Policy / verification term | Source | asexec term | Fit | Note |
|---|---|---|---|---|
| Pre-registered (safety) claims | [OpenAI principles](https://openai.com/index/priorities-principles-third-party-assessments/) | prereg; P3 claim record (`plan` + `items`) | Good | OpenAI names no venue or timestamp; asexec supplies both |
| Safety claim | [OpenAI principles](https://openai.com/index/priorities-principles-third-party-assessments/) | `target` / `declaration`, plus a claim document by digest | Good | — |
| Safety case | [Clymer et al.](https://arxiv.org/abs/2403.10462) (abstract); [Buhl et al.](https://arxiv.org/abs/2410.21572) | claim document in `plan` or `evidence` (by digest) | Partial | asexec never parses it |
| Model Report (CoP); transparency report (SB 53); system card | [CoP C7](https://code-of-practice.ai/?section=safety-security) (mirror); [§22757.12(c)](https://california.public.law/codes/business_and_professions_code_section_22757.12) (mirror) | `evidence` document by digest | Partial | — |
| Verdicts: Verified / Unrefuted / Self-reported / Evaluator-found / Blocked | [Apollo principles](https://www.lesswrong.com/posts/jD32DPYdZEcyLZqto/principles-for-embedded-evaluations) | `status` (reported / excluded / blocked) plus planned `origin` (self / extracted) | Partial | "Blocked" matches exactly; the others are content |
| Claim attribution (company's claim vs assessor's) | [OpenAI principles](https://openai.com/index/priorities-principles-third-party-assessments/) | `presented_by` (M2 planned); `origin` (M3 planned) | Partial | — |
| Meta-transparency (access requested and received, withholdings) | [Apollo thread](https://threadreaderapp.com/thread/2122359108066304415) | `evidence` / `notes` in the assessor's postreg | Partial | Content |
| Redaction disclaimer | [AEF-1 4.7](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf); [§22757.12(f)](https://california.public.law/codes/business_and_professions_code_section_22757.12) (mirror) | digest of the unredacted document in `evidence` | Partial | Binds the text, not the justification |
| Disclosure delay cap (30 business days) | [CoP M3.5](https://code-of-practice.ai/?section=safety-security) (mirror) | `due` + `timely` | Good | — |
| Confidentiality / Art. 78 channel | [AI Act Art. 55(3)](https://artificialintelligenceact.eu/article/55/) (mirror) | digest-only postreg | Partial | Timing public, content private |
| Errors vs fraud | [Frontier AI Auditing](https://arxiv.org/abs/2601.11699) | record-level tampering is caught; content fraud is not | Partial | — |
| Expectations gap | [Frontier AI Auditing](https://arxiv.org/abs/2601.11699) | verify code "not a certificate"; trust tiers TT/TD/U | Partial | A risk asexec itself can create |
| Embedded evaluation | [Anthropic, Oct 2026](https://www.anthropic.com/news/an-update-on-independent-evaluators) | — | None | — |
| Self-reported evaluation | [Scher & Thiergart](https://arxiv.org/abs/2506.15867) | developer prereg/postreg | Partial | asexec adds timing and integrity, not credibility of content |
| Enumeration duty (state what changed) | [Silent Revision](https://arxiv.org/abs/2609.08789) (abstract, preprint) | chained postregs of framework versions | Partial | asexec does not diff |

## 3. asexec-only terms a policy reader will meet

| asexec term | Meaning | Nearest policy idea |
|---|---|---|
| prereg / postreg | Signed commitment before the run / signed record after it, linked by `fulfills` | Registration / results posting |
| ref | `sha-256` of the body bytes exactly as stored | Registration number |
| counted / rejected postreg | Counts toward a commitment only if it has the same key, a valid signature and a valid prereg | Accepted vs rejected filing |
| commitment state | fulfilled / no-due / open / elapsed-no-postreg / invalid-due; says only whether something was reported | Compliance status on a tracker |
| TrustedTested / TrustedDeclared / Untrusted | Read by a test / signed but untested / unsigned diagnostics | Verified vs declared vs unverified |
| verify code | `asexec-verify/1` followed by sorted `name=PASS/FAIL` tokens | None; deliberately not a score |
| floor / ceiling | drand "not before" / Roughtime "not after" | Freshness / time-stamp |
| claim record | P3: `plan` + `items` + per-item postregs with `item_id`, `status`, `evidence` | Protocol plus outcome list |
