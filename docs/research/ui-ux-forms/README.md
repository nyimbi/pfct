# Forms and validation for PFCT

Audit trail for the research behind PFCT's forms and validation guidance. Protocol: `DEEP-RESEARCH.md` and `RESEARCH.md`. Research dates: 2026-12-11 onward. Part of the UI/UX capability series; sibling folders: `ui-ux/`, `ui-ux-viz/`, `ui-ux-density/`.

## Market definition

**Question.** What must PFCT's design brief say about forms so a run produces forms that people finish: clear fields, sensible defaults, validation that helps rather than scolds, errors that say what to fix, and flows that survive mistakes and interruptions?

**Hidden assumptions.**

- PFCT products contain forms: signup, settings, intake, filters, checkouts, admin entry, and any AI feature that takes user input.
- Forms are where operational tools most often fail people, and where generated products most often get it wrong (placeholders as labels, client-only validation, errors at the top, no recovery).
- A form is a conversation: every field is a question, and the form should answer the user as it goes.

**Framings considered.**

1. *Field catalogue:* rules per field type (text, email, date, number, address, file). Useful, but field rules without flow rules leave the hard cases untouched.
2. *Evidence on completion:* what research and large-scale tests (Baymard, NN/g, academic) say makes people abandon or finish a form: length, defaults, progressive disclosure, inline vs submit validation, error placement, password rules, autofill.
3. *Conversation and recovery:* the form as dialogue: what to ask, when, how to help, how to recover from error, how to survive interruption, how to handle partial completion.

**Chosen:** 2, then 3, then 1. The completion evidence decides which rules earn a place; the conversation framing decides how the rules compose; the field catalogue then supplies the specifics. Framing 1 alone was rejected because field rules do not answer why people abandon.

## Sub-questions

| # | Sub-question | What it settles | Depends on |
|---|---|---|---|
| Q1 | What does research and large-scale testing say makes people finish a form: length, field order, defaults, grouping, progressive disclosure, labels vs placeholders, autofill, input modes? | The completion rules | none |
| Q2 | What does research say about validation: when to validate (on input, on blur, on submit), where to show errors, how to word them, how to recover, and what not to do (red borders only, error summaries, character counters, password rules)? | The validation rules | none |
| Q3 | What must a form do to be accessible (labels tied to fields, error announcements, focus management, accessible errors with ARIA, mobile input modes, target sizes)? | The accessibility requirements | none |
| Q4 | What is the state of the art in building forms in code (HTML5 and its pitfalls, validation APIs, design-system form patterns, server vs client validation, optimistic errors, resuming a half-filled form, file uploads, multi-step flows)? | The implementation practice | Q1, Q2 |
| Q5 | How should forms fit the job and surface (first-run onboarding vs daily operational entry vs rare admin task vs checkout), and what do the established guides (Baymard, NN/g, Norman, Krug, Tognazzini) say about each? | The per-job guidance | Q1 to Q4 |

Q6, synthesis: what PFCT should change, derived from Q1 to Q5.

## Method

Plan written before searching. Each sub-question gets its own researcher with its own context, given this README, `DEEP-RESEARCH.md`, `RESEARCH.md` and its question only.

**Prior corpus first.** `docs/research/ui-ux/` (2026-12-11) already archives sources on content design, error copy, AI-native interaction and the executed floor; reuse any that bear on forms by id after checking their sha256.

**Source classes per sub-question** (at least one independent of any vendor):

| Sub-question | Classes |
|---|---|
| Q1 | Peer-reviewed work on form completion and input, large-scale usability testing with method (Baymard, NN/g), established texts |
| Q2 | Peer-reviewed work on error messages and validation, large-scale testing, established texts |
| Q3 | W3C (WCAG, ARIA Authoring Practices), documentation of accessible form patterns, peer-reviewed screen-reader form studies |
| Q4 | W3C HTML and HTML forms specifications, MDN, design-system documentation, maintained libraries |
| Q5 | Established guides (Baymard, NN/g, Krug, Tognazzini, Norman) treated as primary; design-system guidance on forms |

**Inclusion.** Primary sources; research with stated method; standards; maintained open-source projects; the established guides treated as primary. Published or substantially updated within ten years, except foundational work, which is labelled as such.

**Exclusion.** Listicles as evidence; vendor claims without method; AI-written pages; any single source used alone to support a decision.

