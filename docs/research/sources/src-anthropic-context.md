# Effective context engineering for AI agents

- locator-scope: archived extract for src-anthropic-context
- url: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
- fetched: 2026-12-10
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: d560f6131b5e6c3f7ec34a7084aa959fab7d6a8c2276e56cdb2ecb86c08b5cf5
- raw: docs/research/sources/raw/src-anthropic-context.html | markdown: docs/research/sources/md/src-anthropic-context.md

## Passage 1
- locator: "Why context engineering is important to building capable agents"

> Despite their speed and ability to manage larger and larger volumes of data, we’ve observed that LLMs, like humans, lose focus or experience confusion at a certain point. Studies on needle-in-a-haystack* *style benchmarking have uncovered the concept of context rot: as the number of tokens in the context window increases, the model’s ability to accurately recall information from that context decreases.

## Passage 2
- locator: "Why context engineering is important to building capable agents"

> While some models exhibit more gentle degradation than others, this characteristic emerges across all models. Context, therefore, must be treated as a finite resource with diminishing marginal returns. Like humans, who have limited working memory capacity, LLMs have an “attention budget” that they draw on when parsing large volumes of context. Every new token introduced depletes this budget by some amount, increasing the need to carefully curate the tokens available to the LLM.

## Claim

Context must be curated as a finite attention budget; the smallest high-signal token set, externalized to files and retrieved just-in-time, outperforms maximal context.

## Stop

Anthropic's own engineering guidance for its models; token economics and context behaviour are model-dependent and do not transfer unchanged to other providers.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
