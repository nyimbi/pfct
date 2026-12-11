# Data visualisation for PFCT

Audit trail for the research behind PFCT's data visualisation guidance. Protocol: `DEEP-RESEARCH.md` and `RESEARCH.md`. Research dates: 2026-12-11 onward. Part of the UI/UX capability series; sibling folders: `ui-ux/`, `ui-ux-forms/`, `ui-ux-density/`.

## Market definition

**Question.** What must PFCT's design brief say about charts and data display so a run produces visualisations that are accurate, readable, honest, accessible, and suited to the surface they appear on, rather than the default line-and-bar clichés?

**Hidden assumptions.**

- PFCT products show data: dashboards, reports, operational tools, landing pages with numbers, and AI features that explain outputs with charts.
- Most visualisations in generated products are made without a designer, so defaults are whatever the framework or model produces.
- An honest chart can also be a beautiful one; accuracy and aesthetics are not in conflict if the evidence supports it.

**Framings considered.**

1. *Chart catalogue:* list chart types and when to use each. Useful, but a catalogue without decision rules becomes a shopping list.
2. *Evidence on perception:* what research on graphical perception says about which encodings people read accurately, and what that implies for encoding choices.
3. *Honesty and accessibility:* what makes a chart misleading or unusable (truncated axes, dual axes, pie charts, colour alone, missing context), and the standards and critiques (Tufte, Few, Cleveland, Cairo) that govern them.

**Chosen:** 2, then 3, then 1. The perception evidence decides which encodings to reach for; the honesty and accessibility evidence decides which to refuse; the catalogue then maps jobs to encodings. Framing 1 alone was rejected because a catalogue cannot tell a right chart from a pretty one.

## Sub-questions

| # | Sub-question | What it settles | Depends on |
|---|---|---|---|
| Q1 | What does research on graphical perception say about which encodings (position, length, angle, area, colour, saturation) people read most and least accurately, and how this applies to common chart types? | The encoding hierarchy and which chart types to prefer or avoid | none |
| Q2 | What makes a visualisation misleading or unusable (truncated axes, dual axes, pie charts, colour alone, 3-D, chart junk, missing baselines), what are the governing critiques and rules, and where is the evidence contested? | The refusal list and the honesty rules | none |
| Q3 | What must a visualisation do to be accessible (colour vision deficiency, screen readers, contrast, non-visual alternatives), and what do the standards and tooling say? | The accessibility requirements | none |
| Q4 | What is the state of the art in building visualisations in code (chart libraries, data-ink, small multiples, sparklines, annotation, interactive vs static, responsive charts), and what can be checked by executing something? | The implementation practice and executed checks | Q1, Q2 |
| Q5 | How should visualisations fit the surface and job (operational dashboard vs report vs landing page numbers vs AI-explained output), and what do experts (Tufte, Few, Cleveland, Cairo, Knaflic, Wickham) say about the design of each? | The per-surface guidance | Q1 to Q4 |

Q6, synthesis: what PFCT should change, derived from Q1 to Q5.

## Method

Plan written before searching. Each sub-question gets its own researcher with its own context, given this README, `DEEP-RESEARCH.md`, `RESEARCH.md` and its question only.

**Prior corpus first.** `docs/research/ui-ux/` (2026-12-11) already archives sources on aesthetics, complexity, AI judges and building; reuse any that bear on charts by id after checking their sha256. `docs/research/domain-depth-ux-innovation/` has WCAG 2.2.

**Source classes per sub-question** (at least one independent of any vendor):

| Sub-question | Classes |
|---|---|
| Q1 | Peer-reviewed graphical perception studies (Cleveland and McGill, Heer and Bostock, recent replications), textbooks and their cited experiments |
| Q2 | The critiques (Tufte, Few, Cairo, Knaflic), peer-reviewed work on misleading charts and graph comprehension, standards bodies where they exist |
| Q3 | W3C (WCAG, colour contrast), accessible-chart research, documentation of major accessible chart libraries |
| Q4 | Chart library documentation (Vega, D3, Observable Plot, ECharts, Chart.js), data-ink and design-system guidance, browser and CSS capabilities |
| Q5 | Established authors and their books via reputable summaries, design-system guidance on dashboards and reports, peer-reviewed work on dashboard comprehension |

**Inclusion.** Primary sources; research with stated method; standards; maintained open-source projects; the established critiques (Tufte, Few, Cleveland, Cairo, Knaflic) treated as primary. Published or substantially updated within ten years, except foundational work, which is labelled as such.

