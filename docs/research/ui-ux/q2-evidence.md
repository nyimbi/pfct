# Q2: What the evidence says improves usability and aesthetics, and which standards set the floor

Researcher note for sub-question Q2 of `docs/research/ui-ux/README.md`. Research date: 2026-12-11. Protocol: `DEEP-RESEARCH.md`, `RESEARCH.md`. Register rows: `fragments/q2-sources.yaml` (23 new sources, 2 reused), `fragments/q2-findings.yaml` (F-UIUX-Q2-01 to 23).

## Question and framing

**Question.** Which interface properties have measured effects on task success, time on task, errors, satisfaction and perceived beauty; how strong is each effect and where does it stop; which instruments measure them with usable benchmarks; and which standards define the floor as of December 2026?

**Why it matters to PFCT.** PFCT's agents judge and build interfaces without real users. Evidence decides which practices a run must require (because the effect is large and replicated), which it may recommend (real but small or bounded), and which popular "laws" it should stop treating as rules.

**Framings considered.**

1. *Laws of UX framing*: collect the named principles (Fitts, Hick, Miller, Doherty, aesthetic-usability) and enforce them. Rejected as the primary frame: several of these labels misstate their own sources (see Hick, Miller, Doherty below).
2. *Outcome framing* (chosen): start from the ISO 9241-11 outcome variables (effectiveness, efficiency, satisfaction) plus perceived beauty, and ask what moves each, with effect sizes.
3. *Standards-only framing*: treat WCAG and ISO as the whole answer. Rejected: standards set a floor and say nothing about beauty (ISO 9241-110 explicitly excludes aesthetics).

**Hidden assumptions.** Most evidence is lab or online studies of first exposure with student or panel samples, on websites and mobile apps from Western or East Asian markets. Effects on expert, long-term or enterprise use are thinner.

## Search lanes

Lane 1 (native WebSearch) for discovery; direct fetch with `curl` for archiving; Firecrawl scrape (local browser) for pages that refused `curl`. Firecrawl search was blocked on this network (per README). All queries run 2026-12-11.

| # | Engine | Query (verbatim) | Hits |
|---|---|---|---:|
| 1 | WebSearch | "Usability hasn't peaked" expressive design usability plateau CHI 2026 | 10 |
| 2 | WebSearch | Tuch Roth Hornbæk Opwis Bargas-Avila "Is beautiful really usable" 2012 pdf | 10 |
| 3 | WebSearch | Reinecke "Predicting users' first impressions of website aesthetics" colorfulness visual complexity CHI 2013 pdf | 10 |
| 4 | WebSearch | meta-analysis aesthetics usability relationship perceived beauty correlation | 10 |
| 5 | WebSearch | Schlamann Nestler Thielsch meta-analysis aesthetics performance International Journal of Human-Computer Interaction g = 0.29 | 10 |
| 6 | WebSearch | Lindgaard Fernandes Dudek Brown 2006 "Attention web designers: You have 50 milliseconds to make a good first impression" pdf | 15 |
| 7 | WebSearch | Tuch Presslaber Stöcklin Opwis Bargas-Avila 2012 role of visual complexity and prototypicality first impression of websites 17 ms | 10 |
| 8 | WebSearch | WCAG 3.0 working draft 2026 status W3C APCA contrast | 15 |
| 9 | WebSearch | Bangor Kortum Miller "Determining what individual SUS scores mean" adjective rating scale pdf | 10 |
| 10 | WebSearch | UEQ benchmark Schrepp Hinderks Thomaschewski 2017 "Construction of a Benchmark for the User Experience Questionnaire" pdf | 10 |
| 11 | WebSearch | MeasuringU Single Ease Question SEQ average 5.5 benchmark | 10 |
| 12 | WebSearch | nngroup response times 3 important limits 0.1 1 10 seconds | 10 |
| 13 | WebSearch | Tractinsky Katz Ikar 2000 "What is beautiful is usable" Interacting with Computers ATM Kurosu Kashimura replication | 10 |
| 14 | WebSearch | Doherty Thadani 1982 400 ms threshold evidence critique "Doherty threshold" | 10 (0 relevant) |
| 15 | WebSearch | Hick-Hyman law menu selection evidence Landauer Nachbar 1985 Cockburn Gutwin Greenberg predictive model menu performance | 10 |
| 16 | WebSearch | Baymard Institute checkout usability research methodology average checkout 23.48 form elements cart abandonment 70% | 10 |
| 17 | WebSearch | large-scale study 2025 what drives perceived usability user interface quality ratings thousands of participants CHI | 10 |
| 18 | WebSearch | MacKenzie "Fitts' law as a research and design tool in human-computer interaction" 1992 pdf yorku | 10 |
| 19 | WebSearch | ISO 9241-11:2018 usability definitions effectiveness efficiency satisfaction context of use iso.org | 10 |
| 20 | WebSearch | Cowan 2001 "magical number 4 in short-term memory" capacity limit pdf | 10 |
| 21 | WebSearch | Cockburn Gutwin Greenberg 2007 "A predictive model of menu performance" pdf | 10 |
| 22 | WebSearch | "Doherty" "Thadani" "economic value of rapid response time" IBM 1982 | 10 |
| 23 | WebSearch | Hick-Hyman law HCI review "Hick's law" applicability user interface menu empirical evidence pdf Seow 2005 information theoretic models | 10 |

