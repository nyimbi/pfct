# Q4: Building visualisations in code — grammars, libraries, executed checks

## Question and framing

What is the state of the art in building visualisations in code (chart libraries, data-ink, small multiples, sparklines, annotation, interactive vs static, responsive charts), and what can be checked by executing something?

## Search lanes

- Direct fetch (2026-12-12): Vega-Lite encoding reference (90,516 bytes raw, trafilatura); Highcharts accessibility module (also Q3).
- Attempted and failed: Observable Plot docs — HTTP 429 via curl, Vercel browser-verification checkpoint via firecrawl-local scrape with local Chrome (2026-12-12); dropped, recorded as negative. ECharts handbook get-started fetched (2,416 chars of installation prose — no load-bearing claims, dropped from the register rather than padded).

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-VIZ-Q4-01 | Declarative grammars bind marks to channels over scales (position first), separating field/value/datum definitions | src-uiviz-q4-vega-lite-encoding |
| F-VIZ-Q4-02 | Accessibility is a library feature layer (description, keyboard navigation, ARIA semantics, data-table export), absent from a bare chart image | src-uiviz-q3-highcharts-a11y |

## Theory

A grammar-of-graphics specification is a function composition: data -> transform -> mark instantiation -> channel scales -> rendered marks, where each channel c applies a scale s_c mapping data values to visual values. The accuracy ordering from Q1 becomes a constraint on scale assignment: for quantitative fields, assign position channels before angle/area channels, i.e. the spec author minimizes expected judgment error by greedy channel ranking. Cost identity for interactivity: render cost is O(marks) per frame for static SVG/canvas, but axis/label layout and hit-testing make naive interactive charts O(marks) per pointer event unless scales are cached — the practical form of "checkable by executing something": channel assignments, title/description presence, and contrast are statically inspectable in the spec/DOM, while frame cost is measured, not asserted.

## Contradictions

Library-first vs hand-rolled SVG: the corpus supports declarative-library authoring for accessibility features (F-VIZ-Q4-02), while marketing surfaces sometimes need bespoke rendering. No contradiction for data reading surfaces; the brief scopes the rule there.

## Gaps

No fetched source measures responsive chart behaviour (resize/reflow of charts) or small-multiple effectiveness quantitatively; sparklines enter guidance as position-encoded miniatures under the Q1 hierarchy, not from a fetched primary.

## Quantities

None measured in this corpus for Q4; Vega-Lite channel inventory is enumerative (position, polar, geographic, color, opacity, size, angle, shape, text, tooltip, href, description).

## Decisions

- Design brief: data displays are built through a declarative grammar or a library with an accessibility layer; hand-rolled canvas without text alternative/export is refused for reading surfaces. Evidence: F-VIZ-Q4-01, F-VIZ-Q4-02.
- Executed checks for charts: text alternative present, axis titles present, contrast of chart elements >= 3:1, data-table/download equivalent where the library offers it.

## Rejected options

- Adopting Observable Plot as the named exemplar: rejected on evidence availability — its docs were unfetchable (429/checkpoint) on 2026-12-12, and an unarchived exemplar cannot be re-verified.
- Screenshot-only verification of charts: rejected; channel assignment and alternatives are DOM/spec-inspectable.

## Negative results

Observable Plot: 429 (curl) and Vercel checkpoint (firecrawl-local Chrome scrape) — dropped. ECharts get-started: fetched but content-free for claims (installation steps) — dropped from register. Search engines unusable for recovery (see Q2 negatives).

## Depth review

Specificity 2 (grammar mechanics exact, performance unmeasured); Independence 2 (one OSS grammar + one vendor module); Corroboration 2; Contradiction 2; Completeness 2 (responsive/interactive evidence thin); Actionability 3. Weakest claim: F-VIZ-Q4-02 generalizes from one vendor module. What would change it: a second library's accessibility docs fetched and compared. Fixed during this pass: ECharts dropped rather than padded into the register.
