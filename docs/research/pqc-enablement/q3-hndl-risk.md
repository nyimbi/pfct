# Q3 — Harvest-now-decrypt-later exposure: how to assess it

Research date: 2026-12-13. Researcher note for the `pqc-enablement` topic (row Q3 in `README.md`). Sources were fetched by the researcher on 2026-12-13; archiving into `docs/research/sources/` and registry merge are the coordinator's job, per the topic plan. No source was written to `sources/` by this note.

## Question and framing

**Question.** How should harvest-now-decrypt-later (HNDL) exposure be assessed — which formal model, which data-lifetime classes, and what evidence that recorded ciphertext is actually being collected?

**Hidden assumptions.**
- The adversary can record ciphertext today at scale and store it for years/decades; the open variable is not storage but motive, targeting, and eventual decryption cost.
- The collapse time Z (years until a cryptographically relevant quantum computer, CRQC, breaks deployed public-key cryptography) is unknown and opinion-based; any assessment that needs a point date for Z is building on sand.
- Confidentiality lifetime X is a property of a *data class* (set by statute, doctrine, or the intrinsic nature of the data), while migration time Y is a property of a *system*. Conflating the two units is the most common taxonomy error found.
- Retention period ≠ confidentiality lifetime. A record can be legally deletable in 6 years and still need secrecy for life (health records, below).

**Framings considered.**
1. *Deadline framing:* "migrate before Q-Day." Rejected as the primary frame: for long-lived data it is false comfort, because ciphertext created today under vulnerable algorithms is already exposed if X > Z, regardless of when migration finishes (Springer scoping review, §6.3 reasoning; Mosca 2015).
2. *Mosca-inequality framing:* compute X + Y vs Z per data class/system. Chosen as the formal core, with Z treated as a range/distribution, not a date.
3. *Standards-deadline framing:* assess exposure purely by whether a migration deadline (2030/2035) is met. Rejected as a substitute for exposure assessment (retained as the policy output), because deadlines encode Z assumptions implicitly and say nothing about data already harvested.

**Chosen:** framing 2 for exposure, operationalised through the EU/TNO scoring taxonomy (weakness × impact × migration effort), with framing 3's dates as the remediation targets that taxonomy produces.

## Search lanes

Lane 1 (this session): RustXNG search for leads (snippets treated as leads only), then direct `curl` / `firecrawl-local scrape` full-text fetches. Queries logged verbatim (all 2026-12-13, RustXNG):

1. `Mosca theorem X+Y>Z cybersecurity quantum computers paper PDF satisfy shelf-life migration time` — 10 hits; rank 2 ePrint 2015/1075, rank 1 ETSI Mosca keynote PDF.
2. `NCSC UK preparation post-quantum cryptography prepare migrate timeline three phases guidance` — 10 hits; rank 1 NCSC timelines page.
3. `EU Commission recommendation coordinated implementation roadmap post-quantum cryptography 2024 high-risk data lifetime classification` — 10 hits; rank 1 EUR-Lex 2024/1101, rank 3 EC roadmap PDF.
4. `harvest now decrypt later recorded ciphertext threat evidence NSA data lifetime taxonomy migration urgency days years classification` — 10 hits; rank 9 NSA HNDL article, rank 7 arXiv 2603.01091, rank 10/1 Springer scoping review PDF.
5. `NSA CNSA 2.0 suite timeline 2025 2030 2033 software firmware signing full defined legacy` — 10 hits; rank 1 CNSA 2.0 Algorithms PDF (media.defense.gov).
6. `NCSC "harvest now decrypt later" OR "store now decrypt later" preparing post quantum cryptography guidance 2023` — 10 hits; rank 1 CISA/NSA/NIST factsheet PDF.
7. `"Mosca" "Security shelf-life" x=?? years health information trade secrets 25 years migration` — 5 hits; rank 2 ePrint snippet confirming x examples.
8. `CISA NSA NIST joint fact sheet preparing for post-quantum era harvest now decrypt later adversaries collecting encrypted data` — 10 hits; rank 1/10 factsheet PDF.
9. `Bank for International Settlements Project Leap post-quantum cryptography harvest now decrypt later capture store encrypted data report PDF` — 10 hits; rank 1 BIS Leap phase-1 PDF, rank 3 BIS project page.

Fetches attempted (verbatim commands, outcomes; full text held in researcher scratch, to be archived by coordinator):