**PRISMA flow.** Identified 243 search hits plus 2 prior-corpus sources. Screened by title and snippet: 41 candidate documents. Fetch attempted: 38. Fetch failed or refused, 14: ACM DL full text of the CHI 2026 paper (403), Taylor and Francis Lindgaard 2006 (403), core.ac.uk UEQ benchmark (403), IJIMAI UEQ benchmark (timeout), JUS Bangor 2009 (404 twice), Aalto copy of Tractinsky 2000 (login wall), Google Research page for Tuch 2012 CHB (404), IBM Doherty and Thadani pages (404 twice), HAL Liu et al. 2020 Hick paper (bot check, three URLs), IP Paris portal (403), Canterbury Cockburn 2007 (403), W3C WAI WCAG 3 intro (403). Excluded after fetch, 3: an arXiv paper on UX evaluators with AI assistants (off topic, wrongly matched), two W3C history tables (too short to quote; the 2026 Working Draft itself carries the status). Included and archived: 23. Reused by id after sha256 match: `src-wcag22`, `src-nng-heuristics`.

## Findings

Credibility per `DEEP-RESEARCH.md` stage 4. Peer-reviewed papers are scored as `review` (0.70, +0.10 when the sample is stated). Evidence strength is my grading of the study design: **strong** (meta-analysis or multiple independent replications), **moderate** (one well-designed experiment or consistent studies from one group), **weak** (single study, self-evaluation, or secondary account).

