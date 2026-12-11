# Q4: building interfaces well, and what an executed check can settle

Researcher note for sub-question Q4 of `README.md` in this folder. Research date: 2026-12-11. Register rows: `fragments/q4-sources.yaml` (29 sources) and `fragments/q4-findings.yaml` (F-UIUX-Q4-01 to 21). Reused from the prior corpus: `src-wcag22` (sha256 `6e3c5fe3...7f057` re-verified against the raw file today, unchanged).

## Question and framing

**Question.** What is the state of the art, as of December 2026, in building interfaces well (design tokens, component architecture, accessibility in code, motion, performance, responsive and native practice, visual regression, state coverage), and which of these can a run settle by executing something, as opposed to needing a judgement?

**Framing chosen.** Treat each quality as a pair: the *floor* a machine can prove (a number, a pass or fail) and the *ceiling* only judgement reaches. PFCT's reviewers are models, so every quality pushed into an executed check is a quality the reviewer no longer has to be trusted on. The useful output is therefore the boundary line, drawn per quality, with a threshold where one exists.

**Framings rejected.** (1) "List best practices per topic": produces a style guide, not a gate, and cannot say what is provable. (2) "Survey tools": tools change yearly and their vendors overstate coverage (see Contradictions); the thresholds and standards behind the tools are what last.

**Assumptions.** Web is the main target, with native (iOS, Android) secondary. Runs can launch a browser (Playwright) but have no real users, so field metrics (real INP, CrUX) are usually unavailable and lab proxies must stand in.

## Search lanes

Lane 1: native WebSearch for discovery; pages fetched with `curl` and converted with trafilatura (pandoc fallback), JSON sources converted with `jq` or a local DocC flattener. Firecrawl search is blocked on this network (README); Firecrawl scrape was not needed because Apple's HIG serves DocC JSON to a plain GET.

| # | Engine | Query (verbatim) | Date | Hits |
|---|---|---|---|---|
| 1 | WebSearch | `Design Tokens Community Group format specification stable version 2025.10` | 2026-12-11 | 18 |
| 2 | WebSearch | `automated accessibility testing percentage of WCAG issues detected axe-core study` | 2026-12-11 | 10 |
| 3 | WebSearch | `Core Web Vitals thresholds LCP INP CLS good 75th percentile web.dev` | 2026-12-11 | 15 |
| 4 | WebSearch | `Material 3 Expressive motion physics system springs spatial effects` | 2026-12-11 | 19 |
| 5 | WebSearch | `GOV.UK accessibility blog automated tools tested least accessible webpage percentage barriers found` | 2026-12-11 | 20 |
| 6 | WebSearch | `Apple Liquid Glass new software design newsroom June 2025` | 2026-12-11 | 20 |
| 7 | WebSearch | `CSS anchor positioning Baseline newly available 2026 Interop` | 2026-12-11 | 15 |
| 8 | WebSearch | `Material Design blog M3 Expressive motion physics system springs replace easing duration` | 2026-12-11 | 19 |
| 9 | WebSearch | `design system drift detection lint hard-coded values design tokens stylelint enforce tokens` | 2026-12-11 | 19 |
| 10 | WebSearch | `Nielsen Norman Group empty states complex applications design guidelines` | 2026-12-11 | 16 |

Direct fetches from known primary URLs (no search needed): WAI-ARIA APG Read Me First, React Aria, Radix, Ark UI README, Playwright, Storybook, Chromatic, NN/g skeleton screens and Liquid Glass review, react.dev `useOptimistic`, MDN `prefers-reduced-motion`, Android window size classes, WebAIM Million, `web-features` data.json, Apple HIG Motion and Dark Mode (DocC JSON), Material Web theming, Google Design M3 Expressive research. Two fetches failed and were dropped: the Ark UI docs site (JS-only, empty body; replaced by its README) and the Atlassian `ensure-design-token-usage` page (111-byte response). The M3 site `m3.material.io` is a JS application; its spring values were taken from the Material Components Android repository instead.

