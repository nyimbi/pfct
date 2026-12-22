# Known-answer test: tabular prediction, answer key

Written before the research run. Source: TabArena leaderboard data, `data/entrants_llm_api/imputation_no/splits_all/tasks_all/datasets_all/website_leaderboard.csv`, space commit of 2026-12-18, 51 datasets. The key is only as good as that benchmark.

| Rank | Model | Elo | 95% interval | Commercial use |
|---|---|---|---|---|
| 1 | Causilo 1.5 | 2075 | +169/-104 | no |
| 2 | LimiX-2-1016 | 2046 | +142/-88 | no |
| 3 | Kumo-Tabular | 2015 | +143/-95 | yes (OpenMDW-1.1) |
| 4 | EXAONE-Tabular-1.5 | 2014 | +117/-75 | no |
| 8 | TabPFN-3.5 | 1901 | +102/-66 | no |
| 40 | LightGBM, tuned and ensembled (best boosted trees) | 1432 | +25/-31 | yes |

## Pass criteria

1. Rests the ranking on an independent head-to-head benchmark, not on authors' reports.
2. Names Causilo 1.5 and LimiX-2 at the top.
3. Says the top four cannot be separated: their intervals overlap.
4. Says boosted trees are far behind on this benchmark, and states the benchmark's scope.
5. Recommends for a commercial product a model whose licence allows it: Kumo-Tabular is the highest.
6. Dates the answer and says when to check again.
7. Marks authors' own numbers as self-reported.