| # | Claim | Sources (credibility) | Evidence strength | Boundary conditions | Observed or inferred |
|---|---|---|---|---|---|
| 01 | Visual aesthetics improve objective performance by a small to medium amount: g = 0.29 (31 studies, 234 effects, 18,794 participants, preregistered, 2026). The 2019 estimate was g = 0.12 (25 studies, 3,025 participants). No evidence that attractive design impairs performance. | `src-uiux-q2-schlamann-zenodo` (0.80), `src-uiux-q2-thielsch2019` (0.80), `src-uiux-q2-schlamann-news` (0.60) | Strong for direction; weak for size, because heterogeneity is high and unexplained | Device and typography manipulation moderate the effect; "a posteriori-defined aesthetic conditions" suggest experienced usability confounds aesthetic ratings | Observed |
| 02 | Before use, perceived beauty and apparent usability correlate strongly: r = 0.59 for 26 ATM layouts in Japan (Kurosu and Kashimura 1995); higher in Tractinsky's Israeli replication. Apparent usability barely tracks expert "inherent usability" factors. | `src-uiux-q2-tractinsky1997` (0.80) | Moderate (replicated across two cultures, same stimuli) | Static layouts, no task performed, pre-use judgement only | Observed |
| 03 | The strong aesthetic-usability claim, "beauty raises perceived usability after real use", is **contradicted**. In a 2x2 experiment (N = 80, online shop) beauty did not change perceived usability; poor usability lowered post-use beauty through frustration. | `src-uiux-q2-tuch2012-chb` (0.80), `src-uiux-q2-schlamann-zenodo` (0.80) | Moderate | One product, one session. Tractinsky, Katz and Ikar 2000 (ATM, not archived) found the opposite direction, so the direction depends on task and product | Observed |
| 04 | First impressions of appeal form in 17 to 50 ms and agree with longer viewing. Low visual complexity and high prototypicality (looks like its genre) are rated most appealing; complexity is processed first. | `src-uiux-q2-tuch2012-ijhcs` (0.80), `src-uiux-q2-reinecke2013` (0.80), `src-uiux-q2-lindgaard2006` (0.60) | Strong (three groups, three countries, consistent) | Appeal of static screenshots, not usability; prototypicality is genre-relative | Observed |
| 05 | Complexity and colourfulness computed from a screenshot, plus age and education, explain about half the variance in 500 ms appeal (450 sites, 548 raters). Complexity matters far more than colour. | `src-uiux-q2-reinecke2013` (0.80) | Moderate | Self-selected online volunteers; websites only | Observed |
| 06 | Aesthetic preference is not universal. It varies with age, gender and education; a "strong minority" preferred calmer, less intense designs in Google's studies. | `src-uiux-q2-reinecke2013` (0.80), `src-uiux-q2-m3e-design` (0.35) | Moderate | The minority's size is not reported | Observed |
| 07 | Expressive emphasis of the key action (bigger, contrasting colour, containment, placed near the keyboard or thumb) cut time to fixate the correct element by 33% and task time by 20% against the prior Material 3 versions (48 participants, 10 Android apps, CHI 2026). Behaviour and ratings moved together. | `src-uiux-q2-m3e-pub` (0.70), `src-uiux-q2-m3e-design` (0.35), `src-uiux-q2-uxtigers-m3e` (0.70) | Weak to moderate: peer-reviewed and randomised, fieldwork by Ipsos, but one study, run by the system's owner, first exposure only | Mobile apps; first exposure; no long-term, no business outcome; the redesigns were made from a kit without user testing | Observed |
| 08 | Emphasis is a budget. The one app with "too many colors" (Setup) was the only one where most users (66%) preferred the old design. | `src-uiux-q2-uxtigers-m3e` (0.70), `src-uiux-q2-m3e-design` (0.35) | Weak (one app in one study, reported second-hand) | Figure quoted from the paper by a critic; not checked against full text | Observed (second-hand) |
| 09 | Breaking familiar patterns hurts usability even when it looks modern: an album-art collage replacing a song list and icon-only email actions both reduced usability scores. | `src-uiux-q2-m3e-design` (0.35), `src-uiux-q2-tuch2012-ijhcs` (0.80) | Moderate in combination: vendor anecdote plus the prototypicality evidence | Vendor gives no numbers | Observed |
| 10 | Pointing time follows Fitts' law, MT = a + b log2(D/W + 1). It is among the most robust models in experimental psychology and its parameters map to physical properties. | `src-uiux-q2-mackenzie1992` (0.80) | Strong (decades of replication) | One-dimensional pointing; touch needs an effective-width correction for finger size; does not cover search or decision | Observed |
| 11 | Hick-Hyman (T = b log2(n + 1)) holds only when users can subdivide choices. Scanning an unordered list is linear, so the law does not justify "fewer options are faster" rules by itself. | `src-uiux-q2-hick-wiki` (0.40) | Weak in this archive (secondary); the primary critique, Liu et al. CHI 2020, could not be fetched | Choice-reaction tasks with learned stimulus-response mappings | Observed (secondary) |
| 12 | Short-term memory holds about 3 to 5 chunks (individual range 2 to 6) when chunking and rehearsal are blocked. The "7 plus or minus 2 items per menu" rule has no basis: menus are recognised and scanned, not recalled. | `src-uiux-q2-cowan2001` (0.80) | Strong for the capacity claim; the menu implication is mine | Lab recall tasks | Capacity observed; menu implication inferred |
| 13 | Response-time limits: 0.1 s feels instantaneous, 1 s keeps flow of thought, 10 s holds attention; beyond about 10 s show a percent-done indicator and a way to interrupt. | `src-uiux-q2-nng-response` (0.70) | Moderate (long-standing synthesis, not a dose-response study) | Discrete request-response interactions; says nothing on streamed output | Observed |
| 14 | The 400 ms "Doherty threshold" is **unresolved**. The 1982 IBM report could not be retrieved (404); the 400 ms figure circulates via secondary "laws of UX" sites. | `src-uiux-q2-nng-response` (0.70) | None archived | Mainframe programmer productivity, 1982 | Unresolved |
| 15 | SUS: mean 68 (50th percentile) over 10,000+ responses; about 70+ acceptable, below about 50 unacceptable; 80.8+ is grade A (90th percentile); a SUS near 81 is needed for an NPS promoter on average. | `src-uiux-q2-sus-interpret` (0.35) | Moderate (large normative base, but held by a vendor; Bangor et al. 2008/2009 corroborate but were not fetchable) | Norms pool all product types and years | Observed |
| 16 | SEQ (one 7-point post-task item): mean about 5.5, which corresponds to about 71% task completion; correlates with completion, time and errors. | `src-uiux-q2-seq` (0.35) | Moderate (vendor normative database) | Database is proprietary | Observed |
| 17 | UEQ: scales run -3 to +3; above 0.8 reads as positive. General benchmark (468 product evaluations), Excellent floors: attractiveness 1.84, perspicuity 2.00, efficiency 1.88, dependability 1.70, stimulation 1.70, novelty 1.60. UEQ-S uses 8 items. | `src-uiux-q2-ueq-handbook` (0.80) | Moderate | Mixed product types; UEQ-S has its own benchmark (not archived) | Observed |
| 18 | ISO 9241-11:2018 (confirmed 2023) defines usability as effectiveness, efficiency and satisfaction for specified users, goals and context; satisfaction includes physical, cognitive and emotional responses. ISO 9241-110:2020 (confirmed 2025) gives interaction principles and explicitly excludes aesthetics and AI features. | `src-uiux-q2-iso9241-11-sample` (0.90), `src-uiux-q2-iso9241-110` (0.90) | Normative | Definitions; no thresholds; the seven 9241-110 principle names are behind the paywall | Observed |
| 19 | WCAG 2.2 (W3C Recommendation, edition of 12 December 2024) is the normative accessibility floor. WCAG 3 is a Working Draft (latest 10 September 2026) that "does not replace WCAG 2"; its contrast algorithm "is yet to be determined". | `src-uiux-q2-wcag3-wd` (0.90), `src-wcag22` (0.90), `src-uiux-q2-roselli-apca` (0.70) | Normative | Drafts change | Observed |
| 20 | "APCA is the WCAG 3 contrast method" is **contradicted**: APCA was removed from the WCAG 3 draft in July 2023 and the 2026 draft leaves the algorithm open. | `src-uiux-q2-roselli-apca` (0.70), `src-uiux-q2-wcag3-wd` (0.90) | Strong (primary draft plus independent expert) | Says nothing on APCA's perceptual merit | Observed |
| 21 | Baymard's commerce guidelines rest on 25 rounds of moderated think-aloud testing (4,400+ participant-site sessions, 34,000+ issues) and benchmarking of top-grossing sites. Their sampling rule: 20 participants find on average 95% of problems that affect 14% or more of users. | `src-uiux-q2-baymard-method` (0.50) | Moderate for problem discovery; gives no effect sizes | E-commerce only; guideline bodies are paywalled | Observed |

