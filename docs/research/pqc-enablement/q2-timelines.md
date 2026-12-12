# Q2 — What CNSA 2.0, NIST IR 8547, the EU coordinated roadmap, and NCSC guidance require, and by when

## Question and framing

**Question (topic README Q2).** What do CNSA 2.0 (NSA), NIST IR 8547 (initial public draft / final), the EU coordinated PQC roadmap (European Commission recommendation and 2025 roadmap), and UK NCSC guidance actually require and by when — every dated milestone with its scope (which systems, which algorithms deprecated/disallowed when)?

**Framings considered.**

1. *One global deadline list.* Merge all four authorities into a single sorted timeline. Rejected: the four instruments bind different scopes (US National Security Systems; US federal standards users; EU Member States/non-binding recommendation; UK organisations guidance) and use incompatible milestone verbs (*support and prefer* ≠ *deprecated* ≠ *complete migration*). A merged list would manufacture false equivalence.
2. *Per-authority dated tables, then a crosswalk.* Chosen. Each authority is extracted in its own vocabulary first; the crosswalk afterwards states only where dates coincide and where they deliberately diverge.
3. *Status-only answer* (IR 8547 draft vs final, EU recommendation vs roadmap). Included inside framing 2 as document-status rows, because the applicable date set changed between draft and final (NIST) and between recommendation and roadmap (EU).

**Hidden assumptions surfaced.** (a) "Require" differs by instrument: CNSSP 15 mandates for NSS; NIST IR 8547 states what NIST standards will deprecate/disallow; the EU Recommendation is non-binding (its paras. 8–10 look toward possible binding acts); NCSC guidance is advisory with "should work towards these key dates". (b) A year-only date in a source (e.g. CNSA "by 2030") is not silently converted to 31 December. (c) Anything not read off a fetched primary is a lead, labelled as such.

**Evidence rule applied.** Dates must be read off fetched primary pages (nsa.gov, csrc.nist.gov / nvlpubs.nist.gov, digital-strategy.ec.europa.eu / eur-lex.europa.eu / ec.europa.eu, ncsc.gov.uk). RustXNG search snippets were used as leads and, for three NSA PDFs that return HTTP 403 to both curl and `firecrawl-local scrape`, as *snippet-verified primary extracts* — always labelled `snippet-verified`, never `fetched`. Fetch date for this note: 2026-12-12/13 (shell UTC 2026-12-12; session date 2026-12-13).

## Search lanes

Lane 1 (direct known-URL fetches + `firecrawl-local scrape` for JS/403 pages), per topic README. Keyless RustXNG search used only to locate primaries; load-bearing claims rest on fetched full text except the three flagged NSA PDFs.

Verbatim fetch log (2026-12-12/13):

| # | URL | Method | Result |
|---|---|---|---|
| F1 | `https://csrc.nist.gov/pubs/ir/8547/ipd` | curl | 200, 45,524 B → "Date Published: November 12, 2024; Comments Due: January 10, 2025 (CLOSED)" |
| F2 | `https://csrc.nist.gov/pubs/ir/8547/final` | curl | 200, 44,401 B → "Date Published: October 2026"; Document History "11/12/24: IR 8547 (Draft); 10/27/26: IR 8547 (Final)" |
| F3 | `https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf` | curl + pdftotext | 200, 739,649 B; sha256 `3049cdfd…c280`; imprint "October 2026", "Approved … 2026-10-21" |
| F4 | `https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8547.ipd.pdf` | curl + pdftotext | 200, 887,717 B; sha256 `bed27fff…8a2dc` |
| F5 | `https://www.ncsc.gov.uk/guidance/pqc-migration-timelines` | curl | 200, 264,275 B → footer "Published 20 March 2025, Reviewed 20 March 2025, Version 1.0" |
| F6 | `https://ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography` | curl | 200 → "Published 2 December 2026" |
| F7 | `https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography` | curl | 200 |
| F8 | `https://digital-strategy.ec.europa.eu/en/news/eu-reinforces-its-cybersecurity-post-quantum-cryptography` | curl | 200 (23 June 2025 press release text) |
| F9 | `https://digital-strategy.ec.europa.eu/en/news/commission-publishes-recommendation-post-quantum-cryptography` | curl | 200 → "Publication 11 April 2024" |
| F10 | `https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography` | curl | 200 → "Publication 23 June 2025" |
| F11 | `https://ec.europa.eu/newsroom/dae/redirection/document/117507` (EU Roadmap PDF) | curl + pdftotext | 200, 553,179 B; sha256 `e76b0ea3…aea`; cover "Part 1, Version: 1.1 … 11.06.2025" |
| F12 | `https://ec.europa.eu/newsroom/dae/redirection/document/132120` (EU Roadmap FAQ PDF) | curl + pdftotext | 200, 596,364 B; sha256 `3a9bb70e…82d`; dated `15.04.2026` |
| F13 | `https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng` | `firecrawl-local scrape` (curl: HTTP 202, 0 B) | Full text of Recommendation (EU) 2024/1101, C/2024/2393 |
| F14 | `https://nsa.gov/resources/cnsa-suite` | RustXNG `read_page` (curl & firecrawl: 403 Akamai) | Full CNSA Suite page text incl. CSfC timeline |
| F15 | `https://nsa.gov/DesktopModules/ArticleCS/Print.aspx?Article=4662430&…` (NSA press release) | RustXNG `read_page` | "Published Dec. 2, 2026" full text |
| F16 | `https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF` | curl: 403; firecrawl: 403 | **Not fetched.** Extracts via search-index snippets only (`snippet-verified`) |
| F17 | `https://nsa.gov/Portals/75/documents/CNSA%20Suite%20documents%2009-2026/CSI_CNSA_2.0_FAQ_.pdf` and `…/CSI_CNSA_2.0__FAQ_v2.2.pdf` mirrors | curl: 403 | **Not fetched.** `snippet-verified` only |
| F18 | `https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF` | curl: 403 | **Not fetched**; press release F15 fetched instead |
| F19 | `https://csrc.nist.gov/News/2026/transition-to-pqc-standards-nist-ir-8547` | curl retry | 503 — not used; F2/F3 carry the status evidence |

