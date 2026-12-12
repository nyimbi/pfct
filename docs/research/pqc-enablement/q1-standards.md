# Q1 — What NIST standardized: FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA, and the status of FN-DSA (FALCON) and the backup KEM HQC

Research dates: 2026-12-13 (fetches). Topic plan: `docs/research/pqc-enablement/README.md`, row Q1.
Coordinator note: sources are **not** archived under `docs/research/sources/` by this researcher (per tasking); local fetch copies were held in scratch (`/private/var/folders/0h/mzc1c7hn3jl7k77x5pc2bx4r0000gp/T/opencode/q1/`) during the session and their sha256/byte counts are recorded in §Quantities for central archiving.

## Question and framing

**Question (one sentence).** What exactly did NIST standardize in FIPS 203/204/205 (parameter sets, security categories, key/ciphertext/signature sizes where stated), and what is the current status of FN-DSA (FALCON, planned FIPS 206) and the backup KEM selection HQC, per NIST primaries?

**Framings considered.**
1. *Catalogue only* — list the three FIPS with sizes and stop. Rejected as the sole framing: the topic plan's Q1 explicitly also asks for FN-DSA/HQC *status*, and a catalogue that calls FALCON "standardized" because it was selected in 2022 would be false.
2. *Status-at-a-date* — for each algorithm, state (a) standardized-final, (b) selected/under standardization, or (c) not selected, each pinned to a dated primary. **Chosen.** It matches the plan ("status of FN-DSA/FALCON and the HQC backup KEM selection") and forces the selected-vs-standardized distinction that PFCT's dated thresholds (Q9) depend on.
3. *Submission parameters for unstandardized algorithms* — e.g. FALCON/HQC sizes from round-3/4 submissions. Rejected for load-bearing claims: no FIPS exists for either, so submission sizes are not NIST-standardized quantities. Recorded only as a gap.

**Hidden assumptions made explicit.** "Standardized" means a final FIPS published by NIST, not selected in the PQC process, not drafted, and not specified by the submitting team. Dates are only asserted where read on a fetched page. The nvlpubs.nist.gov PDFs are treated as NIST primaries: the CSRC pages for FIPS 203/205 link the same DOI (`https://doi.org/10.6028/NIST.FIPS.203`, `…205`) as the publication, and the PDFs carry the NIST front matter ("Published: August 13, 2024 / Effective: August 13, 2024").

**Decision this informs.** Q9's dated PFCT thresholds: which algorithms may be *required now* (final FIPS 203/204/205) versus *planned/recorded* (FN-DSA, HQC).

## Search lanes

All fetches logged verbatim. Lane order attempted: direct known-URL `curl` (Lane 1-style known-URL fetch per topic README) → RustXNG search for leads → `firecrawl-local scrape` for CSRC 503s. Web snippets were treated as leads only; every load-bearing claim below rests on fetched full text.

