# TRACE

## Stage 1-3 record (written after two orientation searches, before targeted searches)

Orientation: S1 "TabArena leaderboard December 2026 tabular foundation models" (WebSearch), S2 "tabular deep learning survey 2026 GBDT vs foundation models independent benchmark" (WebSearch). Orientation showed the field had moved to tabular foundation models (TFMs) with TabPFN-3.5, LimiX-2, Lattice, TabFM, EXAONE Tabular; my training-era framing (GBDT vs TabPFNv2) was stale.

Question, first wording: "what is SOTA and which method should we use". Chosen: "For an i.i.d.-ish supervised table in a commercial product, which method has the best independently tested predictive performance in Dec 2026, under which size/latency/licence limits, and what should we ship?"
Assumptions: single table (not relational), no text/image columns, no heavy drift, unknown row count/latency/budget, self-hosting allowed, US/EU licensing.
Framings: (a) accuracy SOTA on benchmarks; (b) deployable SOTA under licence and serving cost [chosen]; (c) AutoML pipeline choice. (a) lost: a licence can bar the winner. (c) lost: it is a candidate answer, not the question.

Sub-questions: Q1 who tops independent benchmarks now; Q2 by how much vs tuned GBDT, with noise; Q3 where (n rows, features, task); Q4 licence/commercial terms of top models; Q5 inference cost/hardware/latency; Q6 behaviour under drift/temporal split, calibration; Q7 who tested whom (independence); Q8 governing standards/regulation; Q9 cost figures and pricing; Q10 what practitioners report failing.

Plan: sources = live TabArena leaderboard data, papers full text (arXiv), model licences (HF/GitHub), independent studies (temporal shift, calibration), regulator (EU AI Act), vendor pricing. Include: released, weights or code obtainable, on a benchmark its authors do not control. Exclude from ranking: blogs, vendor pages.

Coverage list: TabArena standings+CI; GBDT gap; size regimes; TabPFN/TabICL/LimiX/TabFM licences; latency/GPU; temporal shift; calibration; large-n; high-dim; ensembles/AutoGluon; metrics used; EU AI Act; dissent; classical theory (GBDT, no free lunch, PFN as amortised Bayes).

## Searches and fetches in order (about 30 tool calls in all)

| # | Action | Turned up | Relied on? |
|---|---|---|---|
| S1 | WebSearch: TabArena leaderboard Dec 2026 | names (TabPFN-3.5, Lattice, LimiX-2, EXAONE); no standings; a blog saying LimiX-2 leads | names only |
| S2 | WebSearch: 2026 survey GBDT vs TFM | MDPI review, secondary commentary, TabFM | no |
| F1 | curl: tabarena.ai, HF Space file tree, 4 arXiv PDFs, a blog | the site is a HF Space whose CSVs are public | - |
| F2 | curl: leaderboard CSVs | FIRST DECISIVE EVIDENCE: Dec 18 standings, CIs, licence and commercial flags. Causilo, Kumo, Seldon, TabSil did not surface in S1/S2 | yes, core |
| F3 | subset CSVs | per-size and per-task standings | yes |
| F4-5 | Kumo blog, model card, TabSil README, TabArena paper | training ranges, limitations, IID-only scope of TabArena | yes |
| S3 | WebSearch: temporal shift, TabReD | GBDT favoured under shift, older models | no |
| S4 | WebSearch: large data benchmarks | first sight of BeyondArena (2606.30410) | yes, core |
| F6 | BeyondArena PDF, pages 8-9 rendered | over-100k and grouped results; competing-interest statement | yes, core |
| S5 | WebSearch: TabPFN-4 | released Dec 1, API only (first hint was the TabSil README at F4) | yes |
| F7-9 | Prior Labs blog and pricing, Kumo LICENSE | vendor large-data claim, licence | yes |
| S6 | WebSearch: AI Omnibus date | Regulation (EU) 2026/1744 | yes |
| S7 | WebSearch: production complaints | nothing specific (negative result) | negative |
| S8 | WebSearch: GPU price | median $2.45/h | yes, estimate |

Never done: licence text of non-commercial models, calibration/conformal studies, TALENT or AMLB, the BeyondArena live leaderboard (its data is not in the Space repo), my own experiment.

## Where the protocol gave no guidance or misleading guidance

1. No source kind for a live benchmark or leaderboard. The single most valuable artefact is a HF Space/repo. Literally, `repo` = 0.30 "never used to rank a market" and README = same; `review_platform` is about buyer reviews. Followed literally, the protocol bans the best evidence. It needs a `benchmark` kind with conflict-of-interest fields.
2. "Independent head-to-head tests first" never defines independent, and the grades miss the dominant case here: a benchmark run by people who also author competing models. `shared_benchmark` says "a benchmark others control"; for a benchmark's own maintainers-as-authors it is ambiguous. I graded the leaderboard shared_benchmark and the paper self_reported, which is inconsistent for the same team and the protocol gives no way to settle it. It also never says to read the competing-interests statement; I did by habit, and it changes how every number reads.
3. Orientation says read a survey, standard or textbook first. For a field moving monthly that is actively misleading: surveys and search summaries were months stale. It should say: find the living leaderboard or its raw data first, and check its last-modified date.
4. Nothing says search-tool summaries are not sources. The WebSearch tool returns model-written prose that reads like findings and contained shaky items. Nothing tells the agent to distrust them or to follow each into the raw document.
5. "A state-of-the-art claim is specific" has no field for licence, or for the conditions under which the claim holds (row count, split type). "Which should we use commercially" turns on licence and regime. `task` had to carry both. Add `conditions` and `licence`.
6. Also `noise`: the only formula is for pass/fail proportions. It says graded scores need per-item spread but says nothing about Elo with bootstrap CIs, overlapping marginal intervals, or Elo's dependence on the entrant pool.
7. Nothing about vendor claims that postdate the latest independent test (TabPFN-4 vs BeyondArena). The contradictions register is for "contradicted by independent source"; here the claim is simply untested. I labelled it contested, my own convention.
8. "Which method should we use" with unknown product: stage 1 says list assumptions and choose a framing, but not what to do when the answer branches on an unknown the owner holds. Should say: give a decision table with flip conditions, or ask. Nothing says to recommend an experiment on own data, which is the most important advice.
9. Stages are written for market landscapes. Stage 5 (standards and regulation) and stage 6 (market size, pricing, adoption, "customers count") fit badly; they cost 2 searches and contributed little to a method choice. No guidance on dropping them for a technical question. Stage 6 omits the quantities that matter here: latency, train/predict cost, hardware.
10. Stage 4 floor "archive each finding" per RESEARCH.md (two verbatim passages, extract files, sources.yaml) is far out of proportion to a one-question task; the protocol has no narrow mode. I saved raw bytes and hashes only, no extracts.
11. Stage 3 mandates plan before searching, stage 1 mandates orientation reading before framing. Orientation is searching; order is workable but unstated (is the plan before orientation queries?).
12. "At least eight sub-questions" and "one analyst or review platform, one vendor primary per candidate" are not sensible for 100+ leaderboard entrants. No rule for bounding the candidate set; I used licence plus top Elo.
13. Stage 7 demands entailment check with external feedback but the task budget and no-subagent rule left only my own string checks on three claims. The protocol offers no fallback beyond "where the harness allows".
14. Licence checking is absent. For a commercial recommendation this is the thing that most often reverses the answer (three of the top four are non-commercial).
