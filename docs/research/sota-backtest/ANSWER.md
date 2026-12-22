# Tabular supervised prediction: state of the art and what to ship (as of 2026-12-22)

## Recommendation

"Method for a commercial product" depends on row count, split type and serving hardware, none of which were given. The rule:

| Your data | Ship | Challenger to test |
|---|---|---|
| Random-split (i.i.d.), up to about 60k training rows, up to about 100 features, GPU available | Kumo-Tabular (NVIDIA, OpenMDW-1.1 weights), default settings | tuned + ensembled CatBoost/LightGBM; TabSil 1.5 (Apache-2.0) |
| Over 100k rows, or temporal or grouped splits | tuned and ensembled LightGBM/CatBoost, plus RealMLP in the ensemble | Kumo-Tabular; TabPFN-4 (API, vendor claim only) |
| CPU only, or single-row latency and cost matter most | CatBoost (default first, tune if it pays) | TabPFN/Kumo distilled or small variants, not evaluated here |

If you can build only one thing before you have looked at the data, build the GBDT pipeline and run Kumo-Tabular beside it in shadow. Most product data drifts in time, and that is where the foundation-model evidence is weakest. Promote whichever wins on your own out-of-time holdout (ROC AUC or log-loss, RMSE, and calibration).

The 60k and 100-feature figures are the ranges Kumo was trained on (context up to 60,000 rows, up to 100 columns). NVIDIA warns that accuracy may degrade far beyond them or under distribution shift. The 100k line comes from BeyondArena. Between 60k and 100k, test both.

Do not ship Causilo, LimiX-2, EXAONE-Tabular, TabPFN-3.5 or TabFM weights without a separate commercial licence: the leaderboard flags each as non-commercial. I read licence text only for Kumo (LICENSE file); for TabSil I read the README and model-card metadata (Apache-2.0); the others rest on the leaderboard's licence column. Have counsel read the licence before shipping.

## State of the art

On medium-sized i.i.d. tables, pretrained tabular foundation models (one forward pass, no tuning) lead tuned gradient-boosted trees by a wide margin. No single model is established as best. On large, temporal or grouped data, trees and tuned MLPs still matched or beat the foundation models tested up to October 2026.

TabArena, live leaderboard, Space updated 2026-12-18, 51 datasets, all task types:

| Model | Elo (95% CI offsets) | Improvability % | Predict s per 1k rows | Commercial |
|---|---|---|---|---|
| Causilo 1.5 | 2075 (+169/-104) | 3.3 | 0.274 | no |
| LimiX-2 | 2046 (+142/-88) | 4.2 | 8.40 | no |
| Kumo-Tabular | 2015 (+143/-95) | 5.1 | 0.253 | yes |
| EXAONE-Tabular-1.5 | 2014 (+117/-75) | 6.2 | 0.312 | no |
| TabSil 1.5 | 1928 (+114/-71) | 6.6 | 0.214 | yes |
| TabPFN-3.5 | 1901 (+102/-66) | 8.1 | 0.473 | no |
| LightGBM tuned + ensembled | 1432 (+25/-31) | 17.4 | 2.64 | yes |
| CatBoost tuned + ensembled | 1423 (+31/-33) | 17.1 | 0.344 | yes |
| CatBoost default | 1383 (+43/-41) | 17.9 | 0.025 | yes |

Improvability is the mean relative error gap to the best method on each dataset. The top four intervals overlap, so they are not ranked here. The gap from Kumo to the best GBDT (about 580 Elo) is far outside both intervals. These are marginal intervals, not a paired test. Elo depends on which models are in the field.

The same order of magnitude holds by subset (Kumo vs best GBDT configuration shown): small 1931 vs 1390, medium 2414 vs 1620, binary 1926 vs 1420, multiclass 2068 vs 1453, regression 2463 vs 1519.

Large data: BeyondArena (NeurIPS 2026 datasets track, 142 datasets) finds current open TFMs "competitive or excel on datasets up to 100k rows, while traditional tree-based and deep learning models still dominate on grouped or large data." On its 22 datasets over 100k rows, tuned and ensembled RealMLP, LightGBM and CatBoost sit well above TabPFN-3 and TabICLv2 (read from Figure 6; values approximate). It did not test Kumo, Causilo, TabSil or TabPFN-4.

Contested, after that paper:
- Prior Labs (vendor, 2026-12-01) reports TabPFN-4 first on BeyondArena's over-100k subset: 1560 against RealMLP 1268, XGBoost 1168, TabPFN-3.5 1164. API only; open weights promised for 2027. Not confirmed by anyone else that I found.
- TabSil's author reports, from his own run of the BeyondArena harness, Kumo-Tabular as best of 41 entries on the Core2K set (Elo 1426), and TabSil 23rd of 35 on large tables and 26th on temporal splits.

### `sota` fields