- `curl -L -A "Mozilla/5.0" -o 1075.pdf https://eprint.iacr.org/2015/1075.pdf` → **Cloudflare challenge stub** (5,010 bytes HTML, "Just a moment…"), not the paper. Substituted below.
- `firecrawl-local scrape https://eprint.iacr.org/2015/1075` → success; abstract page fetched. Title-check: page heading, `citation_title`, and og:title all "Cybersecurity in an era with quantum computers: will we be ready?", author Michele Mosca, received 2015-11-05.
- `curl -L -A "Mozilla/5.0" -o mosca-2015-aegis.pdf https://quantum-aegis.ca/quantum-safe-publications/2015-1075.pdf` → success (64,880 bytes, 4 pp.); p.1 title matches the ePrint abstract exactly. This mirror copy is the fetched full text quoted for Mosca.
- `curl -L -o KEYNOTE_UNIVERSITYofWATERLOO_MOSCA.pdf https://docbox.etsi.org/Workshop/2023/02_QUANTUMSAFECRYPTOGRAPHY/EXECUTIVE_TRACK/KEYNOTE_UNIVERSITYofWATERLOO_MOSCA.pdf` → success (3,814,892 bytes, 35 slides, created 2023-02-13).
- `firecrawl-local scrape https://www.ncsc.gov.uk/guidance/pqc-migration-timelines` → success (34,775 chars markdown).
- `firecrawl-local scrape https://www.ncsc.gov.uk/whitepaper/next-steps-preparing-for-post-quantum-cryptography` → success (22,278 chars).
- `curl https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng` → 0 bytes. `firecrawl-local scrape` same URL → success (27,425 chars).
- `curl -L https://ec.europa.eu/newsroom/dae/redirection/document/117507` → EU Coordinated Implementation Roadmap PDF (553,179 bytes, "Part 1, Version: 1.1 … 11.06.2025", 17 pp.).
- `curl -L https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF` → **Access Denied 403** (485 bytes). `firecrawl-local scrape` same URL → Access Denied stub, `blocked:true`.
- `firecrawl-local scrape https://www.nsa.gov/Cybersecurity/.../Article/4616296/post-quantum-cryptography-a-digital-armor` → 403 Access Denied; `curl` same → 403 stub.
- `firecrawl-local scrape https://nsacyber.github.io/CNSA-Suite/announcements/index.html` and `curl https://nsacyber.github.io/CNSA-Suite/` → GitHub Pages 404.
- `firecrawl-local scrape "https://cisa.gov/sites/default/files/2023-08/Quantum%20Readiness_Final_CLEAR_508c%20%283%29.pdf"` → success (10,780 chars; header "As of August 17, 2023", TLP:CLEAR).
- `curl https://arxiv.org/abs/2603.01091` → success; title-check: `<title>` and og:title "On the Practical Feasibility of Harvest-Now, Decrypt-Later Attacks". Full text via `curl https://arxiv.org/html/2603.01091v1` (313,214 bytes).
- `curl https://link.springer.com/article/10.1007/s44196-026-01526-2` → client-challenge stub (3,038 bytes). `firecrawl-local scrape` same URL → success (98,201 chars; open access, published 20 August 2026).
- `firecrawl-local scrape https://bis.org/project/leap` → success (page "Last updated 11 December 2025").
- `curl -L https://bis.org/publications/project-leap-phase-1-quantum-proofing-financial-system.pdf` → **truncated/corrupt** (2,109,440 bytes; `pdftotext` fails: "Invalid XRef entry 0 … Top-level pages object is wrong type"). Not cited.
- `curl -L https://publications.tno.nl/publication/34643386/fXcPVHsX/TNO-2024-pqc-en.pdf` → success (2,344,352 bytes, 117 pp., PQC Migration Handbook 2nd ed.); text extracted with `pdftotext -layout`.

## Findings

Kinds use the RESEARCH.md vocabulary (`regulator`, `analyst`, `review`, …) as a *guess* for the coordinator's registry; academic preprints/talks have no exact kind in that list and are marked `review` with status noted.