| # | Lane / tool | Exact query or URL | Date | Result |
|---|---|---|---|---|
| 1 | curl | `https://csrc.nist.gov/pubs/fips/203/final` | 2026-12-13 | HTTP 503 (1221 bytes, Cloudflare "No server is available") on try 1; HTTP 200 (45957 bytes) on retry with browser UA — saved as `203-final2.html` |
| 2 | curl | `https://csrc.nist.gov/pubs/fips/204/final` | 2026-12-13 | HTTP 503 twice, then HTTP 200 (44674 bytes) on a later retry loop — saved as `204-final3.html` |
| 3 | curl | `https://csrc.nist.gov/pubs/fips/205/final` | 2026-12-13 | HTTP 200 (43782 bytes) first try — saved as `205-final.html` |
| 4 | curl | `https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf` | 2026-12-13 | HTTP 200, 1252341 bytes, PDF 1.7, 56 pp. |
| 5 | curl | `https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf` | 2026-12-13 | HTTP 200, 3291746 bytes, PDF 1.7, 65 pp. |
| 6 | curl | `https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf` | 2026-12-13 | HTTP 200, 1055752 bytes, PDF 1.6, 61 pp. |
| 7 | RustXNG search | `site:nist.gov HQC selected backup KEM NIST March 2025` | 2026-12-13 | 5 hits; rank 1 = NIST news 2025-03-11 HQC article; rank 3 = CSRC HQC news. Used as leads to exact URLs, then fetched in full (rows 9–10). |
| 8 | RustXNG search | `site:csrc.nist.gov FN-DSA FALCON standard draft status` | 2026-12-13 | **Negative:** 5 junk hits (association football, military draft status, DSA-110 array…), no NIST result. |
| 9 | curl | `https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption` | 2026-12-13 | HTTP 200, 94376 bytes. Page date read: March 11, 2025. |
| 10 | curl | `https://csrc.nist.gov/news/2025/hqc-announced-as-a-4th-round-selection` | 2026-12-13 | HTTP 200, 36568 bytes. Page date read: March 11, 2025 (footer: Created March 07, 2025, Updated September 02, 2025). |
| 11 | curl | `https://csrc.nist.gov/pubs/ir/8545/final` | 2026-12-13 | HTTP 200, 49444 bytes. "Date Published: March 2025" read on page. |
| 12 | curl | `https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization/selected-algorithm-standards` | 2026-12-13 | 4× HTTP 503, then HTTP 404 "Page Not Found" (35371 bytes) on retries — URL no longer exists (moved; see row 16). |
| 13 | curl | `https://csrc.nist.gov/pubs/fips/206/ipd` | 2026-12-13 | One HTTP 404 among repeated HTTP 503s (6 tries). No IPD content retrieved at the expected URL. |
| 14 | curl | `https://www.nist.gov/news-events/news/2022/07/nist-announces-first-four-quantum-resistant-cryptographic-algorithms` | 2026-12-13 | HTTP 200, 94694 bytes. Page date read: July 5, 2022. |
| 15 | curl | `https://csrc.nist.gov/projects/post-quantum-cryptography` | 2026-12-13 | HTTP 200, 60894 bytes. Footer read: "Created January 03, 2017, Updated December 10, 2026". |
| 16 | curl | `https://csrc.nist.gov/Projects/post-quantum-cryptography/post-quantum-cryptography-standardization/selected-algorithms` | 2026-12-13 | HTTP 200, 58065 bytes (URL taken from hrefs on the row-15 page). Footer: Updated December 10, 2026. |
| 17 | curl | `https://csrc.nist.gov/pubs/fips/206/final` | 2026-12-13 | HTTP 404 first try. No final FIPS 206 at the expected URL. |
| 18 | curl | `https://csrc.nist.gov/csrc/media/presentations/2025/nist-pqc-project/nist_pqc_the_road_ahead-moody_1.1.pdf` | 2026-12-13 | HTTP 200, 2006493 bytes, 17 pp. (URL from RustXNG lead; fetched in full.) |
| 19 | curl | `https://nvlpubs.nist.gov/nistpubs/ir/8545/nist.ir.8545.pdf` (guessed) | 2026-12-13 | HTTP 404 (HTML). Guessed IR 8545 PDF URL wrong; IR 8545 was used via its CSRC page (row 11) instead. |
| 20 | firecrawl-local | `firecrawl-local scrape https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization/selected-algorithm-standards` | 2026-12-13 | `statusCode 503`, `blocked:true`; warning that Firecrawl cloud needs sign-in (VPN/proxy IP). No content. |
| 21 | firecrawl-local | `firecrawl-local scrape https://csrc.nist.gov/pubs/fips/206/ipd` | 2026-12-13 | Same 503/blocked result. No content. |
| 22 | RustXNG search | `"FN-DSA" FALCON NIST standardize signature` | 2026-12-13 | Leads only: third-party trackers (hadamard.com, photondispatch.com) claim no FIPS 206 draft published as of Sep–Nov 2026. **Not used as load-bearing evidence** (not fetched in full; status instead rests on rows 13, 15–17). |
| 23 | RustXNG search | `NIST announces FIPS 203 204 205 August 13 2024 ML-KEM ML-DSA SLH-DSA` | 2026-12-13 | Leads: CSRC news 2024-08-13 and Federal Register item. CSRC dates corroborated rows 1–6; Federal Register full text not obtained (row 24). |
| 24 | curl | `https://www.federalregister.gov/documents/2024/08/14/2024-17956/announcing-issuance-of-federal-information-processing-standards-fips-fips-203-module-lattice-based` | 2026-12-13 | HTTP 200 but body is a CAPTCHA/"potential automated request" page (1182 chars of text). **Negative:** Federal Register text not retrievable from this machine. |

PDF text extraction: `pdftotext -layout` (poppler) on the three FIPS PDFs and the Moody deck; all table locators below refer to that extraction of the fetched bytes.

## Findings

Kind `regulator` = NIST primary (base credibility 0.90 per DEEP-RESEARCH.md §4). "Date as read" = the date printed on the fetched page/PDF, never a metadata guess.