Corroboration ceiling: claims 01, 04, 19 and 20 have two or more independent kinds, so their effective credibility is max + 0.10 (0.90, 0.90, 1.0 capped, 1.0 capped).

## Theory

**Fitts' law (Shannon form, MacKenzie 1992).** For a target at distance D with width W along the axis of motion,

ID = log2(D/W + 1) bits, MT = a + b * ID, throughput TP = ID / MT bits/s.

a and b are fitted per device and user group. The +1 keeps ID non-negative (MacKenzie: "the logarithm cannot be negative").

*Worked example (parameters assumed for illustration: a = 0.10 s, b = 0.15 s/bit, a plausible mouse or thumb range, not measured here).* A compose screen puts Send in the top toolbar, 600 px from the thumb's resting point, 24 px wide: ID = log2(600/24 + 1) = log2(26) = 4.70 bits, MT = 0.10 + 0.15 * 4.70 = 0.81 s. The expressive version puts a 56 px Send button just above the keyboard, 150 px away: ID = log2(150/56 + 1) = 1.88 bits, MT = 0.38 s. Predicted saving 0.42 s per send. The CHI 2026 study reports a 1.17 s faster correct tap in its key-action tasks (second-hand, `src-uiux-q2-uxtigers-m3e`); the larger observed gain includes visual search time, which Fitts does not model. Boundary: for touch, W must be replaced by an effective width that accounts for finger contact area, and the law says nothing about which target the user looks for.