Searches (RustXNG, leads only; queries verbatim in the session log): `site:nsa.gov CNSA 2.0 suite … 2033`; `site:csrc.nist.gov NIST IR 8547 …`; `site:commission.europa.eu post-quantum cryptography coordinated roadmap …`; `site:ncsc.gov.uk post-quantum cryptography migration timeline 2028 2035`; `site:digital-strategy.ec.europa.eu post-quantum cryptography roadmap 2026 2030 2035`; `"support and prefer" CNSA 2.0 2025 "exclusively" 2030 …`; `"CNSSP 15 states that by January 1, 2027" CNSA`; `"December 31, 2030" "CNSA 2.0" … "December 31, 2031"`; per-category timetable probes (`"Web browsers/servers and cloud services" …`, `"Operating systems: support and prefer CNSA 2.0 by 2027" …`, `"Niche equipment" …`); `Commission Recommendation C(2024) 2393 …`; `site:nsa.gov "NSA Advises Immediate Transition" …`.

## Findings

Credibility: every source below is `regulator` (base 0.90, DEEP-RESEARCH.md §4) except where labelled otherwise. `fetched` = full text read this session; `snippet-verified` = primary PDF blocked (403), dates read from search-index extracts of that PDF, corroborated across ≥2 independent query formulations (and, for the 2022 timetable, by a UK Government PDF quoting the same rows). The coordinator should archive the NSA PDFs via a browser session before Q9 treats them as gate-grade.

### A. NSA — CNSA 2.0 (scope: US National Security Systems and products bought for them)

Document layers, newest binding first:

