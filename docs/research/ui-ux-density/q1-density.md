# Q1: Density, clutter, and screen-work evidence — what holds and what is folklore

## Question and framing

What does research on information density, visual clutter, and screen work say about productivity, error, and fatigue, and which popular claims hold (information overload, clutter effects, whitespace and reading, 20/20/20)? Framing 2 (evidence on fatigue and error) from the topic README, taken before any density spectrum.

## Search lanes

- Direct fetch (2026-12-12): AAO computer-usage tips page; NN/g white-space article (located via sitemap: form-design-white-space); NN/g coping-with-information-overload (sitemap).
- Attempted and failed: Rosenholtz visual-clutter primaries — PubMed Central eutils searches returned off-topic records (2026-12-12); the Wikipedia "Visual clutter" URL resolves to urban visual pollution (wrong topic, discarded). Recorded as negative; clutter evidence in this topic rests on NN/g proximity/overload articles plus the ui-ux complexity corpus.
- Prior corpus reuse: ui-ux Q2/Q5 complexity and aesthetics sources (sha-verified by the research gate); not refetched.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-DENSITY-Q1-01 | Hours of close screen work produce eye-strain symptoms; periodic distance looks are the fetched AAO mitigation | src-uidensity-q1-aao-computers |
| F-DENSITY-Q1-02 | The 20-20-20 numbers do not appear on the fetched AAO page; the rule is unverified folklore in this corpus | src-uidensity-q1-aao-computers |
| F-DENSITY-Q1-03 | Proximity/grouping (Gestalt) reduces grouping effort and response time in dense forms | src-uidensity-q1-nng-whitespace |
| F-DENSITY-Q1-04 | Unedited streams reach overload (people stop reading) far faster than edited ones; editing/filtering is the coping mechanism | src-uidensity-q1-nng-overload |
| F-DENSITY-Q1-05 | The overload article's growth quantities are 1990s examples; the mechanism claim is current, the numbers are dated | src-uidensity-q1-nng-overload |

## Theory

Two separable costs were conflated in the popular claims this question set out to test. (1) Ocular fatigue from sustained close accommodation: AAO's symptom list (blur, ache, dryness, tearing, stinging after hours of device use) is the fetched evidence; the famous remedy's numbers (20 feet / 20 seconds / every 20 minutes) are **absent** from the fetched AAO page — a clean negative result, recorded rather than repeated as advice. (2) Cognitive grouping cost: Gestalt proximity is the mechanism NN/g cites for whitespace effects — items placed closer are perceived as one object, so a dense screen's parsing cost is governed by grouping structure, not raw item count. Information-theoretic framing: overload arrives when arrival rate exceeds editing/filtering throughput; the NN/g growth example (traffic growing 170%/year vs membership 118%/year in the early 1990s) shows unedited streams crossing the reader's stop-reading threshold by arithmetic, not by density choice. Boundary: none of the fetched Q1 sources measures expert task throughput vs density directly — that evidence load is carried by Q2/Q4 practice sources, disclosed here.

## Contradictions

"More whitespace always reads better" vs density-as-efficiency: the proximity evidence supports *structured* whitespace (grouping signal), not volume. The density topic therefore bans raw whitespace prescriptions and specifies grouping instead (see Q3/Q4).

## Gaps

No fetched peer-reviewed clutter/density throughput study (Rosenholtz-class). No fetched measurement of break-remedy efficacy. Night-shift and high-stakes console fatigue: not located (see Q5).

## Quantities

Overload example quantities (170%/year traffic vs 118%/year membership, 1990-1994) are dated illustrations, flagged in F-DENSITY-Q1-05. No corpus measurement of density vs expert throughput.

## Decisions

- Brief states no 20-20-20 numbers and no raw whitespace volumes; it specifies proximity grouping and break/distance guidance qualitatively, with the folklore flagged. Evidence: F-DENSITY-Q1-02, F-DENSITY-Q1-03.
- Density decisions must name their evidence class (ocular, grouping, throughput) instead of appealing to "overload" generically. Evidence: Q1 theory split.

## Rejected options

- Repeating 20-20-20 as AAO-backed fact: rejected — the fetched AAO page does not contain the numbers (F-DENSITY-Q1-02).
- Wikipedia visual-clutter/pollution material: rejected — wrong topic (urban pollution), discarded at fetch.

## Negative results

Rosenholtz clutter primaries: not located (PMC eutils returned off-topic records; two query shapes tried, 2026-12-12). AAO 20-20-20 text: absent from fetched page (searched for "20-20-20", "20 feet", "20 minutes" — none present; "look up from the screen" present without numbers).

## Depth review

Specificity 2 (mechanisms named, magnitudes dated or absent); Independence 2 (AAO + NN/g); Corroboration 1 (clutter claim single-threaded through NN/g); Contradiction 3 (folklore falsified against its supposed source); Completeness 1 (no throughput study fetched — scored 1 deliberately); Actionability 2 (rules are qualitative by necessity). Weakest claim: F-DENSITY-Q1-02's absence claim is page-specific (this AAO URL, this date). What would change it: an AAO page version or study stating the numbers with evidence. Fixed during this pass: wrong-topic Wikipedia fetch deleted from the archive.
