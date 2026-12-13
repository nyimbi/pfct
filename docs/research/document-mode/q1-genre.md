# Q1/Q2/Q3 — Genre completeness, claim traceability, decision criteria (scoped v1 notes)

Research date: 2026-12-13. Sources archived under `docs/research/sources/` (`src-doc-q1-sba-plan`, `src-doc-q1-govuk-plan`, `src-doc-q1-cfi-plan`, `src-doc-q3-nsf-merit`); claims F-DOC-Q1-01, F-DOC-Q1-02, F-DOC-Q3-01.

## Findings

| # | Claim | Source | Locator |
|---|---|---|---|
| 1 | SBA's guide calls its list the "nine most common sections" but the archived text enumerates eight headings: executive summary, company description, market analysis, organisation and management, service/product line, marketing and sales strategy, funding request, financial projections ("appendix" occurs 0 times — source-internal 9-vs-8 discrepancy, recorded as a contradiction in the README depth review) | SBA guide | "Common traditional business plan sections" |
| 2 | CFI's contents list 9 items (1 Title Page … 7 Operating Plan, 8 Financial Plan, 9 Appendices and Exhibits) and its template 8 sections (no title page), with Section 7 Financial Plan requiring projected income statement, projected cash-flow statement, and balance sheet projections | CFI resource | "Section 7: Financial Plan" |
| 3 | GOV.UK frames the business plan as the document used to secure investment or a bank loan, with finance options signposted | GOV.UK | "Write a business plan" page head + finance section |
| 4 | NSF merit review judges every proposal on two board-approved criteria — intellectual merit and broader impacts — covering quality of the research and potential societal impact; programme solicitations may also contain additional review criteria | NSF merit review | opening paragraphs |

## Theory

Completeness is a census property: a genre's section list is finite and published, so presence/absence is decidable by inspection, exactly like a route census. Traceability is a ledger property: a claim is either sourced or an admitted assumption, and the ledger makes the gap visible rather than rhetorical. Arithmetic consistency is an executed property only where projections articulate as statements (income → cash → balance); outside structured tables it degrades to cross-document consistency checking by review. Decision criteria are reviewer-applied: funders publish them (NSF), so PFCT records criteria per evaluation instead of inventing a persuasion score.

## Contradictions

One contradiction found and registered: SBA's prose says "nine" while enumerating eight headings (CFI independently lists 9 contents items including title page / 8 template sections, suggesting the ninth SBA item is most plausibly an unenumerated appendix or front matter — unresolved in the source). Otherwise SBA, CFI, and GOV.UK converge. prompts/document.md adopts the SBA-level checklist (coarser, regulator-published) with PFCT additions labelled, and treats CFI granularity as guidance for the financial section.

## Gaps

NIH review criteria unfetchable (403, logged in README negatives); no outcome study linking plan features to funding decisions; exemplar funded plans not yet archived as benchmark documents — both-orders document review needs exemplars per genre, recorded as the topic's next research step.

## Quantities

8 sources archived (4 primaries + 4 heuristic-tier advisor files, 2026-12-14); claims F-DOC-Q1-01/02, Q3-01, Q4-01..05, Q5-01 registered; genre checklist = SBA's 8 enumerated headings (business plan; PFCT additions labelled in prompts/document.md) + responsiveness matrix (proposals). No quantities beyond source counts are claimed.

## Decisions

Adopted SBA-level checklist for business plans; NSF-style explicit-criteria recording for proposals; executed invariants limited to census + ledger + structured arithmetic (see README Decisions).

## Rejected options

Persuasion scoring as a gate (no fetched support); OCR-first evaluation of scanned sets (extraction quality unproven); treating CFI's teaching appendix (sample templates) as requirements.

## Negative results

NIH criteria 403 on curl and firecrawl-local (current and legacy URLs); SBA financial-projections/present sub-pages 404 at expected URLs (content covered by the archived guide page). Logged in README.

## Depth review

Specificity 3 (verbatim section lists); independence 2 (regulator guidance by design); corroboration 2 (three-way convergence on structure, single-thread on criteria); completeness 1 (scoped v1, no exemplars yet). Weakest: F-DOC-Q3-01's generalization from NSF. Not checked: NIH (403), outcome studies (none fetched).