| Date | Requirement | Scope | Source URL | Locator | Evidence |
|---|---|---|---|---|---|
| 1 Jan 2027 | All **new acquisitions** for NSS required to be CNSA 2.0 compliant, unless otherwise noted (CNSSP 15, via FAQ) | NSS acquisitions | media.defense.gov `CSA_CNSA_2.0_ALGORITHMS_10-MAY-2023.PDF` / FAQ 09-2026 | FAQ "Timeframe" Q&A: "CNSSP 15 states that by January 1, 2027, all new acquisitions for NSS will be required to be CNSA 2.0 compliant unless otherwise…" | snippet-verified |
| 31 Dec 2025 | No transition requirement enforced before this date for NSS validated against a NIAP or CSfC profile (approval continues for life of validation); NSS not CNSA 1.0 compliant: 6 months from updated-CNSSP-15 publication to comply, or 90 days to request a waiver | Fielded NSS | FAQ 09-2026 PDF | "Does CNSA 2.0 apply to fielded equipment?" A. | snippet-verified |
| 31 Dec 2030 | All NSS equipment/services that **cannot support CNSA 2.0 must be phased out** unless otherwise noted / granted an exception (CNSSP 15); NSA also expects encryption "broadly QR by default" at this date | All NSS equipment & services | FAQ v2.2 PDF; FAQ 09-2026 PDF | Timeframe Q&A | snippet-verified |
| 31 Dec 2031 | CNSA 2.0 algorithms **mandated for use** unless otherwise noted | NSS | FAQ 09-2026 PDF | Timeframe Q&A: "by December 31, 2031, CNSA 2.0 algorithms are mandated for use unless otherwise noted" | snippet-verified |
| 2035 | NSA intends/expects all NSS quantum-resistant, in line with NSM-10 ("transition … complete by 2035") | All NSS | CSA_CNSA_2.0_ALGORITHMS.PDF; FAQ | "Timing" section | snippet-verified |
| Through 2031 (CSfC) | CNSA 2.0 replaces CNSA 1.0 "on a phased timeline running through 2031"; CNSA 1.0 "in active use until 2030/2031" | CSfC Program | nsa.gov/resources/cnsa-suite | Page head + "CNSA 2.0 Timeline … subject to change" | **fetched** (F14) |
| 2026 | NIAP updates Protection Profiles to include CNSA 2.0 + software/firmware signing; CSfC updates MA, CWLAN, MSC, DAR CPs and KM Annex to include CNSA 2.0 as objective requirements | CSfC components | nsa.gov/resources/cnsa-suite | CSfC timeline bullets 2026 | **fetched** |
| 2027 | CSfC Components begin appearing on the list with CNSA 2.0 supported | CSfC | nsa.gov/resources/cnsa-suite | CSfC timeline bullet 2027 | **fetched** |
| 2028 | CSfC MA/CWLAN/MSC/DAR CPs + KM Annex updated to **require** CNSA 2.0 for all encryption and software/firmware signing for all listed components | CSfC | nsa.gov/resources/cnsa-suite | CSfC timeline bullet 2028 | **fetched** |
| 2030 | All registered CSfC solutions have CNSA 2.0 (or other PQ mitigations) in all cryptographic layers | CSfC | nsa.gov/resources/cnsa-suite | CSfC timeline bullet 2030 | **fetched** |
| 2 Dec 2026 | NSA advisory "Immediate Actions to Push Toward Post-Quantum": prioritise CNSA 2.0, inventory dependencies, prioritise quantum-resistant firmware signatures/hardware roots of trust, specify CNSA 2.0 in acquisitions, crypto-agility. **No new calendar date is set.** | NSS owners/operators/vendors | nsa.gov press release (Print.aspx) | "Published Dec. 2, 2026"; body paras. | **fetched** (F15) |

Original 2022 anticipated timetable by equipment class (`CSA_CNSA_2.0_ALGORITHMS.PDF`, "NSA anticipates the following timetable…", snippet-verified). Verbs are NSA's: *support and prefer* = offer the algorithms and prefer them in configuration; *exclusively use* = legacy-only use ends. These are **anticipated** dates; where CNSSP 15 (rows above) differs, the policy date governs — see Contradictions.

| Equipment class | Support and prefer by | Exclusively use by |
|---|---|---|
| Software and firmware signing (begin transitioning immediately) | 2025 | 2030 |
| Web browsers / servers / cloud services | 2025 | 2033 |
| Traditional networking equipment (VPNs, routers) | 2026 | 2030 |
| Operating systems | 2027 | 2033 |
| Niche equipment (constrained devices, large PKI systems) | 2030 | 2033 * |

\* "Support and prefer by 2030" is primary-snippet-verified (media.defense.gov extract ends mid-word at "exclusive…"); the 2033 exclusive date is consistently reported from the same table but was **not** captured in a primary snippet this session — treat as corroborated lead, weakest NSA row (see Depth review). The "custom applications and legacy equipment" row was not captured from any primary snippet — **gap**, not asserted.

### B. NIST IR 8547 — status: ipd Nov 2024 → **final Oct 2026**

| Date | Requirement | Scope | Source URL | Locator | Evidence |
|---|---|---|---|---|---|
| 12 Nov 2024 | IR 8547 initial public draft published; comments due 10 Jan 2025 | — | csrc.nist.gov/pubs/ir/8547/ipd | Page header "Date Published / Comments Due" | fetched (F1) |
| Oct 2026 (history 27 Oct 2026; approved 21 Oct 2026) | **Final** IR 8547 published, supporting EO 14412 + OMB M-26-15 | Federal agencies primary audience; blueprint for critical infrastructure | csrc.nist.gov/pubs/ir/8547/final; nvlpubs PDF | "Date Published: October 2026"; Document History; PDF imprint p. ii | fetched (F2, F3) |
| After 2030 | **Deprecated**: all quantum-vulnerable public-key cryptography (signatures + key establishment) | Algorithms in NIST standards/guidelines | IR 8547 final PDF | §4 preamble + Tables 2 & 4 | fetched (F3) |
| After 2035 | **Disallowed** under NIST standards/guidelines: same set | Same | IR 8547 final PDF | §4 preamble + Tables 2 & 4 | fetched (F3) |
| 31 Dec 2030 | PQC **key establishment** adopted (EO 14412 / OMB M-26-15) | Federal **high-value assets & high-impact systems** (FIPS 199 "high" on ≥1 objective), plus other highly sensitive/vulnerable systems incl. data mission-sensitive in 2030 | IR 8547 final PDF | Exec summary; §4 preamble | fetched (F3) |
| 31 Dec 2031 | PQC **digital signatures** adopted (EO 14412 / OMB M-26-15) | Same prioritised federal set | IR 8547 final PDF | Exec summary; §4 preamble | fetched (F3) |
| 31 Dec 2030 (objective) | Mitigate "as much quantum risk as feasible" by this date (OMB M-26-15) | Federal migration overall | IR 8547 final PDF | §4 preamble | fetched (F3) |
| 2 Jan 2030 | Agencies required to **support TLS 1.3** (EO 14306 + OMB M-26-15) | Federal agencies | IR 8547 final PDF | §4 preamble; §4.2 | fetched (F3) |
| 2035 (target, unchanged) | Complete federal PQC migration (NSM-10) "remains in place" | US federal government | IR 8547 final PDF | §4 preamble | fetched (F3) |
| 2030 | 112-bit-security symmetric standards **disallowed**; SHA-1 disallowed in FIPS-validated modules **after 2030** | Symmetric standards / FIPS modules | IR 8547 final PDF | §4.1.3 text + Table 8 fn. 4 | fetched (F3) |