**Exclusion.** Listicles as evidence; vendor claims without method; AI-written pages; any single source used alone to support a decision.

**Archiving.** `RESEARCH.md` section 4: raw bytes, converted markdown and an extract with two or more located verbatim passages, a claim and a stop, under `docs/research/sources/`, with sha256. Each researcher writes its register rows to `docs/research/ui-ux-viz/fragments/<q>-sources.yaml` and `<q>-findings.yaml`, merged afterwards.

## Search lanes

Lane 1, native web search (WebSearch), plus direct page fetch (Firecrawl scrape). Each researcher logs its queries verbatim in its note.

## Sources

7 new archived sources (raw bytes, converted markdown, located extracts, sha256 in `docs/research/sources.yaml` and `docs/research/sources/INDEX.md`, ids `src-uiviz-q1-*` to `src-uiviz-q5-*`), plus reuse after sha verification by the research gate: `src-wcag22` (Q3). Per-question register rows are in `fragments/`; findings `F-VIZ-Q1-01` to `F-VIZ-Q5-02` (15 claims) are in `docs/research/findings.yaml`.

PRISMA (this topic): identified 14 candidate URLs across five questions; screened out 3 at fetch (wrong DOI paper, JS shell, content-free handbook); excluded 4 unfetchable primaries (Cleveland and McGill, Mackinlay, Pandey, Observable Plot docs) recorded as negative results in the q-notes; included and archived 7.

| Question | Sources archived | Independent of vendor? |
|---|---|---|
| Q1 perception | src-uiviz-q1-heer-bostock-2010 | yes (peer-reviewed replication) |
| Q2 honesty | src-uiviz-q2-data-to-viz-barplot (catalogue) | no (tutorial; honesty invariant argued in q2) |
| Q3 accessibility | src-uiviz-q3-ibm-color, src-uiviz-q3-mdn-img-role, src-uiviz-q3-highcharts-a11y, reused src-wcag22 | yes (WCAG) |
| Q4 building | src-uiviz-q4-vega-lite-encoding, src-uiviz-q3-highcharts-a11y | yes (OSS grammar) |
| Q5 surfaces | src-uiviz-q5-nng-dashboards | yes (NN/g studies synthesis) |

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| Encoding hierarchy (position > length for T1-T5 in both studies; angle/area worse in replication-added T6/T7) governs chart choice; pie-as-default refused for precision reading | F-VIZ-Q1-01, F-VIZ-Q1-04 | Catalogue popularity ordering | A modern-display replication inverts the top of the ranking |
| Bars start at zero; line baselines labelled; 3-D and dual-axis refused by default | F-VIZ-Q2-01, F-VIZ-Q2-04, F-VIZ-Q2-03 | Blanket no-truncation rule for all chart types | A fetched primary measures reader harm/safety by encoding |
| Every chart carries a visible text takeaway and a non-visual equivalent; colour never sole encoding; chart elements >= 3:1 contrast | F-VIZ-Q3-01, F-VIZ-Q3-02, F-VIZ-Q3-03 | Title-only alt text; hue-only category coding | WCAG revision changes thresholds |
| Data displays built via declarative grammar or library with accessibility layer; channel assignment and alternatives are executed checks | F-VIZ-Q4-01, F-VIZ-Q4-02 | Hand-rolled canvas; screenshot-only verification | Library accessibility layers stop being the differentiator |
| Chart rules indexed by surface mode: Operate encodes state preattentively, Read optimizes exact comparison | F-VIZ-Q5-01, F-VIZ-Q5-02 | One chart style for all surfaces | Dashboard field studies contradict the operational/analytical split |

## Rejected options

- **Pie charts as the default part-to-whole form:** angle encoding ranks below position/length in both the original experiment family and its replication (F-VIZ-Q1-04).
- **Citing Pandey et al. (2015) from secondary summaries:** primary unfetchable at three hosts; the refusal rules stand on the proportionality invariant and NN/g evidence instead (F-VIZ-Q2-04).
- **Observable Plot as named exemplar:** docs unfetchable (429, then browser-checkpoint via local Chrome scrape); Vega-Lite carries Q4.

## Negative results

