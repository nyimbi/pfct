# MIPROv2 vs GEPA in DSPy: Which Prompt Optimizer Wins

- locator-scope: archived extract for src-gepa-compare
- url: https://particula.tech/blog/dspy-gepa-vs-miprov2-automatic-prompt-optimization
- fetched: 2026-12-10
- tier: T3 | kind: press | credibility: 0.45
- sha256: b3063b36a7c956244abc36a14bef9ceb9729a1615f46e579be7785fc097648d8
- raw: docs/research/sources/raw/src-gepa-compare.html | markdown: docs/research/sources/md/src-gepa-compare.md

## Passage 1
- locator: "On this page"

> GEPA, short for Genetic-Pareto, was accepted as an ICLR 2026 Oral and ships as an open-source optimizer built on the DSPy framework. The headline numbers are hard to ignore. On Qwen3-8B, GEPA outperforms the reinforcement-learning method GRPO by up to 20% while using up to 35x fewer rollouts, and it beats the prior leading prompt optimizer, MIPROv2, by over 10%. It does this not with policy gradients or weight updates but with natural-language reflection: it reads why a prompt failed, in plain English, and rewrites it.

## Passage 2
- locator: "Benchmarks: GEPA vs GRPO and vs MIPROv2"

> Read the GRPO comparison carefully, because the rollout efficiency is the real story. Beating GRPO by 20% would be notable on its own. Beating it by 20% while using up to 35x fewer rollouts means GEPA reaches better prompts at a fraction of the compute. GRPO in the benchmark used 24,000 rollouts; GEPA hit optimal scores on several tasks with 678. That is not an incremental efficiency win, it is a different cost class.

## Claim

GEPA beats MIPROv2 by over 10% using up to 35x fewer rollouts on reported benchmarks, and suits feedback-rich metrics with 20-100 examples.

## Stop

Secondary practitioner comparison; headline percentages are reported claims requiring primary-source verification before load-bearing use.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