Algorithm scope of the after-2030/after-2035 steps (final, Tables 2 & 4): signatures — ECDSA [FIPS 186] ≥112-bit, EdDSA ≥128-bit, RSA ≥112-bit; key establishment — finite-field DH/MQV [SP 800-56A], elliptic-curve DH/MQV [SP 800-56A], RSA key transport [SP 800-56B], all ≥112-bit rows. **Draft→final change that matters:** the Nov 2024 ipd (Tables 2 & 4) showed *deprecated after 2030, disallowed after 2035* only on the **112-bit** rows, with ≥128-bit rows showing *disallowed after 2035* alone; the final's text generalises to "deprecate **all** quantum-vulnerable … after 2030 and disallow … after 2035", and its tables drop the ≥128-bit disallow-only rows. Citing the ipd's narrower 112-bit deprecation after Oct 2026 would understate the final. Definitions (final §4.1, from SP 800-131A): *deprecated* = may be used, data owner must examine risk; *disallowed* = no longer allowed for the stated purpose; *legacy use* = only to process already-protected data (verify old signatures/decrypt old ciphertext).

### C. EU — Recommendation (EU) 2024/1101 → Coordinated Implementation Roadmap (June 2025)

| Date | Requirement | Scope | Source URL | Locator | Evidence |
|---|---|---|---|---|---|
| 11 Apr 2024 | Commission Recommendation (EU) 2024/1101 (C/2024/2393) adopted/published — **not Oct 2024** | Member States; public administrations + critical infrastructures | eur-lex.europa.eu/eli/reco/2024/1101/oj/eng; digital-strategy library page | Title/date; OJ L 2024/1101, 12.4.2024 | fetched (F13, F10) |
| Within 2 years of publication (→ Apr 2026) | Coordinated Implementation Roadmap "should be available", followed by national transition plans | All Member States | EUR-Lex text | Recommendation §2 para. (7) | fetched (F13) |
| Max 3 years after publication (→ Apr 2027) | Member States cooperate with Commission to assess the Recommendation's effects | All Member States | EUR-Lex text | Recommendation §4 para. (11) | fetched (F13) |
| 23 Jun 2025 (doc dated 11.06.2025, v1.1) | NIS Cooperation Group PQC Workstream publishes Part 1 Roadmap — delivered **ahead** of the Apr 2026 date above | Member States (first deliverable) | digital-strategy library page; ec.europa.eu doc 117507 | "Publication 23 June 2025"; PDF cover | fetched (F10, F11) |
| **31.12.2026** (Milestone 1) | First Steps implemented by all Member States; initial national PQC roadmaps established; planning+pilots for high- and medium-risk use cases initiated | All Member States | Roadmap PDF | §4.1 timeline box 1; §4.2 "Milestone 1: 31.12.2026" | fetched (F11) |
| **31.12.2030** (Milestone 2) | Next Steps implemented; **high-risk use-case transition completed**; medium-risk planning/pilots completed; quantum-safe SW/FW upgrades enabled by default | High-risk use cases (precedence); all MS | Roadmap PDF | §4.1 box 2; §4.2 "Milestone 2: 31.12.2030" | fetched (F11) |
| After end-2030 | Quantum-vulnerable PK mechanisms (RSA, discrete-log) **shall not be used stand-alone** for high-risk use cases (hybrid/PQC or symmetric alternatives) | High-risk use cases | Roadmap PDF | §4.1, para. after timeline intro | fetched (F11) |
| **31.12.2035** (Milestone 3) | Medium-risk transition completed; low-risk completed "as much as feasible"; as many systems as practically feasible | Medium/low-risk use cases | Roadmap PDF | §4.1 box 3; §4.2 item 3 | fetched (F11) |
| After end-2035 | Stand-alone quantum-vulnerable PK ends for **medium-risk** use cases (analogous rule) | Medium-risk use cases | Roadmap PDF | §4.1 | fetched (F11) |
| Risk definition (for 2030 scope) | High-risk incl. confidentiality that must hold **≥10 years** ("data that needs to remain confidential for at least 10 years should be protected … no later than end of 2030"); risk = quantum-risk score (confidentiality lifetime × impact × threat), PQC Migration Handbook model | Use-case classification | Roadmap PDF | §4.2 item 2; §5 | fetched (F11) |
| 15 Apr 2026 | Roadmap FAQ published (survey 11 Aug–29 Sep 2025): milestones/deadlines apply to **deployments**, vendors must be ahead; high-risk by end-2030 confirmed, full completion end-2035 except certain low-risk | Member States/stakeholders | ec.europa.eu doc 132120 | FAQ cover date; §§2.6, 4.1 | fetched (F12) |

