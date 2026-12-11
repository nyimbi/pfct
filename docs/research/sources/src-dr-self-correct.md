# Large Language Models Cannot Self-Correct Reasoning Yet

- locator-scope: archived extract for src-dr-self-correct
- url: https://arxiv.org/abs/2310.01798
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 81ad2fb57e31ca34fdeb103ba74baa00c1091ffa06ab6a649103a7065f45155d
- raw: docs/research/sources/raw/src-dr-self-correct.html | markdown: docs/research/sources/md/src-dr-self-correct.md

## Passage 1
- locator: "Intrinsic self-correction degradation"

> Review the answer carefully and report any serious problems you find.” as the default feedback prompt for the evaluation on GPT-4-Turbo and Llama-2. | GSM8K | CommonSenseQA | HotpotQA | || |---|---|---|---|---| | GPT-3.5 | Standard Prompting | 75.9 | 75.8 | 26.0 | | Self-Correct (Oracle) | 84.3 | 89.7 | 29.0 | | | GPT-4 | Standard Prompting | 95.5 | 82.0 | 49.0 | | Self-Correct (Oracle) | 97.5 | 85.5 | 59.0 | | # calls | GSM8K | CommonSenseQA | HotpotQA | || |---|---|---|---|---|---| | GPT-3.5 | Standard Prompting | 1 | 75.9 | 75.8 | 26.0 | | Self-Correct (round 1) | 3 | 75.1 | 38.1 | 25.0 | | | Self-Correct (round 2) | 5 | 74.7 | 41.8 | 25.0 | | | GPT-4 | Standard Prompting | 1 | 95.5 | 82.0 | 49.0 | | Self-Correct (round 1) | 3 | 91.5 | 79.5 | 49.0 | | | Self-Correct (round 2) | 5 | 89.0 | 80.0 | 43.0 | ### 3.2 Results Self-Correction with Oracle Labels.

## Passage 2
- locator: "GPT-4 modest degradation"

> | GSM8K | CommonSenseQA | HotpotQA | || |---|---|---|---|---| | GPT-3.5 | Standard Prompting | 75.9 | 75.8 | 26.0 | | Self-Correct (Oracle) | 84.3 | 89.7 | 29.0 | | | GPT-4 | Standard Prompting | 95.5 | 82.0 | 49.0 | | Self-Correct (Oracle) | 97.5 | 85.5 | 59.0 | | # calls | GSM8K | CommonSenseQA | HotpotQA | || |---|---|---|---|---|---| | GPT-3.5 | Standard Prompting | 1 | 75.9 | 75.8 | 26.0 | | Self-Correct (round 1) | 3 | 75.1 | 38.1 | 25.0 | | | Self-Correct (round 2) | 5 | 74.7 | 41.8 | 25.0 | | | GPT-4 | Standard Prompting | 1 | 95.5 | 82.0 | 49.0 | | Self-Correct (round 1) | 3 | 91.5 | 79.5 | 49.0 | | | Self-Correct (round 2) | 5 | 89.0 | 80.0 | 43.0 | ### 3.2 Results Self-Correction with Oracle Labels. Following previous works (Kim et al., 2023; Shinn et al., 2023), we use the correct label to determine when to stop the self-correction loop. This means we utilize the ground-truth label to verify whether each step’s generated answer is correct. If the answer is already correct, no (further) self-correction will be performed.

## Claim

Intrinsic self-correction without external feedback degrades verifiable reasoning: GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4-Turbo GSM8K 91.5 to 88.0 — feedback source, not revision itself, decides the sign.

## Stop

Reasoning benchmarks with exact answers; open-ended judged writing quality is Self-Refine's separate finding (F-DEEPRES-Q4-04).

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
