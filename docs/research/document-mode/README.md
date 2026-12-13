# Document-mode evaluation for PFCT

Audit trail for the research behind PFCT's document mode (`prompts/document.md`, the `document` gate, `schemas/document-evaluation.example.yaml`). Research dates: 2026-12-13. This is a deliberately scoped v1 grounding topic — business plans and proposals only — not a full eight-question protocol cycle; the genre checklists rest on the archived primaries below and the scope boundary is stated in Decisions.

## Question

What does it take to evaluate a business plan or a proposal as rigorously as PFCT evaluates a software platform — completeness against its genre, traceability of every load-bearing claim, and internal consistency that can be executed rather than eyeballed? Hidden assumptions: (1) a document set can be a PFCT target in its own right, with the decision-maker as its user; (2) genre conventions (SBA/CFI business-plan structure, funder merit criteria) are stable enough to census against; (3) financial arithmetic in plans is structured enough for executed invariants. Framings considered: genre-checklist evaluation (chosen), pure rhetoric review (rejected: cannot rank or verify), financial-model-only audit (rejected: misses claims and honesty). Chosen: genre checklist + claim ledger + executed arithmetic, judged by review.

## Sub-questions

| # | Sub-question | What it settles | Status |
|---|---|---|---|
| Q1 | What sections must a business plan contain, per primary guidance (SBA, GOV.UK, CFI)? | The completeness dimension and census checklist | answered (q1-genre.md) |
| Q2 | Which claims in such documents are checkable, and how (traceability, arithmetic articulation of projections)? | Claim-traceability and internal-consistency dimensions; what measure.md executes | answered (q1-genre.md) |
| Q3 | By what explicit criteria do funders/reviewers judge proposals? | The review dimensions (audience fit, honesty) and both-orders benchmarking | answered (q1-genre.md) |
| Q4 | What does practitioner evaluation practice (business-plan advisor skill) add beyond the primaries — dimensions, modelling method, lints, narrative/style? | Accuracy/currency split, scenario checks, text lints, narrative_coherence + style_tone dimensions, defect tiers | answered 2026-12-14 (heuristic tier) |

## Method

Scoped topic, four primary sources fetched centrally 2026-12-13 (SBA business-plan guide, GOV.UK write-a-business-plan, CFI business plan resource, NSF merit review), extended 2026-12-14 with the business-plan-advisor community skill (SKILL.md, financial modelling, validator script, mistakes catalogue) at heuristic tier. Archived under `docs/research/sources/` with raw bytes, converted markdown, located extracts, sha256 (`src-doc-q1-*`, `src-doc-q3-*`, `src-doc-q4-*`); claims `F-DOC-Q1-01` to `F-DOC-Q4-05` in `docs/research/findings.yaml`. Prior corpus reuse: the deep-research-sota topic's claim/evidence standards and RESEARCH.md citation discharge, cited not refetched.

## Sources

| Question | Sources archived | Independent of vendor? |
|---|---|---|
| Q1 genre | src-doc-q1-sba-plan, src-doc-q1-govuk-plan, src-doc-q1-cfi-plan | yes (regulator guidance + finance education) |
| Q2 traceability/arithmetic | src-doc-q1-cfi-plan (Section 7 projections), src-doc-q1-sba-plan (financial projections) | yes |
| Q3 decision criteria | src-doc-q3-nsf-merit | yes (funder primaries) |
| Q4 practitioner heuristics | src-doc-q4-advisor-skill, src-doc-q4-advisor-financial, src-doc-q4-advisor-validator, src-doc-q4-advisor-mistakes | community skill repo — heuristic tier, credibility capped 0.4, thresholds labelled as heuristics in the protocol |

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| Document mode covers business plans and proposals in v1; other genres reuse the protocol with their own checklist derived the same way | F-DOC-Q1-01 (convergent genre sections) | Genre-agnostic generic document rubric | A genre's checklist proves unstable in practice |
| Executed invariants cover census, claim-ledger resolution, structured arithmetic, scenario presence, and cheap text lints (vague phrases, superlatives, unquantified funding, citation absence, sentence/paragraph metrics); audience/honesty/narrative judgement stays with review | F-DOC-Q1-02, F-DOC-Q3-01, F-DOC-Q4-03, F-DOC-Q4-05 | Prose-quality detectors as gates; advisor thresholds as hard gates | Independent corroboration of the heuristic thresholds |
| Accuracy (external realism) and Currency are separate dimensions from Consistency and Traceability; narrative coherence and style/tone are dimensions in their own right | F-DOC-Q4-01 (six-dimension practice taxonomy), F-DOC-Q4-05 (narrative/style heuristics) | Folding realism into traceability and story into clarity | Evaluation shows the split adds no discriminating defects |
| Scanned/image-only document sets are recorded coverage gaps, not evaluated from OCR guesses | Fetch log 2026-12-13 (text extraction only) | OCR-first evaluation | Extraction quality evidence justifies it |

## Rejected options

