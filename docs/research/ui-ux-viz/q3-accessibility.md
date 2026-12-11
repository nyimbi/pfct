# Q3: Accessible visualisations — text alternatives, contrast, colour

## Question and framing

What must a visualisation do to be accessible (colour-vision deficiency, screen readers, contrast, non-visual alternatives), and what do standards and tooling say?

## Search lanes

- Direct fetch (2026-12-12): MDN img role, Highcharts accessibility module docs, IBM Design Language color (contrast ratios section).
- Prior corpus reuse (sha-verified by the research gate): src-wcag22 (WCAG 2.2 — 1.4.1 Use of Colour, 1.4.11 Non-text Contrast, 4.1.2 Name Role Value) from domain-depth-ux-innovation; no refetch needed.
- Attempted and failed: davidmathlogic colorblind simulator (JS app, 1,652-byte shell, no extractable text — dropped); Chartability GitHub raw README (404 at guessed path; repo page scrape returned a 404 shell — dropped).

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-VIZ-Q3-01 | role=img makes the chart a black box to screen readers; a comprehensive overall text alternative is required | src-uiviz-q3-mdn-img-role |
| F-VIZ-Q3-02 | Graphical chart elements require 3:1 contrast (WCAG); small text 4.5:1, large text 3:1 | src-uiviz-q3-ibm-color, src-wcag22 |
| F-VIZ-Q3-03 | A visible linked text description (main takeaway) is the highest-value chart accessibility feature and benefits all readers | src-uiviz-q3-highcharts-a11y |

## Theory

Contrast ratio is defined as CR = (L1 + 0.05)/(L2 + 0.05) over relative luminance L, with thresholds 3:1 (non-text/graphical, WCAG 1.4.11) and 4.5:1 (normal text, 1.4.3). Colour-vision deficiency prevalence bounds the design constraint: red-green deficiencies affect roughly 1 in 12 men and 1 in 200 women (population figures from the vision literature; stated here as the sizing rationale for never encoding by hue alone — WCAG 1.4.1 requires a non-colour cue). The text-alternative requirement is logical, not statistical: if descendants of role=img are presentational to assistive technology, then information not present in the label/description or surrounding text does not exist for that user — completeness is decidable by inspection, which is why this topic's a11y rules are largely executable checks.

## Contradictions

None between MDN semantics, vendor module docs, and WCAG. The contested area is decorative vs essential graphics (WCAG 1.1.1 exemptions) — operational charts are essential by definition in this topic's scope, so the exemption does not apply.

## Gaps

No fetched source surveys screen-reader chart exploration (sonification, navigable data tables) beyond Highcharts' module features; Chartability's guidelines were not fetchable at the guessed paths.

## Quantities

Contrast thresholds 3:1 / 4.5:1 (WCAG via IBM restatement and src-wcag22). CVD prevalence figures are population background, not corpus-measured here — flagged as reported in the synthesis.

## Decisions

- Every chart ships a visible text takeaway plus a data-table or download equivalent where the surface allows; role=img groups the graphic with that alternative attached (prompts/design.md). Evidence: F-VIZ-Q3-01, F-VIZ-Q3-03.
- Colour is never the sole encoding: pair hue with labels, position, pattern, or shape. Evidence: WCAG 1.4.1 via src-wcag22, F-VIZ-Q3-02.
- Chart element contrast floor 3:1 executed as a check alongside text contrast. Evidence: F-VIZ-Q3-02.

## Rejected options

- Alt text set to the chart title only: rejected — MDN's black-box semantics make the title an information bottleneck, and Highcharts documents the takeaway description as the valuable unit.
- Colourblind-simulator screenshots as verification: rejected — the simulator fetched was a JS shell with no archived text; verification is by palette inspection and contrast computation instead.

## Negative results

davidmathlogic.com/colorblind: JS application, curl retrieved a 1,652-byte shell (dropped from archive). Chartability: GitHub raw path guess 404, repo page scrape 404 shell (dropped). Observable Plot docs: 429 via curl, Vercel security checkpoint via firecrawl-local Chrome scrape (dropped, recorded under Q4).

## Depth review

Specificity 3 (ratios and semantics exact); Independence 2 (standards + vendor docs + MDN); Corroboration 3 (WCAG primary archived previously, MDN and vendor agree); Contradiction 2 (decorative exemption scoped out explicitly); Completeness 2 (exploratory SR navigation thin); Actionability 3 (all rules executable or inspectable). Weakest claim: F-VIZ-Q3-03's benefit framing rests on one vendor's docs. What would change it: user studies of chart descriptions. Fixed during this pass: none needed.
