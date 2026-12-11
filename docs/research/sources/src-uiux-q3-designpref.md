# DesignPref: Capturing Personal Preferences in Visual Design Generation

- locator-scope: archived extract for src-uiux-q3-designpref
- url: https://arxiv.org/html/2511.20513v1
- fetched: 2026-12-11
- published: 2025-11
- tier: T2 | kind: review | credibility: 0.8
- models and dates: 20 professional designers, 12,000 pairwise UI comparisons; judges GPT-5, Gemini-2.5-Pro, Qwen3-VL 30B and 235B, UIClip
- sha256: 47babded53002bb1178a9cfefc0e57c5903cd500a56487cc300a846071f53614
- raw: docs/research/sources/raw/src-uiux-q3-designpref.html | markdown: docs/research/sources/md/src-uiux-q3-designpref.md

## Passage 1
- locator: "Abstract"

> Generative models, such as large language models and text-to-image diffusion models, are increasingly used to create visual designs like user interfaces (UIs) and presentation slides. Finetuning and benchmarking these generative models have often relied on datasets of human-annotated design preferences. Yet, due to the subjective and highly personalized nature of visual design, preference varies widely among individuals. In this paper, we study this problem by introducing DesignPref, a dataset of 12k pairwise comparisons of UI design generation annotated by 20 professional designers with multi-level preference ratings. We found that among trained designers, substantial levels of disagreement exist (Krippendorff’s alpha = 0.25 for binary preferences). Natural language rationales provided by these designers indicate that disagreements stem from differing perceptions of various design aspect importance and individual preferences. With DesignPref, we demonstrate that traditional majority-voting methods for training aggregated “judge” models often do not accurately reflect individual preferences. To address this challenge, we investigate multiple personalization strategies, particularly fine-tuning or incorporating designer-specific annotations into RAG pipelines. Our results show that personalized models consistently outperform aggregated baseline models in predicting individual designers’ preferences, even when using 20 times fewer examples. Our work provides the first dataset to study personalized visual design evaluation and support future research into modeling individual design taste.

## Passage 2
- locator: "§1 Introduction, dataset and findings"

> To better support visual design personalization, we introduce DesignPref, a dataset of 12,000 pairwise comparisons over generative UI designs, each with binary and four-class preference ratings from one of 20 professional graphic designers. Analysis reveals substantial disagreement across trained designers (Krippendorff’s alpha = 0.25 for binary preferences). 28.5% of comparisons have 96% or more pair-wise disagreement rate. We further collect the rationale on top of pairs that raise highly divergent preferences. Our results show that designers can have different preferences on color contrast (dark or bright), how dense the screen should be (detailed vs simple), or how strongly hierarchy is marked. To show the utility of individual design preference data in improving model performance, we conduct several experiments. We show that finetuning an existing design assessment model [59] on a designer’s individual labels leads to better preference prediction accuracy and rating correlation than the same model trained on a 20 times larger aggregated dataset. We conduct a similar experiment with an existing RAG-based UI assessment system [10] and show similar improvements when retrieving from a smaller, personalized pool of examples.

## Passage 3
- locator: "§5 Table, baseline row GPT-5 zero-shot"

> | GPT-5 (zero-shot) | 57.70 | 31.35 | 0.216 | |

## Claim

Professional designers disagree substantially on which of two generated UIs is better (Krippendorff's alpha 0.25), 2025 frontier judges predict an individual designer's choice only 55 to 59% of the time, and a few of that person's own labelled examples help more than 20 times as many pooled ones.

## Stop

Pairs come from similar generators, so gaps are small; individual rather than consensus preference; no task performance measure.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion.