PRISMA-style count: 10 queries returned 171 links; 31 pages fetched; 2 failed; 29 archived and scored; secondary pages (skills.sh, dev.to, pub.dev packages, Medium) excluded as leads only.

## Findings

Credibility is the DEEP-RESEARCH stage 4 score; "corr." marks a claim backed by two independent kinds (+0.10). Observed means read directly in the archived primary; inferred means my derivation across sources.

| ID | Claim | Sources | Cred. | Basis |
|---|---|---|---|---|
| F-UIUX-Q4-01 | DTCG format 2025.10 is stable since 2025-10-28 (Format, Resolver, Color modules); it is a Community Group Final Report, explicitly "not a W3C Standard nor ... on the W3C Standards Track". Reference implementations: Style Dictionary, Tokens Studio, Terrazzo. | src-uiux-q4-dtcg-announce, -dtcg-format, -dtcg-resolver | 0.7 | observed |
| F-UIUX-Q4-02 | Token tiers converge on reference (primitive) to system (semantic role) to component, each aliasing the one below; DTCG aliases encode it, and the Resolver encodes themes as modifiers whose contexts multiply (2 modes x 3 brands x 2 contrasts = 12 resolutions). | src-uiux-q4-material-web-tokens, -dtcg-format, -dtcg-resolver | 0.7 | observed (tiers), inferred (convergence beyond Material) |
| F-UIUX-Q4-03 | Dark mode is designed, not inverted: Apple says dark colours "aren't necessarily inversions", requires semantic adaptive colours, base and elevated backgrounds for depth, at least 4.5:1 contrast and 7:1 for custom small text, and testing under Increase Contrast and Reduce Transparency. | src-uiux-q4-apple-hig-dark-mode, src-wcag22 | 1.0 (corr.: vendor 0.6 + regulator 0.9) | observed |
| F-UIUX-Q4-04 | Token discipline is executable: Mozilla's stylelint rule fails declarations with hard-coded values or a token of the wrong category for the property. | src-uiux-q4-mozilla-use-tokens | 0.7 | observed |
| F-UIUX-Q4-05 | "A role is a promise": ARIA adds no keyboard behaviour; misused ARIA overrides native semantics. In 2026, home pages with ARIA averaged 59.1 detected errors against 42 without (correlation). | src-uiux-q4-apg-readme, -webaim-million | 1.0 (corr.) | observed |
| F-UIUX-Q4-06 | React Aria, Radix and Ark UI implement APG roles, keyboard and focus; labels, contrast, target size, focus-ring styling and motion preferences remain the author's job. Only React Aria names its tested AT matrix (VoiceOver macOS and iOS, JAWS, NVDA, TalkBack). | src-uiux-q4-react-aria, -radix-a11y, -ark-readme | 0.7 | observed |
| F-UIUX-Q4-07 | "Automation finds most accessibility problems" is contested: 57.38% issue-weighted (Deque, vendor, 13,000+ pages) against 29% missed by all ten tools and 37 to 41% for the best single tool (GDS, 2017, 143 seeded barriers). | src-uiux-q4-deque-coverage, -axe-readme, -gds-tools | contradicted | observed |
| F-UIUX-Q4-08 | Both sides agree on what automation misses: in Deque's data Focus Order, Focus Visible, Non-text Contrast and Meaningful Sequence were 100% manual, Keyboard 97.5% manual; only 16 of 50 WCAG 2.1 AA criteria produced any automated issue. | src-uiux-q4-deque-coverage, -gds-tools | 0.9 (corr.) | observed |
| F-UIUX-Q4-09 | Floor of the web, February 2026: 95.9% of the top million home pages fail automatically detectable WCAG 2 checks; 56.1 errors per page (up 10.1%); low-contrast text on 83.9%. | src-uiux-q4-webaim-million | 0.8 | observed |
| F-UIUX-Q4-10 | Core Web Vitals "good": LCP at most 2.5 s, INP at most 200 ms, CLS at most 0.1, at p75, split mobile and desktop; stable metrics change at most once a year. | src-uiux-q4-cwv | 0.6 | observed |
| F-UIUX-Q4-11 | Loading feedback by wait: none under 1 s; skeleton (full page) or spinner (single module) for about 1 to 10 s; progress bar over 10 s or for processes; no frame-only skeletons. | src-uiux-q4-nng-skeleton | 0.7 | observed |
| F-UIUX-Q4-12 | Optimistic UI is a React primitive (`useOptimistic`); on failure the UI falls back to the real value, so the failure must be shown or the user sees an unexplained revert. | src-uiux-q4-react-useoptimistic | 0.7 | observed |
| F-UIUX-Q4-13 | Modern CSS, per `web-features` 3.50.0 on 2026-12-11: see Quantities. Widely available: container size queries, `:has()`, `light-dark()`, Oklch, `color-mix()`. Newly available: popover, view transitions, invoker commands, `field-sizing`, scroll-driven animations (2026-10-27), anchor positioning and cross-document view transitions (both 2026-12-08). Not Baseline: `popover="hint"`, interest invokers, scroll-state queries, `prefers-reduced-transparency`. | src-uiux-q4-web-features | 0.7 | observed |
| F-UIUX-Q4-14 | M3 motion is spring based: spatial springs damping 0.9, stiffness 1400 / 700 / 300 (fast / default / slow); effects springs damping 1.0 (critically damped, no overshoot), stiffness 3800 / 1600 / 800. Easing and duration tokens (50 ms upward) remain alongside. | src-uiux-q4-mdc-motion | 0.7 | observed |
| F-UIUX-Q4-15 | Motion must be purposeful, optional, brief and cancellable, never the sole carrier of information, and honour `prefers-reduced-motion`; WCAG 2.3.3 (AAA) requires interaction-triggered motion to be disableable. | src-uiux-q4-apple-hig-motion, -mdn-reduced-motion, src-wcag22 | 1.0 (corr.) | observed |
| F-UIUX-Q4-16 | Liquid Glass (Apple, June 2025) puts controls on a translucent layer over content; Apple claims focus on content, NN/g judges it less legible and less predictable. | src-uiux-q4-apple-liquid-glass, -nng-liquid-glass | contradicted | observed |
| F-UIUX-Q4-17 | M3 Expressive (2025): Google reports 46 studies, 18,000+ participants, key elements found "up to four times faster"; no method or data public; "a strong minority" preferred calmer designs. | src-uiux-q4-google-expressive-research | 0.35 | observed (claim), unresolved (truth) |
| F-UIUX-Q4-18 | Adaptive layout keys on available space, not device: Android size classes at 600 / 840 / 1200 / 1600 dp; CSS container size queries widely available since 2025-08-14, so components can adapt to their slot. | src-uiux-q4-android-wsc, -web-features | 0.7 | observed |
| F-UIUX-Q4-19 | Visual regression detects change, not quality. Playwright: pixelmatch, `threshold` default 0.2, `maxDiffPixels` unset, baselines per browser and platform and only valid in the generating environment. Chromatic: YIQ distance, default 0.063, "may miss subtle changes". A person accepts each change. | src-uiux-q4-playwright-snapshots, -storybook-visual, -chromatic-threshold | 0.8 (corr.: oss + vendor) | observed |
| F-UIUX-Q4-20 | Blank is never a valid state; empty states must say loading, done, failed or filtered; a "No records" shown while loading is a defect. | src-uiux-q4-nng-empty-states | 0.7 | observed |
| F-UIUX-Q4-21 | WCAG 2.2 AA executable floors: text 4.5:1 (3:1 large), non-text 3:1, targets at least 24 by 24 CSS px (with exceptions), reflow at 320 CSS px. | src-wcag22 | 0.9 | observed |

