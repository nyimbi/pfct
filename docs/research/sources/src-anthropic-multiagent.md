# Building multi-agent systems: when and how to use them

- locator-scope: archived extract for src-anthropic-multiagent
- url: https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them
- fetched: 2026-12-10
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: d4353babbb20ec1c009ce006468e2567ebbfd50a147dbada19a32f44bdf096f9
- raw: docs/research/sources/raw/src-anthropic-multiagent.html | markdown: docs/research/sources/md/src-anthropic-multiagent.md

## Passage 1
- locator: "The case for starting with a single agent"

> We've observed teams build elaborate multi-agent systems with separate agents for planning, execution, review, and iteration, only to discover that they suffered from lost context at each handoff and spent more tokens coordinating than executing. In our testing, multi-agent implementations typically use 3-10x more tokens than single-agent approaches for equivalent tasks. This overhead stems from duplicating context across agents, coordination messages between agents, and summarizing results for handoffs.

## Passage 2
- locator: "What is a multi-agent system?"

> After building multi-agent systems and working with teams deploying them in production, we've identified three situations where multiple agents consistently outperform a single agent: when context pollution degrades performance, when tasks can run in parallel, and when specialization improves tool selection or task focus. Outside these situations, the coordination costs typically exceed the benefits. See when to fold subagents back into the main agent loop.

## Claim

Multi-agent architectures pay off under context pollution, parallelizable subtasks, and specialization, and otherwise cost 3-10x the tokens of a single agent.

## Stop

Deployment experience from one vendor's agent platform; the token multiplier is their observed range, not a universal constant.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