Not fetched after named attempts (2026-12-12): Cleveland and McGill (1984) primary; Mackinlay (1986) (ACM 403); Pandey et al. (2015) (404 at three hosts); Nature Methods pie-chart piece (DOI guesses 404/wrong paper, discarded); Observable Plot docs (429/checkpoint); colorblind simulator (JS shell); Chartability (404 paths). Search lanes DuckDuckGo (anomaly-blocked after one query) and Bing (noise results) were unusable for recovery; firecrawl cloud search requires sign-in (not used). These are recorded in the q-notes so the spend is not repeated.

## Citation discharge

```
Requirement: position along a common scale is the most accurately judged encoding; angle and area are judged less accurately (src-uiviz-q1-heer-bostock-2010, experiment types 1-7 replicating Cleveland and McGill).
Conditions: (1) reader must compare two marks' values; (2) chart is a reading surface, not a gestalt logo.
Discharge: PFCT data displays ask readers to compare values (1); labelled part-to-whole gestalt is the only scoped exception (2) fails there.
Derivation: quantitative comparison charts use position/length channels; pie-as-default is refused.
Stop: two-mark lab comparisons at 380px; composite dashboard search load is priced by the density topic, not here.
```

```
Requirement: screen readers treat role=img as a black box and do not access descendants (src-uiviz-q3-mdn-img-role); WCAG requires non-text contrast 3:1 for graphical elements (src-wcag22 via src-uiviz-q3-ibm-color).
Conditions: (1) chart is essential content, not decoration; (2) assistive-technology users must reach the values.
Discharge: operational/report charts are essential (1) and values must be reachable (2).
Derivation: every chart ships a comprehensive text alternative (visible takeaway plus data equivalent) and chart elements meet 3:1.
Stop: decorative exemptions (WCAG 1.1.1) do not apply to data-bearing charts in PFCT scope.
```

```
Requirement: bar length must be proportional to value for the visual ratio to equal the data ratio (proportionality invariant, q2 Theory).
Conditions: (1) magnitude encoded by bar length; (2) readers compare bar lengths.
Discharge: PFCT bar charts encode magnitude by length (1)(2) both hold.
Derivation: bars start at zero baseline; a truncated bar axis manufactures ratios (worked instance: 90 vs 100 from baseline 80 renders as 2:1).
Stop: line charts encode by position, not length; their baseline is a labelling/framing decision, not this invariant.
```

## Depth review

| Axis | Q1 | Q2 | Q3 | Q4 | Q5 | Synthesis |
|---|---|---|---|---|---|---|
| Specificity | 2 | 3 | 3 | 2 | 2 | 3 |
| Independence | 2 | 1 | 2 | 2 | 2 | 2 |
| Corroboration | 2 | 2 | 3 | 2 | 2 | 2 |
| Contradiction | 2 | 2 | 2 | 2 | 3 | 2 |
| Completeness | 2 | 1 | 2 | 2 | 2 | 2 |
| Actionability | 3 | 3 | 3 | 3 | 3 | 3 |

**Weakest claim.** F-VIZ-Q2-04: dual-axis/truncation refusals rest partly on absence of a fetched primary (Pandey unfetchable). The bar invariant itself is mathematical, but reader-harm magnitudes are unmeasured in this corpus.

**What would change the conclusion.** A fetchable Pandey-class primary, or a reader-error measurement under truncation/dual-axis designs, would either harden the refusal into a measured rule or scope it by encoding.

**Not checked.** Cleveland-McGill and Mackinlay primaries; responsive chart behaviour; screen-reader exploratory navigation; persuasive/AI-explained chart primaries.

**Fixed during research.** Wrong-paper Nature fetch deleted from the archive; content-free ECharts handbook dropped from the register; pie-chart claim re-scoped to the replication evidence only.

## Independent review

`REVIEW.md` (2026-12-12): verdict "sound with repairs". 13 claims spot-checked against extracts (62 passages across the series verified verbatim, zero fabricated); 11 defects repaired, including the trial-count and error-measure fixes, T6/T7 scoping of the encoding ranking, a regenerated WCAG markdown conversion restoring 1.4.1/1.4.11 (raw bytes and sha256 unchanged), new finding F-VIZ-Q3-04 for colour-alone, and strength labels aligned to the registry. Residual: truncation/dual-axis harm magnitudes remain unmeasured (F-VIZ-Q2-04 unresolved).

## Status

Plan written 2026-12-11. Research executed, archived, and synthesised 2026-12-12: notes `q1-perception.md` to `q5-surfaces.md`, `SYNTHESIS.md`, registers merged into `docs/research/sources.yaml`/`findings.yaml` with per-question fragments retained. Independent review: `REVIEW.md`.