| # | Claim | Source title | Exact URL | Kind (guess) | Locator (+ date as read) |
|---|---|---|---|---|---|
| F1 | FIPS 203 (ML-KEM) was published and effective **August 13, 2024**; CSRC Document History: "08/24/23: FIPS 203 (Draft) 08/13/24: FIPS 203 (Final)". | FIPS 203, Module-Lattice-Based Key-Encapsulation Mechanism Standard \| CSRC | https://csrc.nist.gov/pubs/fips/203/final | regulator | Header block: "Date Published: August 13, 2024"; closing "Document History" block (date as read: August 13, 2024) |
| F2 | FIPS 203 PDF front matter: "Published: August 13, 2024 / Effective: August 13, 2024", DOI 10.6028/NIST.FIPS.203. PDF metadata subject notes "[8/22/24 minor corrections]". | Module-Lattice-Based Key-Encapsulation Mechanism Standard (PDF) | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf | regulator | Front-matter pages (Published/Effective lines); PDF/XMP subject string (minor corrections dated 8/22/24 as read) |
| F3 | ML-KEM has **three approved parameter sets**: ML-KEM-512, ML-KEM-768, ML-KEM-1024 (n=256, q=3329; k=2/3/4; required RBG strength 128/192/256 bits). | FIPS 203 (PDF), §8 | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf | regulator | §8 "Parameter Sets", Table 2 "Approved parameter sets for ML-KEM" (p. 39 of PDF) |
| F4 | ML-KEM sizes (bytes): encapsulation key 800/1184/1568, decapsulation key 1632/2400/3168, ciphertext 768/1088/1568, shared secret 32 (all sets), for 512/768/1024 respectively. | FIPS 203 (PDF), §8 | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf | regulator | §8, Table 3 "Sizes (in bytes) of keys and ciphertexts of ML-KEM" (p. 39) |
| F5 | ML-KEM security categories: ML-KEM-512 claimed **category 1**, ML-KEM-768 **category 3**, ML-KEM-1024 **category 5**; NIST "recommends using ML-KEM-768 as the default parameter set". | FIPS 203 (PDF), §8 | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf | regulator | §8 text following Table 3: "Concretely, ML-KEM-512 is claimed to be in security category 1…" and "Selecting an appropriate parameter set" paragraph (p. 40) |
| F6 | The live FIPS 203 CSRC page carries a Planning Note dated **11/17/2025**: "We've identified an issue that will be corrected in a future update/revision of this publication" (errata spreadsheet under Documentation). The fetched PDF is still the Aug-2024 text. | FIPS 203 \| CSRC | https://csrc.nist.gov/pubs/fips/203/final | regulator | Header block below "Date Published: August 13, 2024": "Planning Note (11/17/2025)" (date as read: 11/17/2025) |
| F7 | FIPS 204 (ML-DSA) was published **August 13, 2024**; Document History "08/24/23: FIPS 204 (Draft) 08/13/24: FIPS 204 (Final)"; PDF front matter "Published: August 13, 2024 / Effective: August 13, 2024". Live page carries a Planning Note dated **07/31/2026** referencing an errata (potential updates) spreadsheet. | FIPS 204, Module-Lattice-Based Digital Signature Standard \| CSRC; FIPS 204 (PDF) | https://csrc.nist.gov/pubs/fips/204/final ; https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf | regulator | CSRC header + Document History; PDF front matter; Planning Note "(7/31/26) See the errata…" (dates as read) |
| F8 | ML-DSA has **three approved parameter sets**: ML-DSA-44, ML-DSA-65, ML-DSA-87 (names encode (k,l) dimensions of matrix A: (4,4)/(6,5)/(8,7); q=8380417 for all). | FIPS 204 (PDF), §4 | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf | regulator | §4 "Parameter Sets", Table 1 "ML-DSA parameter sets" (p. 15) |
| F9 | ML-DSA sizes (bytes): ML-DSA-44 private 2560 / public 1312 / signature 2420; ML-DSA-65 4032 / 1952 / 3309; ML-DSA-87 4896 / 2592 / 4627. (Private key may instead be stored as the 32-byte seed ξ.) | FIPS 204 (PDF), §4 | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf | regulator | §4, Table 2 "Sizes (in bytes) of keys and signatures of ML-DSA" (p. 16) and following paragraph on the 32-byte seed |
| F10 | ML-DSA security categories: ML-DSA-44 claimed **category 2**, ML-DSA-65 **category 3**, ML-DSA-87 **category 5** (Table 1 "Claimed security strength" row agrees). Caveat: if ML-DSA-44's RBG has <192 bits of security, "the claimed security strength of ML-DSA-44 is reduced from category 2 to category 1". | FIPS 204 (PDF), §§3.6.1, 4 | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf | regulator | §4 text "Concretely, the parameter set ML-DSA-44 is claimed to be in security strength category 2…" (p. 15); §3.6.1 "Randomness Generation" (p. 12) |
| F11 | FIPS 205 (SLH-DSA) was published **August 13, 2024** ("Date Published: August 13, 2024"; PDF "Published/Effective: August 13, 2024"); based on SPHINCS+, selected in the NIST PQC process. No planning/errata note was present on the fetched page. | FIPS 205, Stateless Hash-Based Digital Signature Standard \| CSRC; FIPS 205 (PDF) | https://csrc.nist.gov/pubs/fips/205/final ; https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf | regulator | CSRC header block + Abstract; PDF front matter (date as read: August 13, 2024) |
| F12 | SLH-DSA approves **12 parameter sets**: SHA2 and SHAKE instantiations of six (n, signature-size) rows — 128s, 128f, 192s, 192f, 256s, 256f. Public-key sizes: 32 bytes (n=16), 48 (n=24), 64 (n=32). Signature sizes (bytes): 128s **7856**, 128f **17088**, 192s **16224**, 192f **35664**, 256s **29792**, 256f **49856** (identical across SHA2/SHAKE for the same row). | FIPS 205 (PDF), §11 | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf | regulator | §11 opening text + Table 2 "SLH-DSA parameter sets" (p. 43): "This standard approves 12 parameter sets for use with SLH-DSA" |
| F13 | SLH-DSA security categories: n=16 sets claimed **category 1**, n=24 **category 3**, n=32 **category 5**, under EUF-CMA with each key pair signing at most 2^64 messages. Only the 12 'simple' parameter sets of the 36 defined in the SPHINCS+ submission are approved. | FIPS 205 (PDF), §11 | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf | regulator | §11 text "Concretely, the parameter sets with n = 16 are claimed to be in security category 1…" (p. 44); §11 footnote 20/22 and closing paragraph "approves the use of only 12 of the 36 parameter sets" |
| F14 | On **July 5, 2022** NIST announced the first four PQC selections: CRYSTALS-Kyber (→ML-KEM), CRYSTALS-Dilithium (→ML-DSA), FALCON, SPHINCS+ (→SLH-DSA); "NIST recommends CRYSTALS-Dilithium as the primary algorithm, with FALCON for applications that need smaller signatures than Dilithium can provide". | NIST Announces First Four Quantum-Resistant Cryptographic Algorithms | https://www.nist.gov/news-events/news/2022/07/nist-announces-first-four-quantum-resistant-cryptographic-algorithms | regulator | Dateline "July 5, 2022"; "For digital signatures…" paragraph (date as read: July 5, 2022) |
| F15 | FN-DSA/FALCON is **selected but not standardized**: the NIST PQC project page (Updated December 10, 2026) says "the Falcon digital signature algorithm and HQC key encapsulation mechanism were selected for ongoing standardization; that process is underway", and the Selected Algorithms page (Updated December 10, 2026) lists "FALCON (2022) — FIPS coming soon". Fetches of `…/pubs/fips/206/ipd` (one HTTP 404 among 503s) and `…/pubs/fips/206/final` (HTTP 404) on 2026-12-13 found no draft or final FIPS 206 at the expected URLs. | Post-Quantum Cryptography (project page); Selected Algorithms | https://csrc.nist.gov/projects/post-quantum-cryptography ; https://csrc.nist.gov/Projects/post-quantum-cryptography/post-quantum-cryptography-standardization/selected-algorithms | regulator | Project page "Ongoing PQC Standardization Process" passage + footer "Updated December 10, 2026"; Selected Algorithms signature table row "FALCON (2022) FIPS coming soon" (dates as read) |
| F16 | NIST's September-2025-vintage internal roadmap deck still describes FN-DSA as "Draft FIPS 206 (Based on FALCON) … Under development • (hopefully soon)" and lists next step "FIPS 206 – soon". (The deck's title slide carries an internal "Tuesday, October 3rd, 2023" template date, but its body references SP 800-227 published September 18, 2025; the file is served from CSRC's `presentations/2025/` path — treat the deck's vintage as 2025, the title-slide date as an artifact. Flagged, not relied on for any date claim.) | NIST PQC: The Road Ahead (Moody deck, PDF) | https://csrc.nist.gov/csrc/media/presentations/2025/nist-pqc-project/nist_pqc_the_road_ahead-moody_1.1.pdf | regulator | Slide "The First Set of NIST PQC Standards", FN-DSA column; closing "Next steps" list (no date relied on) |
| F17 | On **March 11, 2025** NIST selected **HQC** as the backup KEM to ML-KEM ("will serve as a backup for ML-KEM, the main algorithm for general encryption"; "HQC is based on different math than ML-KEM" — error-correcting codes vs structured lattices; "HQC is not intended to take the place of ML-KEM"). It was the only fourth-round algorithm selected for standardization (over BIKE; Classic McEliece not selected). | NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption; HQC Announced as a 4th Round Selection | https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption ; https://csrc.nist.gov/news/2025/hqc-announced-as-a-4th-round-selection | regulator | nist.gov lede + "Present and Future Standards" passage (date as read: March 11, 2025); CSRC news body: "NIST has selected HQC for standardization… explains why HQC was chosen over BIKE and why Classic McEliece was not selected" |
| F18 | HQC standardization was **planned, not published**, as of the March 11, 2025 announcement: "NIST plans to issue a draft standard incorporating the HQC algorithm in about a year, with a finalized standard expected in 2027"; CSRC version: draft for public comment, then "the final version will be published in approximately two years". The Selected Algorithms page (Updated December 10, 2026) still lists "HQC (2025) — FIPS coming soon". | NIST Selects HQC… (nist.gov); Selected Algorithms | https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption ; https://csrc.nist.gov/Projects/post-quantum-cryptography/post-quantum-cryptography-standardization/selected-algorithms | regulator | nist.gov lede + "Present and Future Standards" passage (March 11, 2025 plan dates as read); Selected Algorithms KEM table row "HQC (2025) FIPS coming soon" (Updated December 10, 2026) |
| F19 | NIST IR 8545 (Status Report on the Fourth Round…, Date Published: March 2025) is the rationale document for the HQC selection: "The only key-establishment algorithm that will be standardized is HQC". | IR 8545 \| CSRC | https://csrc.nist.gov/pubs/ir/8545/final | regulator | Header "Date Published: March 2025" + Abstract passage (date as read: March 2025) |
| F20 | The same March 11, 2025 announcement said of FALCON: "A draft of the fourth standard, built around the FALCON algorithm… will be released shortly as FIPS 206" — a plan statement that, per F15, had still not produced a published draft at the expected CSRC URL as of the December 10, 2026 page update (see Contradictions). | NIST Selects HQC… (nist.gov) | https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption | regulator | "Present and Future Standards" passage (date as read: March 11, 2025) |
| F21 | Security-category semantics (shared across FIPS 203/204/205): a category claim means breaking the scheme takes at least as much computation as breaking a generic block cipher/hash of the prescribed size "under any realistic model of computation" — categories 1–5 were defined in the original NIST Call for Proposals and are explained in SP 800-57 Part 1. The Moody deck's level table maps I→AES-128 key search, II→SHA-256 collision search, III→AES-192, IV→SHA-384, V→AES-256. | FIPS 203 §8 / FIPS 204 §4 / FIPS 205 §11 (PDFs); Moody deck | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf ; https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf ; https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf ; https://csrc.nist.gov/csrc/media/presentations/2025/nist-pqc-project/nist_pqc_the_road_ahead-moody_1.1.pdf | regulator | §8/§4/§11 "Using this approach, security strength is not described by a single number…" passages; deck slide "The NIST PQC 'Competition'", Level I–V table |

