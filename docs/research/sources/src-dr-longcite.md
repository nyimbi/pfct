# LongCite: Enabling LLMs to Generate Fine-grained Citations in Long-Context QA

- locator-scope: archived extract for src-dr-longcite
- url: https://arxiv.org/abs/2409.02897
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 99171ebc005196c2dc2bfe7a2ef582cf4b03c1e3c1695094f94e1432163375ea
- raw: docs/research/sources/raw/src-dr-longcite.html | markdown: docs/research/sources/md/src-dr-longcite.md

## Passage 1
- locator: "Judge agreement (Table 7)"

> | Model | Human scores | GPT-4o scores | ALCE scores | |||||| |---|---|---|---|---|---|---|---|---|---| | R | P | F1 | R | P | F1 | R | P | F1 | | | GLM-4 | 61.2 | 67.5 | 60.2 | 47.6 | 53.9 | 47.1 | 46.1 | 29.1 | 30.8 | | LongCite-8B | 79.6 | 88.9 | 82.6 | 62.0 | 79.7 | 67.4 | 59.6 | 39.5 | 42.0 | | LongCite-9B | 72.8 | 84.2 | 75.8 | 57.6 | 78.1 | 63.6 | 64.2 | 45.1 | 47.1 | | Method | Citation recall | Citation precision | || |---|---|---|---|---| | Kappa () | Acc | Kappa () | Acc | | | GPT-4o | 0.544/0.593* | 75.0/80.2* | 0.655 | 88.8 | | ALCE | 0.247* | 64.7* | 0.146 | 47.4 | ### 4.3 Human Evaluation To verify that our automatic evaluation of citation quality using GPT-4o correlates with human judgment, we conduct a human evaluation on three models: GLM-4, LongCite-8B, and LongCite-9B. Specifically, we anonymized their responses on LongBench-Chat, including 150 responses, 1,064 statements, and 909 citations in total, and manually annotated the citation recall and precision following the same standard as GPT-4o evaluation.

## Passage 2
- locator: "Judge accuracy"

> | Model | Human scores | GPT-4o scores | ALCE scores | |||||| |---|---|---|---|---|---|---|---|---|---| | R | P | F1 | R | P | F1 | R | P | F1 | | | GLM-4 | 61.2 | 67.5 | 60.2 | 47.6 | 53.9 | 47.1 | 46.1 | 29.1 | 30.8 | | LongCite-8B | 79.6 | 88.9 | 82.6 | 62.0 | 79.7 | 67.4 | 59.6 | 39.5 | 42.0 | | LongCite-9B | 72.8 | 84.2 | 75.8 | 57.6 | 78.1 | 63.6 | 64.2 | 45.1 | 47.1 | | Method | Citation recall | Citation precision | || |---|---|---|---|---| | Kappa () | Acc | Kappa () | Acc | | | GPT-4o | 0.544/0.593* | 75.0/80.2* | 0.655 | 88.8 | | ALCE | 0.247* | 64.7* | 0.146 | 47.4 | ### 4.3 Human Evaluation To verify that our automatic evaluation of citation quality using GPT-4o correlates with human judgment, we conduct a human evaluation on three models: GLM-4, LongCite-8B, and LongCite-9B. Specifically, we anonymized their responses on LongBench-Chat, including 150 responses, 1,064 statements, and 909 citations in total, and manually annotated the citation recall and precision following the same standard as GPT-4o evaluation.

## Claim

LongCite: GPT-4o-as-judge agrees with humans on citation precision at kappa 0.655 / 88.8% accuracy, far above the NLI checker (kappa 0.146) — checker choice changes measured rankings.

## Stop

LongCite proposes both a system and its judge; gains are checker-relative and the paper's own tables show scorer-dependent rankings.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