## Fact or judgement

"Executed" means a script returns pass or fail without a model's opinion. The last column is what the reviewer still owns.

| Quality | Executed check can settle? | Tool and threshold | Remains for judgement |
|---|---|---|---|
| Token use (no hard-coded values) | Yes | stylelint `use-design-tokens`-style rule, or a grep for raw hex, rgb, px spacing outside token files; 0 new violations (forward-only gate) | whether the token set itself is coherent; naming |
| Token file validity | Yes | parse against DTCG 2025.10 (Style Dictionary or Terrazzo build succeeds); every alias resolves; every resolver permutation builds | whether tiers are the right abstraction |
| Theme contrast, light and dark | Yes, for text and most controls | axe `color-contrast` run twice, Playwright `colorScheme: 'light'` and `'dark'`; text 4.5:1, large 3:1, non-text 3:1 by computed colours | contrast over images, gradients, translucency (Liquid Glass style); whether dark is designed or merely inverted |
| Automatable WCAG (names, roles, labels, lang, alt presence) | Yes | axe-core in Playwright on every route and every state; 0 serious or critical; `incomplete` results routed to review | alt text quality, label wording, heading sense |
| Keyboard reachability | Partly | scripted Tab walk: every interactive element receives focus, no trap (focus leaves each widget), order matches DOM reading order | whether the order is *logical*; APG keyboard model per widget (arrow keys in menus, tabs, grids) needs a pattern test per widget |
| Focus visible | Partly | screenshot of each element focused vs unfocused must differ; indicator contrast 3:1 against adjacent colours | whether the indicator is noticeable and consistent |
| Screen reader experience | No (accessibility-tree snapshot is a weak proxy) | Playwright `ariaSnapshot` diff to catch regressions | announcement quality, verbosity, live-region timing; needs AT testing per APG and React Aria's matrix |
| Target size | Yes | bounding box of every interactive element at least 24 by 24 CSS px, or spacing exception | 44 pt (Apple) or 48 dp (Material) comfort targets on touch |
| Reflow and responsiveness | Yes for overflow | render at 320, 600, 840, 1200 px: `scrollWidth <= clientWidth`, no clipped text, no overlap of interactive boxes | whether each size is a *good* layout (rearranged for the space, rather than squeezed) |
| Reduced motion | Yes | Playwright `reducedMotion: 'reduce'`: `document.getAnimations()` has no transform or position animation running; essential motion allowed by list | whether the reduced variant still communicates |
| Motion quality | No | none; spring tokens can be required by lint (no ad hoc durations or curves) | purpose, rhythm, interruption feel |
| Performance (lab) | Yes, as proxy | Lighthouse or web-vitals in CI on mobile emulation: LCP at most 2.5 s, CLS at most 0.1, TBT as INP proxy; scripted interactions with Event Timing for INP at most 200 ms | field p75 needs real traffic; perceived speed |
| Perceived performance | Partly | assert: no indicator flash for loads under 1 s (delay before skeleton), skeleton matches final layout (CLS 0 on swap), optimistic writes have a failure path test | whether waiting feels short |
| State coverage | Yes for presence | every data-bound view has a story or test fixture for empty, loading, error, partial and offline; each renders without console errors and passes axe | whether each state's copy and next action are right |
| Visual regression | Yes for change | Playwright `toHaveScreenshot` in a pinned container, per browser, `threshold` 0.2 and a small `maxDiffPixels`, or Chromatic at 0.063 | whether a change is an improvement; baseline acceptance is a judgement |
| Design-system drift | Yes for literal drift | token lint plus component census (count distinct button and heading styles) | conceptual drift (two components doing one job) |
| Modern CSS use | Yes for support | check every used feature against `web-features` Baseline; newly available features only behind `@supports` or with fallback | whether the feature was the right tool |
| Native platform fit | Mostly no | iOS: Xcode Accessibility Inspector audit; Android: Accessibility Scanner or Espresso accessibility checks (not archived here) | idiom (HIG, Material) is judgement |
| Aesthetic quality, delight | No | none | entirely judgement (Q3, Q5) |