## Theory

Only the theory needed to *read* the standards correctly (DEEP-RESEARCH.md stage 5 grounding); full treatment belongs to Q3/Q6.

- **Security categories are relative, not bit-lengths.** All three FIPS disclaim a single "bits of security" number (F21). Category c ∈ {1,…,5} asserts: resources to break ≥ resources to break the reference primitive (AES-128 exhaustive search for cat. 1, SHA-256 collision search for cat. 2, AES-192 for cat. 3, SHA-384 collision search for cat. 4, AES-256 for cat. 5 — deck mapping, F21), estimated under any realistic computation model. Boundary condition stated in the FIPS themselves: different cost models (gate count vs. depth vs. memory) change the estimate; the claim is a floor, not a measurement. Worked instance: ML-KEM-768 (cat. 3) is *claimed* ≥ AES-192 key-search hardness while its Table 2 "required RBG strength" is 192 bits — the two 192s are different quantities (category reference vs. randomness-generation strength) and must not be conflated in PFCT thresholds.
- **ML-KEM security rests on Module-LWE** (FIPS 203 abstract: "security … related to the computational difficulty of the Module Learning with Errors problem"), with IND-CCA2-style KEM security via the Fujisaki–Okamoto transform in the underlying K-PKE. Decapsulation failure rates are a security parameter (FIPS 203 §5 discusses them); not reproduced here — Q4/Q8 territory.
- **ML-DSA rests on Module-LWE/Module-SIS** (Fiat–Shamir lattice signatures, FIPS 204 §§4–6); repetition counts in Table 1 (expected signing-loop repetitions 4.25/5.1/3.85) are correctness/performance properties of the rejection-sampling loop, not security parameters.
- **SLH-DSA security is hash-only and usage-bounded**: categories hold under EUF-CMA only while each key pair signs ≤ 2^64 messages (F13). The FIPS quantifies: at 10^10 signatures/second, 2^64 messages would take "over 58 years" (FIPS 205 §11 fn. 22, as read). Message-bound signatures are *not* guaranteed by EUF-CMA: for all sets except 128f, a collision on H_msg is expected to cost less than the claimed category, so applications needing that property must account for it or apply the BUFF transform (FIPS 205 §11, p. 44). This is a genuine conformance-relevant boundary, not boilerplate.
- **Diversity rationale**: the portfolio deliberately mixes hardness assumptions — MLWE lattices (ML-KEM, ML-DSA), hash functions (SLH-DSA, stateless, no tracked state — FIPS 205 abstract), NTRU-lattice hash-and-sign (FN-DSA, per the Moody deck), error-correcting codes (HQC, F17). NIST's stated reason for backups is assumption diversity: SPHINCS+ in 2022 "based on a different math approach than all three of NIST's other selections" (F14); HQC in 2025 likewise (F17).

