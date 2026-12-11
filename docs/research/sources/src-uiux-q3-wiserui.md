# Do MLLMs Capture How Interfaces Guide User Behavior? A Benchmark for Multimodal UI/UX Design Understanding (WiserUI-Bench)

- locator-scope: archived extract for src-uiux-q3-wiserui
- url: https://arxiv.org/html/2505.05026v4
- fetched: 2026-12-11
- published: 2025-05 (v1); v4 2026-01; ACL 2026
- tier: T2 | kind: review | credibility: 0.8
- models and dates: o1, GPT-4o (2024-08-06), Claude 3.5 Sonnet (2024-06-20), Qwen2.5-VL 7B/32B, InternVL-2.5 8B/38B, LLaVA variants; 300 A/B-tested UI pairs
- sha256: 876b56020352923f1676976ade2ca31efa58bf30c8b640a0bff2b3ff4441b290
- raw: docs/research/sources/raw/src-uiux-q3-wiserui.html | markdown: docs/research/sources/md/src-uiux-q3-wiserui.md

## Passage 1
- locator: "§5.1.2 Table 2, row Claude 3.5 Sonnet (FA, SA, AA, CA)"

> | Claude 3.5 Sonnet | 26.11 | 86.67 | 56.39 | 24.22 | 56.67 | 22.67 | 57.59 | 29.96 | 51.70 | 12.24 | 57.87 | 28.24 |

## Passage 2
- locator: "§5.1.2 Results, Overall Performance"

> Table 2 summarizes model performance on the UI/UX design selection task. Most AA scores hover only slightly above the 50% random baseline for a binary choice. Moreover, they are inflated by strong position bias, especially in proprietary models and the Qwen2.5-VL family, which tend to pick the second image. When we examine CA, the order-invariant metric, performance drops back to near-random levels. Interestingly, Qwen2.5-VL-32B and InternVL-2.5-38B score slightly higher than proprietary models on CA, but still fall short of being adequate. Contrary to expectations, o1 shows the strongest bias and a lower CA than GPT-4o, suggesting that self-reasoning of o1 does not transfer well to this task. Smaller (7B/8B) models perform significantly worse than larger ones, confirming the scaling trend. Overall, existing MLLMs struggle to consistently predict the more effective UI/UX design in real-world UI pairs.

## Passage 3
- locator: "§5.1.2 Effect of Reasoning Strategies"

> We additionally evaluate various reasoning strategies on GPT-4o and Claude 3.5 Sonnet to assess their effectiveness, including Contrastive Chain-of-Thought (CoCoT) (Zhang et al., 2024), Self-Refine (Madaan et al., 2023), Duty-Distinct Chain-of-Thought (DDCoT) (Zheng et al., 2023), and Multi-Agent Debate (MAD) (Liang et al., 2024; Du et al., 2023). For MAD, we stop and moderate the debate after the first (R1) and third (R3) rounds. As shown in Table 3, AA scores remain similar to or below the zero-shot setting, while CA scores often surpass it, especially for MAD (R1) across models, DDCoT on GPT-4o, and CoCoT on Claude 3.5 Sonnet. This gain is mainly due to reduced position bias, enabling more consistent decisions regardless of input order. MAD (R1) performs well by generating and moderating conflicting perspectives, which suits this human behavior pattern-driven task, benefiting from multi-perspective reasoning. However, excessive internal debate may hurt performance, as seen in the drop with MAD (R3).

## Passage 4
- locator: "§5.1.1 Evaluation Metrics"

> We report model accuracies across input-order variations of each UI image pair, reflecting the multi-image input setting. Specifically, we report: (1) First Accuracy (FA), when the more effective UI/UX design is presented first in the input; (2) Second Accuracy (SA), when it is presented second; and (3) Average Accuracy (AA), the mean of FA and SA, reflecting overall correctness. Finally, we compute (4) Consistent Accuracy (CA), which checks whether the model selects the same, correct UI across both input orders of each pair. This metric isolates the model’s core visual reasoning ability by ensuring that its choices are based on content rather than position bias, a well-known issue in pairwise comparison settings (Wang et al., 2025b; Zhang et al., 2023). (Random guessing yields a CA of 25%: since there’s a 50% chance of being correct in each order.) All evaluations are conducted over three independent runs, and we report the averaged results. Experiment details, including the prompts, are provided in Appendix B.2.

## Claim

Asked which of two real UI variants won its A/B test, frontier MLLMs are near chance once order is controlled (order-consistent accuracy 15 to 35% against a 25% random baseline), and their apparent 56 to 60% accuracy is inflated by a strong preference for the second image.

## Stop

Covers conversion-style behavioural outcomes of small UI changes, not aesthetics or usability; models are 2024 to early 2025; A/B winners are a noisy ground truth with unknown effect sizes.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
