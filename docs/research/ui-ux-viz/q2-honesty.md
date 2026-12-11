# Q2: Misleading visualisations — refusal list and honesty rules

## Question and framing

What makes a visualisation misleading or unusable (truncated axes, dual axes, pie charts, colour alone, 3-D, chart junk, missing baselines), what are the governing critiques, and where is the evidence contested? Framing 3 (honesty and accessibility) from the topic README.

## Search lanes

- Direct fetch (2026-12-12): Data to Viz barplot page (includes a Common mistakes section); NN/g dashboards article (area/3-D sections).
- Attempted and failed: Pandey et al. "How to Lie by Visualization" at cs.cmu.edu (404), cs.purdue.edu/pandey2015-lie.pdf (404 page), ajdavist.github.io/files/pandey2015lie.pdf (404); Nature Methods pie-charts DOI guesses nmeth435 (404) and nmeth.3902 (wrong paper — a proteomics article, discarded on inspection, files deleted).
- Search engines unusable for recovery: Bing via curl and via firecrawl-local scrape returned dictionary/file-extension noise for these queries; DuckDuckGo anomaly-blocked.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-VIZ-Q2-01 | Ordered bars expose ranking and value together; bar length from a zero baseline is the honest encoding for magnitude | src-uiviz-q2-data-to-viz-barplot |
| F-VIZ-Q2-02 | Confounding bar chart with histogram, and bars for several-values-per-group distributions, are named common mistakes | src-uiviz-q2-data-to-viz-barplot |
| F-VIZ-Q2-03 | Circular/area graphs and most 3-D treatment are difficult to interpret quickly or accurately in operational display | src-uiviz-q5-nng-dashboards |
| F-VIZ-Q2-04 | Dual-axis and truncated-axis refusal rules lack a fetched primary in this corpus (Pandey unfetchable); guidance refuses by default pending evidence | src-uiviz-q5-nng-dashboards, src-uiviz-q1-heer-bostock-2010 |

## Theory

A bar chart's honesty is a proportionality invariant: bar length L_i must satisfy L_i / L_j = v_i / v_j for values v, which holds only when the axis starts at zero (baseline b = 0); with b > 0 the perceived ratio (v_i - b)/(v_j - b) diverges from v_i/v_j, and the distortion grows as values approach b. Formally the lie factor LF = (size of effect in graphic)/(size of effect in data) must equal 1; truncated axes make LF > 1 by construction. Worked instance: values 90 and 100 drawn from baseline 80 render lengths 10 and 20 — a perceived 2:1 ratio for a true 10:9 ratio, ratio distortion 1.8 (graphic ratio 2.0 divided by data ratio 10:9 = 1.111). The corpus fetched no primary measuring reader susceptibility to this (Pandey negative result above), so the brief states the invariant as a construction rule, not as a measured harm.

## Contradictions

Truncation is sometimes defended for line charts (where position, not length, encodes value) — that defence is encoding-dependent and does not extend to bars. This note records the distinction rather than a blanket axis rule: the invariant binds length encodings; line-chart baseline choice is a framing decision that must be labelled.

## Gaps

No fetched primary quantifies truncation/dual-axis deception rates. Tufte's data-ink ratio enters only as the LF formalization above, not from a fetched Tufte text.

## Quantities

Worked instance computed in Theory (90 vs 100 from baseline 80: perceived 2:1, true 10:9). No corpus measurement of reader error under truncation.

## Decisions

- Brief rule: bars start at zero, always; line-chart baselines are chosen deliberately and the axis is labelled. Evidence: F-VIZ-Q2-01, theory invariant.
- Brief refusal list: 3-D bars/pies for data reading, dual axes for causal implication, pie-as-default for precision. Evidence: F-VIZ-Q2-03, F-VIZ-Q1-04; dual-axis entry marked evidence-pending per F-VIZ-Q2-04.

## Rejected options

- Citing Pandey et al. from secondary summaries: rejected — the primary was not fetchable after three hosts, and an unarchived citation becomes a rumour with a quote (RESEARCH.md section 4).
- A blanket "never truncate any axis" rule: rejected as encoding-blind; the invariant is stated per encoding instead.

## Negative results

Pandey et al. 2015: unfetchable at cs.cmu.edu, cs.purdue.edu, ajdavist.github.io (all 404, 2026-12-12). Nature pie-chart DOIs: nmeth435 404; nmeth.3902 resolved to an unrelated proteomics paper (discarded). Bing and DuckDuckGo search lanes unusable for recovery (noise/anomaly). All recorded to prevent re-spend.

## Depth review

Specificity 3 (invariant + worked numbers); Independence 1 (catalogue + NN/g guidance, no peer-reviewed deception study fetched — scored 1 deliberately); Corroboration 2 (Heer ordering supports the angle/area refusal); Contradiction 2 (line-vs-bar baseline distinction named); Completeness 1 (truncation harm unmeasured in corpus); Actionability 3 (construction rules, not exhortations). Weakest claim: F-VIZ-Q2-04, a refusal resting on absence of evidence. What would change it: a fetchable Pandey-class primary or a reader-error measurement. Fixed during this pass: the wrong-paper Nature fetch was deleted from the archive rather than silently kept.
