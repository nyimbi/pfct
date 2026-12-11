# Q2: Validation — when, where, how worded, and how to recover

## Question and framing

What does research say about validation: when to validate (on input, blur, submit), where to show errors, how to word them, how to recover, and what not to do (red borders only, summaries alone, password rules)?

## Search lanes

- Direct fetch (2026-12-12): NN/g error-correction guidelines; NN/g password creation; GOV.UK error summary and error message component docs (raw markdown from alphagov/govuk-design-system on GitHub, after the design-system site URLs 404'd; repo tree located via the GitHub API).
- Guessed NN/g slugs /articles/inline-validation/ and /articles/inline-validation-web-forms/ both 404'd; the guidelines article (errors-forms-design-guidelines, found via sitemap) carries the timing rules.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-FORMS-Q2-01 | Aim for inline validation; server-checked fields still get clear, actionable, relocatable messages after reload | src-uiforms-q2-nng-errors-guidelines |
| F-FORMS-Q2-02 | Do not validate before input is complete; do not use summaries as the only error indication; do not use tooltips for errors | src-uiforms-q2-nng-errors-guidelines |
| F-FORMS-Q2-03 | Show both a top-of-page summary (linked to answers, announced first) and a per-answer message | src-uiforms-q2-govuk-error-summary |
| F-FORMS-Q2-04 | Messages describe what happened and how to fix it, plain positive English, no jargon/blame/please/sorry | src-uiforms-q2-govuk-error-messages |
| F-FORMS-Q2-05 | Password rules stay visible while the field is selected; fewer technical restrictions = faster creation | src-uiforms-q2-nng-passwords |

## Theory

Validation timing is a feedback-loop problem: validating on every keystroke (input event) fires while the user's intended value is still incomplete, producing certain false errors — the recovery cost is paid by the user as re-reading and re-trusting. Blur/submit timing trades immediacy for accuracy; inline-on-blur with success indication for complex fields is the NN/g equilibrium (F-FORMS-Q2-01/02). Error placement has a search-cost model: an error shown at distance d from its field costs reorientation proportional to d (and, for screen-magnifier users, literal travel), which is why per-field messages sit next to the field and the summary exists only as navigation (GOV.UK pattern: summary links focus the answer). Wording is a constraint-satisfaction problem: a message must encode (what is wrong, why, what to do) in one short plain sentence — GOV.UK's banned list (jargon, forbidden/illegal/you forgot, please, sorry) is exactly the set of phrasings that fail one of the three slots.

## Contradictions

NN/g warns against summaries as the *only* indication; GOV.UK mandates summary *plus* per-field messages. Read together they agree (summary alone insufficient, per-field alone undiscoverable when focus lands at page top after submit). The brief adopts the conjunction, not either alone.

## Gaps

No fetched primary measures inline-vs-submit completion deltas numerically; timing rules are NN/g study-backed practice. Character-counter and password-strength-meter efficacy beyond NN/g passwords guidance was not separately fetched.

## Quantities

None corpus-measured for Q2; GOV.UK message examples (for example "Enter how many hours you work a week") are normative illustrations, not effect sizes.

## Decisions

- Brief validation contract: validate on blur (inline success for complex fields), never mid-typing; errors next to fields in plain fix-it wording; summary at top linked to answers after submit; passwords show rules persistently and minimize technical restrictions. Evidence: F-FORMS-Q2-01 to 05.

## Rejected options

- Summary-only error pages: rejected (F-FORMS-Q2-02).
- Tooltip-only errors: rejected (F-FORMS-Q2-02; tooltips are hover/touch-hostile).
- Red-border-only signalling: rejected by the a11y topic rules (colour alone, WCAG 1.4.1 via src-wcag22) and NN/g's differentiate-plus-iconography guidance in the same article.

## Negative results

NN/g inline-validation slug guesses 404'd (sitemap supplied the guidelines article instead). Baymard validation article unfetchable (see Q1 negatives).

## Depth review

Specificity 3 (GOV.UK wording law is word-level); Independence 3 (NN/g + UK government regulator guidance agree); Corroboration 2; Contradiction 3 (summary tension resolved explicitly); Completeness 2 (no numeric timing study); Actionability 3. Weakest claim: inline-on-blur superiority magnitudes. What would change it: a fetchable timing experiment. Fixed during this pass: summary contradiction reconciled into one conjunction rule.
