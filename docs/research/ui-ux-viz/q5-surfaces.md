# Q5: Visualisations per surface and job — operational vs analytical vs persuasive vs AI-explained

## Question and framing

How should visualisations fit the surface and job (operational dashboard vs report vs landing page numbers vs AI-explained output), and what do the established guides say about each? Depends on Q1-Q4.

## Search lanes

- Direct fetch (2026-12-12): NN/g dashboards article (operational vs analytical, preattentive processing, area/3-D sections).
- Attempted and failed: GOV.UK data-visualisation guidance URL guess (404, generic shell discarded); NN/g slug guesses dashboards/ and dashboards-making-space-data/ (404) before the sitemap revealed dashboards-preattentive.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-VIZ-Q5-01 | Operational and analytical dashboards differ in time sensitivity, update cadence, and consequence; chart choice follows the distinction | src-uiviz-q5-nng-dashboards |
| F-VIZ-Q5-02 | Category distinction should use colour, shape, and grouping channels so preattentive processing carries categorization instead of position-critical reading | src-uiviz-q5-nng-dashboards |

## Theory

Preattentive processing parallelizes channel pop-out: hue, orientation, size, and motion differences are detected in parallel across the visual field in O(1) glances (within display limits), while serial search over position-encoded items costs O(n) fixations. The operational-dashboard consequence: deviation-spotting (the Q5-01 job) should be encoded preattentively (colour/state/shape change) so the glance budget is spent on confirmation by position/length reading, not on search. This composes with ui-ux findings on surface modes (src-uiux synthesis: Operate surfaces prioritize speed and calm) and with the density topic's scan-pattern evidence. Boundary: preattentive channels saturate — beyond roughly a handful of distinct hues/shapes, pop-out collapses into serial search; the claim is ordinal, not a magic number.

## Contradictions

Analytical surfaces invert the priority: exact comparison over glanceability, favouring aligned position encodings and tables. The contradiction is resolved by surface mode (ui-ux Operate vs Read/analyse), which the brief already decides per surface — charts inherit the mode's ranking rather than carrying their own.

## Gaps

Persuasive landing-page numbers and AI-explained output have no fetched primary in this corpus; guidance for those surfaces rests on the ui-ux topic (Persuade mode, AI-native patterns) plus Q1-Q3 rules applied unchanged. No monitored dashboard-specific measurement (time-to-detect-deviation) was fetched.

## Quantities

None measured in this corpus for Q5; the operational/analytical distinction is qualitative with named exemplars (server availability, patient vitals, flight traffic vs daily sales).

## Decisions

- Brief rule by mode: Operate surfaces encode state preattentively and values by position/length with zero baselines; Read/analytical surfaces optimize exact comparison (tables acceptable, often superior); persuasive numbers are limited to one message per chart with the value labelled. Evidence: F-VIZ-Q5-01, F-VIZ-Q5-02, F-VIZ-Q1-01.
- AI-explained output charts inherit the same rules; an explanation chart is a data display with a takeaway description (F-VIZ-Q3-03), not a decoration.

## Rejected options

- One chart style for all surfaces (the airy marketing default): rejected — Q5-01's operational/analytical split shows cadence and consequence change the encoding answer.
- GOV.UK guidance as exemplar: rejected on availability (URL guess 404); NN/g carries the surface distinction with archived text.

## Negative results

GOV.UK data-visualisation guidance: guessed URL 404 (2026-12-12). NN/g dashboard slugs dashboards/ and dashboards-making-space-data/: 404 before sitemap discovery. No landing-page or AI-explanation chart primary fetched.

## Depth review

Specificity 2 (exemplars named, no timings); Independence 2 (NN/g synthesis of studies + Q1 perception corpus); Corroboration 2; Contradiction 3 (operational/analytical inversion stated); Completeness 2 (persuasive/AI surfaces thin, disclosed); Actionability 3 (mode-indexed rules). Weakest claim: F-VIZ-Q5-02's channel guidance rests on one article's synthesis. What would change it: a fetched primary on preattentive limits in dashboards. Fixed during this pass: none.