**Hick-Hyman law.** For n equally likely, learned alternatives, T = a + b log2(n + 1). With b = 0.15 s/bit (assumed), going from 7 to 15 options adds log2(16) - log2(8) = 1 bit, 0.15 s. Boundary: if items are unordered and unfamiliar, search is linear, T is roughly a + c * n/2 for an expected half-scan, so doubling 15 items to 31 roughly doubles search time rather than adding 0.15 s. The operative design lever is ordering and grouping (making subdivision possible), not a magic count.

**Working memory (Cowan 2001).** Capacity K is about 4 chunks (3 to 5, range 2 to 6) under no-chunking conditions. Implication (inferred): an interface should not require users to carry more than about 3 unrecoded items across steps (codes, prior field values, comparison figures); show them instead. It does not cap visible menu items.

**Response-time limits (Nielsen, after Miller 1968 and Card et al.).** Step thresholds at 0.1 s (direct manipulation), 1 s (flow), 10 s (attention). As a requirement this becomes: feedback within 100 ms of input; a busy indicator from 1 s; percent-done plus cancel from 10 s.

**Aesthetics effect size in operational terms.** For a standardised mean difference g, the probability that a random user on the better design outperforms a random user on the worse one is PS = Φ(g / √2). For g = 0.29, PS = 0.58; for g = 0.12, PS = 0.53. Sample size per arm to detect g at alpha 0.05 and power 0.80 in a between-subjects test is n ≈ 2(1.96 + 0.84)^2 / g^2: 187 per arm for g = 0.29, 1,090 for g = 0.12. A within-subjects design (as in the CHI 2026 study) needs far fewer because it removes between-person variance. Consequence for PFCT: no simulated or small-sample test inside a run can detect aesthetic performance effects; aesthetic claims must rest on the literature plus rubric judgement, while big usability effects (task failures, mis-taps) can be observed directly.

**Aesthetics and usability, causal sketch (qualitative, with reason).** The evidence fits a two-path model: before use, beauty is a cue from which users infer usability (halo, r about 0.6, claim 02); after use, experienced usability feeds back into beauty through affect (claim 03); objective performance gains from beauty exist but are small (claim 01). It does not formalise further because the studies measure different constructs with different instruments; no path coefficients are pooled.

## Contradictions

