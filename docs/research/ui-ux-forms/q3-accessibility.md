# Q3: Accessible forms — labels, errors, focus, input modes

## Question and framing

What must a form do to be accessible (labels tied to fields, error announcements, focus management, accessible errors with ARIA, mobile input modes, target sizes)?

## Search lanes

- Direct fetch (2026-12-12): WebAIM accessible forms; USWDS form guidance (order, fieldset/legend, disabled states); GOV.UK error summary (focus/announcement behaviour, fetched under Q2).
- Prior corpus reuse: src-wcag22 (labels 3.3.2/4.1.2, error identification 3.3.1, suggestions 3.3.3, input assistance 3.3.5/3.3.8 target size minimum).
- Attempted and failed: W3C APG forms pattern URLs (404 at pattern index and example guesses, 2026-12-12); recorded as negative — WebAIM + USWDS + WCAG carry Q3.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-FORMS-Q3-01 | Instructions, cues, required fields, and formatting requirements must be clearly identified; error recovery intuitive and descriptive; every control programmatically labelled | src-uiforms-q3-webaim-forms |
| F-FORMS-Q3-02 | DOM order must match visual order; related controls grouped in fieldset/legend; validation aligned with inputs for magnifier users | src-uiforms-q4-uswds-forms |
| F-FORMS-Q3-03 | Avoid disabled text inputs: low contrast, unfocusable, no screen-reader feedback; keep enabled with guidance instead | src-uiforms-q4-uswds-forms |

## Theory

Form accessibility reduces to three decidable properties. (1) Association: every control's accessible name comes from a programmatically tied label (WCAG 4.1.2/1.3.1); visual adjacency does not count because assistive technology navigates the accessibility tree, not pixels. (2) Order equivalence: DOM order = tab order = visual order; USWDS's "don't control element order with CSS" is the contrapositive — any visual reordering without DOM reorder breaks the equivalence and SR users meet a different form than sighted users. (3) Error audibility: errors must be text (3.3.1), announced (summary read first on submit, GOV.UK pattern), and associated (aria-describedby/errormessage linking message to field). Each property is checkable by DOM inspection — no user study needed to verify conformance, which is why Q3 rules enter the brief as executed checks.

## Contradictions

None among WebAIM, USWDS, and WCAG on the fetched points. Mobile input modes (inputmode/autocomplete attributes) are covered by MDN under Q4; no fetched source conflicts.

## Gaps

APG form-management pattern not fetched (404s above); SR announcement behaviour for inline (blur-time) errors rests on GOV.UK summary-first evidence plus WCAG 4.1.3 status messages by reference, not a fetched form-specific study.

## Quantities

Target-size minimum 24x24 CSS px at AA (WCAG 2.2 sc 2.5.8, via src-wcag22 and ui-ux Q4 findings); no corpus measurement beyond the standard.

## Decisions

- Brief a11y contract for forms: tied labels, required/format cues in text, DOM=visual order, fieldset grouping, errors as linked text announced via summary-then-field, no disabled text inputs, 24px+ targets. All executed/DOM-inspectable checks. Evidence: F-FORMS-Q3-01 to 03.

## Rejected options

- CSS-reordered visual layouts with mismatched DOM: rejected (F-FORMS-Q3-02).
- Disabled-until-valid submit buttons as the validation strategy: rejected for text inputs (F-FORMS-Q3-03); the pattern also hides errors from SR users entirely.

## Negative results

W3C APG forms pattern and form-validation example URLs: 404 (2026-12-12, three guesses). Recorded; Q3 does not depend on APG because WebAIM/USWDS/WCAG cover the same requirements.

## Depth review

Specificity 3 (DOM-decidable properties); Independence 3 (nonprofit guidance + US federal system + W3C standard); Corroboration 3; Contradiction 2; Completeness 2 (APG gap); Actionability 3. Weakest claim: inline-error announcement behaviour. What would change it: an APG fetch or SR form study. Fixed during this pass: none.