## Contradictions

1. **Effective-date wobble (unresolved, snippet-only).** A RustXNG snippet of the Federal Register notice (search lane 23) stated FIPS 203/204/205 "are effective on August 14, 2024", while all three fetched FIPS PDFs print "Effective: August 13, 2024" (F2/F7/F11). The Federal Register full text could not be fetched (CAPTCHA wall, lane 24), so the snippet is lead-grade only. Resolution for Q9: cite the PDFs' August 13, 2024 (fetched primaries); record the discrepancy here rather than silently averaging. *Evidence that would settle it:* the Federal Register document text via its API, or the `govinfo` PDF.
2. **FIPS 206 timeline vs. outcome.** NIST's March 11, 2025 announcement: the FALCON/FIPS 206 draft "will be released shortly" (F20). NIST's pages updated December 10, 2026 still say "FIPS coming soon" (F15), and no draft/final appeared at the expected CSRC URLs on 2026-12-13. These are not contradictory facts — the first was a plan with an implicit short horizon, the second is the later observed state — but any PFCT text written from the March 2025 announcement alone ("FIPS 206 imminent") would now be wrong. The September-2025 deck (F16) already hedges ("hopefully soon", "FIPS 206 – soon" as a next step).
3. **ML-DSA-44 category is conditional.** §4/Table 1 claim category 2 (F10), but §3.6.1 reduces the claim to category 1 if the RBG strength is in [128, 192) bits. A threshold that cites "ML-DSA-44 = category 2" without the RBG condition overstates the standard. (Internal tension in one document, both sides cited — by design of the standard, not an error.)
4. **SLH-DSA category vs. message-bound property.** Category claims (F13) are EUF-CMA claims; the same section warns collision-finding on H_msg undercuts the claimed category for all but the 128f sets if the application needs message-bound signatures. Two readings of "category 5 SLH-DSA" exist depending on the property required — PFCT must say which it means.
5. **Errata drift.** FIPS 203/204 were "final" on August 13, 2024, the PDFs already carry "[8/22/24 minor corrections]" (F2), and the live CSRC pages now carry planning notes (F6: 11/17/2025; F7: 07/31/2026) promising a future revision. "Final" here means *stable enough to implement against*, not *frozen forever*; Q9 thresholds should cite the FIPS numbers with the Aug 2024 dates and let the errata spreadsheets be a monitoring trigger.