## Contradictions

1. **Automated accessibility coverage.** Deque (vendor of axe-core): 57.38% of issues found by automation, and "zero false positives". GDS (independent, 2017): 29% of 143 barrier types missed by every tool; aXe found about 29% (comment thread, pre 3.0). Not resolved by averaging. The denominators differ: Deque counts *issue frequency* on real sites (contrast alone is 30% of all issues and 83% automatable), GDS counts *barrier types*. Both agree keyboard and focus are near 100% manual (F-08). Consequence: "axe passes" proves only the frequent, cheap half.
2. **Liquid Glass.** Apple's newsroom says the material brings "greater focus to content"; NN/g says translucent controls over busy content are "less legible". Apple's own HIG Dark Mode page tells developers to test under Reduce Transparency, which concedes the risk. No user study on either side was found.
3. **Anchor positioning support.** A search-result snippet (refontelearning.com, not archived, lead only) said Firefox 147 in January 2026 made anchor positioning Baseline. The `web-features` data says Baseline newly available on 2026-12-08 with Firefox 162, Chrome 157, Safari 27. The data is primary; the snippet probably reflects partial support of the first spec subset. Trust the data.
4. **Springs versus durations.** Third-party skill pages (skills.sh, excluded) say M3 Expressive "replaces" easing with springs. The Material Components Android doc keeps both systems side by side. No replacement; coexistence.

