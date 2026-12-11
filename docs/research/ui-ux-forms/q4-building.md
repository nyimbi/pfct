# Q4: Building forms in code — native validation first, programmatic surface, patterns

## Question and framing

What is the state of the art in building forms in code (HTML5 pitfalls, validation APIs, design-system patterns, server vs client validation, resuming half-filled forms, multi-step flows)?

## Search lanes

- Direct fetch (2026-12-12): MDN form validation tutorial, MDN ValidityState reference, USWDS form component guidance.
- Attempted and failed: MDN Constraint_validation_API legacy slug (404; the live surface is ValidityState + the validation tutorial, both fetched); WHATWG forms spec not fetched (oversized single page; MDN + GOV.UK cover the used surface — recorded as a scoping decision, not a search failure).

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-FORMS-Q4-01 | Start with native HTML validation (faster, less customizable), enhance with JavaScript as needed | src-uiforms-q4-mdn-form-validation |
| F-FORMS-Q4-02 | ValidityState flags + setCustomValidity form the programmatic surface for custom failures beyond built-in constraints | src-uiforms-q4-mdn-validity, src-uiforms-q4-mdn-form-validation |

## Theory

Native validation is a constraint system: each control carries constraints (required, pattern, type, min/max, step), the browser computes a ValidityState vector per control, and submission is blocked iff any flag is set (other than valid). Custom validation enters through exactly one door: setCustomValidity(non-empty) sets customError, after which the native reporting machinery (reportValidity, :invalid styling hooks, submit blocking) treats the field as invalid with the custom message. Design consequence: client validation is a *mirror* of server validation, never the enforcement — the server must re-derive the same constraint set, because client state is user-controlled. Cost model: native checks are O(constraints) in the browser with zero authored code; every custom rule added in JS is a rule that must be duplicated server-side, so the custom surface should be minimized to rules native constraints cannot express (cross-field checks, server lookups), which is the engineering form of F-FORMS-Q4-01's "begin with robust HTML features".

## Contradictions

None between MDN's enhancement stance and GOV.UK/USWDS patterns (Q2/Q3): native constraints supply the mechanics, the design systems supply timing, wording, and placement.

## Gaps

Half-filled-form persistence/resume and multi-step wizard evidence were not fetched as primaries in this corpus; Q5's progressive-profiling finding (F-FORMS-Q5-02) is the nearest evidence and is about capture strategy, not persistence mechanics. WHATWG spec text not archived (scoping decision above).

## Quantities

None measured; constraint-count cost is argued asymptotically (O(constraints), mirrored server-side).

## Decisions

- Brief build rules: native constraints first (type, required, pattern, autocomplete, inputmode), custom JS only where native cannot express the rule, server re-validates everything, errors rendered per Q2/Q3 contract regardless of which layer detected them. Evidence: F-FORMS-Q4-01, F-FORMS-Q4-02.

## Rejected options

- JS-only validation with native attributes omitted: rejected — loses free native blocking/reporting and duplicates the constraint system by hand.
- Client-only enforcement: rejected on principle stated in Theory (client state is adversary-controlled).

## Negative results

MDN legacy Constraint_validation_API slug: 404 (superseded by ValidityState + tutorial, both fetched). No other Q4 fetch failures.

## Depth review

Specificity 3 (API-exact); Independence 2 (MDN normative docs + two government design systems under Q2/Q3); Corroboration 3 (spec behaviour verifiable in any browser); Contradiction 2; Completeness 2 (resume/multi-step thin); Actionability 3. Weakest claim: persistence/resume guidance absence. What would change it: a fetched study or design-system pattern on draft saving. Fixed during this pass: none.
