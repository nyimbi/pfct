# Synthesis: Modern Web Guidance conformance for PFCT

Research date: 2026-12-12. Audit trail: `README.md` in this folder. Claims: `F-MWG-01` to `F-MWG-08` in `docs/research/findings.yaml`. Guides archived as `src-mwg-*` in `docs/research/sources/`.

## Executive synthesis

PFCT now evaluates modern-web conformance as executable checks, not as a prose aspiration. The decidable subset of Google's Modern Web Guidance adopted here: native `dialog element` owns modality semantics (hand-rolled focus traps are defects); responsive tables keep sticky header context and adapt by container query; form validation follows the input-clears / blur-runs / submit-blocks timing matrix with `:user-invalid` deferring error styling until interaction completes; long JavaScript tasks are sliced at 50ms and yielded so INP holds its 200ms budget, with DOM reads batched before writes; dark mode is declared once via `color-scheme` on `:root` with `light-dark()` tokens; and Core Web Vitals budgets (LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1 at p75) are per-route invariants. Browser-support policy is Baseline: Widely Available features need no fallback, Newly Available features follow the guide's fallback or feature detection unless the target repository states its own policy. Every adopted rule was already convergent with the independently reviewed ui-ux topics (NN/g, GOV.UK, USWDS, WCAG) — Modern Web Guidance adds the platform-mechanism layer (which native API owns which behaviour) and the performance budgets as executed checks.

## Problem framing

Question: should the design guidance evaluate conformance to Google's Modern Web Guidance, and which rules become executed checks? Chosen framing: decidable subset — rules applicable to surfaces PFCT products routinely have, stated as DO/DON'T, verifiable by inspection or measurement. Rejected: name-only citation (unenforceable) and wholesale checklist import (manufactures defects for absent features). Hidden assumptions: web target by default (native platforms keep their own guidance); a stated browser policy in the target repository overrides the Baseline default. Decision served: `prompts/design.md` §10/§11 and `prompts/review.md` step 5 floor.

## Historical context and evolution

| Date | Development | Why it mattered |
|---|---|---|
| 2019 | Chrome ships dialog-element modal semantics (inert background, Esc, focus return) | Modality stops being hand-rolled ARIA plumbing |
| 2022-2024 | Baseline browser-compat maturity marks (Widely Available / Newly Available) adopted across MDN/web.dev | Fallback obligation becomes a decidable policy instead of taste |
| 2024 | INP replaces FID as a Core Web Vital (200ms good threshold, p75) | Interaction latency becomes a budgeted, measured quantity |
| 2022-2025 | Container queries, light-dark(), :user-invalid, closedby ship Baseline | Component-adaptive layout, theming, and validation timing become platform features |
| 2026-12-12 | This topic: six guides archived, subset wired into PFCT prompts as executed invariants | Conformance becomes checkable on the render, per route |

Dead end not re-proposed: hand-rolled modal focus traps and media-query-only responsive tables. Forcing function: the platform absorbed behaviours that libraries used to own, so the brief now spends builder effort on jobs instead of plumbing.

## Theoretical underpinnings

1. **Task-slicing bound** (guide heuristic, stated as invariant): if every synchronous task is sliced to <= 50ms with yields between slices, worst-case input delay from long tasks is bounded by one slice quantum plus queueing — the mechanism by which INP <= 200ms (p75, F-MWG-07) is achievable; the 50-250ms band yields, >250ms goes to a worker (F-MWG-04). Worked instance: a 900ms filter operation sliced at 50ms yields <= ~50ms blocking per slice, so the next input event waits at most one slice instead of 900ms.
2. **Layout-thrashing cost**: interleaved read/write forces synchronous layout per pair — O(k) layouts for k elements — versus O(1) batched layouts when reads precede writes. The DO/DON'T is a complexity statement, hence an executed lint/accessibility-scan-adjacent check, not taste.
3. **Baseline policy as a decidability rule**: a feature is fallback-free iff Baseline-since <= target year (default policy: Widely Available). This converts "support old browsers?" from argument into a date comparison against compat data (F-MWG-06).
4. **Contrast and target floors** (unchanged, reused): CR = (L1+0.05)/(L2+0.05) >= 3:1 non-text; targets >= 24px AA ([src-wcag22](https://www.w3.org/TR/WCAG22/)). Modern-web rules compose with, and never relax, these floors.

## SOTA synthesis

| Surface | Frontier (adopted) | Common generated default | Delta |
|---|---|---|---|
| Dialogs | Native `dialog element`, deliberate `closedby`, focus return free | Div overlay + hand-rolled trap/Esc | Semantics correctness by inspection (F-MWG-01) |
| Tables | Sticky headers + @container adaptation | Horizontal-scroll overflow on mobile | Context preserved while scrolling (F-MWG-02) |
| Validation | Timing matrix + :user-invalid + native constraints | JS-only, mid-typing errors, disabled submit | Premature-error elimination (F-MWG-03) |
| Performance | 50ms slicing, scheduler.yield, batched DOM, CWV budgets per route | Unbounded tasks, rAF polling, no budgets | INP/LCP/CLS measured invariants (F-MWG-04/07) |
| Theme | color-scheme on :root, light-dark() tokens, OS preference respected | JS class toggles, inverted dark palettes | Native UI (scrollbars, controls) themes free (F-MWG-05) |

Pattern: the frontier is *less custom code* — the platform owns modality, adaptation, theming, and validation reporting; the product owns jobs, content, and budgets.

## Contested and open questions

- **Baseline policy edge**: features newly Baseline in the current year sit between policies; the brief follows each guide's own fallback note rather than a blanket date. Settling evidence: target-repository policy statements.
- **Guide revision cadence**: the skill version here is 2026_11_26; guides evolve. Settling evidence: a newer skill version changing dialog/table/validation defaults — monitored via the re-review trigger.
- **Non-web surfaces**: native iOS/Android keep platform guidance (ui-ux Q4); this topic's rules are web-scoped and must not be quoted for native.
- Negative knowledge: cloud search lane unavailable (sign-in wall); four retrieved guides held as background unarchived because no load-bearing claim rests solely on them.

## Implications for design

For `prompts/design.md`: §10 gains the modern-platform bullet (native dialog ownership, container-query adaptation, color-scheme theming, Baseline fallback policy); §5a's validation clause gains the :user-invalid/input-clears mechanics; §11's executed-check list gains modern-web conformance items (dialog semantics, table semantics, validation timing, task slicing, color-scheme) alongside the existing CWV entry. For `prompts/review.md` step 5: the floor bullet now names modern-web conformance explicitly, so a reviewer flags hand-rolled traps, media-query-only tables, mid-typing errors, unsliced long tasks, and body-only color-scheme as defects with the surface named. Every rule traces to F-MWG-01..08; nothing in the prompts cites a guide that is not archived or reused by id.

## Gaps and next research

- Guides not archived (background-read): accessible-error-announcement (aria-invalid synchronisation detail), color, size-aware-styling, accessibility discipline guide — archive on demand if a future claim needs them.
- Built-in AI, PWA, privacy, security, and wasm guide areas: out of decidable-subset scope for the design brief; revisit only if PFCT products routinely ship those surfaces.
- Re-review trigger: Modern Web Guidance skill revision changing dialog/table/validation defaults; web.dev threshold revision; WCAG 3 movement; or 12 months from 2026-12-12.
