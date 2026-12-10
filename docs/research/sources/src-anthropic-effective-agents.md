# Building effective agents (Anthropic engineering)

- locator-scope: archived extract for src-anthropic-effective-agents
- url: https://www.anthropic.com/engineering/building-effective-agents
- fetched: 2026-12-10
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 8584137df2bd73b6fce8f4c71b10f3d5faf0f738730b435d0b8c7c1848c2cc0d
- raw: docs/research/sources/raw/src-anthropic-effective-agents.html | markdown: docs/research/sources/md/src-anthropic-effective-agents.md

## Passage 1
- locator: "What are agents?"

> "Agent" can be defined in several ways. Some customers define agents as fully autonomous systems that operate independently over extended periods, using various tools to accomplish complex tasks. Others use the term to describe more prescriptive implementations that follow predefined workflows. At Anthropic, we categorize all these variations as **agentic systems**, but draw an important architectural distinction between **workflows **and** agents**:

## Passage 2
- locator: "Workflow: Orchestrator-workers"

> **When to use this workflow:** This workflow is well-suited for complex tasks where you can’t predict the subtasks needed (in coding, for example, the number of files that need to be changed and the nature of the change in each file likely depend on the task). Whereas it’s topographically similar, the key difference from parallelization is its flexibility—subtasks aren't pre-defined, but determined by the orchestrator based on the specific input.

## Claim

Workflows (LLMs routed through predefined code paths) and agents (LLMs dynamically directing their own process) are distinct patterns; effective systems start simple and compose patterns such as prompt chaining, routing, parallelization, and evaluator-optimizer loops.

## Stop

Vendor engineering guidance from Anthropic's own customer work; pattern choice remains task-dependent.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