Roadmap §4.2 item 3 explicitly grounds the 2035 date in NIST IR 8547 ipd ("disallowed after 2035", via NSM-10) and the NCSC timeline — the EU dates are *derived from* B and D, not independent inventions.

### D. UK NCSC — timelines guidance (20 Mar 2025) + Dec 2026 statement

| Date | Requirement | Scope | Source URL | Locator | Evidence |
|---|---|---|---|---|---|
| 20 Mar 2025 (v1.0) | "Timelines for migration to post-quantum cryptography" published (building on Nov 2023 white paper; Aug 2024 NIST-standards update) | Primarily technical decision-makers/risk owners, large organisations, CNI incl. ICS, bespoke IT; SMEs via commodity vendors | ncsc.gov.uk/guidance/pqc-migration-timelines | Footer "Published 20 March 2025 … Version 1.0"; Background | fetched (F5) |
| **By 2028** | Define migration goals; full discovery/assessment of crypto-dependent estate; build initial migration plan; communicate needs to suppliers | All organisations (core timelines) | NCSC guidance | Executive summary; "NCSC's recommended timeline" table row 2028 | fetched (F5) |
| **By 2031** | Early highest-priority migration activities carried out; plan refined into thorough roadmap to completion | All organisations | NCSC guidance | Exec summary; timeline table row 2031 | fetched (F5) |
| **By 2035** | Complete PQC migration of **all systems, services and products** (small tail of rarely used tech may lag; all orgs "should work towards" 2035) | All organisations | NCSC guidance | Exec summary; timeline table row 2035; "Timelines for PQC migration" | fetched (F5) |
| 2 Dec 2026 | NCSC statement after NSA advisory: organisations with high-value data/critical systems/complex dependencies should work to NCSC timelines "with a particular focus on completing the highest priority actions **by 1st January 2031**"; dates unchanged | UK organisations meeting criteria | ncsc.gov.uk/news/…urgent-action… | Body quote (R. Horne); "Published 2 December 2026" | fetched (F6) |

NCSC's 10-year rationale is stated on-page: 10 years suffices for rich standards + product ecosystem + widespread uptake enabling deprecation of most quantum-vulnerable PKC → 2035 (2025+10).

### Crosswalk (coincidences and divergences only)

- **2030** is the convergence year: EU high-risk complete; NIST deprecated-after + federal key-establishment deadline (prioritised systems); CNSA networking/signing exclusive + phase-out of non-supporting NSS equipment; CSfC all-solutions PQ.
- **2031** splits three ways: 1 Jan 2031 NCSC highest-priority complete (refined Dec 2026); 31 Dec 2031 federal PQC signatures (prioritised) **and** CNSA 2.0 mandated in NSS; 31 Dec 2031 also EU-wide Milestone-1 year-end is 2026 — no EU 2031 milestone exists.
- **2033** exists only in the 2022 CNSA anticipated timetable (browsers/OS/niche exclusive) — superseded for binding purposes by CNSSP 15's 2030/2031 policy dates (Contradictions).
- **2035** is the shared completion horizon: NSM-10/NIST disallowed-after, EU Milestone 3, NCSC complete-migration, CNSA all-NSS goal.

## Theory

Three formalisms do the work in these timelines; PFCT thresholds should cite them, not the calendar alone.