## Gaps

- No independent evidence that spring motion beats duration-based easing for users. Material and Apple both prefer it; no study was found.
- No archived source for offline and partial-failure state design; F-20 covers empty states only.
- No measured false-negative rate for Playwright or Chromatic visual diffs.
- Native executed checks (XCUITest, Xcode Accessibility Inspector audits, Android Accessibility Test Framework) were named but not archived.
- Radix's maintenance trajectory and Base UI as a successor were not checked.
- M3 Expressive's research numbers have no published method.

## Quantities

| Quantity | Value | Unit | Source | Date |
|---|---|---|---|---|
| LCP good | at most 2.5 | s, p75 | src-uiux-q4-cwv | fetched 2026-12-11 |
| INP good | at most 200 | ms, p75 | src-uiux-q4-cwv | 2026-12-11 |
| CLS good | at most 0.1 | unitless, p75 | src-uiux-q4-cwv | 2026-12-11 |
| Text contrast AA | 4.5:1 (large 3:1) | ratio | src-wcag22 | 2023 Rec |
| Non-text contrast AA | 3:1 | ratio | src-wcag22 | 2023 |
| Target size AA | 24 by 24 | CSS px | src-wcag22 | 2023 |
| Reflow | 320 | CSS px width | src-wcag22 | 2023 |
| Apple custom small text | 7:1 | ratio | src-uiux-q4-apple-hig-dark-mode | 2026-12-11 |
| Automated a11y coverage, issue-weighted | 57.38 | % of issues | src-uiux-q4-deque-coverage | vendor study, undated page |
| Barriers missed by all 10 tools | 29 | % of 143 | src-uiux-q4-gds-tools | 2017-02-24 |
| Criteria with any automated issue | 16 of 50 | WCAG 2.1 AA SC | src-uiux-q4-deque-coverage | |
| Home pages failing WCAG (auto) | 95.9 | % | src-uiux-q4-webaim-million | Feb 2026 |
| Errors per home page | 56.1 | count | src-uiux-q4-webaim-million | Feb 2026 |
| M3 spatial springs | 0.9 / 1400, 700, 300 | damping / stiffness | src-uiux-q4-mdc-motion | 2026-12-11 |
| M3 effects springs | 1.0 / 3800, 1600, 800 | damping / stiffness | src-uiux-q4-mdc-motion | 2026-12-11 |
| Loading indicator bands | under 1 none; 1 to 10 skeleton or spinner; over 10 progress bar | s | src-uiux-q4-nng-skeleton | |
| Android width classes | 600, 840, 1200, 1600 | dp | src-uiux-q4-android-wsc | 2026-12-11 |
| Playwright pixel threshold default | 0.2 | pixelmatch colour distance (0 to 1) | src-uiux-q4-playwright-snapshots | 2026-12-11 |
| Chromatic diffThreshold default | 0.063 | YIQ distance (0 to 1) | src-uiux-q4-chromatic-threshold | 2026-12-11 |
| Container size queries widely available | 2025-08-14 | date | src-uiux-q4-web-features | data 3.50.0 |
| `:has()` widely available | 2026-06-19 | date | src-uiux-q4-web-features | |
| Anchor positioning newly available | 2026-12-08 (Chrome 157, Firefox 162, Safari 27) | date | src-uiux-q4-web-features | |
| Scroll-driven animations newly available | 2026-10-27 | date | src-uiux-q4-web-features | |
| `field-sizing` newly available | 2026-06-16 | date | src-uiux-q4-web-features | |
| View transitions (same document) newly available | 2025-10-14 | date | src-uiux-q4-web-features | |
| Popover newly available | 2025-01-27 | date | src-uiux-q4-web-features | |
| DTCG stable | 2025-10-28 | date | src-uiux-q4-dtcg-announce | |

