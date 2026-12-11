# Synthesis: Forms and validation for PFCT

Research dates: 2026-12-11 to 2026-12-12. Audit trail: `README.md` and `q1-completion.md` to `q5-jobs.md` in this folder. Claims: `F-FORMS-Q1-01` to `F-FORMS-Q5-02` in `docs/research/findings.yaml`.

## Executive synthesis

Forms fail multiplicatively and recover conversationally. Completion probability is a product over fields, so the highest-leverage rule is subtractive: eliminate first (derive, infer, defer, reuse), automate second, simplify third — the EAS order (supported as practice, F-FORMS-Q1-01/02). Placeholders must never replace labels: they vanish on input, defeating memory, checking, and error-fixing at once (supported, F-FORMS-Q1-03). Validation is a timing-and-placement contract: validate on blur, never show errors mid-typing (instant success/strength feedback on complex fields is permitted); errors sit next to fields in plain fix-it wording; after submit, a linked top summary plus per-field messages — neither alone suffices (supported, F-FORMS-Q2-01 to 04). Accessibility is decidable in the DOM: tied labels, DOM order equals visual order, linked text errors, no disabled text inputs (supported, F-FORMS-Q3-03). Build native-first: HTML constraints, then JavaScript only where native cannot express the rule, server re-validating everything (supported, F-FORMS-Q4-01/02). Per job: plain entry is a form, complex dialogue is an application, gated capture is short and progressive (supported, F-FORMS-Q5-01/02). Magnitudes are thin: the one priced comparison fetched is Seckler et al. CHI 2014 via NN/g (78% vs 42% one-try submissions, guideline compliance overall — not field deletion alone, F-FORMS-Q1-01 as amended); Baymard's field-level data was paywalled, so per-rule effect sizes remain directional and the brief says so instead of inventing percentages.

## Problem framing

Question: what must PFCT's design brief say so runs produce forms people finish — clear fields, sensible defaults, helpful validation, errors that say what to fix, flows that survive mistakes? Chosen framing: completion evidence first, conversation/recovery second, field catalogue last. Rejected catalogue-first: per-field rules without flow rules leave abandonment unexplained. Hidden assumptions: PFCT products contain forms everywhere (signup, settings, intake, checkout, admin, AI input); generated forms default to the known failure set (placeholder labels, client-only validation, top-only errors, no recovery). Decision served: `prompts/design.md` form guidance and `prompts/review.md` executed checks. Users/jobs: every Operate/Persuade job with user entry, per ui-ux surface modes.

## Historical context and evolution

| Date | Development | Why it mattered |
|---|---|---|
| 1990s-2000s | Paper-form intranets proliferate; forms used as application substitute | The misfit class NN/g later documents (F-FORMS-Q5-01) |
| 2000s | NN/g form studies: placeholders, inline validation, error flows | Timing/placement/wording rules become evidence-based practice |
| 2010s | GOV.UK Design System codifies error summary + message patterns from government service testing | The summary-plus-field conjunction becomes a shipped standard |
| 2010s | HTML constraint validation (ValidityState, setCustomValidity) matures in browsers | Native-first building becomes the cheap default (Q4) |
| 2026-12-12 | This topic: NN/g + GOV.UK + USWDS + MDN/WCAG archived; Baymard corpus paywall-blocked | Rules stand on regulator + research-house evidence; magnitudes disclosed as unmeasured |

Dead end not re-proposed: placeholder-only labels and summary-only error pages. Forcing functions: WCAG error-identification criteria and GOV.UK's shipped patterns.

## Theoretical underpinnings

