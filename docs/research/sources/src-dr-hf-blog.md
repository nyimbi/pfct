# Open-source DeepResearch – Freeing our search agents

- locator-scope: archived extract for src-dr-hf-blog
- url: https://huggingface.co/blog/open-deep-research
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: ad66ec69ea77435f968e21cd52eba566d5176f970320b84f594385c022e7e91d
- raw: docs/research/sources/raw/src-dr-hf-blog.html | markdown: docs/research/sources/md/src-dr-hf-blog.md

## Passage 1
- locator: "GAIA results"

> ## Results 🏅 In our 24h+ reproduction sprint, we’ve already seen steady improvements in the performance of our agent on GAIA! We’ve quickly gone up from the previous SoTA with an open framework, around 46% for Magentic-One, to our current performance of 55.15% on the validation set. This bump in performance is due mostly to letting our agents write their actions in code! Indeed, when switching to a standard agent that writes actions in JSON instead of code, performance of the same setup is instantly degraded to 33% average on the validation set. Here is the final agentic system. We’ve set up a live demo here for you to try it out! However, this is only the beginning, and there are a lot of things to improve! Our open tools can be made better, the smolagents framework can also be tuned, and we’d love to explore the performance of better open models to support the agent.

## Passage 2
- locator: "Ablation"

> (2024), letting the agent express its actions in code has several advantages, but most notably that **code is specifically designed to express complex sequences of actions**. Consider this example given by Wang et al.: This highlights several advantages of using code: - Code actions are **much more concise**than JSON.- Need to run 4 parallel streams of 5 consecutive actions ? In JSON, you would need to generate 20 JSON blobs, each in their separate step; in Code it’s only 1 step. - On average, the paper shows that Code actions require 30% fewer steps than JSON, which amounts to an equivalent reduction in the tokens generated. Since LLM calls are often the dimensioning cost of agent systems, it means your agent system runs are ~30% cheaper.

## Claim

## Results 🏅 In our 24h+ reproduction sprint, we’ve already seen steady improvements in the performance of our agent on GAIA! We’ve quickly gone up from the previous SoTA with an open framework, around 46% for Magentic-One, to our current performance of 55.15% on the validation set. This bump in per

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