```yaml
- claim: tabular foundation models beat tuned GBDTs on small and medium i.i.d. tables
  sota:
    task: supervised classification and regression, i.i.d. splits, up to TabArena's size range
    metric: Elo over ROC AUC (binary), log-loss (multiclass), RMSE (regression); improvability
    compared_with: tuned and ensembled LightGBM, CatBoost, XGBoost, RealMLP, TabM, other TFMs
    measured_by: TabArena maintainers (several affiliated with Prior Labs, AutoGluon, RealMLP, TabICL)
    as_of: 2026-12-18
    noise: 95% CI per model (table above); 51 datasets
    cost: Kumo 2.39 s train and 0.253 s predict per 1k rows on GPU; CatBoost T+E 1346 s train and 0.344 s predict per 1k rows on CPU
  status: established for benchmark data
- claim: Kumo-Tabular is the strongest commercially usable model in its default setting
  sota:
    task: as above
    metric: as above
    compared_with: TabSil 1.5, TabICLv2, Mitra-v2, Inpriora, GBDTs (commercial flag true)
    measured_by: TabArena maintainers; BeyondArena Core2K figure from a third-party author's harness run
    as_of: 2026-12-18
    noise: Kumo 2015 (+143/-95) vs TabSil 1.5 1928 (+114/-71) overlap
    cost: as above
  status: promising, not established (lead over TabSil is within noise)
- claim: trees and tuned MLPs lead on large and grouped data
  sota:
    task: over 100k rows; grouped splits
    metric: BeyondArena Elo
    compared_with: TabICLv2, TabPFN-2.6, TabPFN-3, TabDPT
    measured_by: BeyondArena authors (overlap with TabArena maintainers and Prior Labs)
    as_of: arXiv v2, 2026-10-30
    noise: 22 large datasets; intervals plotted, numbers not tabulated in the passages read
    cost: not reported in the passages read
  status: established for the models tested; open for September to December 2026 models
```

## Costs, rules

- Batch inference compute for Kumo, estimated: 0.253 s per 1k rows at a median $2.45 per GPU-hour (getdeploying, seen via search, 2026-12-19) is about $0.17 per million rows. The benchmark's GPU may differ from the one priced, and single-row serving will cost far more. Latency at your context size: not measured.
- Market size, pricing of commercial TabPFN licences: unknown (not published).
- EU: if the use is Annex III high-risk (credit scoring, hiring, and so on), the Digital Omnibus (number Regulation (EU) 2026/1744, taken from a search summary and not found in the archived page) moved the application date to 2 December 2027. Accuracy, robustness and logging duties apply whichever model you pick. I did not check sector rules elsewhere (for example US bank model-risk guidance).

## Sources

Files are under `run/downloads/`. Hashes are the first 16 hex of sha256.

| Source | File | kind | grade | credibility | publisher_sells | tested_note |
|---|---|---|---|---|---|---|
| [TabArena leaderboard data](https://huggingface.co/spaces/TabArena/leaderboard) | lb_models.csv 5939624fcdff9280 and subset CSVs | repo (no better kind) | shared_benchmark | 0.75 | maintainers partly Prior Labs | maintainer-verified runs on 816 splits |
| [BeyondArena, arXiv 2606.30410v2](https://arxiv.org/pdf/2606.30410) | 2606.30410.pdf dde04280ec59b7ac | paper | self_reported | 0.55 | yes (Prior Labs authors) | authors' own benchmark, includes their own models |
| [TabArena paper, arXiv 2506.16791v4](https://arxiv.org/pdf/2506.16791) | 2506.16791.pdf 8853fd1a1eb09ee7 | paper | self_reported | 0.55 | yes | protocol, metrics, IID-only scope |
| [NVIDIA Kumo Tabular release](https://huggingface.co/blog/nvidia/kumo-tabular) | kumo_blog.html b881e8f092586060 | vendor | n/a | 0.50 | yes | used for limits and training ranges, not ranking |
| [Kumo LICENSE](https://huggingface.co/nvidia/Kumo-Tabular) | kumo_license.txt 44b43ed7b8e0f987 | vendor | n/a | 0.60 | yes | licence text itself |
| [TabSil README](https://github.com/Aiden-Jeon/tabsil) | tabsil.md 559b0c50272c25c8 | repo | self_reported | 0.30 | no | author's own runs |
| [TabPFN-4 announcement](https://priorlabs.ai/blog-posts/tabpfn-4) | pl_blog.html 1611e4e185e06b20 | vendor_blog | asserted | 0.35 | yes | vendor's chart on a benchmark it co-authors |
| [Prior Labs pricing](https://priorlabs.ai/pricing) | pl_pricing.html 1b5c45d16fc8a8cc | vendor | n/a | 0.50 | yes | licence tiers |
| [Lewis Silkin on the AI Omnibus](https://www.lewissilkin.com/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo) | omnibus.html cbea333b97959dc0 | press | n/a | 0.60 | no | law firm summary; Official Journal text not read |

No source here is fully independent of a model vendor except the TabSil author (a competitor) and the law firm.

## Not established

- Any comparison on your data, row counts, latency budget or drift.
- A ranking among the top four TabArena models.
- Whether September to December 2026 models (Kumo, TabPFN-4, Causilo) close the large-data or temporal gap: only vendor or single-author evidence.
- Temporal-split numbers for Kumo-Tabular.
- Calibration and conformal coverage of the current models.
- Production reports (failures, post-mortems) for any 2026 foundation model: none found in one search.
- Licence terms of the non-commercial models, read in full.
- An independent reproduction of the leaderboard. I ran no models myself.
- No second reviewer checked this answer.