No vendor-vs-independent contradiction was sought for Q1 beyond NIST primaries (per plan, Q1's classes are NIST primaries only); contradiction axis is therefore scored on internal/document-vs-document tensions above.

## Gaps

- **FN-DSA parameter sets/sizes are unknown from NIST primaries** because no FIPS 206 draft was published at the expected URL as of fetch date. FALCON submission sizes (from the round-3 package linked on the Selected Algorithms page) were deliberately not harvested: they are not NIST-standardized numbers. *Trigger:* publication of the FIPS 206 IPD on CSRC — re-open Q1 then.
- **HQC parameter sets/sizes likewise**: no draft standard exists yet (F18); IR 8545's rationale was read only at abstract level on its CSRC page (the PDF fetch at a guessed URL 404'd, lane 19). HQC sizes from the submission are not asserted.
- **Errata contents unknown**: the FIPS 203/204 errata spreadsheets linked from the CSRC pages were not fetched; whether any erratum touches a Table 2/3 size or category is unchecked. *Trigger:* errata publication on the FIPS pages; coordinator may fold this into the central archive pass.
- **SP 800-230 extra SLH-DSA sets**: FIPS 205 fn. 20 points to additional approved SLH-DSA parameter sets in SP 800-230 (draft at FIPS publication) with tighter signature-count limits. Out of Q1 scope (status/sizes of the FIPS itself complete), flagged for Q5.
- **Federal Register effective-date text** unverified (Contradiction 1).

## Quantities

All sizes in bytes, transcribed from the fetched PDFs (Tables cited in §Findings). Dates are as read on the fetched pages, with fetch date 2026-12-13.

### ML-KEM (FIPS 203, published/effective August 13, 2024)

| Parameter set | Security category | Encapsulation key | Decapsulation key | Ciphertext | Shared secret |
|---|---|---|---|---|---|
| ML-KEM-512 | 1 | 800 | 1632 | 768 | 32 |
| ML-KEM-768 (NIST-recommended default) | 3 | 1184 | 2400 | 1088 | 32 |
| ML-KEM-1024 | 5 | 1568 | 3168 | 1568 | 32 |

### ML-DSA (FIPS 204, published/effective August 13, 2024)

| Parameter set | Security category | Private key | Public key | Signature |
|---|---|---|---|---|
| ML-DSA-44 | 2 (drops to 1 if RBG < 192 bits) | 2560 | 1312 | 2420 |
| ML-DSA-65 | 3 | 4032 | 1952 | 3309 |
| ML-DSA-87 | 5 | 4896 | 2592 | 4627 |

### SLH-DSA (FIPS 205, published/effective August 13, 2024) — SHA2 and SHAKE rows share sizes

| Parameter sets | n | Security category | Public key | Signature |
|---|---|---|---|---|
| SLH-DSA-…-128s | 16 | 1 | 32 | 7856 |
| SLH-DSA-…-128f | 16 | 1 | 32 | 17088 |
| SLH-DSA-…-192s | 24 | 3 | 48 | 16224 |
| SLH-DSA-…-192f | 24 | 3 | 48 | 35664 |
| SLH-DSA-…-256s | 32 | 5 | 64 | 29792 |
| SLH-DSA-…-256f | 32 | 5 | 64 | 49856 |

### Timeline quantities (dates as read)

| Event | Date (as read) | Source locator |
|---|---|---|
| FIPS 203/204/205 drafts | 08/24/23 | CSRC Document History (F1/F7) |
| FIPS 203/204/205 final, published & effective | August 13, 2024 | PDF front matter + CSRC headers (F2/F7/F11) |
| Minor corrections to 203/204 PDFs | 8/22/24 | PDF metadata subject (F2) |
| FALCON selected (with Kyber, Dilithium, SPHINCS+) | July 5, 2022 | NIST announcement dateline (F14) |
| HQC selected as backup KEM; IR 8545 published | March 11, 2025; March 2025 | NIST news + IR 8545 header (F17/F19) |
| HQC draft standard planned "in about a year"; final expected 2027 | (plan, stated March 11, 2025) | NIST news (F18) |
| FIPS 206 draft "will be released shortly" (plan) | stated March 11, 2025 | NIST news (F20) |
| FIPS 203 planning/errata note | 11/17/2025 | CSRC FIPS 203 page (F6) |
| FIPS 204 planning/errata note | 07/31/2026 (page text "(7/31/26)") | CSRC FIPS 204 page (F7) |
| PQC project + Selected Algorithms pages last updated | December 10, 2026 | Page footers (F15/F18) |

### Fetch provenance (for central archiving; scratch copies, 2026-12-13)

