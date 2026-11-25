# Technical and cryptographic mechanisms for verifying AI claims, evaluations and provenance (plus transparency-log and timestamping infrastructure)

Research date: 2026-11-24.

**How to read "read depth":** All reading went through an automated fetch-and-summarise tool. No PDF was read directly; two PDFs were partly extracted (Brundage 2020 via the ar5iv HTML; Kumar et al. 2018 abstract and intro via raw stream extraction).
- **FULL:** the whole web page was processed.
- **EXCERPTS:** part of a long page or document.
- **ABSTRACT:** the arXiv or datatracker abstract page.
- **SNIPPET:** search-engine excerpts only. The page was not opened, so treat the claim as weaker.

---

## 1. Sources

| # | Citation | Primary URL | Read depth | Summary | Relevance to the library | Superseded? |
|---|---|---|---|---|---|---|
| S1 | Brundage, M., Avin, S., Wang, J., Belfield, H., Krueger, G., Hadfield, G., Khlaaf, H., Yang, J., Toner, H., Fong, R. + 49 others (59 authors). "Toward Trustworthy AI Development: Mechanisms for Supporting Verifiable Claims." arXiv:2004.07213 (cs.CY), v1 15 Apr 2020, v2 20 Apr 2020 | https://arxiv.org/abs/2004.07213 (HTML: https://ar5iv.labs.arxiv.org/html/2004.07213) | EXCERPTS (first ~100k of 359k chars) | 10 mechanisms in three groups: institutional (4), software (3), hardware (3). Calls for audit trails, third-party auditing, secure hardware and compute measurement | High: the canonical framing of "verifiable claims"; no pre-registration mechanism in the part read | Not superseded; partly updated by S2 |
| S2 | Brundage, M., Dreksler, N., Homewood, A., McGregor, S., et al. "Frontier AI Auditing: Toward Rigorous Third-Party Assessment of Safety and Security Practices at Leading AI Companies." arXiv:2601.11699, Jan 2026 (v4 7 Feb 2026) | https://arxiv.org/abs/2601.11699 | SNIPPET | Defines frontier AI auditing; proposes AI Assurance Levels AAL-1 to AAL-4; prerequisites include oversight of auditors and liability rules | High: the 2026 follow-up by the S1 lead author; positions third-party assessors as the users of claims | Current |
| S3 | Fortune. "Former OpenAI policy chief creates nonprofit institute…" 15 Jan 2026 | https://fortune.com/2026/01/15/former-openai-policy-chief-creates-nonprofit-institute-calls-for-independent-safety-audits-of-frontier-ai-models/ | SNIPPET | Reports the launch of AVERI (AI Verification and Evaluation Research Institute) | Low–Med: context on who audits | Current (secondary source) |
| S4 | Reuel, A., Bucknall, B., Casper, S., + 30 others. "Open Problems in Technical AI Governance." arXiv:2407.14981; TMLR 2025 | https://arxiv.org/abs/2407.14981 | ABSTRACT | Taxonomy and catalogue of open technical-governance problems | Med: 2024–25 follow-up to S1; verification sections not read | Current |
| S5 | Jia, H., Yaghini, M., Choquette-Choo, C. A., Dullerud, N., Thudi, A., Chandrasekaran, V., Papernot, N. "Proof-of-Learning: Definitions and Practice." IEEE S&P 2021. arXiv:2103.05633 | https://arxiv.org/abs/2103.05633 | ABSTRACT | PoL: logged SGD checkpoints show a party "expended the compute" to obtain the weights | Med: shows the limits of after-the-fact training proofs | Robustness claim undercut by S7 |
| S6 | "'Adversarial Examples' for Proof-of-Learning." arXiv:2108.09454 (authors and venue not verified in session) | https://arxiv.org/pdf/2108.09454 | SNIPPET | Reports valid PoL proofs forged at much lower cost than honest proving | Med | Followed by S7 |
| S7 | Fang, C., Jia, H., Thudi, A., Yaghini, M., Choquette-Choo, C. A., Dullerud, N., Chandrasekaran, V., Papernot, N. "Proof-of-Learning is Currently More Broken Than You Think." IEEE EuroS&P 2023. arXiv:2208.03567 | https://arxiv.org/abs/2208.03567 | ABSTRACT | Reproducible, cheap PoL spoofing; argues provably robust PoL needs open advances in deep-learning optimisation theory | High: evidence that after-the-fact proofs of training are unsolved | Current |
| S8 | Choi, D., Shavit, Y., Duvenaud, D. "Tools for Verifying Neural Models' Training Data." NeurIPS 2023. arXiv:2307.00682 (**not** 2307.00143, which is an unrelated DRAM-fingerprinting paper) | https://arxiv.org/abs/2307.00682 | SNIPPET (abstract via search) | "Proof-of-Training-Data"; the trainer **pre-commits to a random seed**; uses memorisation signals; catches all known PoL attacks | **High:** a precedent for commit-before-run in ML verification | Current |
| S9 | Srivastava, M., Arora, S., Boneh, D. "Optimistic Verifiable Training by Controlling Hardware Nondeterminism." NeurIPS 2024. arXiv:2403.09603 | https://arxiv.org/abs/2403.09603 | SNIPPET | An auditor re-trains and binary-searches checkpoints for divergence; logged rounding decisions give exact cross-GPU replication (ResNet-50, GPT-2 fine-tune) | Med: an auditor-replication model of verification | Current |
| S10 | Abbaszadeh, K., Pappas, C., Katz, J., Papadopoulos, D. "Zero-Knowledge Proofs of Training for Deep Neural Networks" (Kaizen). IACR ePrint 2024/162; CCS 2024 | https://eprint.iacr.org/2024/162 | SNIPPET | ZK proof of training at VGG-11 (10M parameters) scale; 1.63 MB proof, ~130 ms verification (reported) | Low–Med: shows ZK training proofs are far from frontier scale | Current |
| S11 | South, T., Camuto, A., Jain, S., Nguyen, S., Mahari, R., Paquin, C., Morton, J., Pentland, A. "Verifiable evaluations of machine learning models using zkSNARKs." arXiv:2402.02675 (v2 22 May 2024) | https://arxiv.org/abs/2402.02675 | ABSTRACT | zk proofs that a model with fixed private weights achieves stated metrics over public inputs; packaged as "evaluation attestations" | **High:** the P2 integrity mechanism; does not address which runs are disclosed | Current |
| S12 | Sun, H., Li, J., Zhang, H. "zkLLM: Zero Knowledge Proofs for Large Language Models." ACM CCS 2024. arXiv:2404.16109 | https://arxiv.org/abs/2404.16109 | SNIPPET | ZK proof of full inference for a 13B model in <15 min; proof <200 kB; verification 1–3 s (reported) | Med: P1/P2 zk inference is now feasible at mid-size LLM scale | Current |
| S13 | Schnabl, C., Hugenroth, D., Marino, B., Beresford, A. R. "Attestable Audits: Verifiable AI Safety Benchmarks Using Trusted Execution Environments." arXiv:2506.23706 (30 Jun 2025) | https://arxiv.org/abs/2506.23706 ; https://icml.cc/virtual/2025/48334 | ABSTRACT | Runs benchmarks inside TEEs under mutual distrust between provider and auditor; Llama-3.1 prototype | **High:** a P2 integrity mechanism. Venue discrepancy: arXiv comments say "ICML 2024 Workshop TAIG", but the ICML page is 2025 | Current |
| S14 | Imamura, T. "Attestable Audit: Property-Based Attestation for Proprietary Workloads without Artifact Disclosure." arXiv:2610.04480 (3 Oct 2026; HASP 2026) | https://arxiv.org/abs/2610.04480 | ABSTRACT | Chains an attestable-build certificate with an attestable-audit certificate in TEEs (SGX/Gramine) | Low–Med: the newest TEE attestation-composition work | Current |
| S15 | Jin, X., Duan, M., Lin, Q., Chan, A., Chen, Z., Du, J., Ren, X. "Proof-of-Guardrail in AI Agents and What (Not) to Trust from It." arXiv:2603.05786 (v2 26 Jun 2026) | https://arxiv.org/abs/2603.05786 | ABSTRACT | A TEE attestation that a named guardrail ran before a response; warns that a valid proof says nothing about the guardrail's effectiveness | **High:** a P1 attestation, with an explicit warning about deception | Current |
| S16 | Shumailov, I., et al. (Google DeepMind / Google Research). "Trusted Machine Learning Models Unlock Private Inference for Problems Currently Infeasible with Cryptography." arXiv:2501.08970 (Jan 2025) | https://arxiv.org/abs/2501.08970 | SNIPPET | Proposes Trusted Capable Model Environments (TCMEs): a capable model as a trusted third party under I/O constraints, in practice implemented on TEEs | Low–Med: a secure-access paradigm; trust shifts onto the model | Current |
| S17 | Casper, S., Ezell, C., Siegmann, C., + 18 others. "Black-Box Access is Insufficient for Rigorous AI Audits." FAccT 2024. arXiv:2401.14446 | https://arxiv.org/abs/2401.14446 | ABSTRACT | Argues for white-box and "outside-the-box" access, with technical, physical and legal safeguards | Med: the access question | Current |
| S18 | Beers, K., Toner, H. "Enabling External Scrutiny of AI Systems with Privacy-Enhancing Technologies." arXiv:2502.05219 (Feb 2025) | https://arxiv.org/abs/2502.05219 | ABSTRACT | OpenMined PET infrastructure; case studies with the Christchurch Call and UK AISI | Med | Current |
| S19 | OpenMined. "Secure Enclaves for AI Evaluation" (blog; no date stated, figures dated Nov 2024) | https://openmined.org/blog/secure-enclaves-for-ai-evaluation/ | FULL | UK AISI + Anthropic pilot: Azure AMD SEV-SNP + NVIDIA H100 confidential computing; PySyft; GPT-2 and a 5-row dataset as proxies | **High:** the most concrete public record of enclave-based third-party eval and its trust assumptions | Current |
| S20 | Isaac, W., Messing, S., Lum, K. (Google DeepMind). "Piloting the world's first double-blind AI evaluations." 27 Aug 2026 | https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/ | FULL | Gemini Flash Lite evaluated in Google Cloud Confidential Space; the evaluator cannot see weights and the developer cannot see prompts; participants include Singapore AISI, OpenMined, AVERI, MLCommons | **High:** confidential-compute evals reaching frontier-lab practice in 2026 | Current |
| S21 | NIST. "CAISI signs CRADA with OpenMined to enable secure AI evaluations." Mar 2026 | https://www.nist.gov/news-events/news/2026/03/announcement-caisi-signs-crada-openmined-enable-secure-ai-evaluations | SNIPPET | CAISI–OpenMined research agreement on privacy-preserving evaluations | Low–Med | Current |
| S22 | Maruseac, M. (Google OSS Security). "Taming the Wild West of ML: Practical Model Signing with Sigstore." Sigstore blog, 4 Apr 2025 | https://blog.sigstore.dev/model-transparency-v1.0 | FULL | `model-signing` v1.0 (OpenSSF, Google, NVIDIA, HiddenLayer); Sigstore keyless by default, plus PKI and keys; verification after certificate expiry via log inclusion proof | **High:** signed-artifact integrity is solved for model files | Current |
| S23 | sigstore/model-transparency README (GitHub) | https://github.com/sigstore/model-transparency | EXCERPTS | Signs a manifest of file/shard digests as an in-toto statement in a DSSE envelope inside a Sigstore bundle; optional RFC 3161 TSA; PKCS#11 | **High:** a format the library could reuse | Current |
| S24 | NVIDIA. "Bringing Verifiable Trust to AI Models: Model Signing in NGC." 28 Jul 2025 | https://developer.nvidia.com/blog/bringing-verifiable-trust-to-ai-models-model-signing-in-ngc | FULL | All NVIDIA-published NGC models signed with OMS since Mar 2025; guarantees only origin and integrity | Med: adoption evidence | Current |
| S25 | secure-systems-lab/dsse README (GitHub) | https://github.com/secure-systems-lab/dsse | EXCERPTS | DSSE: authenticates message and type, avoids canonicalisation; key management out of scope; used by in-toto, Sigstore, TUF | **High:** a candidate envelope for signed commitments | Current |
| S26 | in-toto Attestation Framework (GitHub) | https://github.com/in-toto/attestation | SNIPPET | Statement + predicate format; vetted predicates include SLSA Provenance and Test Result | Med–High: a possible predicate type for prereg and postreg | Current |
| S27 | SLSA specification (slsa.dev) | https://slsa.dev/spec/ | EXCERPTS | Current version 1.2; Build and Source tracks; no ML-specific notes on the page read | Med | v1.0/1.1 superseded by 1.2 |
| S28 | "Building an Open AIBOM Standard in the Wild." arXiv:2510.07070 (authors not verified) | https://arxiv.org/abs/2510.07070 | SNIPPET | AIBOM as an SPDX 3.0 extension; CycloneDX is a credible alternative | Low–Med | Current |
| S29 | C2PA. "C2PA Technical Specification 2.2" (May 2025) | https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification | EXCERPTS | Signed manifests bind assertions to assets; X.509 C2PA Trust List; RFC 3161 timestamps; hard vs soft bindings; no "value judgments" on truth | Med: content provenance, not runs | Superseded by v2.3 (dated 2026-01-05, SNIPPET: https://spec.c2pa.org/specifications/specifications/2.3/specs/_attachments/C2PA_Specification.pdf) |
| S30 | C2PA Implementation Guidance 2.2 | https://c2pa.org/specifications/specifications/2.2/guidance/Guidance.html | SNIPPET | Every manifest must have a hard binding; soft bindings are vulnerable to collision attacks | Low–Med | See S29 |
| S31 | Google. "SynthID Detector — a new portal to help identify AI-generated content." 20 May 2025 | https://blog.google/technology/ai/google-synthid-ai-content-detector/ | FULL | Over 10 billion pieces of content watermarked; the portal covers only content from Google tools | Low–Med: P1 output marking with a cooperating provider | Figures later updated (unverified, see Gaps) |
| S32 | Nature 2024 SynthID-Text paper ("Scalable watermarking for identifying large language model outputs"; title, authors and pages **not verified** in session) | https://www.nature.com/articles/s41586-024-08025-4 | NOT READ (redirected to login) | — | Low | — |
| S33 | "Robustness Assessment and Enhancement of Text Watermarking for Google's SynthID." arXiv:2508.20228 (Han et al. per snippet) | https://arxiv.org/abs/2508.20228 | SNIPPET | Paraphrase and back-translation degrade SynthID-Text detection | Low | Current |
| S34 | Chueayen, A. (Aqta Technologies). "Enforcement Attestation Receipts for AI Inference Decisions." draft-chueayen-attestation-receipts-03, individual Internet-Draft, Informational, 20 Sep 2026 | https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html | FULL | Ed25519-signed, JCS-canonicalised receipt per LLM inference decision, with optional hash chaining. **Explicitly does not prove** creation time, the model that ran, or completeness (no detection of omitted decisions); key lifecycle out of scope | **Very high:** a near-identical P1 primitive (Ed25519 + hash chain) that names omission as out of scope | Active draft (-01 to -03 in Jul–Sep 2026) |
| S35 | Guan, Y. "AEX: Non-Intrusive Multi-Hop Attestation and Provenance for LLM APIs." arXiv:2603.14283 (15 Mar 2026) | https://arxiv.org/abs/2603.14283 | ABSTRACT | A signed attestation object binding a request projection to a complete or streamed response, plus intermediary receipts; TypeScript prototype | **High:** a P1 signed-inference receipt | Current |
| S36 | Laurie, B., Messeri, E., Stradling, R. RFC 9162 "Certificate Transparency Version 2.0." IETF, Experimental, Dec 2021 | https://datatracker.ietf.org/doc/rfc9162/ | EXCERPTS (~100k of 135k chars) | CT 2.0; obsoletes RFC 6962; monitors and auditors; names inconsistent views as the log trust problem; multiple SCTs reduce collusion | **High:** the canonical transparency-log design | Current (Experimental) |
| S37 | RFC 6962 "Certificate Transparency" (2013) | https://datatracker.ietf.org/doc/rfc6962/ | NOT FETCHED | The original CT RFC | Med | Obsoleted by RFC 9162 (per S36) |
| S38 | Google Chrome. "Chrome Certificate Transparency Policy" | https://googlechrome.github.io/CertificateTransparency/ct_policy.html | FULL | 2 SCTs (≤180-day certificates) or 3 SCTs; operator diversity; non-compliant certificates fail validation; enforcement lapses after 70 days without a fresh log list | **High:** the "teeth" (relying-party enforcement) | Current (no version date on page) |
| S39 | Chromium net/docs "Certificate Transparency" | https://chromium.googlesource.com/chromium/src/+/3876bf6f5d1152a40333fbd3d2153c92b43bb03b/net/docs/certificate-transparency.md | SNIPPET | CT required for new certificates issued after 30 Apr 2018 | Med | Historical |
| S40 | Sleevi, R. "Sustaining Digital Certificate Security." Google Security Blog, 28 Oct 2015 (and the 18 Sep 2015 post "Improved Digital Certificate Security") | https://security.googleblog.com/2015/10/sustaining-digital-certificate-security.html ; https://security.googleblog.com/2015/09/improved-digital-certificate-security.html | SNIPPET (Sep post fetched but body empty) | An unauthorised Thawte EV **pre-certificate** for google.com (14 Sep 2015); Symantec disclosed 23 unauthorised test certificates; Symantec required to CT-log all certificates from 1 Jun 2016 | **High:** CT as a detection mechanism and a remedy | Historical |
| S41 | TechTarget/SearchSecurity. "Certificate Transparency snags Symantec CA for improper certs." Jan 2017 | https://www.techtarget.com/searchsecurity/news/450411573/Certificate-Transparency-snags-Symantec-CA-for-improper-certs | SNIPPET (secondary) | Andrew Ayer found 108 misissued Symantec/CrossCert certificates by scanning CT logs; Symantec confirmed 127 in scope | High (secondary): CT found real misissuance | Historical |
| S42 | Google Security Blog. "Chrome's Plan to Distrust Symantec Certificates." 11 Sep 2017; Chromium "Symantec Legacy PKI" page | https://security.googleblog.com/2017/09/chromes-plan-to-distrust-symantec.html ; https://chromium.org/Home/chromium-security/symantec-legacy-pki | SNIPPET | Phased distrust from Chrome 65/66 to Chrome 70 (all legacy certificates) | High: the sanction that gave CT findings consequence | Historical |
| S43 | Stark, E., Sleevi, R., et al. "Does Certificate Transparency Break the Web? Measuring Adoption and Error Rate." IEEE S&P 2019 | https://research.google/pubs/does-certificate-transparency-break-the-web-measuring-adoption-and-error-rate/ | SNIPPET (+ secondary https://portswigger.net/daily-swig/certificate-transparency-a-case-study-for-system-wide-change) | Wide adoption with minimal breakage; >60% of HTTPS traffic CT-supporting (secondary report) | Med: a deployment case study | Historical |
| S44 | Scheitle, Q., Gasser, O., Nolte, T., Amann, J., Brent, L., Carle, G., Holz, R., Schmidt, T. C., Wählisch, M. "The Rise of Certificate Transparency and Its Implications on the Internet Ecosystem." IMC 2018. arXiv:1809.08325 | https://arxiv.org/abs/1809.08325 | ABSTRACT | Exponential CT growth; ~33% of connections CT-supporting; a honeypot shows attackers mine CT logs within minutes | Med: transparency leaks metadata | Historical |
| S45 | "Tracking Certificate Misissuance in the Wild" (Jupiter/ZLint). IEEE S&P 2018 (lead author believed to be D. Kumar; **author list not verified** in session) | https://faculty.cc.gatech.edu/~mbailey/publications/oakland18_zlint.pdf | EXCERPTS (abstract + intro) | Misissuance fell from 8.4% (2013) to 0.02% (2017), but 140k trusted certificates are still misissued; problems were often "found by chance" on the Mozilla forum | **High:** quantitative CA-behaviour evidence (correlational) | Historical |
| S46 | Dahlberg, R., Pulls, T., Vestin, J., Høiland-Jørgensen, T., Kassler, A. "Aggregation-Based Certificate Transparency Gossip." arXiv:1806.08817 (v4 Apr 2019) | https://arxiv.org/abs/1806.08817 | ABSTRACT | Says no gossip mechanism is widely deployed; proposes on-path aggregation | High: split-view defence was a real gap | Gossip approach largely displaced by witnessing (see S48) |
| S47 | Chrome SCT auditing (ct-policy list posts, 2021–22); "SoK: SCT Auditing in Certificate Transparency" arXiv:2203.01661 | https://groups.google.com/a/chromium.org/g/ct-policy/c/ItjScsxTjR0 ; https://arxiv.org/abs/2203.01661 | SNIPPET | Enhanced Safe Browsing users share SCTs (from Chrome 90); k-anonymous lookups for default Safe Browsing users | Med | Current |
| S48 | C2SP tlog-cosignature / tlog-witness specs; transparency.dev witness list | https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md ; https://transparency.dev/witnesses | SNIPPET | Witnesses cosign checkpoints after checking consistency; clients require a quorum to prevent split views | **High:** the off-the-shelf anti-equivocation layer for a no-service design | Current (v0.1.0 per list) |
| S49 | Blauzvern, H. "Rekor v2 GA." Sigstore blog, 10 Oct 2025 | https://blog.sigstore.dev/rekor-v2-ga/ | FULL | Tile-backed log; only `hashedrekord` and `dsse` entries; no search index; timestamps from a separate TSA; yearly shards; witnessing "will be implemented soon" | **High** | Supersedes Rekor v1 |
| S50 | Sigstore docs. "Security model" | https://docs.sigstore.dev/about/security/ | FULL | OIDC → Fulcio short-lived certificates; all certificates logged; users must monitor their own identity; misbehaviour goes undetected without third-party monitors | **High:** the key-compromise and repudiation model | Current |
| S51 | "Sigstore: Software Signing for Everybody." ACM CCS 2022 (byline believed to be Newman, Meyers, Torres-Arias; **not fully verified**) | https://blog.sigstore.dev/sigstore-software-signing-for-everybody-has-been-published-in-the-proceedings-of-the-acm-bb7e7d679a73/ | SNIPPET | The keyless/ephemeral signing design paper | Med | Current |
| S52 | Birkholz, H., Delignat-Lavaud, A., Fournet, C., Deshpande, Y., Lasker, S. RFC 9943 "An Architecture for Trustworthy and Transparent Digital Supply Chains" (SCITT). Proposed Standard, Jun 2026 | https://www.rfc-editor.org/rfc/rfc9943 | SNIPPET | COSE_Sign1 signed statements registered with a Transparency Service, which returns **receipts** (inclusion proofs) | **High:** the newest standard for "signed statement + log receipt"; a direct design analogue | Current (supersedes the SCITT drafts) |
| S53 | Melara, M. S., Blankstein, A., Bonneau, J., Felten, E. W., Freedman, M. J. "CONIKS: Bringing Key Transparency to End Users." USENIX Security 2015 | https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara | SNIPPET | Users monitor their own key bindings (<20 kB/day); providers cross-audit for non-equivocation | Med–High: key-binding history against repudiation | Foundational; deployed descendants below |
| S54 | WhatsApp/Meta. "WhatsApp Key Transparency" (engineering blog, Apr 2023) and whitepaper (22 Aug 2023) | https://engineering.fb.com/2023/04/13/security/whatsapp-key-transparency/ ; https://www.whatsapp.com/security/WhatsApp-Key-Transparency-Whitepaper.pdf | SNIPPET | Open-source Auditable Key Directory (AKD) | Med | Current |
| S55 | Cloudflare. "Cloudflare helps verify the security of end-to-end encrypted messages by auditing key transparency for WhatsApp." 24 Sep 2024 | https://blog.cloudflare.com/key-transparency | SNIPPET | A third-party auditor (Plexi) of WhatsApp AKD epochs | Med: an independent auditor model | Current |
| S56 | Apple Security Research. "Advancing iMessage security: iMessage Contact Key Verification" (late 2023) | https://security.apple.com/blog/imessage-contact-key-verification/ | SNIPPET | CT-like log-backed map; on-device verification; 48-hour maximum merge delay | Med | Current |
| S57 | Adams, C., Cain, P., Pinkas, D., Zuccherato, R. RFC 3161 "Internet X.509 PKI Time-Stamp Protocol (TSP)." Proposed Standard, Aug 2001; updated by RFC 5816 | https://datatracker.ietf.org/doc/rfc3161/ | EXCERPTS | The TSA signs a hash plus time ("proof-of-existence"); a trusted third party; TSA key compromise voids tokens | **High:** the "existed by T" anchor | Current |
| S58 | drand project. "About drand" | https://docs.drand.love/about/ | FULL | Threshold-BLS distributed beacon; unpredictable, bias-resistant, publicly verifiable; League of Entropy mainnet since 2019 | **High:** "not before T" anchor and anti-grinding | Current |
| S59 | drand blog. "quicknet is live" (16 Oct 2023); drand docs "Timelock Encryption" | https://drand.love/blog/2023/10/16/quicknet-is-live ; https://docs.drand.love/docs/timelock-encryption/ | SNIPPET | quicknet: unchained, 3-second period, RFC 9380 BLS; tlock (by Gailly, Melissaris, Romailler) relies on unchained rounds; not post-quantum | Med–High | fastnet deprecated in favour of quicknet |
| S60 | Ladd, W., Dansarie, M. draft-ietf-ntp-roughtime-19, Mar 2026 | https://datatracker.ietf.org/doc/draft-ietf-ntp-roughtime/ ; https://www.ietf.org/archive/id/draft-ietf-ntp-roughtime-19.html | SNIPPET | Signed time; malfeasance proofs by chaining requests across servers; server-list ecosystem and impeachment out of scope | Med–High | Still a draft (aimed at Experimental) |
| S61 | NIST. Interoperable Randomness Beacons; NISTIR 8213 (draft) "A Reference for Randomness Beacons: Format and Protocol Version 2" | https://csrc.nist.gov/projects/interoperable-randomness-beacons ; https://csrc.nist.gov/pubs/ir/8213/ipd | SNIPPET | 512-bit pulses, signed and hash-chained; a precommitment field for the next pulse's local value | Med: a beacon with built-in commit-reveal | Still draft per NIST page |

---

## 2. Key findings

### 2.0 Compact comparison: mechanism → proves → trust assumption → maturity → blind spot

"Against" marks whether the mechanism defends against **F** (fabricated or altered results) or **O** (omission or selective disclosure).

| Mechanism | What it proves | Trust assumption | Maturity / adoption 2024–26 | Blind spot | Against |
|---|---|---|---|---|---|
| Plain signatures + DSSE envelope | The key holder signed these exact bytes and type ([DSSE](https://github.com/secure-systems-lab/dsse)) | Key holder controls the key; key distribution is out of scope | Mature; used by in-toto, Sigstore, TUF | Says nothing about time, truth or completeness | F |
| OpenSSF Model Signing (OMS) v1.0 | Model files are unchanged since signing, by an identity or key ([Sigstore blog](https://blog.sigstore.dev/model-transparency-v1.0); [README](https://github.com/sigstore/model-transparency)) | OIDC provider + Fulcio + Rekor, or PKI or self-managed keys | v1.0 Apr 2025; NVIDIA NGC signs all its own models since Mar 2025 ([NVIDIA](https://developer.nvidia.com/blog/bringing-verifiable-trust-to-ai-models-model-signing-in-ngc)) | No claim about behaviour, safety, training or evals ([NVIDIA](https://developer.nvidia.com/blog/bringing-verifiable-trust-to-ai-models-model-signing-in-ngc)) | F |
| Sigstore keyless (Fulcio + Rekor) | An OIDC identity signed X at a logged time | OIDC IdP, Fulcio CA, Rekor operator, and someone monitoring ([Sigstore security](https://docs.sigstore.dev/about/security/)) | Production; Rekor v2 GA Oct 2025 ([Rekor v2](https://blog.sigstore.dev/rekor-v2-ga/)) | An IdP compromise is caught only if the identity owner monitors the log | F (plus partial O for "what did my identity sign") |
| in-toto / SLSA provenance | Signed claims about how an artifact was produced ([in-toto](https://github.com/in-toto/attestation); [SLSA](https://slsa.dev/spec/)) | The build platform and attestor are honest | SLSA 1.2 current; in-toto predicates vetted | Covers declared steps only; ML-specific use not documented on pages read | F |
| AI-BOM (SPDX 3.0 AI / CycloneDX ML-BOM) | A structured declaration of model and data components ([AIBOM paper](https://arxiv.org/abs/2510.07070)) | The declarer is honest | Formats exist (SPDX 3.0, CycloneDX 1.5+); fields largely free text (SNIPPET) | A declaration, not evidence | Neither (unless signed: F) |
| C2PA Content Credentials | Assertions are bound to an asset by a credentialed signer ([C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification)) | X.509 C2PA Trust List; claim generator | Spec 2.2 (May 2025) → 2.3 (Jan 2026) | Makes "no value judgments" about truth; manifests can be stripped; soft bindings are collision-prone ([guidance](https://c2pa.org/specifications/specifications/2.2/guidance/Guidance.html)) | F (provenance chain) |
| Watermarking (SynthID) | Content likely came from a cooperating provider's model ([Google](https://blog.google/technology/ai/google-synthid-ai-content-detector/)) | The provider embeds and detects; detector access | >10B items watermarked (May 2025) | Paraphrase and editing degrade it ([2508.20228](https://arxiv.org/abs/2508.20228)); a negative is not evidence | Attribution only |
| P1 inference receipts (IETF draft, AEX) | The issuer key attested that a request hash maps to an output or decision ([IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html); [AEX](https://arxiv.org/abs/2603.14283)) | Issuer key pinned out of band; issuer honest | Individual drafts and prototypes (2026); no confirmed provider deployment found | Not the time, not which model ran, not omissions | F only |
| TEE-attested eval or inference (Attestable Audits; OpenMined/AISI; DeepMind double-blind; Proof-of-Guardrail) | Approved code ran on approved inputs in a measured enclave ([S13](https://arxiv.org/abs/2506.23706); [S19](https://openmined.org/blog/secure-enclaves-for-ai-evaluation/); [S20](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/); [S15](https://arxiv.org/abs/2603.05786)) | CPU/GPU vendor root of trust; attestation-service provider; side channels | Pilots: 2024 (AISI/Anthropic, proxies), 2026 (Gemini Flash Lite, double-blind) | Doesn't prove the guardrail or eval is meaningful; doesn't prove all runs were reported | F (+ contamination) |
| zkSNARK evals or inference (South et al.; zkLLM) | A model with committed private weights yields metric M on public inputs ([S11](https://arxiv.org/abs/2402.02675)); 13B inference proofs ([S12](https://arxiv.org/abs/2404.16109)) | Soundness of the proof system; commitment to weights | Research prototypes; 13B in <15 min per proof (reported) | Dataset choice and run selection out of scope; frontier-scale cost | F |
| PoL / PoTD / optimistic verifiable training / ZK-PoT | Compute expended (PoL), data used (PoTD), or exact replication (optimistic) ([S5](https://arxiv.org/abs/2103.05633); [S8](https://arxiv.org/abs/2307.00682); [S9](https://arxiv.org/abs/2403.09603); [S10](https://eprint.iacr.org/2024/162)) | PoL: no provable robustness ([S7](https://arxiv.org/abs/2208.03567)); optimistic: an auditor able to re-train | Research only; ZK-PoT at ~10M parameters | Frontier scale; PoL spoofable | F |
| Certificate Transparency | Every accepted certificate is publicly logged ([RFC 9162](https://datatracker.ietf.org/doc/rfc9162/)) | Logs (mitigated by multiple operators); monitors watch; **browser enforces** ([Chrome policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html)) | Mandatory in Chrome for new certificates since Apr 2018 | Split views without gossip or witnesses ([S46](https://arxiv.org/abs/1806.08817)) | **O** (for the class the relying party gates) |
| Transparency services (Rekor, SCITT RFC 9943) | A statement was registered; a receipt (inclusion proof) exists ([Rekor v2](https://blog.sigstore.dev/rekor-v2-ga/); [RFC 9943](https://www.rfc-editor.org/rfc/rfc9943)) | Log operator, unless witnessed | Rekor production; SCITT RFC June 2026 | Only what was submitted; no policy forcing submission | O (registered set only) |
| Witness cosigning (C2SP) | A quorum saw the same consistent checkpoint ([C2SP](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md)) | A threshold of honest witnesses | Spec v0.1.0; public witnesses running | Liveness depends on witnesses | Anti-equivocation |
| Key transparency (CONIKS, WhatsApp AKD, Apple CKV) | Key bindings over time are consistent and globally visible ([S53](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara); [S54](https://engineering.fb.com/2023/04/13/security/whatsapp-key-transparency/); [S56](https://security.apple.com/blog/imessage-contact-key-verification/)) | Users or auditors check; directory audits | Deployed at WhatsApp (2023) and iMessage (2023); third-party auditor (Cloudflare 2024) | Can't tell a genuine theft from a false claim of theft | Repudiation / key substitution |
| RFC 3161 TSA | A hash existed before time T ([RFC 3161](https://datatracker.ietf.org/doc/rfc3161/)) | A single trusted TSA and its key | Mature (2001); used by C2PA, OMS, Rekor v2 | Single point of trust; no content or requester identity | Back-dating (F) |
| Roughtime | Signed time, with malfeasance proofs across servers ([draft-19](https://www.ietf.org/archive/id/draft-ietf-ntp-roughtime-19.html)) | Not all chained servers collude | IETF draft-19 (Mar 2026), not an RFC | Server-list governance out of scope | Back-dating |
| drand / NIST beacon | A value could not be known before round R ([drand](https://docs.drand.love/about/); [NIST](https://csrc.nist.gov/projects/interoperable-randomness-beacons)) | Threshold of League of Entropy nodes; NIST as operator | drand mainnet since 2019; quicknet 3 s since Oct 2023 | Proves "not before", not "not after" | **Grinding / re-run-until-lucky** |
| Commit–reveal / seed pre-commitment | A choice was fixed before outcomes were seen ([S8](https://arxiv.org/abs/2307.00682); NIST precommitment field [S61](https://csrc.nist.gov/pubs/ir/8213/ipd)) | Commitment published with a not-after timestamp | Used inside PoTD and beacons; no general AI-claims registry found | Uncommitted alternatives stay invisible unless relying parties demand commitments | **O** (plus anti-grinding) |

### 2.1 Brundage et al. 2020 and follow-ups

**Takeaway:** The arXiv ID 2004.07213 is confirmed. The 10 mechanisms are institutional, software and hardware. None in the part read is a pre-registration or disclosure-commitment primitive; the 2026 follow-up moves to assurance levels for third-party auditing.

**Cited findings**
- arXiv:2004.07213 has 59 authors, v1 15 Apr 2020, v2 20 Apr 2020. It says it "analyzes ten mechanisms" across institutions, software and hardware ([arXiv](https://arxiv.org/abs/2004.07213)).
- **Institutional:** third-party auditing, red-team exercises, bias and safety bounties, sharing of AI incidents ([ar5iv](https://ar5iv.labs.arxiv.org/html/2004.07213)).
- **Software:** audit trails (standards bodies should define audit-trail requirements for safety-critical systems), interpretability, privacy-preserving ML ([ar5iv](https://ar5iv.labs.arxiv.org/html/2004.07213)).
- **Hardware:** secure hardware for ML (accelerator security features or enclave best practice), high-precision compute measurement (measure one project's compute in great detail), compute support for academia (so academics can verify industry claims) ([ar5iv](https://ar5iv.labs.arxiv.org/html/2004.07213)).
- In the ~28% of the text read, pre-registration is not mentioned. The report does discuss ex-ante commitments, for example legally binding intra-organisational commitments and the Windfall Clause ([ar5iv](https://ar5iv.labs.arxiv.org/html/2004.07213)).
- 2026 follow-up: Brundage et al. define frontier AI auditing as independent checking of developers' safety and security claims using secure access to non-public information. They propose AAL-1 to AAL-4, with AAL-1 as a baseline and AAL-2 as a near-term goal for leading developers ([arXiv 2601.11699](https://arxiv.org/abs/2601.11699), SNIPPET).
- AVERI launched in Jan 2026 ([Fortune](https://fortune.com/2026/01/15/former-openai-policy-chief-creates-nonprofit-institute-calls-for-independent-safety-audits-of-frontier-ai-models/), SNIPPET). AVERI took part in the Aug 2026 double-blind eval pilot ([DeepMind](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/)).
- "Open Problems in Technical AI Governance" (33 authors, TMLR 2025) is a 2024–25 taxonomy successor; its verification sections were not read ([arXiv](https://arxiv.org/abs/2407.14981)).

**Inferences**
- S1's "audit trails" is the closest ancestor of hash-chained receipts. Its "third-party auditing" is the ancestor of the assessor user. Neither specifies when the claim-maker must commit relative to running the test.
- S2 shifts the frame to third-party assessors with privileged access, which matches the library's move toward assessor users. AAL-style levels could map to promise levels, but this was not verified in the full text.

**Gaps**
- I did not read S1's later sections (~72%) or S2's full text. Whether S2 addresses commitments, timing or non-disclosure is unknown.

### 2.2 Proof-of-learning and verifiable training

**Takeaway:** After-the-fact proofs of training are not robust (PoL spoofing). Workable approaches either need pre-commitment (PoTD seed commitment), auditor re-execution with controlled nondeterminism, or ZK proofs that so far cover only ~10M-parameter models.

**Cited findings**
- PoL (IEEE S&P 2021) argues that forging a proof costs at least as much as honest gradient descent. It is applied to model-ownership disputes and to distributed training with untrusted workers ([Jia et al.](https://arxiv.org/abs/2103.05633)).
- Fang et al. (EuroS&P 2023) report spoofing that is reproducible across verification configurations and costs a fraction of earlier attacks. They conclude that provably robust PoL needs further understanding of deep-learning optimisation ([arXiv 2208.03567](https://arxiv.org/abs/2208.03567)). An earlier attack paper reported valid proofs forged far below honest cost ([arXiv 2108.09454](https://arxiv.org/pdf/2108.09454), SNIPPET).
- Choi, Shavit & Duvenaud (NeurIPS 2023) define Proof-of-Training-Data. One strategy has the **trainer pre-commit to a random seed**; another uses temporary overfitting to test data inclusion. They report catching all known PoL attacks ([arXiv 2307.00682](https://arxiv.org/abs/2307.00682), SNIPPET).
- Srivastava, Arora & Boneh (NeurIPS 2024) propose that an auditor re-train and binary-search checkpoints. Logged rounding decisions remove GPU nondeterminism, with exact FP32 replication across three NVIDIA GPUs for ResNet-50 and GPT-2 fine-tuning ([arXiv 2403.09603](https://arxiv.org/abs/2403.09603), SNIPPET).
- Kaizen (CCS 2024) gives ZK proofs of training up to VGG-11 (10M parameters, batch 16): a 1.63 MB proof verified in ~130 ms (reported) ([ePrint 2024/162](https://eprint.iacr.org/2024/162), SNIPPET).

**Inferences**
- The most robust training-verification idea in this set (PoTD) depends on a **commitment made before the run**, the same primitive as pre-registration. This is precedent, not redundancy: PoTD commits to training randomness for one training run, not to a disclosure schedule.
- Training verification is mainly "compute/hardware" level and stays research-grade for frontier models in 2024–2026.

**Gaps**
- No 2025–2026 verifiable-training papers at frontier scale were found in the searches run.

### 2.3 Verifiable evaluation: zkML, TEEs, secure access

**Takeaway:** zk and TEE evals defend against **fabricated or altered** eval results and, in double-blind setups, against contamination. They do not defend against choosing which runs, datasets or seeds to report. Trust moves to proof-system soundness (zk) or to hardware vendors and attestation providers (TEE).

**Cited findings**
- **zk evals.** South et al. prove that a model with fixed private weights achieves stated performance or fairness metrics over public inputs, packaged as "evaluation attestations" ([arXiv 2402.02675](https://arxiv.org/abs/2402.02675)). zkLLM reports full-inference proofs for 13B parameters in under 15 minutes, proofs under 200 kB and 1–3 s verification ([arXiv 2404.16109](https://arxiv.org/abs/2404.16109), SNIPPET).
- **Attestable Audits.** These run model, audit code and dataset inside TEEs so provider and auditor need not trust each other; prototype on Llama-3.1 ([arXiv 2506.23706](https://arxiv.org/abs/2506.23706)). Venue: the arXiv comments say "ICML 2024 Workshop TAIG", but the ICML virtual page is under 2025 ([ICML](https://icml.cc/virtual/2025/48334)). This is likely a typo in the comments field, but unverified.
- **OpenMined + UK AISI + Anthropic pilot.** Azure confidential container (AMD SEV-SNP) with an NVIDIA H100 and PySyft; stakeholders approve and sign all code to be executed; attestation is checked layer by layer ([OpenMined](https://openmined.org/blog/secure-enclaves-for-ai-evaluation/)). Limits stated:
  - GPT-2 and a 5-row CAMEL-bio sample were proxies.
  - Model architecture was visible to the researcher.
  - "You need to trust that provider" (the attestation service).
  - Side channels were not tested.
  - Governance took 28 min against 1 min 11 s of execution ([OpenMined](https://openmined.org/blog/secure-enclaves-for-ai-evaluation/)).
- **Google DeepMind double-blind pilot (27 Aug 2026).** Gemini Flash Lite in Google Cloud Confidential Space; the evaluator can't see weights and Google can't see test prompts; aimed at contamination. Participants: Singapore AISI, OpenMined, AVERI, MLCommons. No limitations stated on the page ([DeepMind](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/)). NIST CAISI signed a CRADA with OpenMined in Mar 2026 ([NIST](https://www.nist.gov/news-events/news/2026/03/announcement-caisi-signs-crada-openmined-enable-secure-ai-evaluations), SNIPPET).
- **Proof-of-Guardrail.** A TEE attests that an open-source guardrail ran before a response and is verifiable offline. The authors warn a valid proof does not show the guardrail works, and flag "risk of deception about safety" through deliberate jailbreaks ([arXiv 2603.05786](https://arxiv.org/abs/2603.05786)).
- **Attestable Audit (Oct 2026).** Chains attestable-build and attestable-audit TEE certificates so a verifier knows the running artifact came from audited source, without seeing it (SGX/Gramine PoC) ([arXiv 2610.04480](https://arxiv.org/abs/2610.04480)).
- **Secure access.**
  - TCMEs use a capable model as the trusted third party, practically on TEEs; this assumes the model is trustworthy and aligned with all parties ([arXiv 2501.08970](https://arxiv.org/abs/2501.08970), SNIPPET).
  - Casper et al. argue black-box audits are insufficient and call for white-box and "outside-the-box" access with safeguards ([arXiv 2401.14446](https://arxiv.org/abs/2401.14446)).
  - Beers & Toner describe OpenMined PET setups for external scrutiny ([arXiv 2502.05219](https://arxiv.org/abs/2502.05219)).

**Inferences**
- **Threat addressed:**
  - zk and TEE evals address "the reported number wasn't produced by this model on this data".
  - Double-blind TEE evals also address contamination and leakage.
  - None addresses "this was the 7th attempt", "the metric was chosen post hoc" or "a worse run went unpublished". A prereg commitment naming the model hash, dataset hash, metric, seed derivation and due date, before the enclave or zk run, is complementary, not redundant. A TEE quote or zk proof is a natural payload for the postreg receipt.
- Both pilots record *approval of code before execution* (OpenMined) or confidentiality of prompts (DeepMind). That is a private, two-party pre-commitment. It is not a public, third-party-checkable commitment with a due date.

**Gaps**
- I did not read the double-blind technical report, so its methodology and any disclosure policy for failed runs are unknown.
- No public data on side-channel evaluation for GPU enclaves in AI evals was found.

### 2.4 Model and output provenance (OMS, SLSA, in-toto, DSSE, C2PA, watermarking, P1 receipts)

**Takeaway:** Integrity and origin of artifacts and single outputs are **solved enough to reuse**: OMS v1.0, DSSE, in-toto, Sigstore bundles, C2PA, and 2026 IETF and academic P1 receipt designs. None proves completeness, and the closest P1 design names omission and timestamping as out of scope.

**Cited findings**
- **OMS v1.0 (4 Apr 2025)** is a Python library and CLI built on sigstore-python from Google, NVIDIA and HiddenLayer under OpenSSF. Sigstore keyless is the default, with PKI and self-signed options. Verification checks integrity and signer identity, and still works after certificate expiry via the stored certificate plus inclusion proof ([Sigstore blog](https://blog.sigstore.dev/model-transparency-v1.0)).
  - Format: a manifest of per-file or per-shard digests → an in-toto statement (predicate `https://model_signing/signature/v1.0`) → DSSE envelope → Sigstore bundle. Optional RFC 3161 timestamps; PKCS#11 keys ([README](https://github.com/sigstore/model-transparency)).
- **NVIDIA** signs all its own NGC models with OMS (since Mar 2025). Guarantees are limited to origin and integrity, with no claims about behaviour or safety ([NVIDIA](https://developer.nvidia.com/blog/bringing-verifiable-trust-to-ai-models-model-signing-in-ngc)). Hugging Face default adoption was not confirmed: a SNIPPET-level secondary source says it has not committed.
- **DSSE** authenticates payload and payload type and avoids canonicalisation. Key management and PKI are out of scope. Used by in-toto, Sigstore (a Rekor entry type), TUF and gittuf ([DSSE](https://github.com/secure-systems-lab/dsse)).
- **in-toto** defines statement and predicate attestations with vetted predicates such as SLSA Provenance and Test Result ([in-toto](https://github.com/in-toto/attestation), SNIPPET).
- **SLSA** is at v1.2 with Build and Source tracks ([SLSA](https://slsa.dev/spec/)).
- **AI-BOMs:** SPDX 3.0 has AI and Dataset profiles, and CycloneDX 1.5+ has ML-BOM. Secondary sources say AI-assurance fields are weak or free text ([AIBOM paper](https://arxiv.org/abs/2510.07070), SNIPPET).
- **C2PA 2.2 (May 2025):** manifests bind assertions to assets under X.509 credentials, with a C2PA Trust List limited to `c2pa-kp-claimSigning` certificates. Without RFC 3161 timestamps, manifests stop being valid when the credential expires or is revoked. The spec "SHOULD NOT provide value judgments" about provenance data ([C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification)). Hard bindings are required; soft bindings are collision-prone ([guidance](https://c2pa.org/specifications/specifications/2.2/guidance/Guidance.html), SNIPPET). Version 2.3 is dated 2026-01-05 (SNIPPET).
- **SynthID:** over 10 billion items watermarked as of 20 May 2025. The Detector covers only Google-tool content ([Google](https://blog.google/technology/ai/google-synthid-ai-content-detector/)). Paraphrase and back-translation weaken SynthID-Text ([arXiv 2508.20228](https://arxiv.org/abs/2508.20228), SNIPPET).
- **P1 receipts, IETF:** draft-chueayen-attestation-receipts-03 (individual, Informational, 20 Sep 2026) defines an Ed25519 receipt over an RFC 8785-style canonical payload with a SHA-256 `request_hash`. Optional `prev_attestation_id`/`prev_attestation_hash` provide chaining ([IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html)). It states it does **not** prove:
  - when the receipt was created (the timestamp is issuer-chosen);
  - which organisation holds the key, unless the key is pinned;
  - that the claimed model ran;
  - **that no decision was omitted** (omission needs reconciliation against records the issuer does not produce);
  - validity after later key compromise.
  It also leaves key rotation and revocation undefined and claims no novelty for signed audit trails ([IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html)).
- **P1 receipts, AEX (Mar 2026):** a signed attestation object for JSON LLM APIs binding a request projection to a complete or streamed output. The claim is "deliberately narrow" and depends on a trusted issuer ([arXiv 2603.14283](https://arxiv.org/abs/2603.14283)). A TEE-bound variant (draft-tsyrulnikov-rats-attested-inference-receipt) is referenced but was not read.

**Inferences**
- **P1 is already covered** at the format level by S34 and S35 (and, with hardware binding, by TEE quotes). The library should interoperate with or reuse these formats (DSSE or COSE, in-toto predicates, Sigstore bundles) rather than define a new P1 receipt.
- S34 is close to the library's own primitives (Ed25519 + hash chain) and explicitly lists omission, timestamping and key lifecycle as gaps. Those are exactly the gaps a prereg commitment with a due date, external time anchors, and key-binding history are meant to fill. This is the strongest evidence that the commitment layer is **not** redundant.

**Gaps**
- I couldn't confirm any LLM provider ships signed per-call receipts in production.
- The SynthID Nature paper was not read.

### 2.5 Transparency logs and timestamps as accountability infrastructure

**Takeaway:** CT changed CA behaviour because logging was paired with **relying-party enforcement** (Chrome rejects unlogged certificates) and with **sanctions** (Symantec distrust). Detection came from independent monitors scanning logs. Split-view resistance came late, through witnesses rather than gossip.

**Cited findings**
- **Design.** RFC 9162 (Dec 2021, Experimental) obsoletes RFC 6962 ([RFC 9162](https://datatracker.ietf.org/doc/rfc9162/)). It aims for clients to eventually refuse certificates that don't appear in a log. It names a log presenting "different, inconsistent views" as the reason logs remain trusted parties. Its other provisions:
  - Merkle proofs let auditors catch SCTs issued without logging.
  - A failed audit yields signed proof of log misbehaviour.
  - Servers should present SCTs from multiple logs to hinder CA–log collusion.
- **Teeth.**
  - Chrome required CT for new certificates issued after 30 Apr 2018 ([Chromium docs](https://chromium.googlesource.com/chromium/src/+/3876bf6f5d1152a40333fbd3d2153c92b43bb03b/net/docs/certificate-transparency.md), SNIPPET).
  - The current policy needs 2 SCTs for ≤180-day certificates and 3 otherwise, from distinct operators; non-compliant certificates fail validation ([Chrome CT policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html)).
  - Non-compliant issuance is *not* itself treated as misissuance ([Chrome CT policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html)).
  - Enforcement switches off if Chrome's log list is more than 70 days old ([Chrome CT policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html)).
- **Empirical CA-behaviour evidence.**
  - **2015:** a Symantec/Thawte EV pre-certificate for google.com, unrequested by Google, was issued on 14 Sep 2015. Symantec then disclosed 23 unauthorised test certificates across five organisations, and Google required all Symantec-issued certificates to be CT-logged from 1 Jun 2016 ([Google, Oct 2015](https://security.googleblog.com/2015/10/sustaining-digital-certificate-security.html), SNIPPET).
  - **Jan 2017:** Andrew Ayer found 108 misissued certificates (CrossCert reseller) by scanning CT logs; Symantec confirmed 127 ([TechTarget](https://www.techtarget.com/searchsecurity/news/450411573/Certificate-Transparency-snags-Symantec-CA-for-improper-certs), SNIPPET, secondary).
  - **2017–2018:** Chrome's phased distrust removed trust for all legacy Symantec certificates by Chrome 70 ([Google, Sep 2017](https://security.googleblog.com/2017/09/chromes-plan-to-distrust-symantec.html); [Chromium Symantec page](https://chromium.org/Home/chromium-security/symantec-legacy-pki), SNIPPET).
  - **Misissuance trend (correlational):** misissuance fell from 8.4% when the Baseline Requirements took effect (2013) to 0.02% in 2017. Still, 140k trusted certificates remained misissued, 60% of trusted intermediates misissued ≥10% of their certificates, and misissued certificates were "often found by chance" ([Jupiter, IEEE S&P 2018](https://faculty.cc.gatech.edu/~mbailey/publications/oakland18_zlint.pdf)). The paper does not attribute the decline to CT alone.
  - **Adoption and side-effects:** about 33% of connections supported CT by 2018. A honeypot showed attackers use CT logs to pick scan targets within minutes ([Scheitle et al.](https://arxiv.org/abs/1809.08325)). CT was adopted with minimal breakage ([Stark et al. 2019](https://research.google/pubs/does-certificate-transparency-break-the-web-measuring-adoption-and-error-rate/), SNIPPET); a secondary report cites >60% of HTTPS traffic supporting CT and ~99.5% compliance where required ([PortSwigger](https://portswigger.net/daily-swig/certificate-transparency-a-case-study-for-system-wide-change), SNIPPET).
- **Equivocation defences.**
  - A 2018 paper says "no gossip mechanism is widely deployed" ([Dahlberg et al.](https://arxiv.org/abs/1806.08817)). The IETF gossip draft defined SCT Feedback, STH Pollination and Trusted Auditor ([draft-ietf-trans-gossip](https://datatracker.ietf.org/doc/html/draft-ietf-trans-gossip), SNIPPET).
  - Chrome instead deployed opt-in SCT auditing: Enhanced Safe Browsing users share SCTs (Chrome 90+) and default users get k-anonymous lookups ([ct-policy](https://groups.google.com/a/chromium.org/g/ct-policy/c/ItjScsxTjR0); [SoK](https://arxiv.org/abs/2203.01661), SNIPPET).
  - The current anti-split-view approach is witness cosigning of checkpoints with client-side quorum ([C2SP tlog-cosignature](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md); [transparency.dev](https://transparency.dev/witnesses), SNIPPET).
- **Sigstore Rekor v2 (GA 10 Oct 2025)** ([Rekor v2](https://blog.sigstore.dev/rekor-v2-ga/)):
  - tile-backed, CDN-cacheable;
  - entries limited to `hashedrekord` and `dsse`;
  - the inclusion proof is returned at upload and should be stored with the artifact;
  - the search index has been removed;
  - signed timestamps now come from a separate TSA;
  - yearly shards are distributed via TUF;
  - built-in witnessing "will be implemented soon".
- **SCITT (RFC 9943, Proposed Standard, Jun 2026):** COSE_Sign1 signed statements registered with a Transparency Service, which returns COSE **receipts** (inclusion proof plus service signature) ([RFC 9943](https://www.rfc-editor.org/rfc/rfc9943), SNIPPET).
- **Key transparency.**
  - CONIKS lets users monitor their own bindings for under 20 kB per day, with providers cross-auditing for non-equivocation ([USENIX 2015](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara), SNIPPET).
  - WhatsApp open-sourced AKD in 2023 ([Meta](https://engineering.fb.com/2023/04/13/security/whatsapp-key-transparency/), SNIPPET), and Cloudflare became its third-party auditor in Sep 2024 ([Cloudflare](https://blog.cloudflare.com/key-transparency), SNIPPET).
  - Apple iMessage Contact Key Verification uses a log-backed map, on-device verification and a 48-hour maximum merge delay ([Apple](https://security.apple.com/blog/imessage-contact-key-verification/), SNIPPET).
- **Time anchors.**
  - RFC 3161 tokens prove a hash existed before a time. The TSA is a trusted third party that never sees content or authenticates the requester, and a TSA key compromise voids its tokens ([RFC 3161](https://datatracker.ietf.org/doc/rfc3161/)).
  - Roughtime builds malfeasance proofs by chaining requests to different servers; the server-list ecosystem and impeachment are out of scope; still draft-19 (Mar 2026) ([Roughtime draft](https://datatracker.ietf.org/doc/draft-ietf-ntp-roughtime/), SNIPPET).
- **Randomness beacons.**
  - drand is a threshold-BLS beacon (unpredictable, bias-resistant, publicly verifiable); League of Entropy mainnet since 2019 ([drand](https://docs.drand.love/about/)).
  - quicknet is unchained with 3-second rounds and supports timelock encryption ([quicknet](https://drand.love/blog/2023/10/16/quicknet-is-live); [tlock docs](https://docs.drand.love/docs/timelock-encryption/), SNIPPET).
  - NIST's beacon reference includes a precommitment to the next pulse's local random value and is still draft ([NIST](https://csrc.nist.gov/projects/interoperable-randomness-beacons), SNIPPET).

**Inferences**
- **CT's lesson for non-disclosure:** a log makes omission visible only for objects a relying party refuses to accept without a log entry. CT's completeness is a *policy* property (browser enforcement), not a cryptographic one. A prereg registry's "silence after the due date" signal is a different but related device. It makes omission visible for *committed* items regardless of enforcement, but it cannot see uncommitted runs unless assessors discount uncommitted claims. That is the CT-style "teeth" analogue.
- **Two time directions are needed and come from different tools:**
  - "Not after T" (the commitment existed before the run): RFC 3161, Roughtime, log inclusion, witness cosignatures.
  - "Not before T" (the seed or test selection could not have been known earlier): drand or NIST beacon output.
  - Grinding resistance comes from deriving seeds or sample selection from a beacon round *after* the commitment time. This pairing is the inference; the cited sources supply each half separately.
- **Equivocation risk:** a self-hosted, serviceless commitment log is exposed to split views (showing different commitment sets to different assessors). Witness cosigning (C2SP) or publishing checkpoints to an existing log (Rekor, a SCITT service) is the off-the-shelf mitigation.

**Gaps**
- No causal study isolating CT's effect on CA misissuance was found.
- I couldn't confirm whether Rekor v2 witnessing shipped by Nov 2026.
- I couldn't confirm whether the CT ecosystem has moved from RFC 6962 to RFC 9162 in production.

### 2.6 Key compromise, rotation, revocation and repudiation

**Takeaway:** Mature systems avoid long-lived-key repudiation through **short-lived certificates plus transparency logs plus self-monitoring** (Sigstore), or through **logged key-binding histories** (key transparency). Plain-key designs (the IETF receipts draft, RFC 3161 TSAs, C2PA without timestamps) leave key lifecycle to outside mechanisms.

**Cited findings**
- **Sigstore** ([Sigstore security](https://docs.sigstore.dev/about/security/)):
  - OIDC identity → short-lived Fulcio certificate, so verifiers only check the signature was made during validity (shown by Rekor's timestamp) and revocation is avoided.
  - Every certificate must be logged; clients must reject unlogged certificates.
  - Identity owners must monitor the log for certificates issued to them.
  - Fulcio or Rekor misbehaviour, or a compromised identity, can go undetected without third-party monitoring.
  - The trust root is TUF with five keyholders.
- **OMS** verification survives certificate expiry through the stored inclusion proof ([Sigstore blog](https://blog.sigstore.dev/model-transparency-v1.0)).
- **C2PA:** without RFC 3161 timestamps, manifests stop being valid once the credential expires or is revoked ([C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification)).
- **RFC 3161:** verifiers must check TSA certificate revocation, and tokens from a compromised TSA key can no longer be trusted ([RFC 3161](https://datatracker.ietf.org/doc/rfc3161/)).
- **IETF receipts draft:** key distribution, rotation and revocation are undefined, and the draft does not prove old receipts stay valid after later compromise. It points to key transparency, append-only issuance logs or witnesses ([IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html)).
- **Key transparency:** CONIKS, AKD and Apple CKV make key-binding history auditable, so a provider can't silently substitute keys ([CONIKS](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara); [Cloudflare](https://blog.cloudflare.com/key-transparency); [Apple](https://security.apple.com/blog/imessage-contact-key-verification/), SNIPPETs).

**Inferences**
- None of the sources solves *self*-repudiation ("my key was stolen; I didn't sign that commitment") cryptographically. The available evidence is:
  - (a) an independent timestamp showing the signature predates any compromise report;
  - (b) a logged key-binding history showing the key was bound and unrevoked at that time;
  - (c) for keyless signing, the OIDC identity binding plus log entry.
  For a pseudonymous-key library, (a) and (b) are the relevant pieces: append-only key-event logs witnessed by others. A repudiation claim after a damaging receipt is then judged against when the compromise was reported.
- Short-lived keys reduce how much can be repudiated but conflict with long due-date commitments. A due date months away needs a key or identity that is still bound at reveal time, or a commitment chain that survives rotation.

**Gaps**
- No source specifically on adversarial self-repudiation in signing systems was found in this session.

---

## 3. Verification questions

| What is to be verified | Who asks | Who must prove it | Promise level | Source |
|---|---|---|---|---|
| Were the model files altered after publication? | Deployer, user, assessor | Model publisher | N-A (artifact) | [OMS / Sigstore blog](https://blog.sigstore.dev/model-transparency-v1.0); [NVIDIA NGC](https://developer.nvidia.com/blog/bringing-verifiable-trust-to-ai-models-model-signing-in-ngc) |
| Did this output or decision come from issuer X for request R? | User, auditor | API provider or gateway | P1 | [IETF receipts draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html); [AEX](https://arxiv.org/abs/2603.14283) |
| Did the claimed model actually run, and did a named guardrail run before the response? | User, regulator | Agent or developer (via TEE) | P1 | [Proof-of-Guardrail](https://arxiv.org/abs/2603.05786) |
| Is this text, image or audio from a SynthID-enabled model? | Journalist, public | Provider (embeds and detects) | P1 / N-A | [SynthID Detector](https://blog.google/technology/ai/google-synthid-ai-content-detector/) |
| Is this media's provenance chain intact, and who signed it? | Platform, consumer | Claim generator or signer | N-A | [C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification) |
| Does a model with private weights achieve metric M on public dataset D? | Assessor, customer | Developer | P2 | [South et al.](https://arxiv.org/abs/2402.02675) |
| Was the benchmark run with approved code on a model the evaluator can't see, using prompts the developer can't see? | AISI or evaluator, and developer | Both, via enclave attestation | P2 | [DeepMind double-blind](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/); [OpenMined](https://openmined.org/blog/secure-enclaves-for-ai-evaluation/); [Attestable Audits](https://arxiv.org/abs/2506.23706) |
| Is the reported eval the only or the pre-specified run, rather than the best of many? | Assessor | Developer | P2 / P3 | **No surveyed mechanism addresses this directly.** Closest: seed pre-commitment ([Choi et al.](https://arxiv.org/abs/2307.00682)); the IETF draft disclaims omission ([draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html)) |
| Was the seed or sample chosen without grinding? | Assessor | Developer | P2 | [drand](https://docs.drand.love/about/); [NIST beacon](https://csrc.nist.gov/projects/interoperable-randomness-beacons); [Choi et al.](https://arxiv.org/abs/2307.00682) |
| Did the commitment exist before time T? | Assessor | Committer (via TSA, Roughtime or log) | P2 / P3 / P4 | [RFC 3161](https://datatracker.ietf.org/doc/rfc3161/); [Roughtime](https://datatracker.ietf.org/doc/draft-ietf-ntp-roughtime/); [Rekor v2](https://blog.sigstore.dev/rekor-v2-ga/) |
| Did the developer expend the compute to train these weights? | Model-ownership dispute party, regulator | Trainer | Compute / hardware | [PoL](https://arxiv.org/abs/2103.05633); broken per [Fang et al.](https://arxiv.org/abs/2208.03567) |
| What data trained these weights? Was data point x included? | Regulator, rights holder | Trainer | Compute / hardware | [Choi et al.](https://arxiv.org/abs/2307.00682) |
| Can an auditor reproduce the training run exactly? | Auditor | Trainer (logs rounding and checkpoints) | Compute / hardware | [Srivastava et al.](https://arxiv.org/abs/2403.09603); [Kaizen](https://eprint.iacr.org/2024/162) |
| How much compute did a project use? | Policymaker | Lab | Compute / hardware | [Brundage et al. 2020](https://ar5iv.labs.arxiv.org/html/2004.07213) |
| Do the lab's safety and security practices match its claims? | Third-party auditor | Developer | P4 | [Frontier AI Auditing](https://arxiv.org/abs/2601.11699) (SNIPPET) |
| Is every certificate a CA issued publicly logged? | Browser, domain owner | CA + log | N-A (analogue for omission) | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [Chrome policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html) |
| Is the log showing everyone the same history? | Clients, monitors | Log operator (via witnesses) | N-A (infrastructure) | [C2SP cosignature](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md); [Dahlberg et al.](https://arxiv.org/abs/1806.08817) |
| Was this key bound to this identity when it signed, and has the binding changed silently? | Verifier, user | Key directory or signer | N-A (applies to all levels) | [CONIKS](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara); [Sigstore security](https://docs.sigstore.dev/about/security/) |

---

## 4. Threats and evasion

| Actor | Behaviour or evasion | Detection or mitigation proposed | Source |
|---|---|---|---|
| Developer | Forges a Proof-of-Learning for weights it didn't train, at a fraction of the cost | None provably robust; authors say it needs advances in optimisation theory | [Fang et al.](https://arxiv.org/abs/2208.03567); [2108.09454](https://arxiv.org/pdf/2108.09454) |
| Developer | Picks training randomness after the fact to fake a training transcript | Pre-commit to the random seed before training | [Choi et al.](https://arxiv.org/abs/2307.00682) |
| Developer | Blames divergent weights on GPU nondeterminism | Log rounding decisions; auditor re-trains and binary-searches checkpoints | [Srivastava et al.](https://arxiv.org/abs/2403.09603) |
| Developer | Trains on or tunes to the test set (contamination) | Double-blind enclave eval: the developer never sees prompts | [DeepMind](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/) |
| Developer | Reports a fabricated metric | zkSNARK eval attestation; TEE-run benchmark | [South et al.](https://arxiv.org/abs/2402.02675); [Attestable Audits](https://arxiv.org/abs/2506.23706) |
| Developer | Proves a guardrail ran while deliberately jailbreaking it | Not solved; authors warn that attestation is not efficacy | [Proof-of-Guardrail](https://arxiv.org/abs/2603.05786) |
| Developer / issuer | Leaves unfavourable decisions out of a receipt chain | Chaining doesn't detect it; needs reconciliation against records the issuer doesn't control | [IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html) |
| Developer / issuer | Back-dates a receipt timestamp (issuer-chosen) | External append-only log, witness or TSA | [IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html); [RFC 3161](https://datatracker.ietf.org/doc/rfc3161/) |
| Developer / issuer | Recovers low-entropy requests from `request_hash` (privacy leak, not evasion) | Noted as a limitation; salting not specified on the page read | [IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html) |
| Signer | Disowns its key, or its key is actually compromised | Short-lived certificates plus logged timestamp plus self-monitoring (Sigstore); key transparency; timestamp before compromise | [Sigstore security](https://docs.sigstore.dev/about/security/); [CONIKS](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara) |
| Attacker with IdP access | Obtains a Fulcio certificate for a victim identity | The certificate must be logged; the victim monitors Rekor/CT for their identity | [Sigstore security](https://docs.sigstore.dev/about/security/) |
| Downstream re-publisher | Strips a C2PA manifest or forges a soft-binding match | Hard binding required; soft bindings acknowledged as collision-prone | [C2PA guidance](https://c2pa.org/specifications/specifications/2.2/guidance/Guidance.html); [C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification) |
| User / adversary | Paraphrases or back-translates to remove a text watermark | Improved detectors proposed (e.g. SynGuard) | [arXiv 2508.20228](https://arxiv.org/abs/2508.20228) |
| CA (analogue for the developer) | Misissues certificates (unauthorised google.com pre-certificate; CrossCert test certificates) | CT logging, independent log monitors, then root-program distrust | [Google 2015](https://security.googleblog.com/2015/10/sustaining-digital-certificate-security.html); [TechTarget](https://www.techtarget.com/searchsecurity/news/450411573/Certificate-Transparency-snags-Symantec-CA-for-improper-certs); [Google 2017](https://security.googleblog.com/2017/09/chromes-plan-to-distrust-symantec.html) |
| Log operator | Shows different views to different clients (split view or equivocation) | Gossip (not widely deployed); SCT auditing; witness cosigning with client quorum | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [Dahlberg et al.](https://arxiv.org/abs/1806.08817); [C2SP](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md) |
| Log operator | Issues an SCT or promise but never incorporates the entry | Monitors check entries within the MMD; inclusion proof against a later tree head; Chrome SCT auditing | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [ct-policy](https://groups.google.com/a/chromium.org/g/ct-policy/c/ItjScsxTjR0) |
| Collusion (CA + log) | A colluding log hides misissuance | Require SCTs from distinct log operators | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [Chrome policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html) |
| Key-directory operator | Serves different keys for a user to different parties | User self-monitoring; cross-provider audits; third-party auditor; on-device proof checks | [CONIKS](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara); [Cloudflare](https://blog.cloudflare.com/key-transparency); [Apple](https://security.apple.com/blog/imessage-contact-key-verification/) |
| TSA | Key compromise or a lying clock | Treat tokens as untrusted after compromise; check revocation | [RFC 3161](https://datatracker.ietf.org/doc/rfc3161/) |
| Time server | Signs a false time | Roughtime chained requests across servers produce a malfeasance proof | [Roughtime draft](https://datatracker.ietf.org/doc/draft-ietf-ntp-roughtime/) |
| Beacon operators | Bias or predict randomness | Threshold BLS across the League of Entropy; NIST precommitment field for combining beacons | [drand](https://docs.drand.love/about/); [NIST](https://csrc.nist.gov/projects/interoperable-randomness-beacons) |
| Attestation provider or TEE vendor | Vouches for a compromised enclave | Acknowledged trust assumption: "you need to trust that provider" | [OpenMined](https://openmined.org/blog/secure-enclaves-for-ai-evaluation/) |
| Collusion (auditor + developer) | Auditor rubber-stamps claims | Credible oversight of auditors listed as a prerequisite | [Frontier AI Auditing](https://arxiv.org/abs/2601.11699) (SNIPPET) |
| Other (transparency side effect) | Attackers mine public logs for targets within minutes | None proposed; inherent cost of public logs | [Scheitle et al.](https://arxiv.org/abs/1809.08325) |
| Relying party (browser) | Stale client silently disables enforcement | Enforcement switches off after 70 days without a fresh log list (a design choice, not a fix) | [Chrome policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html) |

---

## 5. Vocabulary

| Term | Definition (paraphrased) | Source |
|---|---|---|
| Verifiable claim | A claim about an AI system or its development backed by evidence outsiders can scrutinise | [Brundage et al. 2020](https://arxiv.org/abs/2004.07213) |
| Audit trail | A traceable record of a safety-critical AI system's development and operation, for review | [Brundage et al. 2020](https://ar5iv.labs.arxiv.org/html/2004.07213) |
| Attestation (supply chain) | A signed, typed statement about software artifacts (in-toto statement plus predicate) | [in-toto](https://github.com/in-toto/attestation) |
| Remote attestation (TEE) | Hardware-signed evidence that a measured program runs in an enclave | [Attestable Audit 2026](https://arxiv.org/abs/2610.04480); [OpenMined](https://openmined.org/blog/secure-enclaves-for-ai-evaluation/) |
| Evaluation attestation | A zk proof that a committed model achieves stated metrics on public inputs | [South et al.](https://arxiv.org/abs/2402.02675) |
| Provenance | Information about the origin and history of an asset or artifact | [C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification); [SLSA](https://slsa.dev/spec/) |
| Manifest (C2PA) | Assertions plus a claim plus a claim signature, bound to an asset | [C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification) |
| Hard binding / soft binding | A cryptographic hash of the exact bytes, versus a content-derived fingerprint or watermark identifying renditions | [C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification) |
| DSSE | Dead Simple Signing Envelope: signs payload plus payload type with no canonicalisation | [DSSE](https://github.com/secure-systems-lab/dsse) |
| Transparency log | An append-only, Merkle-tree-based public log whose consistency anyone can audit | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/) |
| Inclusion proof | A Merkle audit path showing an entry is in a tree with a given head | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/) |
| Consistency proof | Proof that a later tree head extends an earlier one (append-only) | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/) |
| SCT (Signed Certificate Timestamp) | A log's signed promise to incorporate a certificate within the MMD | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [Chrome policy](https://googlechrome.github.io/CertificateTransparency/ct_policy.html) |
| MMD (Maximum Merge Delay) | The deadline by which a promised entry must appear in the log; Apple KT uses 48 h | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [Apple](https://security.apple.com/blog/imessage-contact-key-verification/) |
| Monitor / auditor | A monitor watches log contents for entries of interest; an auditor checks proofs and consistency | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/) |
| Split view / equivocation | A log (or directory) showing different, inconsistent histories to different clients | [RFC 9162](https://datatracker.ietf.org/doc/rfc9162/); [Dahlberg et al.](https://arxiv.org/abs/1806.08817) |
| Gossip | Clients exchanging observed tree heads or SCTs to detect split views | [draft-ietf-trans-gossip](https://datatracker.ietf.org/doc/html/draft-ietf-trans-gossip) |
| Witness / cosignature | An independent party that verifies checkpoint consistency and cosigns it; clients require a quorum | [C2SP tlog-cosignature](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md) |
| Checkpoint | A signed log state (size plus root hash) that witnesses cosign | [C2SP](https://www.github.com/C2SP/C2SP/blob/main/tlog-cosignature.md) |
| Receipt (SCITT sense) | A transparency service's signed inclusion proof for a registered signed statement | [RFC 9943](https://www.rfc-editor.org/rfc/rfc9943) |
| Receipt (inference sense) | An issuer-signed record binding one inference request hash to a decision or output | [IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html); [AEX](https://arxiv.org/abs/2603.14283) |
| Signed statement / transparent statement | A COSE_Sign1 statement by an issuer; the "transparent" version embeds a receipt | [RFC 9943](https://www.rfc-editor.org/rfc/rfc9943) |
| Commitment / pre-commitment | Fixing a value (for example a seed) in advance so it can't be changed after outcomes are seen; NIST pulses pre-commit to the next local value | [Choi et al.](https://arxiv.org/abs/2307.00682); [NIST beacon](https://csrc.nist.gov/projects/interoperable-randomness-beacons) |
| Proof-of-existence / time-stamp token | A TSA-signed token showing a hash existed before a time | [RFC 3161](https://datatracker.ietf.org/doc/rfc3161/) |
| Malfeasance report (Roughtime) | Chained signed responses proving a time server lied | [Roughtime draft](https://datatracker.ietf.org/doc/draft-ietf-ntp-roughtime/) |
| Randomness beacon | A service emitting public, unpredictable, bias-resistant, verifiable random values at fixed intervals | [drand](https://docs.drand.love/about/) |
| Unchained beacon / timelock | Rounds whose signatures depend only on the round number, which enables encrypting to a future round | [drand tlock docs](https://docs.drand.love/docs/timelock-encryption/) |
| Keyless signing / short-lived certificate | An OIDC-bound ephemeral key with a minutes-long Fulcio certificate; validity is shown by the log timestamp instead of revocation | [Sigstore security](https://docs.sigstore.dev/about/security/) |
| Key transparency | A verifiable log or map of user-to-key bindings that users and auditors check for consistency | [CONIKS](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara); [Apple](https://security.apple.com/blog/imessage-contact-key-verification/) |
| Non-repudiation | A signer can't credibly deny a signature. In practice this depends on key-binding history and independent time evidence (inference; see 2.6) | [Sigstore security](https://docs.sigstore.dev/about/security/); [IETF draft](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-03.html) |
| Proof-of-Learning (PoL) | A transcript of training checkpoints meant to show the compute was expended | [Jia et al.](https://arxiv.org/abs/2103.05633) |
| Proof-of-Training-Data (PoTD) | A protocol convincing a verifier which data produced given weights | [Choi et al.](https://arxiv.org/abs/2307.00682) |
| Spoofing (PoL) | Producing a passing PoL without doing honest training | [Fang et al.](https://arxiv.org/abs/2208.03567) |
| Double-blind evaluation | The evaluator can't see weights and the developer can't see test prompts; run in a confidential enclave | [DeepMind](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/) |
| TCME | Trusted Capable Model Environment: a capable model acts as the trusted third party under I/O constraints | [Shumailov et al.](https://arxiv.org/abs/2501.08970) |
| Black-box / white-box / outside-the-box access | Query-only access; access to internals; access to development information | [Casper et al.](https://arxiv.org/abs/2401.14446) |
| AI Assurance Level (AAL) | A tiered rigour scale (AAL-1 to AAL-4) for frontier AI audits | [Frontier AI Auditing](https://arxiv.org/abs/2601.11699) |

---

## 6. Gaps and caveats

**Overall inference.** The gap a prereg/disclosure-commitment primitive fills is real but narrow, and the sources support it:
- **Already solved; reuse rather than rebuild:**
  - artifact integrity (OMS, DSSE, in-toto, Sigstore bundles);
  - single-call authenticity (IETF receipt draft, AEX, TEE quotes);
  - existence-time anchoring (RFC 3161, Roughtime, Rekor plus TSA);
  - log infrastructure with inclusion and consistency proofs and witnesses (Rekor v2, SCITT RFC 9943, C2SP);
  - anti-grinding randomness (drand, NIST beacon).
- **Not solved by any surveyed mechanism:**
  - making *non-disclosure* of a promised P2/P3 result visible on a deadline;
  - binding *which* runs, datasets, metrics and analysis count *before* outcomes are seen.
  The nearest precedents are inside other systems (PoTD seed pre-commitment, the NIST pulse precommitment, CT's MMD). The P1 receipt draft explicitly disclaims omission.
- **Where it would be redundant:** at P1, and wherever the relying party already gates acceptance on log inclusion (the CT model).
- **Where it is weak:** it can't reveal runs that were never committed unless assessors discount uncommitted claims. This is the same "teeth" problem CT solved through browser policy.

**Source limitations**
- All page reading went through an automated summariser. PDFs were not read directly. Several key items are SNIPPET-only (see the Sources table): S2, S8, S9, S10, S12, S16, S40–S43, S52–S56, S59–S61.
- Unverified bibliographic details:
  - the full author list for the Jupiter/ZLint paper (S45);
  - the full byline for the Sigstore CCS 2022 paper (S51);
  - authors and venue for "'Adversarial Examples' for Proof-of-Learning" (S6);
  - authors of the AIBOM paper (S28);
  - title, authors and pages of the SynthID Nature paper (S32, not read).
- Venue discrepancy: Attestable Audits' arXiv comment says "ICML 2024 Workshop TAIG", but the ICML page is 2025 (S13).

**Claims I could not verify (left out of findings)**
- A search summary said Google opened the SynthID Detector to everyone in Oct 2026, with "180 billion images and videos" and partners including OpenAI, Kakao and Apple. The two Google pages I fetched are dated May 2025 and don't contain these figures. **Treat as unverified.**
- The drand "default" chained network's 30-second period comes only from a third-party gem doc, and sources conflict on G1/G2 key placement.
- I couldn't confirm Hugging Face adoption of OMS as a default.
- I couldn't confirm the SLSA v1.2 release date.
- I couldn't confirm RFC 9943's final receipt format; only the abstract-level description was read.
- Roughtime is not an RFC as of draft-19 (Mar 2026); IESG status is unclear.
- NIST IR 8213 is still a draft per the NIST page; final status is unconfirmed.

**Empirical evidence on CT**
- The decline in misissuance (8.4% to 0.02%) is correlational and spans the Baseline Requirements era; the paper doesn't attribute it to CT alone (S45).
- The Symantec chain (2015 pre-certificate, 2017 CT-found misissuance, 2017–18 distrust) relies on Google posts plus a secondary news source for the 2017 CT discovery. The primary Mozilla dev-security-policy thread was found but not read.
- No 2024–2026 measurement study of CT's deterrent effect was found.

**Not found**
- Any production LLM provider issuing signed per-call receipts.
- Any public registry of AI eval pre-commitments.
- Any study of self-repudiation attacks on signing systems.
- The double-blind pilot's technical report, including whether failed or unfavourable runs must be disclosed.
- Whether Rekor v2 witnessing has shipped as of Nov 2026.

**Found but not read; may be relevant**
- arXiv:2609.11552 "Accountability in Certificate Transparency and Variants" (Sep 2026).
- draft-tsyrulnikov-rats-attested-inference-receipt (TEE-bound inference receipt).
- arXiv:2603.00178 (TEE process attestation, 2026).
- arXiv:2603.02378 (a 2026 paper on C2PA soft-binding and watermark mismatch; title not verified).
- Bucknall & Trager / Shevlane on "structured access" (not searched separately).
- OpenSSF "OMS specification" (mentioned by HiddenLayer per snippet; date unknown).

**Superseded or outdated material flagged**
- RFC 6962 → RFC 9162. Whether production CT still uses v1 was not verified.
- Rekor v1 → v2 (Oct 2025).
- C2PA 2.2 → 2.3 (Jan 2026).
- drand fastnet → quicknet.
- SLSA 1.0/1.1 → 1.2.
- SCITT drafts → RFC 9943 (Jun 2026).
- The PoL robustness claims (2021) are undercut by Fang et al. (2023).
- The SynthID 10B figure (May 2025) has likely been overtaken; later figures are unverified.
- The 2015–2018 CT/Symantec evidence is historical but still the main case study.

**Terminology collision**
- "Receipt" means a log inclusion proof in SCITT and Sigstore, but a signed per-inference record in the IETF inference-receipt draft and AEX. The library's postreg "receipt" is closer to the second, and benefits from carrying the first. The final synthesis should disambiguate.
