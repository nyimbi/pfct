# Document evaluation brief

Use this when the target is a document set — a business plan, a proposal, a grant application, a report — declared as `target_type: document` (with `genre`) in `target.yaml`. The document set is the product under review: there is no running interface to probe, so evaluation turns on completeness, claim traceability, and internal consistency, judged by reading as the decision-maker would. The genre criteria below are grounded in `$KIT/docs/research/document-mode/SYNTHESIS.md`; the research protocol behind every source claim is `$KIT/DEEP-RESEARCH.md`. This brief loads alongside `$KIT/prompts/product.md`; measure.md's Document census section executes its facts, review.md judges its verdicts.

## 1. Census every document first

Before judging any document, list every document in `aim.md` under **Document census**: id (`DOC-<GENRE>-<n>`), path, genre (business plan, proposal, grant application, report, or the set's own declared genre), the decision it must support, and its audience/decision-maker. Include appendices, financial models, and exhibits as censused items — a model spreadsheet carrying the numbers is a document, not an attachment to skip. A document found later that is not in the census is a census defect: record it, evaluate it, and plan its fixes like the rest. Source of truth is text (md, docx extracted to text, pdf extracted to text); scanned or image-only documents are recorded as coverage gaps with the extraction they need, never silently passed.

## 2. Genre completeness

Each genre has a checklist of sections a competent submission contains, derived from the archived primaries in the document-mode synthesis (SBA and CFI structures for business plans; solicitation requirements and merit criteria for proposals):

- **Business plan:** executive summary; company and product description; market analysis; organisation and management; marketing and sales strategy; funding request; financial projections (projected income, cash-flow, and balance statements); risks; milestones.
- **Proposal / grant application:** responsiveness to the solicitation itself (every stated requirement, deadline, format, and eligibility rule answered), technical approach, team capability, budget with justification, timeline, evaluation criteria as published by the funder.

A missing or token section is a defect naming the document and section. Extra sections are welcome; omitted required ones are not excused by quality elsewhere. Where the set responds to a solicitation, build a responsiveness matrix (requirement → where answered → page/section) in aim.md; an unanswered requirement is a defect regardless of prose quality.

## 3. Claim traceability (the load-bearing rule)

Every load-bearing claim — every number, market figure, forecast, credential, and comparative assertion the decision rests on — is registered in the document's evaluation record with either:

- **sources**: archived source ids (the target's `docs/research/sources.yaml`) that actually support the claim as written, or
- **assumption: true**: the claim is the author's own assumption or plan, labelled as such in the document itself.

A claim with neither is a defect. A claim whose cited source does not support it as written (different number, different scope, stale date presented as current) is a defect naming source and passage. Research-grade claims (market size, competitor figures) follow DEEP-RESEARCH.md: archived raw bytes, located extracts, dated figures, denominators stated. Undated or unsourceable superlatives ("the leading provider", "rapidly growing market") are defects by construction.

## 4. Internal consistency and arithmetic (executed where structured)

Numbers that appear in structured form (financial tables, budgets, models) are recomputed by executed checks in measure.md's invariants, not eyeballed: income/cash-flow/balance articulation, column and row sums, percentages totalling 100, unit economics (price × volume = revenue), scenario tables agreeing with their inputs. Unstructured prose numbers are checked for consistency across the set: the same quantity must not carry two different values, dates must order sanely (founded before projections, milestones after funding), defined terms must keep one meaning, names and figures in the summary must match the body. Each executed arithmetic check that fails is remediation backlog with the item named — never silently re-totalled by the reviewer.

## 5. Audience, argument, and structure

Name the decision-maker and the moment (target.yaml `pain`, by analogy): who reads this, under what deadline, deciding what. The document is judged as that reader meets it: the summary states the ask, the case, and the evidence in the reader's terms; headings carry the argument; a reader who reads only headings and the summary can reconstruct the decision. Structure/navigation defects (buried ask, evidence after the conclusion it supports, appendices carrying load-bearing content) name the section.

## 6. Honesty

No invented numbers, testimonials, credentials, or urgency; no hidden costs, risks, or dependencies the decision prices; no cancellation-equivalent traps (terms that punish the reader for declining). Every instance is a defect and decides the document's verdict against it, however persuasive the prose. Assumptions are labelled where they are made, downside cases are stated where the genre requires them, and conflicts of interest are disclosed, not discovered by the reviewer.

## 7. Clarity

Plain language; jargon defined at first use; one term per concept throughout the set; numbers formatted consistently (units, currency, rounding stated once and kept). Ambiguity that changes the decision (who pays, by when, contingent on what) is a defect naming the passage; ambiguity that merely slows reading is recorded as a clarity defect at the reviewer's judgement.

## Boundaries

This protocol evaluates the document: its completeness, evidence, consistency, and honesty. It does not certify legal compliance (flag unsubstantiated regulated claims; counsel certifies), does not advise whether to fund or approve (it tests whether the document earns the decision it asks for), and does not rewrite the author's voice beyond named defects.

## Record and verdict

One record per censused document in `docs/pfct/document-evaluations.yaml` (schema: `$KIT/schemas/document-evaluation.example.yaml`): genre, decision-maker, dimensions (`completeness`, `claim_traceability`, `internal_consistency`, `audience_fit`, `honesty`, `clarity`, `structure_navigation`) each `pass | defect | not_applicable` with evidence or reason, the claim ledger, executed arithmetic checks, defects linked to findings, and an overall verdict the `document` gate can verify agrees with its defects. A dimension with no evidence is not a pass. Every defect enters findings/invariants and the plan, grouped by shared root cause (one evidence gap behind five claims is one item naming all five). Execution edits the document source on the run branch, one commit per item; rendered outputs (pdf/docx) are regenerated, never hand-edited.