**Archiving.** `RESEARCH.md` section 4: raw bytes, converted markdown and an extract with two or more located verbatim passages, a claim and a stop, under `docs/research/sources/`, with sha256. Each researcher writes its register rows to `docs/research/ui-ux-forms/fragments/<q>-sources.yaml` and `<q>-findings.yaml`, merged afterwards.

## Search lanes

Lane 1, native web search (WebSearch), plus direct page fetch (Firecrawl scrape). Each researcher logs its queries verbatim in its note.

## Sources

13 new archived sources (raw bytes, converted markdown, located extracts, sha256 in `docs/research/sources.yaml` and `docs/research/sources/INDEX.md`, ids `src-uiforms-q1-*` to `src-uiforms-q5-*`), plus reuse after sha verification: `src-wcag22` (Q3). Per-question register rows are in `fragments/`; findings `F-FORMS-Q1-01` to `F-FORMS-Q5-02` (16 claims) are in `docs/research/findings.yaml`.

PRISMA (this topic): identified 17 candidate URLs; screened out 2 at fetch (Baymard paywall shells via curl and local-Chrome scrape); excluded 3 unfetchable primaries (Baymard corpus, W3C APG forms pattern, MDN legacy slug superseded); included and archived 13 (some fetched under corrected slugs found via the NN/g sitemap and the GOV.UK GitHub API tree).

| Question | Sources archived | Independent of vendor? |
|---|---|---|
| Q1 completion | src-uiforms-q1-nng-form-design, src-uiforms-q1-nng-placeholder, src-uiforms-q1-nng-eas-forms | yes (NN/g studies) |
| Q2 validation | src-uiforms-q2-nng-errors-guidelines, src-uiforms-q2-nng-passwords, src-uiforms-q2-govuk-error-summary, src-uiforms-q2-govuk-error-messages | yes (NN/g + UK regulator) |
| Q3 accessibility | src-uiforms-q3-webaim-forms, src-uiforms-q4-uswds-forms, reused src-wcag22 | yes (nonprofit + US federal + W3C) |
| Q4 building | src-uiforms-q4-mdn-form-validation, src-uiforms-q4-mdn-validity, src-uiforms-q4-uswds-forms | yes (normative docs) |
| Q5 jobs | src-uiforms-q5-nng-forms-vs-apps, src-uiforms-q5-nng-content-behind-forms | yes (NN/g casework) |

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| EAS order (eliminate, automate, simplify); placeholders never replace labels; no fixed field-count cap | F-FORMS-Q1-01, F-FORMS-Q1-03 | Mega-form onboarding; placeholder-only labels | Fetchable field-level data contradicts the serial model |
| Validation: on-blur inline, never mid-typing; per-field plain fix-it messages plus linked top summary; passwords show rules persistently | F-FORMS-Q2-01 to Q2-05 | Summary-only errors; tooltip errors; submit-only validation | Timing experiments favour submit-only at equal completion |
| A11y contract: tied labels, DOM=visual order, fieldset grouping, announced linked errors, no disabled text inputs | F-FORMS-Q3-01, F-FORMS-Q3-02, F-FORMS-Q3-03 (24px targets: F-FORMS-Q3-04 via WCAG 2.5.8) | CSS-reordered layouts; disabled-until-valid | WCAG revision |
| Native HTML constraints first, JS enhancement only where native cannot express the rule; server re-validates everything | F-FORMS-Q4-01, F-FORMS-Q4-02 | JS-only validation; client-only enforcement | Browser constraint model changes |
| Per-job form fitness: plain entry = form, dialogue = application; gated capture progressive and short | F-FORMS-Q5-01, F-FORMS-Q5-02 | One long profile form; form for complex workflows | Checkout/wizard measurements relocate the boundary |
| Every form in the repository is censused (aim.md) and evaluated; defects become failing invariants and plan items. The probe gate warns (never blocks) when source forms exist with no form invariant | F-FORMS-Q1-01 to Q5-02 as the evaluation contract; census mechanism in prompts/design.md 5a and pfct_gates/probe.py advisory | Sampling only job-path forms; hard-stopping a run on a malformed form | Two consecutive runs where the advisory fires but every censused form already carries a check (then the advisory is noise and should be retuned) |

## Rejected options

- **Placeholder-as-label:** seven documented failure modes (F-FORMS-Q1-03); hints belong outside the field or as persistent hint text.
- **Summary-only or tooltip-only errors:** NN/g and GOV.UK converge on summary-plus-field (F-FORMS-Q2-02/03).
- **Disabled-until-valid controls:** unfocusable, low-contrast, and silent to screen readers (F-FORMS-Q3-03).

