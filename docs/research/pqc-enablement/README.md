# Post-quantum cryptography enablement for PFCT

Audit trail for the research behind PFCT's PQC evaluation (`prompts/measure.md` Security: cryptographic inventory, harvest-now-decrypt-later exposure, crypto-agility, migration path). Protocol: `DEEP-RESEARCH.md` and `RESEARCH.md`. Research dates: 2026-12-13 onward. Owners' direction: "design for PQC enablement" recorded as protocol decision; this topic supplies its evidence base and dated thresholds.

## Market definition

**Question.** What does a platform need to do, by when, to be post-quantum ready — and how should PFCT's security inspection evaluate cryptographic inventory, quantum exposure by data lifetime, crypto-agility, and migration progress without inventing dates or mandating premature cutovers?

**Hidden assumptions.**
- Cryptographically relevant quantum computers are a when-not-if planning horizon for long-lived confidential data; the operative risk today is harvest-now-decrypt-later, not imminent decryption.
- Migration is multi-year and dependency-bound (libraries, HSMs, certificate authorities, protocols), so enablement means inventory + agility + sequenced migration, not a flag flip.
- Standards and timelines now exist in primary form (NIST FIPS 203/204/205 finalized; CNSA 2.0; EU coordinated roadmap; NIST IR 8547 transition guidance) — the research pins what they actually say, with dates, rather than folklore versions.

