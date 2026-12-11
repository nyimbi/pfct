# Independent review: forms and validation (ui-ux-forms)

Date: 2026-12-12. Reviewer: separate agent session (hostile spot-check; read-only). Method: 13 synthesis claims checked against archived extracts and converted markdown; all F-FORMS ids resolve; all extract quotes verbatim. This was the best-corroborated topic: GOV.UK, USWDS, and NN/g converge.

Verdict: **sound with repairs** — one arithmetic error, one contradicted negative claim, one over-absolute timing rule, plus traceability gaps.

## Defects found and repairs applied

1. Serial-model arithmetic wrong: deleting three of ten 0.95 fields gives 0.70, not 0.66 — corrected in q1 Theory and synthesis.
2. Model presented as an arithmetic identity — relabelled a model under a per-field independence assumption everywhere it appears.
3. "No percentages in the corpus" contradicted by fetched material: Seckler et al. CHI 2014 via NN/g reports 78% vs 42% one-try submissions (guideline compliance overall, not field deletion alone) — acknowledged with that exact scoping in exec summary, contested section, and q1 Quantities; passage added to the form-design extract (Passage 3); F-FORMS-Q1-01 statement amended.
4. Traceability gaps: F-FORMS-Q4-01/02 omitted the server re-validation rule the prompts cite them for — statements amended; the README accessibility decision cited Q3 findings for 24px targets none of them mention — new finding F-FORMS-Q3-04 (WCAG 2.5.8 via src-wcag22) registered and cited.
5. "Validate on blur, never mid-typing" over-absolute and contradicted by its own source (instant validation endorsed for complex fields such as passwords) — prompts and synthesis now forbid mid-typing *errors* while permitting instant success/strength feedback.
6. Citation bundling inflated support (exec summary attached disabled-inputs to Q3-01..03) — single owning claims cited per rule.
7. Working-memory bound cited Cowan without registering it in this topic — src-uiux-q2-cowan2001 added to F-FORMS-Q1-03 sources.
8. Historical table dates (GOV.UK 2013+, HTML validation 2014+) appear in no fetched source — replaced with decade labels.

## Residual caveats

Per-rule effect magnitudes remain directional except the Seckler compliance comparison; Baymard's field-level corpus remains paywall-blocked and is recorded as a negative result, not silently dropped.