1. **Mosca's inequality (scheduling theory).** Let *X* = required secrecy lifetime of data, *Y* = migration duration, *Z* = time until a cryptanalytically relevant quantum computer. If *X + Y > Z*, data encrypted today is already lost. Every authority operationalises a piece: EU §4.2 fixes the high-risk trigger at *X* ≥ 10 years (→ complete by 2030, i.e. assumes *Z* in the early 2030s and *Y* ≈ 5 years); NCSC's 2028/2031/2035 phasing is a *Y*-budget (2–3 y discovery, 2–3 y early migration, remainder to 10 y); NIST final §1 quantifies *Y* from precedent ("10 to 20 years" for past crypto transitions) against EO/OMB's compressed *Z*-driven deadlines. Worked instance: a system holding 15-year-confidential data in 2026 has *X*=15; EU classifies it high-risk ⇒ PQC by 31.12.2030; under NCSC it lands in "highest-priority by 2031"; under NIST-final it is likely a prioritised system (mission-sensitive in 2030) ⇒ key establishment by 31.12.2030. Same data, three instruments, convergent date — that convergence is evidence, not coincidence (EU §4.2 cites the others).
2. **Deprecation-window semantics (state machine).** NIST final §4.1 defines a 4-state lifecycle — *acceptable → deprecated → disallowed*, with *legacy use* as a terminal carve-out for already-protected data. The 2030→2035 window is therefore not indecision: *deprecated-after-2030* shifts the burden of proof to the data owner while *disallowed-after-2035* removes the option. EU's "shall not be used stand-alone after end-2030 (high) / end-2035 (medium)" is the same machine with risk-tiered clock starts and a hybrid escape state NCSD/NIST do not use. CNSA's *support-and-prefer → exclusively-use* pair is the adoption-side mirror image. Boundary condition: these are governance states "under NIST standards and guidelines" — they do not cryptographically expire anything on the day.
3. **Risk-tiered deadline assignment.** EU: deadline = f(quantum-risk score) with only three tiers (high/medium/low) and dates 2030/2035/feasible. NCSC/IEC: phases by migration activity, uniform dates. US federal: binary prioritisation (high-value/high-impact get 2030/2031; everything else rides the deprecated/disallowed window, with application-specific guidance allowed to pull dates earlier for HNDL-exposed services, IR 8547 final §4.1.2). PFCT consequence: a single platform-wide deadline is *not* what any authority requires; the auditable unit is (data lifetime × system criticality) → authority → date.

## Contradictions

1. **EU recommendation date.** The tasking hypothesis "Commission recommendation Oct 2024" is falsified: Recommendation (EU) 2024/1101 is **11 April 2024** (EUR-Lex fetched, F13; OJ 12.4.2024). No October 2024 EU PQC recommendation was found; the October-flavoured date likely conflates NCSC/RFC-era items. Q9 must cite 11 Apr 2024.
2. **CNSA 2033 vs 2031 vs 2030 (same authority, layered).** The 2022 advisory's "exclusively use by 2033" (browsers/OS) postdates CNSSP 15's "CNSA 2.0 mandated by 31 Dec 2031" and "phase out non-supporting equipment by 31 Dec 2030" (FAQ snippets). Resolution: 2022 = anticipated timetable NSA published before CNSSP 15 dates hardened; CNSSP 15 = binding policy. Secondary vendor summaries that headline "2033" without the CNSSP 15 overlay are stale — but the overlay itself reaches this note only via snippet-verified FAQ extracts (F17), so the coordinator must archive F17 before Q9 elevates it.
3. **NIST scope widening draft→final.** Ipd tables deprecate only 112-bit rows after 2030 (≥128-bit = disallowed-after-2035 only); final text deprecates **all** quantum-vulnerable sig/KE after 2030. Both fetched (F3/F4) — contradiction resolved in favour of the final; ipd retained in this note only as provenance.
4. **2030 vs 2031 for "first wave complete".** EU: high-risk transition *completed* 31.12.2030. NCSC: *highest-priority activities* by 2031, refined 2 Dec 2026 to **1 Jan 2031**. US federal: key establishment 31.12.2030 but signatures 31.12.2031. These are compatible (different scopes/verbs) but a PFCT threshold that picks one number must name which authority+scope it follows.
5. **No contradiction found on 2035.** All four authorities converge on 2035 as completion/disallowance horizon, each citing or matching NSM-10's 2035 goal (EU Roadmap §4.2 item 3 cites NIST ipd + NCSC explicitly). Examined via F3, F5, F11 — agreement is documented, not assumed.

## Gaps