**Framings considered.**
1. *Standards first:* what NIST standardized and what remains draft. Necessary but insufficient — standards say nothing about sequencing a real platform.
2. *Risk and timelines:* HNDL exposure by data lifetime (Mosca's theorem) plus regulatory/standards-body migration deadlines. Decides urgency per data class.
3. *Deployment evidence:* what hybrid TLS, PQC certificates, and library support measurably do today (sizes, latency, failure modes). Decides what is adoptable now vs planned.

**Chosen:** 2, then 1, then 3. Risk-by-lifetime decides where urgency lives; standards decide the target algorithms; deployment evidence decides what PFCT may require now versus record as a planned migration. Framing 1 alone was rejected because a standards catalogue cannot prioritise a platform's migration.

## Sub-questions

| # | Sub-question | What it settles | Depends on |
|---|---|---|---|
| Q1 | What exactly did NIST standardize (FIPS 203 ML-KEM, 204 ML-DSA, 205 SLH-DSA; parameter sets and security levels; status of FN-DSA/FALCON and the HQC backup KEM selection), per NIST primaries? | The target algorithm set and its status | none |
| Q2 | What do CNSA 2.0, NIST IR 8547, the EU coordinated roadmap, and NCSC guidance actually require and by when (dates, scopes, deprecation milestones)? | Dated thresholds PFCT can cite | Q1 |
| Q3 | How should harvest-now-decrypt-later exposure be assessed (Mosca's theorem, data-lifetime classes, recorded-ciphertext threat evidence, per-data-class urgency)? | The exposure taxonomy for the inventory | none |
| Q4 | What is deployed today for TLS/key establishment (hybrid groups in TLS 1.3 per RFC 9370 and successors, browser/CDN rollout measurements, performance and failure evidence)? | What "hybrid now" measurably means | Q1 |
| Q5 | What is the state for signatures and certificates (ML-DSA vs SLH-DSA trade-offs, size/latency, X.509 composite/alternative-signature profiles, code/document signing lifetimes, HSM support)? | Signature migration sequencing | Q1 |
| Q6 | What stays sufficient quantumly (AES-256, SHA-384/512 short hashes aside, HMAC, password KDFs) under Grover-class speedup, and where are the exceptions? | What the inventory can mark no-action | Q1 |
| Q7 | How is crypto-agility engineered and inventoried (CBOM/CycloneDX cryptography bills of materials, abstraction/config patterns, OpenSSL/provider support status, vendor dependency readiness)? | The agility questions the inspection asks | Q1, Q4, Q5 |
| Q8 | What does migration cost and break (handshake/certificate size and latency measurements, fragmentation/middlebox failures, implementation pitfalls, sequencing patterns from published migrations)? | Cost and risk evidence for plan items | Q4, Q5, Q7 |

Q9, synthesis: dated PQC thresholds for PFCT's measure.md security inspection and review checks, derived from Q1 to Q8, each traced to claims.

## Method

Plan written before searching. One researcher per sub-question, given this README, `DEEP-RESEARCH.md`, `RESEARCH.md`, and its question only. Researchers write notes only (`q1-standards.md` to `q8-costs.md`); the coordinator archives sources centrally into `docs/research/sources/` and merges registers (single-writer rule).

**Prior corpus first.** `docs/research/ui-ux/` Q4 (executed floors), `deep-research-sota/` Q6 (cost identity), and the measure.md security inspection this topic grounds. The archived OWASP source (`src-owasp-llm01`) is the only crypto-adjacent prior source; reuse by id after sha verification by the research gate. No PQC-specific source exists in the archive yet — that absence is this topic's reason to exist.

**Source classes per sub-question** (at least one independent of any vendor):

| Sub-question | Classes |
|---|---|
| Q1 | NIST CSRC primaries (FIPS 203/204/205 pages/PDFs), NIST selection announcements for FN-DSA/HQC status |
| Q2 | NSA CNSA 2.0 suite page, NIST IR 8547, European Commission coordinated roadmap, NCSC guidance — primaries with dates read off the page |
| Q3 | Mosca's theorem primary (paper/talk), peer-reviewed HNDL analyses, standards-body risk guidance |
| Q4 | IETF RFCs/drafts (RFC 9370 et al.), browser/vendor deployment measurements (Cloudflare, Google, Chrome status) labelled vendor where self-reported |
| Q5 | NIST signature standards (shared with Q1, different facet), CA/Browser Forum / IETF LAMPS drafts, HSM vendor support statements labelled vendor |
| Q6 | NIST/NSA guidance on symmetric security levels, peer-reviewed Grover-impact analyses |
| Q7 | CycloneDX CBOM specification (OWASP), OpenSSL release notes, provider/library docs labelled vendor |
| Q8 | Published migration case studies and measurements (CDN/browser rollouts, academic measurement papers) |

**Inclusion.** Primary standards and regulator guidance with dates read off the fetched page; measurements with stated method and date. **Exclusion.** Vendor marketing percentages without method; undated "quantum threat is here" claims as evidence; any timeline asserted without a fetched primary carrying the date.

**Archiving.** `RESEARCH.md` section 4 (raw, markdown, located extracts, sha256, INDEX, registry). Claims land in `docs/research/findings.yaml` as `F-PQC-Q1-01` … after synthesis. Inline URLs in the synthesis per DEEP-RESEARCH.md. No tool-call budget: stopping is evidence-driven.

## Search lanes

Lane 1 (this session): direct known-URL fetches (curl; NIST CSRC, rfc-editor.org, NSA, EC, NCSC, IETF datatracker) and `firecrawl-local scrape` for JS pages. Built-in websearch and Firecrawl cloud search unavailable 2026-12-12/13 (keyless/sign-in walls, logged in ui-ux-viz negatives); keyless RustXNG search was restored and may be used, with snippets treated as leads only — load-bearing claims rest on fetched full text. Each researcher logs queries and fetches verbatim in its note.

## Sources

86 new archived sources (raw bytes, converted markdown, located extracts, sha256 in `docs/research/sources.yaml` and `docs/research/sources/INDEX.md`, ids `src-pqc-q1-*` to `src-pqc-q8-*`). Prior corpus reuse: none load-bearing (no PQC source existed in the archive; OWASP LLM source is adjacent only). Per-question register rows are in `fragments/`; findings `F-PQC-Q1-01` to `F-PQC-Q8-04` (38 claims) are in `docs/research/findings.yaml`.

PRISMA (this topic): 88 candidate URLs fetched centrally from researchers' lists; excluded 2 at screening (NSA CNSA suite page and NSA Dec-2026 press page, HTTP 403 on curl and firecrawl-local — CNSA-dated claims re-scoped to fetched IR 8547/NCSC restatements and capped in F-PQC-Q2-05 `unresolved`); archived 86. Researcher-level negatives (wrong arXiv IDs discarded on title-check, Springer/BugHunters stubs recovered via firecrawl-local, EU PDFs recovered by pdftotext after extension mislabel) are logged in q-notes.

| Question | Sources archived | Independent of vendor? |
|---|---|---|
| Q1 standards | src-pqc-q1-fips203-page/pdf, fips204-page/pdf, fips205-page/pdf, nist-selection-2022, nist-hqc-2025, csrc-hqc-news, ir8545, project-page, selected-algorithms | yes (NIST primaries) |
| Q2 timelines | src-pqc-q2-ir8547-ipd-page/pdf, ir8547-final-page/pdf, eu-recommendation, eu-roadmap-page/pdf, eu-faq-pdf, ncsc-timelines, ncsc-dec2026 | yes (regulators; NSA primary blocked, see Decisions) |
| Q3 HNDL risk | src-pqc-q3-mosca-abs/mirror/etsi, eu-roadmap-pdf (cross-cited), ncsc-whitepaper, cisa-factsheet, bis-leap, tno-handbook, springer-review, harvest-econ-html | yes |
| Q4 hybrid TLS | src-pqc-q4-rfc9370/9954/10024, draft-tls-mlkem, google-kyber-blog, chromium-amazing-bet, cloudflare-pq2025/origins-2023/autokex/docs, mozilla-blog, mind-the-gap | mixed (IETF primaries + labelled vendor + independent measurement) |
| Q5 signatures | src-pqc-q5-rfc9881/9909/9814/10073, draft-fndsa-certs, draft-cose-falcon, draft-cert-binding, draft-tls-mldsa, aws-kms-specs, gcp-kms-algorithms (+ FIPS PDFs cross-cited) | yes (RFCs/FIPS; KMS pages vendor) |
| Q6 symmetric | src-pqc-q6-sp800-57/131a-ipd/107, nist-faq, ncsc-grover-slides, grover/zalka/bht/hamoudi/grassl/jaques/blocki/vickers-hayes abs pages, rfc9106 | yes |
| Q7 agility | src-pqc-q7-cbom-guide/page, openssl35-notes/provider, sp1800-38b (draft), boringssl-mlkem, aws-pqkeys/pqtls, gcp-pqc-insights/kem-blog, azure-keytypes, thales-luna | mixed (CycloneDX/OpenSSL primaries; KMS vendor) |
| Q8 costs | src-pqc-q8-cloudflare-sizing/pqall/pq2024, chromium-kyber-2023, google-bughunters, madweb-2024, kyberslash (+ RFC9954/9370, mind-the-gap cross-cited) | mixed (independent measurement + labelled vendor) |

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| Dated reference horizons in measure.md: discovery/inventory 2028-class, high-risk (≥10-yr confidentiality) hybrid key establishment on the 2030 horizon, deprecated after 2030 / disallowed after 2035 completion (IR 8547 final) | F-PQC-Q2-01 to Q2-04, F-PQC-Q3-03 | Undated "plan your migration" advice | NIST/EU/NCSC publish revised dates (named re-review trigger) |
| CNSA-specific dates recorded `unresolved` (snippet-verified only) — NSA primaries blocked (403) on curl, firecrawl-local and read_page; claims rest on fetched IR 8547/NCSC restatements for the shared 2030/2035 horizons | F-PQC-Q2-05 | Citing NSA snippets as archived primaries; dropping CNSA entirely | Primary bytes archived (browser/manual capture), then status upgrades |
| Symmetric guidance: no transition expected for AES/SHA at ≥128-bit classical (IR 8547); CNSA AES-256/SHA-384 treated as NSS margin, not a universal requirement; SHA-1/224-bit flagged as current classical findings | F-PQC-Q6-01, F-PQC-Q6-04 | Mandating AES-256 everywhere "for quantum" | NIST guidance changes |
| Hybrid-first sequencing as the evaluation expectation (key establishment hybrid now where long-lived data flows; certificates via parallel chains, not composite-by-default given the SUF-CMA reduction and 10 kB cliff) | F-PQC-Q4-03, F-PQC-Q5-03, F-PQC-Q8-01, F-PQC-Q8-02 | Big-bang PQC-only cutover; composite certificates as default | Pure-PQ TLS defaults ship (none fetched) |
| CBOM as the inventory schema (variant-level, provides≠uses, lifecycle + provider pin + owner path); validate family↔primitive↔OID when consuming CBOMs (guide's own example mislabels ML-KEM-768) | F-PQC-Q7-01, F-PQC-Q7-02 | Free-text crypto lists | CycloneDX supersedes the model |

## Rejected options

- **RFC 9370 as "the TLS hybrid RFC":** it is IKEv2 (May 2023); TLS authority is RFC 9954/10024 — citing 9370 for TLS would be a category error the review brief must not inherit (F-PQC-Q4-01).
- **Composite certificates as the default hybrid shape:** RFC 10073 states no quantum SUF-CMA, and the 10 kB congestion cliff punishes single-chain size — parallel chains / related-certificates binding are the recorded alternatives (F-PQC-Q5-03, F-PQC-Q8-01).
- **AES-128 panic:** the Grover iteration headline understates fault-tolerant cost by 22–54 bits in fetched costings; AES-128 is not a quantum finding (F-PQC-Q6-02).

## Negative results

Not fetched after named attempts (2026-12-13): NSA CNSA suite page and press page (403 to curl, firecrawl-local; PDFs non-text to read_page) — CNSA-dated claims capped `unresolved` (F-PQC-Q2-05); OpenID Cross-App Access normative spec (curl empty + scrape timeout; XAA claims vendor-reported only, Q2 note); no fetched source measures actual adversary harvest archives, a complete quantum Argon2/scrypt/bcrypt circuit, wild rug-pull-style PQC failure rates, or any pure-PQ TLS default deployment. EU PDFs initially mis-saved as .html (0-char conversions) and recovered via pdftotext; Springer and BugHunters stubs recovered via firecrawl-local. Search lanes: direct canonical fetches + firecrawl-local; keyless RustXNG used for discovery only.

## Citation discharge

```
Requirement: data with confidentiality lifetime >=10 years is high-risk and should complete PQC key-establishment migration by end-2030 (EU roadmap via src-pqc-q2-eu-roadmap-pdf; NCSC 2028/2031/2035 via src-pqc-q2-ncsc-timelines; IR 8547 deprecate-after-2030 via src-pqc-q2-ir8547-final-pdf).
Conditions: (1) platform holds data whose secrecy must outlive ~10 years; (2) that data transits/stores under quantum-vulnerable key establishment.
Discharge: PFCT-evaluated platforms with long-lived confidential data meet (1) by classification and (2) wherever the crypto inventory shows classical-only key exchange — both decidable from aim.md inventory + flows.
Derivation: measure.md security inspection now records adopted migration dates against the 2028/2030/2035 reference horizons; absence of dates for in-scope data is a named gap with a plan item, never a pass.
Stop: symmetric-only data (AES-256/SHA-384 at rest with no vulnerable key exchange wrapping it) does not trigger this requirement (F-PQC-Q6-01).
```

```
Requirement: hybrid key establishment is deployable now with measured cost near zero at median (independent longitudinal median delta 0 ms; src-pqc-q4-mind-the-gap) while certificate size hits a ~10 kB congestion cliff (src-pqc-q8-cloudflare-sizing).
Conditions: (1) TLS-terminating or TLS-originating surface; (2) long-lived confidential data in transit.
Discharge: PFCT platforms with (1)(2) can adopt hybrid groups today; certificates follow via parallel chains, not composite-by-default (F-PQC-Q5-03 SUF-CMA reduction).
Derivation: measure.md sequencing expectation is hybrid key exchange first, certificates later — matching every published migration fetched (F-PQC-Q8-02).
Stop: pure-PQ-only defaults do not exist in fetched evidence (F-PQC-Q8-04); do not require them.
```

```
Requirement: X+Y>Z exposure test (Mosca; src-pqc-q3-mosca-mirror): shelf-life X plus migration time Y exceeding collapse time Z means already-compromised.
Conditions: (1) X estimable per data class; (2) Y estimable per system (inventory+agility+rollout).
Discharge: the crypto inventory (Q7) supplies Y's inputs; data classification supplies X; Z is taken from regulator bands (10-16 yr) not estimated per system.
Derivation: every long-lived data class gets an explicit X+Y vs Z-band statement in aim.md; X>=20 classes fail across the whole band and are first in the migration queue (F-PQC-Q3-02).
Stop: Z is a policy band, not a prediction; the test orders work, it does not date the collapse.
```

## Depth review

| Axis | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Synthesis |
|---|---|---|---|---|---|---|---|---|---|
| Specificity | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Independence | 3 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 |
| Corroboration | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Contradiction | 2 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 |
| Completeness | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Actionability | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |

**Weakest claim.** F-PQC-Q2-05 (CNSA 2.0 dates) rests on search-index snippets of NSA primaries that are 403-blocked to every archiving lane tried; it is registered `unresolved` and no protocol threshold rests solely on it (2030/2035 horizons are corroborated by fetched IR 8547/EU/NCSC primaries).

**What would change the conclusion.** Archiving the NSA primaries (browser/manual capture) upgrades Q2-05; a shipped pure-PQ TLS default would change the sequencing expectation in F-PQC-Q8-04.

**Not checked.** OpenID XAA normative spec (unfetchable); complete quantum KDF circuits (none exist in fetched literature); adversary archive measurements (none published); HSM firmware beyond fetched vendor pages.

**Fixed during research.** EU Recommendation date corrected (11 Apr 2024, not Oct 2024 — hypothesis falsified by EUR-Lex text); RFC 9370 re-scoped from TLS to IKEv2 after title-check; RFC 9881's internal 2592-vs-2602 size inconsistency recorded and cited at 2592; CBOM guide's own ML-KEM-768 family mislabel caught and recorded as a consumption-validation rule.

## Independent review

`REVIEW.md` (2026-12-13): verdict "sound with repairs". 18 numeric claims checked hostilely against extracts/markdown (56/56 passages verbatim, registry clean); 11 defects repaired, chiefly re-archiving the Grassl full text (abstract-only capture had left the §Q6 costing numbers unverifiable), relocating the RFC 10073 SUF-CMA passage, relabelling BHT exponents as derived arithmetic, correcting the Google +4% and +9 kB source mappings, registering the CNSA symmetric table as its own unresolved claim with proxy provenance named, and de-overstating two measure.md horizons. Residual: CNSA primaries remain unarchived (403 on every lane); no threshold rests on them alone.

## Status

Plan written 2026-12-13. Protocol decision (owner direction) already landed: cryptographic inventory, HNDL exposure, and crypto-agility are required elements of the measure.md security inspection (commit e5f9362). This research grounds its dated thresholds; measure.md gains specific dates only where Q2/Q9 evidence carries them. Research executed 2026-12-13: notes `q1-standards.md` to `q8-costs.md`, `SYNTHESIS.md`, registers merged into `docs/research/sources.yaml`/`findings.yaml` (86 sources, 38 claims). Dated thresholds applied to `prompts/measure.md`. Independent review: `REVIEW.md`.
