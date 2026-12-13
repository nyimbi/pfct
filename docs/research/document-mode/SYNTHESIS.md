# Synthesis: Document-mode evaluation for PFCT

Research date: 2026-12-13. Audit trail: `README.md` and `q1-genre.md` in this folder. Claims: `F-DOC-Q1-01 [[src-doc-q1-sba-plan](https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan), [src-doc-q1-cfi-plan](https://corporatefinanceinstitute.com/resources/valuation/business-plan/), [src-doc-q1-govuk-plan](https://www.gov.uk/write-business-plan)]`, `F-DOC-Q1-02 [[src-doc-q1-cfi-plan](https://corporatefinanceinstitute.com/resources/valuation/business-plan/), [src-doc-q1-sba-plan](https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan)]`, `F-DOC-Q3-01 [[src-doc-q3-nsf-merit](https://www.nsf.gov/funding/merit-review)]`, `F-DOC-Q4-01` to `F-DOC-Q4-05`, `F-DOC-Q5-01` in `docs/research/findings.yaml`. Scoped v1 topic: business plans and proposals.

## Executive synthesis

A business plan or proposal can be evaluated with PFCT-grade rigour if the unit of evaluation shifts from the running system to the document set: census every document against its genre, ledger every load-bearing claim as sourced or admitted assumption, execute the arithmetic that structured projections make checkable, and judge the rest — audience fit, clarity, honesty — by a reviewer reading as the decision-maker, against criteria named in advance (F-DOC-Q1-01 [[src-doc-q1-sba-plan](https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan), [src-doc-q1-cfi-plan](https://corporatefinanceinstitute.com/resources/valuation/business-plan/), [src-doc-q1-govuk-plan](https://www.gov.uk/write-business-plan)], F-DOC-Q1-02 [[src-doc-q1-cfi-plan](https://corporatefinanceinstitute.com/resources/valuation/business-plan/), [src-doc-q1-sba-plan](https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan)], F-DOC-Q3-01 [[src-doc-q3-nsf-merit](https://www.nsf.gov/funding/merit-review)]). The genre checklists converge across primary guidance (SBA's eight enumerated headings — its prose says "nine", a recorded discrepancy — CFI's 9 contents items / 8 template sections, GOV.UK), financial projections articulate as income/cash-flow/balance statements and therefore admit recomputation, and funders already publish the criteria their reviewers apply — so document mode records criteria explicitly instead of scoring persuasion. What does not transfer from software PFCT is execution against a live interface; what replaces it is text extraction, executed arithmetic, and both-orders review against benchmark documents.

## Problem framing

Question: what does it take to evaluate a business plan or proposal as rigorously as a software platform, without pretending prose quality is mechanically decidable? Chosen framing: genre census + claim ledger + executed arithmetic + criteria-explicit review. Rejected: rhetoric-only review (cannot verify), financial-model-only audit (misses claims and honesty), persuasion scoring (no fetched evidence supports an executed metric). Decision served: `prompts/document.md`, the `document` gate, and measure/review wiring for `target_type: document`. Scope boundary: text-extractable sets; business plans and proposals in v1; legal certification and funding advice explicitly out of scope.

## Historical context and evolution

| Date | Development | Why it mattered |
|---|---|---|
| standing practice | SBA publishes the traditional business-plan section structure | A censusable completeness checklist exists from the regulator |
| standing practice | CFI and GOV.UK publish convergent plan structures and projection requirements | Independent corroboration of the same checklist |
| standing practice | NSF merit review formalizes two published criteria (intellectual merit, broader impacts) | Proposal judgement demonstrates criteria-explicit review at scale |

No dead ends are recorded by this scoped topic; the rejected framings are in the README. The forcing function is internal: PFCT's own evidence standards (archived sources, claim discharge, executed invariants) already describe document evaluation better than prose review does — document mode is the protocol admitting it.

## Theoretical underpinnings

1. **Completeness as census** (decidable): a genre's required sections are a finite published list, so presence/absence is an inspection fact, like a route census. Worked instance: SBA's eight enumerated traditional headings (executive summary through financial projections; its "nine" prose count vs eight headings is a recorded source discrepancy) vs a submitted plan missing its financial projections section — a defect by construction, not by taste (F-DOC-Q1-01 [[src-doc-q1-sba-plan](https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan), [src-doc-q1-cfi-plan](https://corporatefinanceinstitute.com/resources/valuation/business-plan/), [src-doc-q1-govuk-plan](https://www.gov.uk/write-business-plan)]).
2. **Claim ledger** (classification): every load-bearing claim is sourced (archived, supports-as-written) or assumption (labelled in the document). The ledger converts "unsupported assertion" from a reviewer impression into a countable, gate-checkable property.
3. **Statement articulation** (arithmetic identity): projected income, cash-flow, and balance statements must agree with each other and with their driver inputs; recomputation is therefore an executed invariant, while prose forecasts without tables remain review-judged (F-DOC-Q1-02 [[src-doc-q1-cfi-plan](https://corporatefinanceinstitute.com/resources/valuation/business-plan/), [src-doc-q1-sba-plan](https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan)]).
4. **Criteria-explicit judgement** (procedural): funders publish review criteria in advance (NSF's two merit criteria); document mode records its criteria per evaluation and judges against them, with deception decisive — the same discipline review.md applies to landing pages (F-DOC-Q3-01 [[src-doc-q3-nsf-merit](https://www.nsf.gov/funding/merit-review)]).

## SOTA synthesis

| Practice | Frontier (fetched evidence) | Common default | Delta |
|---|---|---|---|
| Completeness | Census against published genre sections, missing section = named defect | Vibes-based "looks complete" | Decidable coverage per document |
| Claims | Ledger: sourced or labelled assumption, sources archived | Numbers asserted in prose | Every load-bearing figure traced or admitted |
| Financials | Articulated projections recomputed by executed checks | Totals eyeballed | Broken arithmetic fails mechanically |
| Review | Published criteria recorded in advance, both-orders vs benchmark document | Unstated taste | Reproducible judgement a second reviewer can audit |

Pattern: frontier practice makes the evaluation *inspectable before it is persuasive* — named sections, traced claims, recomputed totals, published criteria — while the common failure is a fluent document whose numbers nobody can trace.

## Contested and open questions

- **Outcome validity** (open): no fetched source links plan features to funding outcomes; completeness checklists rest on convergent official guidance, weighted by convention not evidence.
- **Exemplar benchmarks** (open): both-orders document review needs archived exemplar documents per genre (funded plans, winning proposals); none archived yet.
- **Criteria generalization** (contested): F-DOC-Q3-01 [[src-doc-q3-nsf-merit](https://www.nsf.gov/funding/merit-review)] generalizes from one funder's published criteria; other funders (NIH unfetchable this round) may weight differently — hence criteria recorded per evaluation, not baked in.
- Negative knowledge: NIH review criteria were unfetchable (403); SBA sub-pages 404; no executed persuasion or clarity metric was found in fetched sources.

## Implications for design

For `prompts/document.md` (implemented with this topic): census every document including models and appendices; genre checklists from SBA/CFI/GOV.UK convergence; claim ledger with sourced-or-assumption rule enforced by the `document` gate against the target's sources registry; arithmetic invariants only where tables are structured; review dimensions (audience fit, clarity, honesty, structure) judged against recorded criteria. Anti-patterns: rating persuasion, OCR-guessing scanned sets, hand-editing rendered outputs, and treating a missing required section as a style issue. Post-v1 additions from practitioner heuristics (2026-12-14, F-DOC-Q4-01 to Q4-05): accuracy split from consistency (bottom-up drivers, benchmarked inputs, scenario sets, ratio flags), currency as its own dimension, narrative coherence (summary promises kept by the body, one through-line) and style/tone (voice, register, sentence/paragraph metrics) as dimensions, cheap text lints executed in measure.md, and defect tiers (critical/high/enhancement) for author action order — thresholds labelled heuristic until independently corroborated. Boundaries stated in the protocol: no legal certification, no funding advice, no voice rewriting beyond named defects.

## Gaps and next research

- Archive exemplar documents per genre (funded business plans, winning proposals) to enable both-orders benchmark review.
- Recover NIH (or equivalent health-funder) review criteria when a fetch lane opens; widen F-DOC-Q3-01 [[src-doc-q3-nsf-merit](https://www.nsf.gov/funding/merit-review)]'s base.
- Outcome evidence: studies linking plan features to funding decisions, to weight the completeness checklist by evidence.
- Additional genres (grant reports, technical reports, contracts) each need their own checklist derivation under the same method.
- Re-review trigger: a second genre adopted, exemplar corpus archived, or 12 months from 2026-12-13.
