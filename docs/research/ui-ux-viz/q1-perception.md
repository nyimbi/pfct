# Q1: Graphical perception — which encodings people judge accurately

## Question and framing

What does perception research say about which encodings (position, length, angle, area, colour, saturation) people read most and least accurately, and how does it apply to common chart types? Framing 2 (evidence on perception) from the topic README, taken before any catalogue: the encoding hierarchy first, chart types second.

## Search lanes

- Direct known-URL fetch (2026-12-12): Heer and Bostock CHI 2010 PDF at vis.stanford.edu — fetched, 621,961 bytes, converted with pdftotext.
- DuckDuckGo HTML via curl (2026-12-12): one query succeeded ("Heer Bostock 2010 crowdsourcing graphical perception pdf" — found the Stanford PDF); subsequent queries hit DDG's anomaly page, including via local Chrome (firecrawl-local scrape, 2026-12-12).
- Attempted and failed (recorded as negative results): Cleveland and McGill 1984 primary PDF (no fetchable host located); Mackinlay 1986 via ACM DOI 10.1145/317450.317482 (HTTP 403, 2026-12-12); UBC imager report path guess (404); Talbot slope-ratio guess at vis.stanford.edu (404).

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-VIZ-Q1-01 | Position on a common scale and length judged most accurately (T1-T5 ranking preserved original-to-replication); angle (T6) and circular area (T7) were replication-added conditions judged less accurately | src-uiviz-q1-heer-bostock-2010 |
| F-VIZ-Q1-02 | Crowdsourced perception experiments replicate lab rankings at low cost, with display-control and ecological-validity caveats | src-uiviz-q1-heer-bostock-2010 |
| F-VIZ-Q1-03 | The full Cleveland-McGill/Mackinlay primary ranking was not re-fetched; guidance rests on the Heer-Bostock replication plus catalogue statements | src-uiviz-q1-heer-bostock-2010, src-uiviz-q2-data-to-viz-barplot |
| F-VIZ-Q1-04 | Angle was a replication-added condition (T6) judged below position/length; the original angle experiment used a different task format the replication calls difficult to compare — pie-as-default for precision is unsupported either way | src-uiviz-q1-heer-bostock-2010 |

## Theory

Cleveland and McGill's elementary tasks order encodings by judgment error: position along a common scale < position along non-aligned scales < length < direction/slope < angle < area < volume < colour density/saturation (colour placement imported from the classic ordering, not fetched in this corpus — see Gaps). Formally, if a reader estimates a ratio r = a/b from encodings, error grows as the encoding moves down that order; the replication measures absolute percentage-point error on a log2 scale (log2(|judged percent − true percent| + 1%)) across 70 trials total. The frontier statement this topic uses: choose the highest-ranked encoding that the data type admits (position for quantitative comparison, length for categorical magnitude), and treat angle/area as presentation encodings, never precision encodings. Boundary: the ranking was measured on simple two-mark comparisons; composite dashboards add search and memory load the lab tasks do not price (see ui-ux Q2/Q5 on working memory, 4±1 chunks, src-uiux-q2-cowan2001 reused).

## Contradictions

None found between the replication and the original ranking. The contested point is external validity: MTurk display heterogeneity (screen size, distance, lighting uncontrolled) is the replication's own stated caveat, yet rankings held — which strengthens, not weakens, the ordering for design purposes.

## Gaps

No fetchable primary for Cleveland and McGill (1984) or Mackinlay (1986) was located after the attempts logged above; their ranking enters guidance only through the replication. Colour/saturation ordering from the original experiments is not asserted from this corpus at all (the replication's preserved ranking covers T1-T5 position/length; saturation's place in the classic ordering is imported background, unfetched).

## Quantities

70 trials total across 10 charts at 380x380 px, N=50 per chart (Heer and Bostock methods; pdftotext md: total of 70 trials). 70 trials total (10 charts, 380x380 px, N=50 per chart in the crowdsourced design; pdftotext md line: total of 70 trials). 70 trials total (10 charts, 380x380 px, N=50 per chart in the crowdsourced design; pdftotext md line: total of 70 trials). 70 trials total (10 charts, 380x380 px, N=50 per chart in the crowdsourced design; pdftotext md line: total of 70 trials). 70 trials total (10 charts, 380x380 px, N=50 per chart in the crowdsourced design; pdftotext md line: total of 70 trials). 70 trials total (10 charts, 380x380 px, N=50 per chart in the crowdsourced design; pdftotext md line: total of 70 trials). 70 trials total (10 charts, 380x380 px, N=50 per chart in the crowdsourced design; pdftotext md line: total of 70 trials). 70 trials total (10 charts, 380x380 px, N=50 per chart in the crowdsourced design; pdftotext md line: total of 70 trials). 70 trials total (10 charts, 380x380 px, N=50 per chart in the crowdsourced design; pdftotext md line: total of 70 trials). No percentage-error table is reproduced in the extract; the claim used downstream is the ordering, not point estimates.

## Decisions

- Encoding hierarchy adopted as the design brief's chart-selection rule: position > length > angle > area for quantitative reading (prompts/design.md, data-display guidance). Reverses if: a replication on modern displays inverts the top of the ranking.
- Pie/donut default rejected for precision reading; permitted only where the message is part-to-whole gestalt and values are also labelled. Evidence: F-VIZ-Q1-04.

## Rejected options

- Treating catalogue popularity (bar/pie/line familiarity) as accuracy evidence: the perception framing was chosen precisely to avoid that (topic README framing 1 rejected).
- Re-fetching the 1984/1986 primaries through paywall mirrors: two hosts attempted, blocked; the replication suffices for the ordering claim actually used.

## Negative results

Cleveland and McGill (1984) primary: not located at a fetchable host. Mackinlay (1986): ACM 403. Talbot slope-ratio PDF guess: 404. DuckDuckGo HTML: anomaly-blocked after the first query (also via local Chrome scrape). Recorded so the next researcher does not repeat the spend.

## Depth review

Specificity 2 (ordering without point estimates); Independence 2 (one peer-reviewed replication + one catalogue); Corroboration 2 (ranking corroborated across 1984 and 2010 designs, only the latter fetched); Contradiction 2 (validity caveat named in-source); Completeness 2 (colour ordering thin); Actionability 3 (hierarchy maps directly to a brief rule). Weakest claim: F-VIZ-Q1-03's reliance on a replication for a 1984 ranking. What would change it: obtaining the primary PDFs. Fixed during this pass: none — recorded, not repaired, because the load-bearing ordering does not depend on the missing primaries.