- **Treating the document set as a software repo with docs lanes:** most lanes (runtime probes, CWV, form census) vacuate; the document census, claim ledger, and arithmetic invariants replace them (prompts/document.md).
- **Scoring persuasiveness as a gate:** no fetched source supports an executed persuasion metric; NSF-style published criteria are judged by reviewers against named criteria instead (F-DOC-Q3-01).

## Negative results

Not fetched after named attempts (2026-12-13): NIH review-criteria pages (HTTP 403 to curl and firecrawl-local on both current and legacy URLs); SBA financial-projections and present-your-plan sub-pages (404 at the expected URLs — their content is covered by the archived SBA guide page). No fetched source measures which plan features predict funding outcomes; genre checklists rest on convergent official guidance, labelled as such.

## Citation discharge

```
Requirement: a business plan's completeness can be censused against genre sections (SBA's eight enumerated headings: executive summary, company description, market analysis, organisation and management, product line, marketing and sales strategy, funding request, financial projections) per primary guidance (src-doc-q1-sba-plan, src-doc-q1-cfi-plan, src-doc-q1-govuk-plan).
Conditions: (1) the target declares genre business-plan; (2) the set is text-extractable.
Discharge: PFCT document-mode runs meet both by declaration + census; missing sections are defects by construction.
Derivation: prompts/document.md section 2 genre checklist; the document gate enforces record completeness per censused document.
Stop: genres outside the archived primaries need their own checklist derivation before this requirement applies.
```

```
Requirement: financial projections must articulate (income, cash-flow, balance statements agree), making arithmetic an executed invariant (src-doc-q1-cfi-plan Section 7; F-DOC-Q1-02).
Conditions: (1) the document carries structured financial tables; (2) the tables are text-extractable.
Discharge: measure.md Document census writes recomputation invariants for every structured table; a failing total is backlog with the item named.
Derivation: prompts/document.md section 4; claims ledger separates sourced figures from labelled assumptions so recomputation targets the author's own model honestly.
Stop: prose-only numbers without tables are consistency-checked by review, not executed.
```

## Depth review

| Axis | Score | Sentence |
|---|---|---|
| Specificity | 2 | Most content verbatim-named, but pre-review drafts carried two false counts (CFI "ten", SBA appendix) against the archive; corrected 2026-12-14 with the SBA 9-vs-8 discrepancy registered. |
| Independence | 1 | Four Q4 sources are one community repo; primaries converge by design; no disagreeing source and no outcome evidence was sought. |
| Corroboration | 1 | Only genre structure is multi-source; Q3, every Q4 claim, tiers, and page bands are single-thread. |
| Contradiction | 2 | The one available contradiction (SBA "nine" vs eight headings) is now registered; no outcome-prediction claims are made. |
| Completeness | 1 | Scoped v1 topic (8 sources incl. heuristic tier, 4 questions + design derivation); NIH criteria unfetchable (403, browser lane reached the restructured page but full-fidelity archival deferred); no exemplar-document study. |
| Actionability | 2 | Rules are written to be built; gate bypasses found in independent review (2026-12-14) repaired same-day — encoded now matches checked for the pass condition. |

**Weakest claim.** F-DOC-Q1-01 as originally written contained a false numeral (CFI "ten-section"); corrected to the archived counts (CFI 9 contents/8 template; SBA 8 headings vs "nine" prose). Post-correction weakest is F-DOC-Q3-01 (single-funder NSF generalization, honestly labelled) and the Q4 heuristic thresholds (single community source, capped credibility).

**What would change the conclusion.** Investor/grants outcome studies linking plan features to decisions would let completeness scoring weight sections by evidence instead of convention.

**Not checked.** NIH criteria (403); SBA sub-pages (404); exemplar funded-plan teardown studies; non-English genre conventions.

## Independent review

`REVIEW.md` (2026-12-14): verdict "not sound as shipped (repairable without redoing the research)". 14 claim checks (7 pass, 5 extract-partial, 2 false counts), 17/17 passages verbatim, five gate bypasses confirmed empirically. Repairs applied same-day: CFI/SBA counts corrected with the discrepancy registered, extracts rebuilt (SBA financial section, validator checks, NSF review-conduct, skill tiers/lean band), §4a registered as F-DOC-Q5-01 design derivation, judgment-only rules labelled, heuristic/gate wording reconciled, and the gate hardened (verdict whitelist, empty-file and empty-ledger failures, registry-required resolution, NA policy, defect coverage, contradiction classes with mapped-dimension enforcement, declaration normalisation, census-row cross-checks) with regression tests (16 document tests). Residual: heuristic thresholds single-source; NIH archival deferred; no exemplar corpus yet.

## Status

Implemented 2026-12-13: `prompts/document.md`, `pfct_gates/document.py` (`document` gate), `schemas/document-evaluation.example.yaml`, wiring in prompt.md/measure.md/review.md/plan.md/INTAKE.md/schemas/target.example.yaml, tests in `tests/test_document.py`. Synthesis: `SYNTHESIS.md`.
