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

## Status

Plan written 2026-12-13. Protocol decision (owner direction) already landed: cryptographic inventory, HNDL exposure, and crypto-agility are required elements of the measure.md security inspection (commit e5f9362). This research grounds its dated thresholds; measure.md gains specific dates only where Q2/Q9 evidence carries them. Researcher notes: `q1-standards.md` to `q8-costs.md`, in progress. Synthesis: `SYNTHESIS.md`.