## Decisions

**Executed checks PFCT should require** (each runs in a browser the run controls, on every route and every declared state, in light and dark):

| # | Check | Threshold | Reverses if |
|---|---|---|---|
| D1 | axe-core via Playwright | 0 serious or critical; `incomplete` listed for review | a tool with published independent recall clearly above axe appears |
| D2 | Contrast in both colour schemes | 4.5:1 text, 3:1 large and non-text | WCAG 3 replaces ratios with APCA as a normative method |
| D3 | Keyboard walk | every interactive focusable, no trap, focus indicator present and differing on screenshot | none foreseen; this is the cheapest part of the 100%-manual category |
| D4 | Target size | at least 24 by 24 CSS px or the spacing exception | platform scope changes to touch-first (raise to 44 pt or 48 dp) |
| D5 | Reflow | no horizontal overflow at 320 px; layout snapshots at 600, 840, 1200 | product declared desktop-only by the owner |
| D6 | Reduced motion | no non-essential transform or position animation under `reduce` | none |
| D7 | Lab Core Web Vitals | LCP at most 2.5 s, CLS at most 0.1, scripted INP at most 200 ms, mobile emulation | field data exists; then field p75 replaces lab |
| D8 | Token lint | 0 new hard-coded colour, spacing, radius, font or motion values outside token files | product has no design system scope (single static page) |
| D9 | Token build | DTCG 2025.10 file builds; all aliases and resolver permutations resolve | DTCG publishes a breaking 2026 version |
| D10 | State matrix | every data-bound view renders empty, loading, error, partial and offline fixtures, each passing D1 | none |
| D11 | Visual regression | pinned container, per browser, Playwright threshold 0.2 with small `maxDiffPixels`; every accepted change named in the run log | flake rate above about 2% of runs, then move to a hosted renderer |
| D12 | Baseline check | features not Baseline widely available need `@supports` or fallback | target audience pinned to evergreen Chromium only |

**Implementation practice PFCT should require** (judged by reviewers, not gated):

- Three-tier tokens (primitive, semantic, component) in DTCG format; themes as resolver modifiers; dark theme designed with its own elevation steps, not an inversion (F-02, F-03).
- Native elements first; headless library (React Aria first for its published AT matrix, then Radix or Ark) for composite widgets; no hand-rolled ARIA widgets without an APG pattern test (F-05, F-06).
- Springs for spatial motion, critically damped for colour and opacity, all motion from tokens, cancellable, and a designed reduced variant (F-14, F-15).
- Skeletons only for full-region loads over about 1 s, matching final layout; optimistic writes only where reversible, with a visible failure (F-11, F-12).
- Container queries for components, size classes for page layout (F-18).
- Translucent surfaces only with a solid fallback under reduced transparency and contrast checked against the worst background (F-16).

