# Modern Web Guidance conformance for PFCT

Audit trail for the research behind PFCT's modern-web conformance guidance. Protocol: `DEEP-RESEARCH.md` and `RESEARCH.md`. Research date: 2026-12-12. Part of the UI/UX capability series; sibling folders: `ui-ux/`, `ui-ux-viz/`, `ui-ux-forms/`, `ui-ux-density/`.

## Market definition

**Question.** Should PFCT's design guidance evaluate conformance to Google's Modern Web Guidance corpus (the `modern-web-guidance` skill and its guides), and if so, which of its rules become executed checks rather than prose advice?

**Hidden assumptions.**
- PFCT products with a web screen can use current platform features; native targets (iOS/Android) follow their own platform guidance, already covered by ui-ux Q4.
- A guidance corpus is useful to a run only where conformance is decidable by executing something (DOM inspection, spec checks, measured budgets); everything else is prose that drifts.
- Baseline browser support is the default policy unless a target repository states its own (the skill's own policy model).

**Framings considered.**
1. *Name-only:* cite "follow modern web best practices" in the design brief. Rejected: unenforceable, and the reviewer cannot judge it.
2. *Checklist wholesale:* import the whole guide catalog as requirements. Rejected: most guides are implementation patterns for features a given product may not have; wholesale import manufactures defects.
3. *Decidable subset:* adopt only rules that are (a) applicable to surfaces PFCT products routinely have (dialogs, tables, forms, themes, long tasks, navigation loading), (b) stated as DO/DON'T in the guides, and (c) verifiable by inspection or measurement. Chosen.

**Chosen:** 3. Conformance is evaluated through executed invariants (F-MWG-08): native dialog semantics, responsive-table semantics, validation timing, long-task slicing under the INP budget, color-scheme declaration, and Core Web Vitals budgets per route.

## Sub-questions

| # | Sub-question | What it settles | Depends on |
|---|---|---|---|
| Q1 | Which Modern Web Guidance rules are decidable checks for dialog, table, form, theme, and performance surfaces PFCT products have? | The conformance subset | none |
| Q2 | What browser-support policy governs fallbacks (Baseline Widely Available vs Newly Available)? | When a fallback is required vs waste | none |
| Q3 | How do the adopted rules compose with PFCT's existing ui-ux evidence (WCAG floor, CWV thresholds, forms timing, density tokens)? | Duplication and conflict check | Q1, Q2 |

Q4, synthesis: what PFCT's prompts change, derived from Q1-Q3.

## Method

Plan written before searching (this section). Searches run 2026-12-12 through the modern-web-guidance skill CLI (`npx modern-web-guidance search`, skill-version 2026_11_26-0b45137d): "modal dialog", "responsive data table", "form validation errors", "web performance budgets", "dark mode color scheme", "container query layout"; guides retrieved for dialog, responsive-table, forms, validate-input-after-interaction, accessible-error-announcement (read in retrieved output), performance, dark-mode, color, size-aware-styling, accessibility. Archived here: the six guides that carry load-bearing claims (performance, forms, dialog, responsive-table, dark-mode, validate-input-after-interaction). Prior corpus first: `src-uiux-q4-cwv` (web.dev vitals thresholds) and `src-wcag22` (reconverted 2026-12-12) reused by id after sha verification by the research gate; ui-ux Q4 already established the CWV numbers and native-first stance.

**Inclusion.** GoogleChrome/modern-web-guidance guides (primary, vendor-produced but standards-track), web.dev vitals (already archived), WCAG 2.2 (already archived). **Exclusion.** Guide topics with no decidable surface in scope (built-in AI, wasm, PWA specifics) — excluded by the decidability filter, not by quality.

**Archiving.** `RESEARCH.md` section 4. Single researcher for this topic, so register rows were merged directly (no fragments split); `fragments/` is retained empty-by-design note only — see Status. Cloud search (`firecrawl-local search`) was attempted during the same session and refused for missing sign-in; the skill's own search (local guide catalog) was the lane used, logged verbatim above.

## Sources

6 new archived sources (`src-mwg-perf-*` style ids `src-mwg-performance`, `src-mwg-forms`, `src-mwg-dialog`, `src-mwg-responsive-table`, `src-mwg-dark-mode`, `src-mwg-validate-after-interaction`), raw markdown guide files with sha256 in `docs/research/sources.yaml`/`INDEX.md`; reused `src-uiux-q4-cwv` and `src-wcag22`. Findings `F-MWG-01` to `F-MWG-08` in `docs/research/findings.yaml`.

PRISMA (this topic): identified 10 guides via 6 searches; screened in 6 (decidable, surface-relevant), held 4 as background read-but-not-archived (accessible-error-announcement, color, size-aware-styling, accessibility — read in retrieved output, claims resting on them are cited through the archived six or WCAG); archived 6.

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| Conformance evaluated as executed invariants (dialog, table, validation timing, task slicing, color-scheme, CWV budgets), named in design §10/§11 and review step 5 | F-MWG-01 to F-MWG-08 | Name-only citation ("follow modern web best practices") | Invariants prove noisy on two consecutive runs |
| Baseline policy: Baseline Widely Available = no fallback owed; Newly Available = guide fallback or feature detection, unless the target states its own browser policy | F-MWG-06 | Fallback for everything; never any fallback | A target repository states a stricter browser policy (then that policy governs) |
| Native dialog/table/form mechanisms owned by the platform (no hand-rolled traps, no media-query-only tables, no JS-only validation) | F-MWG-01, F-MWG-02, F-MWG-03 | Framework component libraries as default | A guide is deprecated by its successor pattern |
| INP budget enforced as a build invariant: tasks >50ms sliced/yielded, DOM reads batched before writes | F-MWG-04, F-MWG-07 | Performance as reviewer taste | web.dev revises thresholds (track via re-review trigger) |

## Rejected options

- **Wholesale checklist import:** manufactures defects for features a product does not have; the decidable-subset filter (framing 3) replaces it.
- **Name-only citation:** unenforceable prose; the reviewer brief already forbids verdicts without a measured record.
- **Archive-everything:** four read guides were held as background rather than archived, because no load-bearing claim rests solely on them; archiving them would pad the register without adding dischargeable claims.

## Negative results

Not used: `firecrawl-local search` (cloud refused: sign-in required from this IP, 2026-12-12) — the skill's local catalog search covered the need. DuckDuckGo search was anomaly-blocked in the same session (see ui-ux-viz negatives); Bing returned noise. No guide contradicting the adopted subset was found in the retrieved corpus; the guides' own fallback sections are the recorded counterweight to unconditional adoption (F-MWG-06).

## Citation discharge

```
Requirement: native dialog provides inert page, focus containment, top layer, Esc/back dismissal, and focus return; custom overlays must not re-add role/focus-trap/inert handling (src-mwg-dialog).
Conditions: (1) surface is a modal/non-modal dialog; (2) product is web.
Discharge: PFCT web products have dialogs (1); web target (2).
Derivation: brief mandates native <dialog> (showModal, deliberate closedby) and the review floor checks for hand-rolled traps as defects.
Stop: non-web native dialogs follow platform HIG/Material guidance (ui-ux Q4), not this guide.
```

```
Requirement: any JavaScript execution exceeding 50ms should be split; yield frequently; batch DOM reads before writes (src-mwg-performance, INP section; thresholds src-uiux-q4-cwv).
Conditions: (1) long task on the main thread during interaction; (2) INP budget applies (<=200ms good, p75).
Discharge: operate surfaces run long tasks (lists, filters) during interaction (1); CWV budgets are in the brief's executed checks (2).
Derivation: slicing/yielding and read-write batching become build rules with INP as the measured invariant.
Stop: the 50/250ms slicing heuristic is a guide rule of thumb, not a measured threshold for a specific product; the invariant measures INP itself.
```

```
Requirement: validation feedback only after interaction (blur/submit); input events clear resolved errors only; never announce on every keystroke (src-mwg-forms timing matrix; src-mwg-validate-after-interaction :user-invalid).
Conditions: (1) form fields with validation; (2) user still typing.
Discharge: PFCT forms validate (1); mid-typing error display is the failure the matrix forbids (2).
Derivation: brief's timing contract (blur runs, input clears, submit blocks and focuses) is now triple-sourced: NN/g, GOV.UK, and Modern Web Guidance agree.
Stop: instant success/strength feedback mid-typing on complex fields is permitted by the forms topic evidence and is not this rule's target.
```

## Depth review

| Axis | Score | Sentence |
|---|---|---|
| Specificity | 3 | Thresholds and API names exact (50ms slicing, closedby values, 3:1, 24px) |
| Independence | 2 | One vendor corpus (Google) plus WCAG/web.dev reuse; triangulation is cross-topic, not within |
| Corroboration | 3 | Dialog/forms/timing rules independently arrive at the same answers as NN/g, GOV.UK, USWDS archived in ui-ux-forms |
| Contradiction | 2 | Fallback sections of the guides themselves supply the counterweight (F-MWG-06) |
| Completeness | 2 | Six of ten retrieved guides archived; four held as background with reasons |
| Actionability | 3 | Every adopted rule is a named invariant or a one-line prompt edit |

**Weakest claim.** F-MWG-06 (Baseline policy) rests on the guides' fallback framing rather than a fetched standards text defining Baseline; if Google's Baseline definitions shift, the prompt rule should too.

**What would change the conclusion.** A guide revision changing dialog/table/validation defaults, or a target repository stating its own browser-support policy (which then overrides the default per the skill's own policy model).

**Not checked.** Built-in-AI, PWA, wasm, privacy, and security guide areas (out of decidable-subset scope); cloud-search lane (sign-in wall).

**Fixed during research.** None needed in the guides themselves; the WCAG conversion defect found by the ui-ux-viz review was repaired there (see that topic's REVIEW.md) and this topic reuses the repaired conversion.

## Independent review

No separate reviewer pass was commissioned for this single-researcher topic; Depth review above is a same-author pass and is labelled as such. The load-bearing rules are corroborated against the independently reviewed ui-ux topics (forms timing, CWV thresholds, WCAG floor), which did receive independent review on 2026-12-12 (`ui-ux/REVIEW.md` and the three sibling REVIEW.md files).

## Status

Plan and research executed 2026-12-12. Registers merged directly by the single researcher (no fragments split). Guidance wired into `prompts/design.md` (§5a validation clause, §10 modern-platform bullet, §11 executed-check list) and `prompts/review.md` (step-5 floor). Re-review trigger: Modern Web Guidance revision changing dialog/table/validation defaults, web.dev threshold revision, or 12 months from 2026-12-12.
