# Q5: Forms per job and surface — onboarding, daily entry, admin, checkout, gated capture

## Question and framing

How should forms fit the job and surface (first-run onboarding vs daily operational entry vs rare admin task vs checkout), and what do the established guides say about each? Depends on Q1-Q4.

## Search lanes

- Direct fetch (2026-12-12): NN/g forms-vs-applications (form vs app boundary, intranet case); NN/g content-behind-forms (gated capture, progressive profiling) — both located via the NN/g sitemap after slug guesses 404'd.
- Baymard checkout/validation articles: unfetchable (paywall shell via curl and firecrawl-local Chrome scrape) — recorded under Q1 negatives; Q5 therefore rests on NN/g instead of Baymard's checkout-specific measurements.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-FORMS-Q5-01 | Forms fit plain data entry with few decision points; complex dialogue belongs in applications, not paper-form imitations | src-uiforms-q5-nng-forms-vs-apps |
| F-FORMS-Q5-02 | Gated capture works when questions are short/targeted and collected progressively over time (progressive profiling), with valuable content behind the gate | src-uiforms-q5-nng-content-behind-forms |

## Theory

Form fitness is a dialogue-depth threshold: each decision point (branch, dependent field, conditional rule) multiplies the state space the user must model, while plain entry is linear. The forms-vs-applications case (a single intranet form that turned out to sit inside a multi-step workflow with cart/checkout-class complexity) shows the failure signature: a "form" that is secretly an application inherits form affordances (stacked boxes, submit-at-end) for a job that needs dialogue (feedback, branching, undo). Progressive profiling is the capture-side dual: splitting questions across touchpoints converts one multiplicative completion risk Π p_i (Q1 theory) into a sequence of independent small asks, each with its own high p_i — the same serial model, applied over time instead of over fields.

## Contradictions

Onboarding wants completeness (know the user); gated capture wants deferral (earn the right to ask). Resolution is by job and commitment level (content-behind-forms maps questions to journey stage), which the brief encodes as: ask early only what the current step strictly needs (EAS eliminate, F-FORMS-Q1-02).

## Gaps

Checkout-specific abandonment measurements (Baymard) not fetched; daily operational entry edge cases (bulk edit, keyboard-first entry) enter only via the density topic's Q2/Q4 evidence. No fetched primary on wizard/multi-step completion rates.

## Quantities

The forms-vs-apps article cites a surrounding workflow with 32 documented usability guidelines (checkout-class complexity) — used here as an existence marker for the complexity threshold, not as a measured cutoff.

## Decisions

- Brief per-job rules: onboarding = EAS-minimal first screen, defer the rest; daily entry = persistent labels, no disabled fields, keyboard-complete (with density topic); rare admin = summary+per-field errors and confirmation for destructive submits; checkout/gated capture = short targeted asks, progressive profiling, value visible before the gate. Evidence: F-FORMS-Q5-01, F-FORMS-Q5-02, Q1-Q4 rules inherited.

## Rejected options

- One mega-form for onboarding ("complete your profile"): rejected by the serial-completion model (Q1 Theory) and F-FORMS-Q5-02.
- Treating NN/g's single-form case anecdote as a measured threshold: rejected — used as existence proof of the misfit class only.

## Negative results

Baymard checkout/validation corpus: unfetchable (paywall shell through curl and local-Chrome scrape, 2026-12-12). GOV.UK task-list pattern not fetched (out of retrieved scope; Q2 GOV.UK components fetched cover error patterns).

## Depth review

Specificity 2 (threshold qualitative); Independence 2 (NN/g casework, two articles); Corroboration 2; Contradiction 3 (onboarding-vs-gating tension resolved by commitment level); Completeness 2 (checkout measurements missing); Actionability 3 (per-job rules briefable). Weakest claim: the form/app boundary threshold is argued from cases, not measured. What would change it: fetchable Baymard checkout data or a wizard-completion study. Fixed during this pass: none.
