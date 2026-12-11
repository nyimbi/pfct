# Synthesis: Data visualisation for PFCT

Research dates: 2026-12-11 to 2026-12-12. Audit trail: `README.md` and `q1-perception.md` to `q5-surfaces.md` in this folder. Claims: `F-VIZ-Q1-01 [[src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)]` to `F-VIZ-Q5-02 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/)]` in `docs/research/findings.yaml`.

## Executive synthesis

Chart choice in PFCT products is decided by measured judgment accuracy, not catalogue habit. Position and length encodings are read most accurately; angle and area — the pie chart's and bubble chart's channels — are read worse, in both the original Cleveland and McGill experiments and their crowdsourced replication (supported for T1-T5 in both studies; angle/area worse in the replication's added T6/T7 conditions, F-VIZ-Q1-01 [[src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)]/04). Honesty is a proportionality invariant: bar length must be proportional to value, which forces a zero baseline (derived mathematically; reader-harm magnitudes unmeasured in this corpus, F-VIZ-Q2-04 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/), [src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)]). Accessibility is decidable by inspection: screen readers treat `role=img` as a black box, so a chart without a comprehensive text alternative simply does not exist for those users (supported, F-VIZ-Q3-01 [[src-uiviz-q3-mdn-img-role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles/img_role)]), and its graphical elements need 3:1 contrast (supported, F-VIZ-Q3-02 [[src-uiviz-q3-ibm-color](https://www.ibm.com/design/language/color/), [src-wcag22](https://www.w3.org/TR/WCAG22/)]). Build data displays through declarative grammars or libraries with accessibility layers, and index every rule by surface mode: operational surfaces encode state preattentively for deviation-spotting, analytical surfaces optimize exact comparison (supported as guidance, F-VIZ-Q5-01 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/)]). The open wound is evidentiary: the two foundational primaries and the best-known misleading-charts paper were not fetchable, so two refusal rules rest on invariant-plus-guidance rather than measurement.

## Problem framing

Question: what must PFCT's design brief say about charts so a run produces visualisations that are accurate, readable, honest, accessible, and suited to the surface — instead of default line-and-bar clichés? Chosen framing: perception evidence first (which encodings win), honesty/accessibility second (which to refuse), catalogue last (job-to-encoding map). Rejected: catalogue-first, because a list of chart types cannot distinguish a right chart from a pretty one. Hidden assumptions recorded in the README: PFCT products show data; most charts are generated without a designer, so defaults decide; accuracy and beauty are not in conflict when the evidence supports the encoding. Decision served: `prompts/design.md` data-display guidance and its executed checks. Users/jobs: Operate and Read surface jobs from the ui-ux topic (surface modes), where chart reading is a core job step.

## Historical context and evolution

| Date | Development | Why it mattered |
|---|---|---|
| 1984 | Cleveland and McGill rank elementary graphical-perception tasks (position > length > angle > area > colour) | Gave chart choice an empirical ordering instead of taste |
| 1986 | Mackinlay's APT formalizes expressiveness and effectiveness criteria for encodings | Made channel assignment computable in grammars |
| 2001-2007 | Tufte's data-ink and lie-factor formalizations circulate as practice doctrine | Proportionality becomes a checkable invariant (lie factor = 1) |
| 2010 | Heer and Bostock replicate the T1-T5 ordering crowdsourced at 380px (70 trials total) and add angle/area conditions (T6/T7) | Ordering survives cheap, uncontrolled displays; perception checks become scalable; angle/area evidence is replication-only |
| 2015 | Pandey et al. catalogue deception barriers (truncation, dual axes) | Named the refusal list — but see the negative result below |
| 2026 | This topic: replication + grammars + a11y modules fetched and archived; primaries for 1984/1986/2015 not fetchable | Guidance stands on replication and invariant; gaps recorded, not filled with summaries |

Dead end not re-proposed: pie-as-default part-to-whole (`F-VIZ-Q1-04 [[src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)]`). Forcing function: libraries now ship accessibility layers, making the text-alternative rule executable rather than aspirational.

## Theoretical underpinnings

1. **Encoding accuracy ordering** (supported, replicated): judgment error increases as encodings descend position-common-scale > length > angle > area (T1-T5 preserved across original and replication; angle/area from the replication's added conditions; colour/saturation placement from the classic ordering is imported background, not fetched here). Measured in the replication as log2(|judged percent − true percent| + 1%) per elementary task (absolute percentage-point error on a log scale, per the paper's md text). No worked numeric instance is claimed from this corpus beyond the ordering itself.
2. **Proportionality invariant** (mathematical): for length encodings, require L_i/L_j = v_i/v_j, equivalently baseline b = 0. With b > 0, perceived ratio (v_i-b)/(v_j-b) ≠ v_i/v_j. Worked instance: 90 vs 100 from b=80 renders 10 vs 20 — perceived 2:1 for a true 10:9 — a ratio distortion of 1.8 (graphic ratio 2.0 / data ratio 1.111; lie factor 1.8 >= 1, with equality only at a zero baseline). Line charts encode by position, so the invariant does not bind them; their baseline is a labelled framing choice.
3. **Contrast ratio** (standardized): CR = (L1+0.05)/(L2+0.05) over relative luminance; thresholds 3:1 non-text, 4.5:1 normal text (WCAG 1.4.11/1.4.3 in the reconverted [src-wcag22](https://www.w3.org/TR/WCAG22/) markdown, including the (L1+0.05)/(L2+0.05) definition; restated in [src-uiviz-q3-ibm-color](https://www.ibm.com/design/language/color/)).
4. **Black-box semantics** (logical): descendants of `role=img` are presentational to assistive technology; information absent from the alternative does not exist for those users. Completeness is decidable by inspection — no statistics needed.

## SOTA synthesis

| Practice | Frontier | Common (generated default) | Delta |
|---|---|---|---|
| Quantitative comparison | Position on common scale, zero-baseline bars, labelled values | Pie/donut or truncated decorative bars | Accuracy ordering (F-VIZ-Q1-01 [[src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)] vs catalogue habit) |
| Operational display | Preattentive state encoding + position confirmation (F-VIZ-Q5-01 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/)]/02) | Airy cards, area/3-D widgets | Time-to-deviation-detection (qualitative in corpus) |
| Accessibility | Visible takeaway text + data-table equivalent + keyboard/ARIA module (F-VIZ-Q3-03 [[src-uiviz-q3-highcharts-a11y](https://www.highcharts.com/docs/accessibility/accessibility-module)]) | Title-only alt on a chart image | Existence of the data for SR users (decidable) |
| Authoring | Declarative grammar, channels assigned by accuracy rank (F-VIZ-Q4-01 [[src-uiviz-q4-vega-lite-encoding](https://vega.github.io/vega-lite/docs/encoding.html)]) | Hand-rolled canvas, no semantics | Static inspectability of spec/DOM |

Patterns: every frontier practice is the Q1 ordering applied under a surface-mode constraint; every common failure is an encoding chosen for familiarity (pie, 3-D, truncated bars) instead of rank.

## Contested and open questions

- **Truncation/dual-axis harm magnitude** (contested by absence): the proportionality invariant condemns truncated bars mathematically, but no fetched primary measures reader error. Settling evidence: a fetchable Pandey-class study or a reader-error experiment; until then the brief refuses by construction rule, labelled as such (F-VIZ-Q2-04 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/), [src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)], unresolved).
- **Line-chart baselines**: truncation defensible for position encodings with labelled axes; contested in practice guidance. Settling evidence: same reader-error measurements, split by encoding.
- **Exploratory screen-reader chart navigation** (sonification, navigable tables): not fetched; Highcharts-class modules gesture at keyboard navigation. Settling evidence: SR user studies or module audits.
- Negative knowledge: Cleveland-McGill (1984), Mackinlay (1986), Pandey (2015) primaries unfetchable 2026-12-12 after named attempts; Observable Plot docs blocked (429/checkpoint); search engines unusable (DDG anomaly, Bing noise, Firecrawl cloud sign-in wall).

## Implications for design

Derived rules for `prompts/design.md` (each names its claim): quantitative comparison uses position/length channels (F-VIZ-Q1-01 [[src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)]); pie restricted to labelled gestalt part-to-whole (F-VIZ-Q1-04 [[src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)]); bars zero-based, lines labelled-baseline (F-VIZ-Q2-01 [[src-uiviz-q2-data-to-viz-barplot](https://www.data-to-viz.com/graph/barplot.html)], invariant); no 3-D data reading (F-VIZ-Q2-03 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/)]); every chart carries a visible takeaway plus data equivalent, colour never sole encoding, chart contrast ≥ 3:1 (F-VIZ-Q3-01 [[src-uiviz-q3-mdn-img-role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles/img_role)]/02/03); build via grammar/library with a11y layer and verify by inspection of spec/DOM (F-VIZ-Q4-01 [[src-uiviz-q4-vega-lite-encoding](https://vega.github.io/vega-lite/docs/encoding.html)]/02); index by surface mode — Operate: preattentive state + position confirmation; Read/analytical: exact comparison, tables welcome (author composition from Q1 encoding evidence, not a dashboard-study finding; F-VIZ-Q5-01 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/)]/02). Anti-patterns: decorative chart widgets on operational surfaces, hue-only legends, title-only alt text, canvas without semantics. No new capability taxonomy keys are created by this topic; the rules attach to the ui-ux topic's existing design/verify capabilities.

## Gaps and next research

- Fetch the three missing primaries when a reachable host appears (Cleveland and McGill 1984; Mackinlay 1986; Pandey 2015); re-review F-VIZ-Q1-03 [[src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf), [src-uiviz-q2-data-to-viz-barplot](https://www.data-to-viz.com/graph/barplot.html)] and F-VIZ-Q2-04 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/), [src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)] on arrival.
- Reader-error measurement for truncation/dual-axis by encoding type (would convert F-VIZ-Q2-04 [[src-uiviz-q5-nng-dashboards](https://www.nngroup.com/articles/dashboards-preattentive/), [src-uiviz-q1-heer-bostock-2010](https://vis.stanford.edu/files/2010-MTurk-CHI.pdf)] from unresolved to measured).
- Responsive chart behaviour and SR exploratory navigation primaries.
- Re-review trigger: WCAG revision touching 1.4.1/1.4.11, or a replication inverting the top of the encoding ranking. Re-review condition for this document: any of those events, or 12 months from 2026-12-12, whichever first.