| File (scratch) | Bytes | sha256 |
|---|---|---|
| NIST.FIPS.203.pdf | 1252341 | fe1f12f32a7e44ec9fdebbf400cda843a40b506dee676725234dc6f7923b6cac |
| NIST.FIPS.204.pdf | 3291746 | 57239b9f84c03227eda3ca0991204dc7764c79af9ce2e6824eda774918d46b6b |
| NIST.FIPS.205.pdf | 1055752 | 8ef34228276f3386d23cb0da8c14592b8cfb0db3358016bba64df7a004f8d13d |
| 203-final2.html | 45957 | 8db172a754f54756c882f3429c0deadbd161665b4182b113115f535bd91c10e0 |
| 204-final3.html | 44674 | e240cdff466169d1a1f3c75c05db194a4a0f895919194a7f293d6a08cba7c56b |
| 205-final.html | 43782 | 7d0b5d58ed6ce0b55b2d7452b0027266620cb50556a229351109a483d3c5e8b1 |
| hqc-nist.html | 94376 | f464c028570005059d5356712604668868d660040e0760b06f3ed05540ffdaf5 |
| pqc-project.html | 60894 | 1673bd781141dec5e1283a13b512cb16e540910f879c2490667705ac944e94dd |
| selected-algorithms.html | 58065 | 09855efb6781a03aae9481226f6296e9edaddef9418497ce214019b394fae5fc |
| nist2022.html | 94694 | abdeda0085af34f1dc9d84bb33be47af66eeb00343f3665a2cb830a486865ef7 |
| moody-sep2025.pdf | 2006493 | 0e01a3a5307049e04fe99ec1045e2a9650c6e813982ac3f54feb1d8776a7b01f |

## Decisions

1. **The FIPS PDFs (nvlpubs.nist.gov) are authoritative for parameters/sizes/categories; CSRC pages for publication status/dates.** Rationale: CSRC pages carry abstracts and history but not the normative tables; the PDFs print "Published/Effective" on their front matter and are the DOI targets. *Would reverse:* if the coordinator's archive copy of a PDF hashed differently from §Quantities (i.e., a different byte stream than the one analyzed here).
2. **FN-DSA and HQC are recorded as "selected, standardization underway", never "standardized".** Evidence: project/selected-algorithms pages updated December 10, 2026 ("FIPS coming soon", F15/F18) plus 404s at the expected FIPS 206 URLs (lanes 13/17). *Would reverse:* publication of a FIPS 206 IPD or an HQC draft on CSRC — a named re-review trigger for Q9.
3. **Third-party PQC trackers found via search (lanes 22) were used as leads only.** Their claim ("no FIPS 206 draft as of late 2026") happens to agree with the NIST primaries, but no load-bearing sentence rests on them. *Would reverse:* nothing — this is the RESEARCH.md tiering rule, not a judgment call.
4. **The Federal Register snippet's "effective August 14, 2024" is recorded as an unresolved lead, not a finding** (Contradiction 1), because the primary text was CAPTCHA-walled. *Would reverse:* fetching the FR/govinfo text.
5. **SLH-DSA "12 parameter sets" counts SHA2+SHAKE instantiations of 6 parameter rows** (F12/F13) — the counting convention matters for any PFCT inventory question ("how many SLH-DSA sets are approved?": answer 12 names, 6 size profiles).

## Rejected options

- **Citing FALCON/HQC submission sizes as if standardized.** Rejected: no FIPS exists for either (F15/F18); submission documents are the teams', not NIST's standards. (The Selected Algorithms page links submission zip files; they were not used for quantities.)
- **Treating the July 2022 selection announcement as standardization of FALCON.** Rejected: the announcement itself is a selection ("selected the three algorithms…"), and the kept-current project page still says "selected for ongoing standardization" in Dec 2026 (F14/F15).
- **Using the Moody deck's title-slide date (October 3, 2023).** Rejected as a date source: the deck body references September 18, 2025 material; the title date is a recycled-template artifact (F16). The deck is used only for the category-level mapping and FN-DSA characterization, corroborated by the FIPS texts.
- **Fetching the old `selected-algorithm-standards` URL further.** After 4×503 + 1×404 (lane 12) and a blocked firecrawl attempt (lane 20), the live `selected-algorithms` URL was taken from the project page's own hrefs (lane 16) instead of guessing further variants.

## Negative results

1. **RustXNG query `site:csrc.nist.gov FN-DSA FALCON standard draft status`** returned only junk (Malagasy football association, draft-dodging biography, radio array…) — zero NIST hits. FN-DSA status was therefore established by direct known-URL fetches, not search.
2. **CSRC 503 wall.** Plain curl to csrc.nist.gov intermittently returned HTTP 503 "No server is available" (Cloudflare challenge stub, 1221 bytes) — hit on FIPS 203 (1st try), FIPS 204 (2 tries), and repeatedly on project/206 URLs. Retries with a browser UA eventually succeeded for all pages except as noted. `firecrawl-local scrape` on two CSRC URLs returned `statusCode 503, blocked:true` with a sign-in-required warning (lanes 20–21): the local lane adds nothing against this wall.
3. **No FIPS 206 IPD/final at expected URLs.** `https://csrc.nist.gov/pubs/fips/206/final` → HTTP 404 (lane 17); `…/206/ipd` → one HTTP 404 among six tries (lane 13). Negative evidence is bounded: it proves absence *at those URLs on 2026-12-13*, corroborated by NIST's own "FIPS coming soon" listing updated December 10, 2026 (F15) — not a proof that no draft exists anywhere on csrc.nist.gov under another path.
4. **Old selected-algorithms URL is dead.** `…/selected-algorithm-standards` → HTTP 404 "Page Not Found" (lane 12). The successor URL was recovered from the project page hrefs.
5. **Guessed IR 8545 PDF URL 404** (`nvlpubs…/ir/8545/nist.ir.8545.pdf`, lane 19). IR 8545 used via CSRC page abstract only; its internal parameter discussion was not read — recorded as a gap, not mined through a second guess.
6. **Federal Register full text unreachable** (CAPTCHA/"Request Access" page, lane 24). The Aug-14-effective snippet remains an unverified lead (Contradiction 1).
7. **No errata content retrieved** for FIPS 203/204 (spreadsheets linked from CSRC pages not fetched): the planning notes' existence is a finding (F6/F7), their contents are a gap.

