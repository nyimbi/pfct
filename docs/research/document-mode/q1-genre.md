# Q1/Q2/Q3 — Genre completeness, claim traceability, decision criteria (scoped v1 notes)

Research date: 2026-12-13. Sources archived under `docs/research/sources/` (`src-doc-q1-sba-plan`, `src-doc-q1-govuk-plan`, `src-doc-q1-cfi-plan`, `src-doc-q3-nsf-merit`); claims F-DOC-Q1-01, F-DOC-Q1-02, F-DOC-Q3-01.

## Findings

| # | Claim | Source | Locator |
|---|---|---|---|
| 1 | SBA's traditional business plan sections are: executive summary, company description, market analysis, organisation and management, service/product line, marketing and sales strategy, funding request, financial projections, appendix | SBA guide | "Common traditional business plan sections" |
| 2 | CFI structures a business plan in ten sections ending with Section 7 Financial Plan requiring projected income statement, projected cash-flow statement, and balance sheet projections | CFI resource | "Section 7: Financial Plan" |
| 3 | GOV.UK frames the business plan as the document used to secure investment or a bank loan, with finance options signposted | GOV.UK | "Write a business plan" page head + finance section |
| 4 | NSF merit review judges every proposal on two board-approved criteria — intellectual merit and broader impacts — covering quality of the research and potential societal impact; programme solicitations state criteria explicitly | NSF merit review | opening paragraphs |

## Theory

Completeness is a census property: a genre's section list is finite and published, so presence/absence is decidable by inspection, exactly like a route census. Traceability is a ledger property: a claim is either sourced or an admitted assumption, and the ledger makes the gap visible rather than rhetorical. Arithmetic consistency is an executed property only where projections articulate as statements (income → cash → balance); outside structured tables it degrades to cross-document consistency checking by review. Decision criteria are reviewer-applied: funders publish them (NSF), so PFCT records criteria per evaluation instead of inventing a persuasion score.

## Contradictions

None fetched on structure: SBA, CFI, and GOV.UK converge. CFI's ten-section teaching structure is more granular than SBA's traditional list; prompts/document.md adopts the SBA-level checklist (coarser, regulator-published) and treats CFI granularity as guidance for the financial section.

## Gaps

NIH review criteria unfetchable (403, logged in README negatives); no outcome study linking plan features to funding decisions; exemplar funded plans not yet archived as benchmark documents — both-orders document review needs exemplars per genre, recorded as the topic's next research step.

## Quantities

4 sources archived; 3 claims registered; genre checklist = 9 SBA sections (business plan) + responsiveness matrix (proposals). No quantities beyond source counts are claimed.

## Decisions

Adopted SBA-level checklist for business plans; NSF-style explicit-criteria recording for proposals; executed invariants limited to census + ledger + structured arithmetic (see README Decisions).

## Rejected options

Persuasion scoring as a gate (no fetched support); OCR-first evaluation of scanned sets (extraction quality unproven); treating CFI's teaching appendix (sample templates) as requirements.

## Negative results

NIH criteria 403 on curl and firecrawl-local (current and legacy URLs); SBA financial-projections/present sub-pages 404 at expected URLs (content covered by the archived guide page). Logged in README.

## Depth review

Specificity 3 (verbatim section lists); independence 2 (regulator guidance by design); corroboration 2 (three-way convergence on structure, single-thread on criteria); completeness 1 (scoped v1, no exemplars yet). Weakest: F-DOC-Q3-01's generalization from NSF. Not checked: NIH (403), outcome studies (none fetched).