| # | Claim | Source title | Exact URL | Kind (guess) | Locator |
|---|---|---|---|---|---|
| F1 | Mosca defines x = security shelf-life (examples: x=0 real-time only; x=10, 20, 100 years for personal health information, trade secrets, national security information), y = migration time (y=0 for a single-vendor auto-update; y ≥ 15 years for an untested method in a constrained multi-player standardisation), z = collapse time; "If x + y > z, we have a serious problem today" because information protected at the end of the y years can be broken in less than x years from then. | Cybersecurity in an era with quantum computers: will we be ready? (Mosca, ePrint 2015/1075) | https://eprint.iacr.org/2015/1075 (abstract); full text fetched at https://quantum-aegis.ca/quantum-safe-publications/2015-1075.pdf | review (preprint; published IEEE S&Pmag 2015 version not fetched) | §1 "The Problem", p.1, bullets 1–3 and following paragraph |
| F2 | Mosca's own 2015 collapse-time estimate: "a 1/7 chance of breaking RSA-2048 by 2026 and a 1/2 chance by 2031" — i.e. a median Z of ≈16 years from 2015. | Same as F1 | https://eprint.iacr.org/2015/1075 | review | §1, "So what is z?" → "At present … I estimate…" |
| F3 | Mosca's 2023 ETSI keynote restates the split rule: for critical infrastructure "Make sure y<z"; for data that "must remain confidential over time (record now, decrypt later)" make sure x+y<z. Confidentiality (key establishment) and authenticity/availability (signatures, infrastructure) have different sufficient conditions. | PowerPoint Presentation (Mosca keynote, ETSI Quantum-Safe Cryptography Workshop 2023) | https://docbox.etsi.org/Workshop/2023/02_QUANTUMSAFECRYPTOGRAPHY/EXECUTIVE_TRACK/KEYNOTE_UNIVERSITYofWATERLOO_MOSCA.pdf | review (talk slides) | Slide with "Security shelf-life (x years) / Migration time (y years) / Collapse time (z years)" and the two make-sure rules (extracted text lines 134–146) |
| F4 | EU high-risk test: a use case is high-risk if "compromising confidentiality after 10 years or more would still cause significant damage"; data needing ≥10 years' confidentiality "should be protected from quantum computer attacks starting no later than by the end of 2030" (quantum-vulnerable standalone mechanisms shall not be used for high-risk after end-2030, medium-risk after end-2035). | A Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography (NIS CG PQC Workstream, Part 1 v1.1, 11.06.2025) | https://ec.europa.eu/newsroom/dae/redirection/document/117507 (via https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography) | regulator | §4.1, §4.2 item 2, timeline box (Milestones 31.12.2026 / 31.12.2030 / 31.12.2035) |
| F5 | EU roadmap adopts the TNO PQC Migration Handbook §2.4 model: quantum risk level (low/medium/high) from three factors — quantum weakness, expected impact, migration time/effort — mapped from handbook risk score 1=low, 2=medium, 3–4=high; "If confidentiality needs to be protected, then the quantum risk level is medium or high"; "If the transition effort is high (taking more than 8 years), the quantum risk level is medium or high"; high effort + high impact (e.g. software updates) = high. The model "incorporates the quantities present in Mosca's theorem" but factors Z into the timeline dates rather than the per-system score. | Same EU roadmap | https://ec.europa.eu/newsroom/dae/redirection/document/117507 | regulator | §5 "Estimating the quantum risk", incl. score-mapping table and rough classification bullets (pp.9–10) |
| F6 | EU roadmap Z inputs (reported, not primary-fetched here): BSI study updated 2024 — CRQC "likely … feasible in a maximum of 16 years (i.e. by 2040 or earlier)", reducible to 10 years if heuristics verify; Global Risk Institute Quantum Threat Timeline — 19%–34% chance of breaking RSA-2048 in 24h within the next decade. Migration duration: previous transitions "well over five years"; full migration "about 5 to 10 years". | Same EU roadmap | https://ec.europa.eu/newsroom/dae/redirection/document/117507 | regulator (reporting BSI/GRI) | §2 Introduction (BSI/GRI figures); §4.2 item 3 (5–10 years) |
| F7 | NCSC: for key establishment/encryption there is a present-tense recording risk — "an attacker collecting and storing data today and decrypting it at some point in the future" — but given storage cost over decades it is "only likely to be worthwhile for very high-value information", so it is a relevant threat now for organisations needing long-term protection of very high-value data. Signatures are a different threat (forgery once a CRQC exists), to be considered before a CRQC exists for long-lived trust anchors. Parameter-set choice should follow "the sensitivity and the lifetime of the data being protected". | Next steps in preparing for post-quantum cryptography (NCSC whitepaper, Nov 2023, updated Aug 2024) | https://www.ncsc.gov.uk/whitepaper/next-steps-preparing-for-post-quantum-cryptography | regulator | §"Traditional PKC … primarily used for" → key-establishment and digital-signature paragraphs; parameter-set paragraph |
| F8 | NCSC discovery duty includes "forming a record of the data you hold (including its expected lifetime and its value to an adversary)"; prioritisation is by "most valuable or long-lived data"; milestones: discovery + initial plan by 2028, highest-priority migration by 2031, complete migration by 2035. | Timelines for migration to post-quantum cryptography (NCSC, Mar 2025) | https://www.ncsc.gov.uk/guidance/pqc-migration-timelines | regulator | Executive summary milestones; §Discovery and assessment; §6 table (2028/2031/2035) |
| F9 | CISA/NSA/NIST joint factsheet: "cyber threat actors could be targeting data today that would still require protection in the future (or in other words, has a long secrecy lifetime), using a catch now, break later or harvest now, decrypt later operation." Inventory should record "when and where quantum-vulnerable cryptography is being leveraged to protect the most sensitive and critical datasets and include estimates on length of protection for these datasets"; prioritise "high impact systems, industrial control systems (ICSs), and systems with long-term confidentiality/secrecy needs". | Quantum-Readiness: Migration to Post-Quantum Cryptography (CISA, NSA, NIST factsheet, as of 17 Aug 2023) | https://cisa.gov/sites/default/files/2023-08/Quantum%20Readiness_Final_CLEAR_508c%20%283%29.pdf (mirror fetched: media.defense.gov copy was 403-blocked) | regulator | §Why prepare now; §Prepare a cryptographic inventory; §Supply chain quantum-readiness, prioritisation bullet |
| F10 | BIS Project Leap (central-bank payment systems): "Malicious actors can intercept and store confidential, classically encrypted data with the intention of decrypting it later when quantum computers become powerful enough to do so. This means that data stored or transmitted today are, in fact, exposed to 'harvest now, decrypt later' attacks"; payment systems "require long-term data confidentiality"; transition "should be initiated well in advance". | Project Leap (BIS Innovation Hub project page, last updated 11 Dec 2025) | https://bis.org/project/leap | regulator | §"Quantum computers present a cyber threat to financial data"; Phase-2 paragraph |
| F11 | TNO handbook taxonomy (§2.4): weakness 0=quantum-safe, 1=not yet in danger (symmetric/hash), 2=replace; impact 1/2/3 where impact 3 requires a realistic interceptor *and* data that "need[s] to stay confidential for at least 10 years" and still significantly impacts in 10–20 years (state secrets, IP, confidential contracts, special personal information); migration effort 1=≤2 yr, 2=≤8 yr, 3=>8 yr; combined quantum risk score 0–4, where 4 (acute) is glossed as migration effort + secrecy duration exceeding time-to-CRQC. §3.1 restates Mosca and adds a waiting-for-certified-implementations term: migrate so X+Y+M < Z. | The PQC Migration Handbook, 2nd ed. (TNO/AIVD/CWI, 2024; PDF created 2025-09-10) | https://publications.tno.nl/publication/34643386/fXcPVHsX/TNO-2024-pqc-en.pdf | analyst | §2.4.2–2.4.5 (pp.37–43), Fig.2.6 flowchart ≥10-year test; §3.1 (pp.45–46), Table 3.1 |
| F12 | Scoping-review lifetime chart (42 sources): national-security confidentiality 25 yr default, 50/75 yr exemptions (EO 13526); health confidentiality tracks record life (retention examples 30 yr research, 75 yr VA; HIPAA's 6 yr is documentation retention, not a secrecy lifetime); genomic/biometric "effectively perpetual"/immutable; financial records years-to-decades (BIS: "often decades"); legal privilege long-lived to perpetual across distinct doctrines. Review's exposure ratings are explicitly "reasoned inferences rather than measurements"; readiness evidence absent for health/genomics/law. | Harvest Now, Decrypt Later as a Cross-sector Threat (Int. J. Computational Intelligence Systems 19:430, 20 Aug 2026) | https://link.springer.com/article/10.1007/s44196-026-01526-2 | review (peer-reviewed scoping review; search pragmatic, not exhaustive — authors' own limitation) | Abstract; §2.2 Mosca; §4.1–4.5; §6.1; Limitations |
| F13 | Recorded-ciphertext economics (preprint, testbed + model): adversary archive storage at a fully-loaded cloud upper bound of $12.16/TB-year; harvesting 1% of global traffic ≈ 88 EB/yr ≈ $1.1B/yr archive cost, 10% ≈ $11B/yr, 100% ≈ $107B/yr (at-rest only, interception capex excluded); authors conclude retaining intercepted traffic is "economically trivial" relative to the later decryption phase, shifting defence to per-session quantum-cost inflation (rekeying, larger parameters) and collection friction (ECH). | On the Practical Feasibility of Harvest-Now, Decrypt-Later Attacks (Blanco-Romero et al., arXiv:2603.01091v1, 1 Mar 2026) | https://arxiv.org/abs/2603.01091 (full text https://arxiv.org/html/2603.01091v1) | review (preprint, not peer-reviewed) | Abstract; §5.3/Table 2 storage economics; §6 defence axes |

No claim above rests on a RustXNG snippet; every URL was fetched and title-checked in-session (two titles checked against abstract-page metadata where the publisher PDF was challenge-walled: ePrint 2015/1075 and arXiv:2603.01091).

## Theory

### Mosca's inequality, formalised

Fix an assessment time t = 0 (years). For a data class *d* protected by quantum-vulnerable public-key cryptography in a system *s*:

- **X_d ≥ 0** — security shelf-life / confidentiality lifetime: years, from creation/transmission, during which disclosure of *d* causes significant damage. X is set by policy/law/physics (statute, doctrine, immutability), not by the encrypting system. Mosca's anchors: X = 0 (real-time only), 10, 20, 100 (health, trade secrets, national security).
- **Y_s ≥ 0** — migration time: years until system *s*'s new ciphertext/signatures are quantum-safe. Anchors: Y = 0 (single-vendor auto-update), Y ≥ 15 (untested method, constrained environment, many parties must agree).
- **Z ≥ 0** — collapse time: years until a CRQC (or other advance) breaks the deployed public-key cryptography. Z is a random variable with a wide, expert-elicited distribution; it is not observable today.

Ciphertext for *d* created at time τ ∈ [0, Y] (still vulnerable) is sensitive until τ + X_d. An adversary who records it decrypts it at Z. The datum is therefore **exposed iff τ < Z < τ + X_d** (harvested before collapse, still sensitive at collapse). The worst case is the last vulnerable ciphertext, τ → Y, giving Mosca's condition, verbatim from the primary:

> "If x + y > z, we have a serious problem today, since information protected by quantum-vulnerable tools at the end of the next y years can be broken by quantum attacks in less than x years from then." (Mosca 2015, §1)

Equivalently: **timely migration iff X + Y ≤ Z** (TNO writes the safe side as X + Y < Z, §3.1; the boundary X+Y = Z is measure-zero under any continuous Z). Two corollaries matter for assessment:

1. **Already-exposed data:** if X_d > Z, even ciphertext created at τ = 0 is exposed. No future migration speed repairs it; the loss occurred at transmission. (Springer §2.2 states this special case explicitly.)
2. **Authenticity is not HNDL:** signatures cannot be harvested for later forgery advantage in the same way; the sufficient condition is only **Y < Z** (migrate before collapse), with extra urgency for long-lived trust anchors whose verification must remain trustworthy across Z (Mosca ETSI 2023; NCSC whitepaper signature paragraph). Long-lived *devices* enter through Y (refresh cycles), not X.

**Probabilistic form (the usable version).** Since Z is unknown, replace the inequality on a point estimate with a probability over an elicited Z distribution, gated by harvest feasibility:

P(exposed_d) ≈ P(harvested_d) · P(Z < X_d + Y_s)

where P(harvested_d) is the adversary-economics term (NCSC: worthwhile only for very high-value data given decades of storage; arXiv:2603: archive storage ≈ $12.16/TB-yr at a cloud upper bound, so targeted harvest of high-value flows is cheap, indiscriminate global harvest is $10^9–$10^11/yr archive-only). An assessment that reports only the binary X+Y>Z without the Z range and the harvest term overstates precision.

**Standards-body operationalisation.** EU/TNO do not ask assessors to estimate Z per system. Z is folded into fixed policy dates (high-risk done by 2030, medium by 2035), and per-system risk is scored on the controllable factors: weakness (0/1/2), impact (1/2/3, with the impact-3 test requiring ≥10-year secrecy + realistic interception), effort (≤2 yr / ≤8 yr / >8 yr mapped to Y). Combined score 0–4 (TNO) → low/medium/high (EU: 1/2/3–4). TNO §3.1 additionally allows an explicit standards-maturity wait M, giving **X + Y + M < Z** for planning against certified implementations; EU instead says use tested hybrid solutions now, i.e. it refuses to let M excuse delay for high-risk classes.

### Worked instance (fetched numbers only)

Assessment year 2026 (this research). Inputs, each traced above:

- Z range: BSI via EU roadmap — CRQC feasible within **10–16 years** (F6); GRI via EU/TNO — **19–34% within 10 years**, >60% within 20 years (F6, F11 §2.4.1/§3.1: "conservative estimate … 2040, less conservative … 2030"). Use Z ∈ [10, 16] years as the plausible band, not a date.
- Y range: EU — full migrations take **5–10 years**; >8 years = high effort (F5, F6). Use Y ∈ [5, 10].
- X classes: EU high-risk threshold **X ≥ 10 yr** with significant damage = high (F4); Mosca health/trade-secret anchor **X = 20 yr** (F1); classified default **X = 25 yr** (F12, EO 13526 via Springer).

| Data class | X (yr) | Y (yr) | X+Y | vs Z∈[10,16] | Verdict |
|---|---:|---:|---:|---|---|
| EU threshold case (minimum high-risk) | 10 | 5 | 15 | inside band | Safe only if Z takes its maximum (16); exposed under the reduced 10-yr estimate. Borderline → EU still requires protection by end-2030 (F4). |
| EU threshold, slow migration | 10 | 10 | 20 | > 16 | Exposed under every Z in band. |
| Mosca health/trade-secret example | 20 | 15 (Mosca's ≥15 anchor) | 35 | ≫ 16 | Exposed; also X=20 > Zmax=16 → already-exposed at τ=0 (corollary 1). |
| Classified information (default declassification) | 25 | 5 (fastest EU band) | 30 | ≫ 16 | Exposed regardless of migration speed; X alone exceeds Zmax. |

The inequality bites exactly where the EU draws its line: the *minimum* high-risk class (X=10) is only marginally timely even with the fastest plausible migration (Y=5) and the latest plausible collapse (Z=16) — 15 ≤ 16 with one year of slack — which is why the EU demands high-risk completion by 2030 (≈4 years from this research, i.e. inside even the fastest Y band) rather than by the 2035 disallowance date it cites from NIST IR 8547. Any class with X ≥ 20 fails under the whole Z band before Y is even added.

## Contradictions

1. **Is bulk harvesting cheap or prohibitive?** NCSC (F7): decades of storage costs make HNDL "only likely to be worthwhile for very high-value information". arXiv:2603 (F13): retaining intercepted traffic is "economically trivial" *relative to the decryption phase*, at $12.16/TB-yr archive-only. Both can hold: NCSC is making a targeting/value statement for a typical organisation's data; arXiv is modelling a positioned state adversary's marginal archive cost and explicitly excludes interception capex. Resolution for assessment: P(harvested) is high for targeted high-value flows, contested/unquantified for indiscriminate bulk. Neither source measures actual adversary archives.
2. **When is Z?** Mosca 2015: median ≈2031 (½ chance of breaking RSA-2048 by 2031, F2). BSI 2024 via EU: ≤16 years to ≈2040, possibly 10 (F6). GRI 2024 via EU/TNO/Springer: 19–34% within a decade, ≈39% by 15 yr, ≈60% by 20 yr, 28/32 experts ≥70% by 30 yr (F12 §2.2). The 2015 median is earlier than the 2024 conservative tail; expert distributions disagree by roughly a decade at the median. Any X+Y verdict within ±5 years of the boundary is estimate-sensitive — hence the band treatment above.
3. **TNO effort bands are internally inconsistent.** §2.4.4 text: effort 2 = "up to 8 years", effort 3 = ">8 years". Table 3.1 (§3.1): effort 1 = 0–2 yr, effort 2 = **5–8** yr, effort 3 = >8 yr — leaving 2–5 years unmapped. The EU roadmap only uses the >8-year threshold (F5), which is consistent in both, so the EU mapping survives; a PFCT-side scoring rubric must pick one banding and say so.
4. **"Already exposed" vs "at risk".** Springer §6.1/§6.3 calls multi-decade/perpetual classes "already exposed in the strong sense" while simultaneously labelling this a reasoned inference contingent on expert Z estimates, not a measurement (F12). EU/NCSC/CISA language is prospective risk ("could be targeting", F9; "relevant threat now", F7). The deterministic Mosca reading needs a realised Z; the policy reading needs only P(Z < X+Y) non-trivial. PFCT wording should use the probabilistic form.
5. **Endpoint strictness differs.** NCSC: *all* systems migrated by 2035 (F8). EU: high by 2030, medium by 2035, low "as much as feasible" by 2035 (F4). Not a contradiction about exposure, but the two regulators encode different risk appetites for the low class; Q2/Q9 must not merge them into one date.
6. **Retention ≠ secrecy (source-level trap, resolved in-corpus).** HIPAA's 6-year figure and financial retention rules (3/6/7 years) are retention periods; Springer (F12 §4.2/§4.4) shows confidentiality duties tracking record/instrument life instead (decades). Any inventory that copies a retention schedule into X without this check understates exposure by an order of magnitude.

## Gaps

- **CNSA 2.0 primary not fetched.** NSA and media.defense.gov returned 403 Access Denied on both curl and firecrawl-local; nsacyber.github.io paths 404'd. CNSA *lifetime* guidance therefore enters this note only second-hand (Springer quoting NSA p.16 on decades-long NSS lifecycles, F12 §4.1). CNSA dates themselves are Q2's row; Q3's X-class evidence does not depend on them, but a primary CNSA fetch remains owed before synthesis.
- **No measurement of actual harvesting.** CISA ("could be targeting", F9), BIS ("can intercept and store", F10), and Springer §7 all concede prevalence is "not directly measurable from open sources". There is no fetched evidence of a specific adversary archive, its size, or its triage. P(harvested) remains a judgement term.
- **BSI and GRI primaries not fetched.** Z ranges arrive via EU roadmap (F6), TNO (F11), and Springer (F12) — three fetched secondaries triangulating the same surveys, but the BSI "Status of quantum computer development" v2.1 (2024) and GRI Quantum Threat Timeline Report 2024 PDFs were not themselves retrieved.
- **TNO Figure 2.7 combination matrix is graphical.** The score definitions (§2.4.5 text) were extracted cleanly, but the exact weakness×impact×effort → 0–4 table is a figure; the EU's 1/2/3–4 → low/medium/high summary (F5) had to stand in for cell-level values.
- **Readiness evidence holes are findings, not absences of risk.** Springer found no rigorous sector readiness evidence for health care, genomics, or law (F12 §5.5) — precisely the longest-X classes. No fetched source measures Y for those sectors.
- **BIS Project Leap phase-1 PDF corrupt** (see Search lanes); BIS claims rest on the fetched project page (F10), adequate for the HNDL statement but not for the report's internal lifetime figures (those arrive via Springer).
- **Maturity of the economics preprint.** arXiv:2603.01091 (1 Mar 2026) is unrefereed; its $/TB-yr and global-traffic point estimates carry stated fixed assumptions (session-size distribution, traffic growth 20–30%, storage-price drift −10%/+20%) that a PFCT assessment should propagate as ranges, not points.

## Quantities

| Quantity | Value | Unit / horizon | Source (fetched) | Date of source |
|---|---:|---|---|---|
| EU high-risk confidentiality threshold | ≥10 years + significant damage if broken after 10 yr | years of secrecy X | EU roadmap §4.2 (F4) | 2025-06-11 |
| EU high-risk completion deadline | end of 2030 (no standalone quantum-vulnerable PK for high-risk after) | date | EU roadmap §4.1–4.2 (F4) | 2025-06-11 |
| EU medium-risk completion | end of 2035 | date | EU roadmap timeline box (F4) | 2025-06-11 |
| EU First Steps / national roadmaps | by 31.12.2026 | date | EU roadmap Milestone 1 (F4) | 2025-06-11 |
| NCSC milestones | discovery+plan 2028; highest-priority done 2031; all migrated 2035 | dates | NCSC timelines (F8) | 2025-03 |
| Z band (BSI via EU) | feasible in ≤16 yr (by ≈2040); possibly 10 yr | years to CRQC | EU roadmap §2 (F6) | study updated 2024, reported 2025 |
| Z probabilities (GRI via EU/TNO) | 19–34% within 10 yr; >60% within 20 yr | probability | EU §2; TNO §2.4.1 (F6/F11) | 2024 survey |
| Mosca 2015 median Z | 1/7 by 2026; 1/2 by 2031 | probability by year | Mosca 2015 §1 (F2) | 2015-11-05 |
| Migration duration Y (system/full) | >5 yr (previous transitions); 5–10 yr full; >8 yr = high effort | years | EU §2, §4.2, §5 (F5/F6) | 2025-06-11 |
| TNO effort bands | 1: ≤2 yr; 2: ≤8 yr (Table 3.1: 5–8 yr); 3: >8 yr | years (Y) | TNO §2.4.4, Table 3.1 (F11) | 2nd ed. 2024 |
| Mosca X anchors | 0; 10; 20; 100 | years of secrecy | Mosca 2015 §1 (F1) | 2015 |
| Mosca Y anchors | 0 (auto-update); ≥15 (untested, multi-player) | years | Mosca 2015 §1 (F1) | 2015 |
| Classified confidentiality (US) | 25 yr default; 50/75 yr exemptions | years (X) | Springer §4.1 via EO 13526 (F12) | order 2009, charted 2026 |
| Health record life examples | 30 yr (FDA research); 75 yr (VA) | years retained ⇒ secrecy ≥ retention | Springer §4.2 (F12) | charted 2026 |
| Archive storage cost (HN-DL) | $12.16/TB-year (cloud upper bound, at-rest) | USD / TB / yr | arXiv:2603 Table 2 (F13) | 2026-03-01 |
| Global harvest archive scenarios | 1% ≈ $1.1B/yr (88 EB/yr); 10% ≈ $11B/yr; 100% ≈ $107B/yr | USD/yr, archive only | arXiv:2603 Table 2 (F13) | 2026-03-01 |

## Decisions

- **Assessment unit = (data class × system) pair.** X from the data class (statute/doctrine/immutability), Y and weakness from the system, impact from both. Mirrors CISA's inventory instruction (F9), NCSC's lifetime-and-adversary-value record (F8), and EU/TNO's per-use-case scoring (F5/F11). Reversal evidence: a fetched primary that scores exposure at whole-organisation level only.
- **Z as a 10–16-year band with elicited probabilities, never a date.** Mosca's binary test is reported against the band (safe only if X+Y ≤ 10 is robust; X+Y > 16 is exposed under all fetched estimates; between is contested). Reversal evidence: a fetched primary BSI/GRI distribution materially outside 10–20 years at the 20% tail.
- **EU ≥10-year + significant-damage test adopted as the "high" X-class boundary**, because it is the only fetched regulator rule that maps a secrecy lifetime directly to a migration deadline (F4), and TNO's impact-3 flowchart independently uses ≥10 years (F11). Classes below 10 years are not "safe" — they fall to medium/low via the score mapping and Y.
- **Retention schedules are not X.** Where only retention is documented, X must be argued from sensitivity persistence (Springer §4.2 pattern, F12), and the inference labelled. This is the single easiest way to understate PFCT findings, so the rubric should force the distinction.
- **Signature/authenticity exposure assessed separately** with the Y < Z condition and trust-anchor lifetime (F3/F7), not folded into X. Q5 owns the algorithm side; Q3 owns only the timing rule.

## Rejected options

- **Point-estimate Mosca** ("Z = 2035, therefore X > 9 is exposed"): rejected — every fetched Z source is a distribution (F2/F6/F12), and 2035 in EU/NCSC texts is a policy disallowance date (NIST IR 8547 draft, NSM-10 goal), not a forecast.
- **Storage-cost dismissal** ("decades of storage ⇒ nobody harvests", a careless reading of NCSC F7): rejected — NCSC itself scopes the claim to very-high-value data, CISA/BIS assert current targeting/interception capability (F9/F10), and arXiv:2603 prices targeted archival as cheap (F13).
- **Citing NSA CNSA/HNDL pages from search snippets:** rejected — both fetches returned 403 (see Negative results); snippet text was not used for any claim.
- **Vendor/secondary lifetime tables** (consultancy "data-class → years" charts appearing in search results): rejected — no method, no statute, undated; the Springer chart (F12) and EU/TNO rules (F4/F5/F11) cover the same ground with traceable sources.
- **TNO Table 3.1 banding (5–8 yr) over §2.4.4 text (≤8 yr)** without flagging: rejected as silent choice; the gap is recorded as Contradiction 3 and Q9 must resolve it explicitly.

## Negative results

- `curl https://eprint.iacr.org/2015/1075.pdf` → Cloudflare challenge HTML stub, not the PDF. Workaround fetched: ePrint abstract page via firecrawl + author-site mirror PDF; titles match exactly.
- `curl https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng` → 0 bytes. Workaround fetched: same URL via firecrawl-local (27,425 chars). Result: the 2024 Recommendation itself contains **no** lifetime classes, harvest language, or 2030/2035 deadlines (string counts: harvest 0, lifetime 0, high-risk 0) — the taxonomy lives in the 2025 roadmap, not the Recommendation. Recording this prevents a common citation error.
- `curl` and `firecrawl-local scrape` on `https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF` → 403 Access Denied (485-byte stub / `blocked:true`). CNSA 2.0 primary **not** obtained in this note.
- `curl` and firecrawl on `https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/Article-Display/Article/4616296/…` → 403 Access Denied. NSA HNDL article **not** obtained; no snippet text cited.
- `https://nsacyber.github.io/CNSA-Suite/` and `…/announcements/index.html` → GitHub Pages 404 (both curl and firecrawl).
- `curl https://link.springer.com/article/10.1007/s44196-026-01526-2` → client-challenge stub. Workaround fetched: firecrawl-local (full open-access text).
- `curl https://bis.org/publications/project-leap-phase-1-quantum-proofing-financial-system.pdf` → truncated file (2,109,440 bytes); `pdftotext` reports corrupt xref/top-level pages. Not cited; BIS landing page fetched instead.
- Search for a regulator-published numeric lifetime-class table (e.g. "Class A/B/C data, X years") in CNSA/NCSC/EU primaries → **none found**. Lifetimes are handled as per-class judgements against thresholds (EU ≥10 yr; TNO impact flowcharts), not as a universal class table. This absence is itself the answer to "which lifetime classes do standards bodies use": they use thresholds and scoring factors, not fixed classes — with one partial exception, the classification regimes charted by Springer (F12).

## Depth review

Scores are 0–3 per DEEP-RESEARCH.md stage 9 (3 = strongest), judged by the researcher on 2026-12-13.

- **Specificity: 3.** Every load-bearing claim carries a number with unit and source date (Quantities table): 10-year EU threshold, 5–10-year Y, 10–16-year Z band, $12.16/TB-yr, 25/50/75-year classification lifetimes. No "long-term" claim stands without a year figure attached or an explicit "unknown" (P(harvested)).
- **Independence: 2.** Sources span a primary academic author (Mosca, incl. his own mirror), three regulators (EU, NCSC, CISA/NSA/NIST factsheet via CISA), an intergovernmental body (BIS), a national research institute handbook (TNO), a peer-reviewed review, and an unrefereed economics preprint. No vendor source is used. Docked one point because the Z distribution's primaries (BSI, GRI) were not fetched directly — independence of the *numbers* is asserted through three corroborating secondaries, not proven at source.
- **Corroboration: 2.** The Mosca inequality is confirmed in four independent fetched texts (Mosca 2015, Mosca ETSI 2023, TNO §3.1, EU §5 attribution, Springer §2.2). The ≥10-year threshold is confirmed twice (EU rule, TNO impact-3 test). Docked because CNSA corroboration failed (403) and the BIS phase-1 PDF is corrupt, leaving two expected corroborations unlanded.
- **Contradiction: 3.** Six contradictions recorded with both sides cited (harvest economics, Z timing, TNO band inconsistency, deterministic-vs-probabilistic exposure language, NCSC-vs-EU endpoint strictness, retention≠secrecy). Each was searched for, not stumbled into.
- **Completeness: 2.** The note covers the formal model, probabilistic form, authenticity variant, EU/TNO taxonomy, NCSC/CISA inventory duties, lifetime chart by data class, and harvest economics. Docked because CNSA lifetime guidance is absent (blocked) and readiness/Y evidence for the longest-X sectors (health, genomics, law) does not exist in the fetched corpus — a gap in the world, mirrored honestly rather than filled.
- **Actionability: 3.** The output is a computable rubric: per (data class × system), record X (with retention≠secrecy check), Y band, weakness, impact; apply X+Y vs Z∈[10,16] plus EU score bands; classes at X≥20 fail under all fetched Z estimates before migration speed is considered. A PFCT lane can execute this against a cryptographic inventory today.

**Weakest claim.** F13's harvest-economics conclusion (archive storage "economically trivial") rests on a single unrefereed March-2026 preprint whose global-traffic scenarios use fixed session-size/traffic assumptions and exclude interception capex. It is the only fetched source pricing P(harvested), so it carries weight it has not yet earned peer-review-wise.

**What would change the conclusion.** (a) A fetched BSI/GRI primary putting P(CRQC ≤ 10 yr) below ~5% would move the EU-threshold case (X=10, Y=5) from borderline-exposed to timely, though X≥20 classes would remain exposed under any Z ≤ 20. (b) A fetched CNSA primary with explicit secrecy-lifetime classes could replace the EU threshold as the high-X boundary for NSS-scoped assessments. (c) Peer review or replication of arXiv:2603's storage model would firm up (or puncture) the P(harvested) term.

**What was not checked, and why.** CNSA/NSA primaries (403-blocked on every lane available here; Q2 may have a working lane); BSI/GRI primary PDFs (time-boxed triage — three fetched secondaries agree); the IEEE magazine version of Mosca 2015 (ePrint preprint fetched and title-matched; journal pagination not needed for the inequality); TNO Figure 2.7 cell values (graphical; EU summary used).

**What was fixed during review.** The first draft treated NCSC's storage-cost sentence as a general dismissal of HNDL; against F13's numbers and NCSC's own "very high-value" scoping, that reading was withdrawn and became Contradiction 1. The worked instance was also rebuilt: an early version used Z=2035 as a point (rejected in Rejected options) before the BSI 10–16-year band was extracted from the EU roadmap §2.