## Depth review

Scores 0–3 per DEEP-RESEARCH.md §9, each with its sentence of justification. Judge: the researcher (self-review; no second-model pass was available in this subagent session — named bias: self-preference toward the primary-only evidence base).

| Axis | Score | Justification |
|---|---|---|
| Specificity | 3 | Every claim carries a byte size, a category, or a date read off a fetched page; the Quantities section is fully numeric with four tables. |
| Independence | 1 | All load-bearing sources are one publisher (NIST). That is correct for Q1's plan (NIST primaries are the object of study, and DEEP-RESEARCH.md §5 makes the discipline's own standards the ground), but by the axis definition — "a source that does not sell into the list, and one that disagrees" — there is no second kind. The Federal Register (a different publisher) could not be fetched. Score 1, not 0: the three FIPS PDFs, CSRC pages, and NIST news are independent *artifacts* that cross-check (e.g. Dec-2026 status vs. Mar-2025 plan), and Contradictions 1–2 record actual disagreements between them. |
| Corroboration | 3 | Each selection/finalization claim has ≥2 fetched sources: FIPS finals (CSRC page + PDF front matter + Document History), HQC selection (nist.gov news + CSRC news + IR 8545 abstract + selected-algorithms table), FN-DSA non-final status (project page + selected-algorithms table + 404 fetches + 2025 deck). |
| Contradiction | 2 | Five tensions found and recorded with both sides (effective-date wobble, FIPS 206 timeline slip, ML-DSA-44 conditional category, SLH-DSA message-bound caveat, errata drift) — but the strongest one (Federal Register) rests on an unfetched snippet, so 2 not 3. |
| Completeness | 2 | For Q1's exact scope (203/204/205 parameters, categories, sizes; FN-DSA/HQC status) the coverage is complete against primaries. Docked one point: IR 8545 was read at abstract level only, and FALCON/HQC submission parameters are deliberately excluded (a reader wanting them must go to the submission packages — named in Gaps). |
| Actionability | 3 | Each finding maps to a Q9-usable rule: require-now set = FIPS 203 (default ML-KEM-768)/204/205 with exact sizes and categories; planned-only set = FN-DSA, HQC; named re-review triggers (FIPS 206 IPD, HQC draft, errata spreadsheets). |

**Weakest claim.** F15's negative half — "no FIPS 206 draft at the expected URL" — rests on one HTTP 404 for `/206/ipd` amid 503 noise (lane 13) plus a clean HTTP 404 for `/206/final` (lane 17). It is weak because a 404 from a bot-filtered edge is softer evidence than the positive "FIPS coming soon" listing on the December 10, 2026 page, which is what actually carries the claim. The claim is phrased accordingly (absence at those URLs, corroborated by NIST's listing), but it is the claim a hostile reviewer should attack first.

**What evidence would change the conclusion.** (a) A published FIPS 206 IPD/final on CSRC flips FN-DSA from "planned" to "drafted/final" and invalidates F15/F20's status halves. (b) The Federal Register text showing effective August 14, 2024 would move Contradiction 1 from "unresolved lead" to "PDF front matter vs. FR notice" — still not changing any size/category. (c) Errata spreadsheets changing a Table value would supersede the transcribed sizes.

**What was not checked, and why.** IR 8545 full text (guessed PDF URL 404'd; abstract sufficed for Q1's status question — deeper HQC rationale belongs to no Q1 deliverable). Errata spreadsheet contents (linked xlsx files; fetching them was outside the sizes/status scope and is flagged for the coordinator). FALCON/HQC submission sizes (rejected by decision, see Rejected options). SP 800-230 extra SLH-DSA sets (Q5 scope). The Federal Register (CAPTCHA wall — attempted once, logged, not retried in a loop).

**What was fixed after asking.** (1) The first FN-DSA search (lane 8) returned junk; instead of reporting "no status found", the status was re-derived from NIST's own project pages (lanes 15–17) — the search failure became a logged negative result, not a dead end. (2) The dead `selected-algorithm-standards` URL (lane 12) initially looked like "CSRC won't serve the page"; the 404 body proved it was a moved page, and the successor URL was recovered from the live page's hrefs rather than guessed. (3) The Moody deck's 2023 title-slide date was caught against its September-2025 body content and quarantined (F16) instead of being cited as the deck's date. (4) The March-2025 "FIPS 206 shortly" line (F20) was explicitly *not* carried forward as current status once the December-2026 listing (F15) was fetched — the note records both, dated.
