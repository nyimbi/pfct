# Can LLM Agents Simulate Multi-Turn Human Behavior? Evidence from Real Online Customer Behavior Data

- locator-scope: archived extract for src-uiux-q3-shopping-sim
- url: https://arxiv.org/html/2503.20749v8
- fetched: 2026-12-11
- published: 2025-03 (v1); ACL 2026
- tier: T2 | kind: review | credibility: 0.8
- models and dates: Claude 3 to 3.7 Sonnet, DeepSeek-R1, Llama, Qwen2.5, Mistral; fine-tuned Qwen2.5-7B; 31,865 real sessions, 230,965 actions
- sha256: ff9e87a7e87fc148c719dfa92ab0ec0746aeb8e6bb996cb3382af6ad8e1bff7c
- raw: docs/research/sources/raw/src-uiux-q3-shopping-sim.html | markdown: docs/research/sources/md/src-uiux-q3-shopping-sim.md

## Passage 1
- locator: "Abstract"

> Recent research shows that LLM Agents can generate “believable” human behaviors via prompt-only methods, and such agents have been increasingly adopted in downstream applications. However, existing evaluation of these agents only focuses on qualitative believability (whether human raters think they are accurate), leaving open questions of whether LLM agents can accurately generate step-by-step actions mimicking a particular human’s behavior in a multi-turn interaction task. In this work, we take shopping as a case study and present the first large-scale quantitative evaluation of state-of-the-art LLMs’ ability to accurately simulate human behavior. Using real-world data from 31,865 online shopping sessions containing 230,965 user actions, our evaluation reveals that prompt-based LLMs (DeepSeek-R1, Llama, Claude) achieve only 11.86% accuracy in generating human actions, highlighting a substantial gap in actual behavioral accuracy. Through experiments, we also showcase that strategies as simple as fine-tuning LLMs on real human click-through data augmented with synthesized reasoning traces can greatly enhance models’ performance. The fine-tuned Qwen2.5-7B achieves 17.26% action generation accuracy and 33.86% F1 score on final purchase prediction, representing substantial improvements of 5.4% and 13.85% over prompt-only baselines. This work establishes the first rigorous benchmark for human behavior simulation and provides actionable insights for developing more accurate LLM agents for future downstream applications.

## Passage 2
- locator: "§5 Results, Table of action generation accuracy, row Claude 3.5 Sonnet v2"

> | Claude 3.5 Sonnet v2 | 11.69% | - | -0.17% | 18.54% | - | -1.47% |

## Passage 3
- locator: "§1 Introduction, fine-tuning paragraph"

> Beyond evaluation, our dataset uniquely positions us to fine-tune LLMs to enhance their accuracy in behavior simulation tasks. While prior work has primarily relied on prompt-based approaches, we show that simply fine-tuning the model on user click-through data yields significantly better accuracy in action generation and session outcome prediction. Furthermore, drawing inspiration from reasoning-augmented modeling DeepSeek-AI et al. (2025), we hypothesize that exposing models to intermediate reasoning traces–even if synthetically generated–can enhance their ability to simulate human behavior. To test this hypothesis, we augment our dataset with synthesized reasonings from action traces using Claude 3.5 Sonnet and fine-tune models using this augmented data (context, action, reasoning triplets) to learn how to generate not only accurate actions but also the underlying reasoning. Our results show that this reasoning-augmented fine-tuning further boosts model performance, highlighting the importance of modeling not just what humans do, but also why they do it. Taken together, our results provide the first quantitative evidence that out-of-the-box LLMs cannot accurately simulate action-level human behavior in realistic settings, and our ablation and error analyses provide insights to support future research.

## Claim

Prompted LLM agents reproduce a real shopper's next action about 12% of the time at best (Claude 3.5 Sonnet v2: 11.69%), and fine-tuning on real click data with synthesized reasoning raises a 7B model only to 17.26%.

## Stop

Next-action prediction for specific individuals on one shopping site; does not test whether simulated users find the same usability problems as real ones in aggregate.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