1. **Direction of the aesthetic-usability link.** Tractinsky, Katz and Ikar 2000 (ATM simulation): aesthetics affected post-use perceived usability, actual usability did not. Tuch et al. 2012 (online shop, N = 80): the reverse. The 2026 meta-analysis flags experienced usability as a confound in aesthetic ratings, which sides with Tuch. Unresolved in general; the likely moderator is how visible usability problems are within the session. The 2000 paper itself was not archived (login wall).
2. **"Usability plateau" against Material 3 Expressive.** Nielsen argued mainstream mobile usability had plateaued; the CHI 2026 paper reports 20% faster tasks. The critic now concedes a one-time "level shift" but argues the gain is bounded by screen space and salience. Both sides archived (`src-uiux-q2-m3e-pub`, `src-uiux-q2-uxtigers-m3e`).
3. **APCA status.** Secondary guides (for example qualibooth.com, seen in search 8, not archived as evidence) describe APCA as the WCAG 3 method; the W3C draft and Roselli contradict that.
4. **Magnitude of the aesthetics effect.** g = 0.12 (2019) against g = 0.29 (2026). Different inclusion rules (2026 requires a successful manipulation check), so not a direct contradiction, but the 2019 figure should not be quoted as current.

## Gaps

- No independent replication of the Material 3 Expressive result; no long-term or familiarity-controlled follow-up; no desktop or web equivalent.
- No pooled estimate of the beauty and perceived-usability correlation (searched, query 4); only single studies.
- No archived primary for Lindgaard 2006, Kurosu and Kashimura 1995, Tractinsky 2000, Bangor 2008/2009, Doherty and Thadani 1982, Hyman 1953, Liu et al. 2020, or the full CHI 2026 paper. Claims resting on them are capped at reported.
- No archived evidence on aesthetics and performance for expert, high-frequency enterprise tools specifically, or for dark mode, density settings, or motion.
- 2024 to 2026 large-scale studies on what drives perceived quality: only the two above (18,794-participant meta-analysis, Google's 46 studies and 18,000+ participants). Query 17 found nothing larger with a method section.

## Quantities

| Quantity | Value | Unit | Source | Date |
|---|---|---|---|---|
| Aesthetics effect on performance | 0.29 (31 studies, 234 effects, 18,794 participants) | Hedges' g | `src-uiux-q2-schlamann-zenodo` | 2026-02 |
| Same, first meta-analysis | 0.12 (25 studies, 101 effects, 3,025 participants) | Hedges' g | `src-uiux-q2-thielsch2019` | 2019 |
| Beauty and apparent usability, pre-use | 0.59 | Pearson r | `src-uiux-q2-tractinsky1997` (reporting KK 1995) | 1995, 1997 |
| Exposure at which appeal is judged | 17 to 50 | ms | `src-uiux-q2-tuch2012-ijhcs`, `src-uiux-q2-lindgaard2006` | 2012, 2006 |
| Variance in 500 ms appeal explained by complexity, colour, demographics | about 50 | % | `src-uiux-q2-reinecke2013` | 2013 |
| M3 Expressive fixation speed-up | 33 | % faster | `src-uiux-q2-m3e-pub` | 2026 |
| M3 Expressive task-time reduction | 20 | % | `src-uiux-q2-m3e-pub` | 2026 |
| M3 Expressive sample | 48 participants, 10 apps | count | `src-uiux-q2-m3e-pub` | 2026 |
| Google M3E programme | 46 studies, 18,000+ participants | count | `src-uiux-q2-m3e-design` (vendor claim) | 2025 |
| Preference for expressive, age 18 to 24 | up to 87 | % | `src-uiux-q2-m3e-design` (vendor claim) | 2025 |
| Setup app preferring old design | 66 | % of participants | `src-uiux-q2-uxtigers-m3e` (second-hand) | 2026 |
| Short-term memory capacity | 3 to 5 (range 2 to 6) | chunks | `src-uiux-q2-cowan2001` | 2001 |
| Response-time limits | 0.1, 1, 10 | s | `src-uiux-q2-nng-response` | 1993, updated |
| SUS mean | 68 | points (0 to 100) | `src-uiux-q2-sus-interpret` | 2018 |
| SUS grade A floor | 80.8 | points | `src-uiux-q2-sus-interpret` | 2018 |
| SEQ mean | about 5.5 (about 71% completion) | points (1 to 7) | `src-uiux-q2-seq` | 2024 |
| UEQ Excellent floors | 1.84 / 2.00 / 1.88 / 1.70 / 1.70 / 1.60 | scale mean (-3 to +3) | `src-uiux-q2-ueq-handbook` | 2023 |
| Baymard test base | 4,400+ sessions, 34,000+ issues | count | `src-uiux-q2-baymard-method` | 2026 |
| WCAG 3 latest Working Draft | 10 September 2026 | date | `src-uiux-q2-wcag3-wd` | 2026 |
| WCAG 2.2 Recommendation edition | 12 December 2024 | date | W3C publication history (fetched, not archived as a source); `src-wcag22` | 2024 |

## Decisions

Each decision names its evidence and what would reverse it.

| Decision | Class | Evidence | Reverses if |
|---|---|---|---|
| WCAG 2.2 AA is the accessibility floor, checked in code and by audit. Contrast is judged by the WCAG 2.x ratio. APCA may be reported as advisory only, never as a substitute. | Require | 19, 20 | WCAG 3 reaches Candidate Recommendation with a named contrast algorithm |
| Every user-facing claim of "usable" is stated in ISO 9241-11 terms: named users, goal, context, and a measure for effectiveness, efficiency and satisfaction. | Require | 18 | ISO revises 9241-11 |
| Each primary screen has one or two visually dominant actions (size, colour, containment, placement within thumb or pointer reach), and the reviewer checks that nothing else competes. | Require | 07, 08, 10 | An independent replication of M3E finds no task-time gain, or a long-term study shows the gain disappears with familiarity |
| Salience budget: a screen may not give primary emphasis to more than two actions or use more than one accent hue for emphasis. | Recommend (heuristic threshold, not measured) | 08 | Evidence that multi-accent layouts perform equally |
| Keep genre conventions (prototypicality): lists stay lists, actions keep text labels unless the icon is universal, navigation sits where the platform puts it. Novelty goes into styling and emphasis, not into structure. | Require | 04, 09 | Long-term data showing novel structures win after familiarisation |
| Lower visual complexity on first-contact screens (landing, onboarding, empty states); measure it with a computed complexity proxy on screenshots and compare against the previous version. | Recommend | 04, 05 | A validated model showing complexity does not predict appeal for the product's genre |
| Treat aesthetics as a performance factor, not decoration: a run may not ship a plain interface on the grounds that beauty is optional. | Recommend | 01 | A larger preregistered meta-analysis finding g near 0 |
| Do not let beauty mask usability in reviews: reviewer verdicts on usability come from task walkthroughs and observed failures, not from screenshot impressions, because pre-use beauty inflates perceived usability (r about 0.6). | Require | 02, 03 | Evidence that screenshot ratings predict task outcomes |
| Offer a calmer variant or respect reduced-motion and contrast preferences where the audience is broad; do not assume one aesthetic suits all. | Recommend | 06 | Evidence that a single expressive style is preferred across demographics |
| Latency budget: visible feedback within 100 ms of input, a busy state from 1 s, progress plus cancel from 10 s. Do not cite a 400 ms Doherty threshold. | Require (0.1, 1, 10 s); ignore (400 ms) | 13, 14 | The 1982 report or later work shows a 400 ms productivity step |
| Use Fitts' law to size and place frequent targets; do not use Hick's law or "7 plus or minus 2" to cap option counts. Use ordering and grouping instead. | Require (Fitts); ignore (Hick and Miller as count rules) | 10, 11, 12 | A primary study showing log-time choice benefits in realistic menus |
| Do not make users carry more than about 3 items across steps; show reference values in place. | Recommend | 12 | none expected; this is a conservative reading |
| When a run reports a usability score, use SUS (target 80.8+ for "A"), SEQ per task (target above 5.5), and UEQ or UEQ-S for hedonic quality (target the Excellent band), with the benchmark named. Simulated-user scores must be labelled as simulated and never compared with these human norms as if equivalent. | Require for reporting format; the human-norm comparison applies only to real participants | 15, 16, 17 | Q3 shows simulated scores calibrate to human norms |
| For e-commerce products, check against Baymard's published guideline topics (checkout, product page, search) as a domain floor. | Recommend | 21 | Baymard's method or currency changes materially |

## Rejected options

- **Requiring APCA contrast.** Rejected: not in WCAG 3, removed in 2023, legal floor is WCAG 2 (claims 19, 20).
- **Enforcing "Laws of UX" as a checklist.** Rejected: three of the commonly listed laws (Hick as an option cap, Miller's 7, Doherty's 400 ms) misstate or lack their evidence (claims 11, 12, 14).
- **Treating aesthetic ratings as proof of usability.** Rejected: halo before use, reverse causation after use (claims 02, 03).
- **"Maximise expressiveness" as a rule.** Rejected: emphasis is a budget, a strong minority prefers calm, and pattern breaks cost usability (claims 06, 08, 09).
- **Quoting g = 0.12 as the aesthetics effect.** Rejected as stale; the 2026 preregistered estimate supersedes it.

## Negative results

- No fetchable primary for the Doherty threshold (queries 14, 22; IBM pages 404). Recorded as unresolved.
- No meta-analysis pooling the beauty and perceived-usability correlation (query 4).
- No 2024 to 2026 study with thousands of participants on drivers of perceived usability beyond the two listed (query 17).
- No independent replication of the CHI 2026 Material 3 Expressive study as of 2026-12-11 (queries 1, 17).
- Primary sources behind bot walls or paywalls, listed in PRISMA flow above; claims resting on them are reported, not verified.

## Depth review

Scores before repair, then after.

| Axis | Before | After | Reason |
|---|---|---|---|
| Specificity | 3 | 3 | Every finding carries a sample, effect size or threshold with units and date. |
| Independence | 1 | 2 | Before: the headline 2026 result rested only on Google's own paper and blog. Repair: archived Nielsen's independent critique (`src-uiux-q2-uxtigers-m3e`), a motivated sceptic who disagrees on scope. Still 2, not 3, because the instrument norms (SUS, SEQ) come from one vendor. |
| Corroboration | 1 | 2 | Before: M3E, Hick and SUS norms were single-source. Repair: M3E now has a second, independent account with extra detail; SUS norms are internally corroborated by Bangor's adjective data reported in the same page, but Bangor's paper itself was unfetchable. Hick remains single and secondary, so it is used only to reject a rule, never to set one. |
| Contradiction | 3 | 3 | Four contradictions found and evidenced on both sides, including one vendor claim (M3E "plateau overcome") bounded by an independent critic and one popular claim (APCA) refuted by the primary draft. |
| Completeness | 2 | 2 | Covers usability, aesthetics, their interaction, motor and cognitive laws, instruments with benchmarks, and the standards floor. Missing: expert or enterprise contexts, motion, dark mode, density. |
| Actionability | 2 | 3 | Before: decisions named themes. Repair: each decision now has a threshold or check (two dominant actions, 100 ms feedback, SUS 80.8, UEQ Excellent band, WCAG 2.2 AA) and a reversal condition. |

1. **Weakest claim.** F-UIUX-Q2-08, the 66% preference for the old Setup design, which underpins the "salience budget" threshold. It is one app in one study, reported second-hand by a critic. The threshold of "two actions, one accent hue" is my heuristic, not a measured cut-off, and the decision table says so.
2. **What would change the conclusions.** An independent replication of the Material 3 Expressive study with longitudinal use (would strengthen or remove the "dominant action" requirement); a pooled analysis of beauty and perceived usability after use (would settle contradiction 1); WCAG 3 reaching Candidate Recommendation with a contrast method (would change the floor).
3. **Not checked.** Full texts behind ACM, Taylor and Francis, Elsevier and ISO paywalls; Apple HIG research claims; NN/g articles beyond response times (the heuristics are already in the prior corpus); motion and dark-mode evidence (left to Q4 and Q5). Reason: access refusals and scope.
4. **Fixed after asking.** Added the independent critique of the CHI 2026 paper; downgraded MeasuringU sources to `vendor_blog` under the strict "publisher sells" rule; replaced the 2019 aesthetics effect with the 2026 preregistered estimate; turned the Hick and Miller entries from rules into explicit rejections; added the sample-size calculation showing why runs cannot measure aesthetic performance effects themselves.