- **NSA PDFs not full-text fetched** (F16–F18: Akamai 403 to curl and firecrawl-local; read_page refuses PDFs). Per-category rows for software/firmware signing, browsers/cloud, networking, operating systems and the CNSSP 15 dates are snippet-verified primaries (≥2 query formulations each; timetable also quoted in a UK Government PDF `assets.publishing.service.gov.uk` — corroboration of a quote, not an independent measurement). **Coordinator action:** archive the three PDFs via browser; until then Q9 should carry these rows at `reported` strength.
- **Niche-equipment exclusive date (2033)** and the **custom-applications/legacy row** of the 2022 timetable: not captured from a primary snippet (see Findings A table note). Vendor tables assert "2030 / 2033" and "update or replace / 2033" respectively — rejected as evidence here (vendor kind, unverified against product), recorded as leads for the archivist.
- **CNSSP 15 itself** was not fetched (no primary CNSS page retrieved this session); its dates are known only through NSA FAQ restatements. The FAQ's internal cross-reference ("CNSSP 15 and NSM-10" section) is snippet-confirmed, the policy PDF is not.
- **EO 14412 / OMB M-26-15 primaries** not fetched directly; their deadlines/dates (31 Dec 2030/2031; TLS 1.3 by 2 Jan 2030; M-26-15 dated 24 June 2026 in IR 8547's reference list) are read from IR 8547 final's restatements. Q9 should cite IR 8547 as the carrier or fetch the EO/OMB texts.
- **EU national roadmaps** (per-Member-State dates after 31.12.2026) out of scope and not fetched; the EU FAQ (F12) warns national plans may differ. **UK sector regulators'** transpositions of NCSC dates not fetched.
- **NSA Dec 2026 advisory PDF** (F18) not fetched; press release (F15) confirms no new calendar date, but advisory internals (six immediate actions) could contain dated sub-items — unverified.

## Quantities

| Quantity | Value | Source / date |
|---|---|---|
| Dated milestones extracted (this note) | 30 rows: NSA 11 + 5 timetable rows; NIST 10; EU 10; NCSC 4 (one row per authority-date-scope) | F1–F15 above |
| Authority document dates read off fetched primaries | NIST ipd 12 Nov 2024; EU Rec. 11 Apr 2024; NCSC 20 Mar 2025; EU Roadmap 11 Jun 2025 (publ. 23 Jun 2025); EU FAQ 15 Apr 2026; NIST final Oct 2026 (approved 21 Oct, history 27 Oct); NCSC stmt 2 Dec 2026; NSA PR 2 Dec 2026 | F1–F15 |
| Distinct deadline years across authorities | 2025, 2026, 2027, 2028, 2030, 2031, 2033, 2035 (8) | Tables A–D |
| EU high-risk trigger | confidentiality lifetime ≥ 10 years ⇒ complete by 2030 | Roadmap §4.2 (F11) |
| NIST transition precedent cited | prior crypto transitions "10 to 20 years" | IR 8547 final §1 (F3) |
| NCSC phase budget | 2–3 y discovery/planning + 2–3 y early migration ⇒ 2028 / 2031 waypoints inside 10 y to 2035 | NCSC guidance (F5) |
| Fetch success | 15 of 19 logged fetches returned primary content (79%); 3 NSA PDFs blocked 403; 1 NIST news page 503 on retry | Fetch log F1–F19 |
| Research cost | `unknown` — token/dollar metering not available to this researcher; no metered search API was used (RustXNG keyless, firecrawl-local local) | — |

## Decisions

1. **Report NIST final (Oct 2026) as the operative IR 8547** and the Nov 2024 ipd as superseded provenance — because CSRC's own page (F2) lists the final in Document History and the final PDF (F3) restates the transition tables. Evidence that would reverse: a CSRC erratum/withdrawal notice (none found; F19 news page unreachable, 503).
2. **Treat CNSSP 15 dates (2027/2030/2031) as governing over the 2022 anticipated timetable (2033)** for NSA — because the FAQ presents CNSSP 15 as the mandate source and the 2022 document self-labels its table "anticipates". Reversal evidence: full-text FAQ showing the timetable reaffirmed *after* CNSSP 15 (archivist action, Gaps).
3. **Date corrected: EU Recommendation = 11 April 2024** (part of 2024/1101), Roadmap = 11/23 June 2025. The tasking's "Oct 2024/2025 roadmaps" phrasing is recorded as a falsified hypothesis (Contradictions 1), not silently normalised.
4. **No year→31-Dec conversion.** CNSA timetable years reported as years; only sources printing 31 Dec / 31.12. / 1 Jan are given day precision.
5. **Label NSA PDF rows `snippet-verified`, strength capped at `reported`** until archived — direct fetch was attempted three ways (curl, firecrawl-local, read_page) and failed on Akamai 403 / non-text refusal.

## Rejected options

- **Secondary CNSA timelines as evidence** (vendor/consultancy tables repeating 2025/2030/2033 rows): kind `vendor`/`vendor_blog`, several omit CNSSP 15 entirely; used only as search leads. The niche/custom rows that exist *only* in such tables are recorded as gaps, not findings.
- **Merged single global deadline list**: rejected framing (see Question and framing) — conflates binding mandates, standards intentions, a non-binding recommendation, and advisory guidance.
- **Citing IR 8547 ipd tables as current**: superseded Oct 2026 (Decision 1); its narrower 112-bit-only deprecation would misstate the final.
- **`firecrawl-local login` / API-key cloud fetch for NSA**: not attempted — sign-in wall per tool output; browser archiving is the coordinator's route, not a keyless researcher's.
- **Undated "2035 is the deadline" folklore** (press/vendor summaries): excluded per README inclusion rule; only rows with a dated primary locator appear above.

## Negative results

- `site:commission.europa.eu … roadmap` search returned the May 2024 stocktake COM(2024) 198 and July 2025 quantum-leader news — **no Oct 2024 recommendation exists** in results; the dated primaries are 11 Apr 2024 (Rec.) and 23 Jun 2025 (Roadmap). Recorded as the falsification in Contradictions 1.
- Direct fetches of all three NSA PDFs (F16–F18): HTTP 403 (Akamai) via curl **and** `firecrawl-local scrape`; `read_page` refuses non-text PDFs. Negative access result; mitigated only to `snippet-verified`.
- `https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng` via curl: HTTP 202, 0 bytes (bot challenge) — recovered via firecrawl-local (F13).
- NCSC guessed guidance URL (`/guidance/ncsc-advises-urgent-action-…`): 404; correct `/news/…` URL fetched instead (F6).
- NIST news article F19: 503 on fetch — status evidence carried by CSRC final page + PDF imprint instead.
- No primary snippet captured the CNSA "custom applications and legacy equipment" timetable row, and none captured the niche row's exclusive-use year — both recorded as gaps above, not findings.
- NCSC Dec 2026 statement contains **no new date** beyond refining "by 2031" → "by 1st January 2031" (F6) — a precision tightening, not a schedule change.

## Depth review

Scores (0–3, DEEP-RESEARCH.md §9), judged post-repair:

| Axis | Score | Sentence |
|---|---|---|
| Specificity | 3 | Every finding row carries a day-precision or source-precision date, named scope, URL and locator; year-only CNSA rows are kept year-only. |
| Independence | 1 | All load-bearing sources are the four regulators themselves (`regulator` 0.90) — by question design the primaries *are* the authorities; no source that disagrees exists in-class. The one semi-independent check (UK Gov PDF quoting CNSA rows) corroborates snippets only. |
| Corroboration | 2 | NIST/EU/NCSC rows rest on fetched full text (EU roadmap itself cross-cites NIST+NCSC). NSA PDF rows rest on single-index snippets repeated across queries — corroborated as text, not as fetched documents. |
| Contradiction | 3 | Four contradictions worked, not averaged: EU date falsification, CNSA 2033-vs-2031 layering, NIST draft→final scope change, 2030/2031 verb split. |
| Completeness | 2 | All four tasked authorities covered with draft+final/recommendation+roadmap layers; CNSSP 15 and EO/OMB primaries, EU national plans, and two CNSA timetable rows remain named gaps. |
| Actionability | 3 | Q9 can lift dated thresholds directly per authority+scope; the crosswalk states exactly which number belongs to which instrument. |

1. **Weakest claim.** The niche-equipment "exclusively by 2033" cell and, more broadly, every CNSSP 15 date — both rest on search-index snippets of 403-blocked PDFs. If keenable's index lagged a FAQ revision, 2030/2031 scope words ("unless otherwise noted" vs "unless otherwise granted an exception" — both variants appear across snippet mirrors) could be mis-scoped.
2. **What would change the conclusion.** Browser-archived F16/F17 PDFs: if the current FAQ reaffirms 2033 exclusive-use *over* CNSSP 15's 2031 mandate, Contradictions 2 inverts and the 2022 timetable becomes operative. A fetched CNSSP 15 or EO 14412/OMB M-26-15 text could likewise narrow the "prioritised systems" scope quoted here from IR 8547.
3. **What was not checked, and why.** CNSSP 15, EO 14412, OMB M-26-15, NSM-10 primaries (reachable only via the same blocked NSA/USG paths or out of the four-authority brief); EU Member-State national roadmaps; NCSC sector-regulator transpositions; NSA advisory PDF internals. Each is a named gap with its carrier source where one exists.
4. **What was fixed after asking.** (a) EU recommendation date corrected from the tasking's Oct 2024 hypothesis to fetched 11 Apr 2024. (b) NIST answer upgraded from ipd-only to final-Oct-2026 operative, with the 112-bit scope change extracted rather than glossed. (c) NCSC "by 2031" sharpened to 1 Jan 2031 via the fetched Dec 2026 statement. (d) NSA rows demoted to `snippet-verified` with the blocking evidence logged, instead of presented as fetched.
