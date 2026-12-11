# AUV-Bench: Aesthetic Understanding and Generation EValuation for User Interfaces

- locator-scope: archived extract for src-uiux-q3-auv-bench
- url: https://arxiv.org/html/2609.34854
- fetched: 2026-12-11
- published: 2026-09
- tier: T2 | kind: review | credibility: 0.8
- models and dates: 12 models incl. Claude Opus 5, GPT-5.6 Sol, Grok 4.6, Kimi-K3, Qwen3.7-Plus, Qwen3.8-Max; GPT-5.4 (2026-03-05) as calibrated judge; 1,395 executable web UIs rated by professional designers
- sha256: 2f90683baebc3d8f263c14792843c36af73b6faab5c3c9a93a01b7523d55e675
- raw: docs/research/sources/raw/src-uiux-q3-auv-bench.html | markdown: docs/research/sources/md/src-uiux-q3-auv-bench.md

## Passage 1
- locator: "Abstract"

> Multimodal foundation models are increasingly used for evaluating and generating user interfaces (UIs), often producing seemingly reasonable aesthetic judgments and visually plausible pages. However, under professional design scrutiny, their behavior can differ substantially from that of human designers. In professional design practice, designers rely on a systematic set of aesthetic principles that consistently guide judgment, diagnosis, repair, and creation. A coherent aesthetic capability should therefore connect aesthetic judgment with design actions. Existing evaluations, however, typically assess these abilities in isolation, making it difficult to determine whether task-level success reflects a shared aesthetic understanding or merely fragmented task-specific competence. To address this gap, we introduce AUV-Bench, developed in collaboration with professional UI designers around 1,395 executable web interfaces and four tasks: aesthetic scoring, diagnosis, repair, and text-to-UI generation. The tasks share a pool of UIs and aesthetic principles, with diagnosis and repair further aligned on 660 controlled-degradation instances to enable instance-level analysis of judgment and action. Evaluation of 12 models reveals a capability imbalance: models show moderate agreement with professional designers in holistic aesthetic scoring, yet exact diagnosis-chain success peaks at only 24.7%. On the aligned diagnosis–repair cases, correct judgments and successful repairs do not consistently coincide, exposing a Judgment–Action Gap between identifying aesthetic problems and successfully acting on them. In open-ended generation, even leading models achieve only moderate aesthetic quality under human-calibrated evaluation. Overall, current models exhibit partial aesthetic competence, but still lack the fine-grained understanding and judgment–action coherence required for reliable UI design. Our code and dataset are available at https://github.com/yuu250/AUV_Bench.

## Passage 2
- locator: "Appendix, rating reliability (ICC)"

> Since the benchmark uses the mean of the retained expert ratings as its ground-truth score, we additionally examine the reliability of rating aggregation. On the UIs retaining all three valid ratings, we use a one-way random-effects intraclass correlation coefficient (ICC), which is appropriate for the rotating-rater setting. The single-rating reliability, ICC(1,1), ranges from 0.329 to 0.431 across dimensions, whereas the reliability of the average of three independent ratings, ICC(1,3), ranges from 0.596 to 0.694, with a macro-average of 0.637. These results show that aggregating multiple professional ratings improves score reliability relative to relying on a single designer, while fine-grained aesthetic assessment still retains non-negligible inter-expert variation.

## Passage 3
- locator: "Appendix E.1 Validation and Calibration of GPT-5.4"

> As shown in Table 10, the raw GPT-5.4 ratings exhibit moderate ranking agreement with professional designers, with a macro-average SRCC of 0.570. However, the raw ratings also show substantial systematic overestimation: the macro-average MAE is 0.950 and the mean signed error is . The bias is consistently positive across all eight dimensions, indicating that GPT-5.4 tends to assign more lenient numerical ratings than professional designers.

## Passage 4
- locator: "§5 Analysis, finding 1 on score sensitivity"

> ❶Current models’ aesthetic scores often fail to distinguish controlled changes in specific aesthetic attributes. We use the controlled degradation samples from Aesthetic Diagnosis to evaluate Qwen3.7-Plus and Qwen3.8-Max on aesthetic scoring. As shown in Figure 4 (a), for 83.5% and 86.4% of samples, respectively, the overall score remains unchanged after degradation, with average changes of only and . Even on dimensions directly corresponding to the injected defects, most scores remain unchanged. Qwen3.8-Max shows relatively higher local sensitivity: typography degradation reduces the corresponding score by on average, compared with for Qwen3.7-Plus, yet both changes remain small relative to the 1–5 scale. These results indicate that current models can respond to some local aesthetic changes, but their principle-level sensitivity remains weak and rarely propagates to overall aesthetic judgment.

## Claim

With 2026 models, holistic aesthetic scores rank UIs with moderate agreement with designers (SRCC about 0.55 to 0.57, against single-designer ICC of 0.33 to 0.43), but absolute scores are systematically lenient until calibrated on designer ratings, scores often do not move when a specific defect is injected, and exact principle-level diagnosis succeeds at most 24.7% of the time.

## Stop

Aesthetics only, on static renders of executable pages; controlled degradations rather than natural defects (though a blind check found them hard to tell apart); no usability or behaviour measure.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. Inline math is dropped by the converter.