1. **Serial completion** (a model under a per-field independence assumption): P(complete) = ∏ p_i over fields (an O(n)-factor product): ten fields at 0.95 give 0.60; deleting three (p=1 by construction) gives 0.70 before any fatigue benefit, and each deleted field multiplies P by 1/p_i >= 1. Elimination dominates simplification because it removes a factor instead of improving one — the formal content of EAS ordering.
2. **Validation timing as feedback control**: validating before input completes guarantees false positives (the intended value hasn't arrived yet); blur timing validates the committed value; submit timing batches discovery. Recovery cost is paid in reorientation, minimized by per-field adjacency (message at the field) and maximized by summary-only designs (travel + mapping cost).
3. **Working-memory bound**: persistent labels keep the question on screen; disappearing placeholders push it into memory beyond the ~4-chunk bound (ui-ux Q2, src-uiux-q2-cowan2001) exactly while the user types the answer.
4. **Constraint mirroring**: client validation is a mirror of the server constraint set; every custom rule costs twice (once per side), so minimize custom rules to those native constraints cannot express.

## SOTA synthesis

| Practice | Frontier | Common (generated default) | Delta |
|---|---|---|---|
| Length | EAS: eliminate/infer/defer before asking | Ask-everything single page | Multiplicative completion (Q1 theory) |
| Labels | Persistent visible labels, hints outside field | Placeholder-only | Memory/checking/error recovery (F-FORMS-Q1-03) |
| Errors | Summary + per-field, plain fix-it wording, linked focus | Red borders, top-only summary, tooltip errors | Recovery cost and SR audibility |
| Validation build | Native constraints, JS for the inexpressible, server re-checks | JS-only or client-only | Free blocking/reporting vs hand-rolled duplication |
| Disabled states | Enabled inputs with guidance | Disabled-until-valid fields | Focusability and SR feedback (F-FORMS-Q3-03) |

Pattern: frontier forms are *shorter conversations*, not prettier widgets; every common failure is a shortcut that moves cost from the builder to the user at submit time.

## Contested and open questions

- **Effect magnitudes** (open): the one priced comparison in corpus is Seckler et al. CHI 2014 via NN/g (78% vs 42% one-try submissions for guideline-compliant vs violating forms — compliance overall, not field deletion or timing alone); no fetched source prices field elimination or validation timing separately; Baymard's corpus was paywall-blocked via curl and local-Chrome scrape. Settling evidence: fetchable field-level measurements.
- **Wizard/multi-step vs single page**: no fetched primary in this corpus; progressive profiling (F-FORMS-Q5-02) is the nearest evidence and concerns capture timing, not wizard UI. Settling evidence: wizard completion studies.
- **Half-filled resume mechanics**: not fetched; the brief requires draft persistence behaviour without a corpus primary — flagged as practice, not evidence.
- Negative knowledge: Baymard articles (paywall shell), APG forms pattern (404s), NN/g guessed slugs (404, sitemap recovered real ones).

## Implications for design

For `prompts/design.md`: EAS ordering with no field-count cap (F-FORMS-Q1-01/02); persistent labels, placeholders forbidden as labels (F-FORMS-Q1-03); defaults/inference/autofill attributes as first resort (F-FORMS-Q1-04); blur-timing inline validation with success indication on complex fields (F-FORMS-Q2-01); submit failure renders summary-plus-field with focus management (F-FORMS-Q2-03/04); password rules visible and minimized (F-FORMS-Q2-05); DOM=visual order, fieldset grouping, no disabled text inputs (F-FORMS-Q3-02/03); native constraints first, server re-validation (F-FORMS-Q4-01/02); per-job fitness including progressive profiling for gated capture (F-FORMS-Q5-01/02). Executed checks in `prompts/review.md`: label association, error linkage/announcement, DOM order, disabled-input census, required/tooltip error scan. Anti-patterns: mega-forms, placeholder labels, summary-only errors, red-only signalling, client-only enforcement. Enforcement wiring (2026-12-12): design.md 5a requires a whole-repository forms census in aim.md; prompt.md step 3 requires at least one invariant per censused form; prompts/plan.md requires every failing form to appear in plan items; review.md step 5 re-runs the census and evaluates every censused form. The probe gate carries a warn-only advisory when source files contain `<form` but invariants.yaml has no form invariant — a run never hard-stops on forms, and unevaluated forms stay visible as planned remediation instead.

## Gaps and next research

- Baymard-class field-level magnitudes (access via subscription or an open mirror); re-review F-FORMS-Q1-01/Q2-01 effect claims on arrival.
- Wizard/resume primaries; APG forms pattern fetch.
- Monitoring trigger: GOV.UK/USWDS pattern revisions or WCAG 3 error-handling changes. Re-review condition: those events, or 12 months from 2026-12-12.