## Rejected options

- **Treating an axe pass as accessibility done.** Rejected by F-07 and F-08: the categories axe misses are the ones that lock keyboard users out.
- **Pixel-zero visual regression (threshold 0).** Rejected: both Playwright and Chromatic document anti-aliasing noise; a zero threshold trains reviewers to accept diffs blindly.
- **Chromatic as a required dependency.** Rejected for PFCT's default: hosted, paid, and its docs are written by the seller. Playwright local baselines suffice; Chromatic remains an option.
- **Prescribing exact animation durations.** Rejected: both major platforms moved to springs or adaptive motion; durations remain only as tokens.
- **Gating on M3 Expressive or Liquid Glass styling.** Rejected: one is evidenced only by its owner, the other is contested.
- **Lighthouse performance score as the gate.** Rejected in favour of the three metric thresholds, which are the stable, documented targets.

## Negative results

- No official m3.material.io page could be fetched without JavaScript; no static copy of M3 Expressive motion guidance exists outside the component repositories.
- No independent replication of Deque's 57% figure was found (query 2); the only independent study found (GDS) is from 2017.
- No controlled study comparing spring motion with duration easing on task outcomes was found (queries 4 and 8).
- No source publishing false-negative rates for visual diff tools was found.
- Query 9 found tooling for drift (stylelint, Atlassian, Salesforce, Flutter) but no study of how much drift they prevent.

## Depth review

Scores before repair, then after.

| Axis | Before | After | Sentence |
|---|---|---|---|
| Specificity | 3 | 3 | Every decision carries a number with a unit and a source: 2.5 s, 200 ms, 0.1, 4.5:1, 24 px, 0.2, 0.063, spring constants, Baseline dates. |
| Independence | 2 | 2 | GDS, WebAIM and NN/g sell nothing into these tool lists, and NN/g disagrees with Apple; motion evidence is still platform-owner only. |
| Corroboration | 2 | 2 | Accessibility, contrast, dark mode and visual regression claims have two kinds; CWV thresholds, skeleton bands and spring values rest on one primary each, which is acceptable for definitions but not for effects. |
| Contradiction | 3 | 3 | Four recorded: automated coverage, Liquid Glass, anchor positioning dates, springs versus durations. |
| Completeness | 1 | 2 | First pass had no source for state coverage or drift detection, both named in the question; repaired by archiving NN/g empty states and Mozilla's token lint. Offline state and native test tools remain unarchived. |
| Actionability | 3 | 3 | Twelve executed checks with thresholds and reversal conditions, plus a fact-or-judgement table naming what each check cannot see. |

1. **Weakest claim.** F-UIUX-Q4-11 (skeleton time bands): one practitioner article citing one 2018 study; the bands are heuristics. D10 and the perceived-performance row lean on it only for the "no flash under 1 s" rule.
2. **What would change the conclusion.** An independent, recent replication of automated coverage above about 60% of barrier types would let PFCT trust axe for more; a user study showing translucent controls do not reduce task performance would remove the Liquid Glass caveat; WCAG 3 adopting APCA would change D2.
3. **Not checked.** Native test tooling (XCUITest, Espresso, Accessibility Scanner), Interop 2026 focus areas, Radix maintenance and Base UI, WCAG 3 draft status, offline state guidance. Reason: time and the sub-question's web emphasis; each is listed in Gaps.
4. **Fixed after asking.** Completeness was 1 (state coverage and drift unsourced); added src-uiux-q4-nng-empty-states and src-uiux-q4-mozilla-use-tokens and the state and drift rows. Removed an unverified claim about Material Web maintenance status from an extract stop line. Replaced a secondary anchor-positioning date with the `web-features` primary data and recorded the disagreement.