## Negative results

Not fetched after named attempts (2026-12-12): Baymard form corpus (paywall shell via curl, 183,904-byte app shell, and via firecrawl-local Chrome scrape — navigation only); W3C APG forms pattern/examples (404 at three URLs); MDN legacy Constraint_validation_API slug (404, superseded paths fetched instead); NN/g guessed slugs for placeholder/inline-validation (404, real slugs found via sitemap). DuckDuckGo anomaly-blocked after one query; Bing returned noise; Firecrawl cloud search requires sign-in (not used).

## Citation discharge

```
Requirement: placeholders that replace labels strain short-term memory and block checking/error-fixing (src-uiforms-q1-nng-placeholder).
Conditions: (1) placeholder disappears on input; (2) no persistent label text remains visible.
Discharge: PFCT generated forms commonly use placeholder-only fields: (1)(2) hold.
Derivation: brief forbids placeholder-as-label; hints sit outside the field or persist.
Stop: placeholder as *additional* hint text alongside a persistent label is a different pattern and is not condemned by this evidence.
```

```
Requirement: on validation error, show both a top error summary linked to each answer and a per-answer message (src-uiforms-q2-govuk-error-summary); never use a summary as the only indication (src-uiforms-q2-nng-errors-guidelines).
Conditions: (1) submit-time validation failure; (2) user must locate and fix each error.
Discharge: PFCT transactional forms submit and fail (1); recovery requires locating errors (2).
Derivation: summary (navigation + announcement) plus per-field messages (fixing) are both mandatory; neither alone passes.
Stop: inline blur-time errors need no summary; the conjunction binds at submit failure.
```

```
Requirement: disabled text inputs have low contrast, cannot be focused, and give screen-reader users no meaningful feedback (src-uiforms-q4-uswds-forms).
Conditions: (1) text input in disabled state; (2) keyboard or screen-reader user.
Discharge: PFCT operational forms have text inputs (1); keyboard/SR operation is in scope per ui-ux a11y floor (2).
Derivation: keep text inputs enabled; guide with helper text and inline validation instead of disabling.
Stop: disabled states for non-input display or genuinely unavailable actions are a separate pattern not covered here.
```

## Depth review

| Axis | Q1 | Q2 | Q3 | Q4 | Q5 | Synthesis |
|---|---|---|---|---|---|---|
| Specificity | 2 | 3 | 3 | 3 | 2 | 3 |
| Independence | 2 | 3 | 3 | 2 | 2 | 2 |
| Corroboration | 2 | 2 | 3 | 3 | 2 | 2 |
| Contradiction | 2 | 3 | 2 | 2 | 3 | 2 |
| Completeness | 2 | 2 | 2 | 2 | 2 | 2 |
| Actionability | 3 | 3 | 3 | 3 | 3 | 3 |

**Weakest claim.** Completion magnitudes: no fetched source quantifies field-removal or validation-timing effects; Q1/Q2 rules rest on NN/g directional findings plus the serial-probability model.

**What would change the conclusion.** Fetchable Baymard-class field-level measurements, or a validation-timing experiment, would price the rules; the EAS ordering and GOV.UK conjunction would survive any plausible magnitudes.

**Not checked.** Baymard corpus (paywalled); APG form pattern (404); wizard/resume mechanics primaries; checkout-specific abandonment data.

**Fixed during research.** NN/g slug misses replaced by sitemap-discovered articles; GOV.UK docs recovered via GitHub raw after site URLs 404'd; summary-only vs summary-plus-field tension reconciled into one conjunction rule (Q2).

## Independent review

`REVIEW.md` (2026-12-12): verdict "sound with repairs". 13 claims spot-checked; 8 defects repaired, including the serial-model arithmetic (0.66 → 0.70), the Seckler 78%/42% magnitude acknowledged with guideline-compliance scoping (Passage 3 added to the form-design extract), the mid-typing rule qualified for instant password feedback, server-revalidation traceability in F-FORMS-Q4-01/02, and new finding F-FORMS-Q3-04 for the 24px target minimum. Per-rule magnitudes beyond Seckler remain directional; Baymard remains paywall-blocked (recorded negative).

## Status

Plan written 2026-12-11. Research executed, archived, and synthesised 2026-12-12: notes `q1-completion.md` to `q5-jobs.md`, `SYNTHESIS.md`, registers merged into `docs/research/sources.yaml`/`findings.yaml` with per-question fragments retained. Independent review: `REVIEW.md`.
