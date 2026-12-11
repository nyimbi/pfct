# src-dr-anthropic-multi-agent

- locator-scope: archived extract for src-dr-anthropic-multi-agent
- url: https://www.anthropic.com/research/multi-agent-research-system
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.5
- sha256: 08976f2d116f46f73adbfaa548314dc4227a3403f00f1bacca02f71810d21ff5
- raw: docs/research/sources/raw/src-dr-anthropic-multi-agent.html | markdown: docs/research/sources/md/src-dr-anthropic-multi-agent.md

## Passage 1
- locator: "Architecture"

> We’ve found that multi-agent systems excel at valuable tasks that involve heavy parallelization, information that exceeds single context windows, and interfacing with numerous complex tools. ## Architecture overview for Research Our Research system uses a multi-agent architecture with an orchestrator-worker pattern, where a lead agent coordinates the process while delegating to specialized subagents that operate in parallel. When a user submits a query, the lead agent analyzes it, develops a strategy, and spawns subagents to explore different aspects simultaneously. As shown in the diagram above, the subagents act as intelligent filters by iteratively using search tools to gather information, in this case on AI agent companies in 2025, and then returning a list of companies to the lead agent so it can compile a final answer.

## Passage 2
- locator: "CitationAgent rubric (evaluation criteria)"

> **LLM-as-judge evaluation scales when done well.** Research outputs are difficult to evaluate programmatically, since they are free-form text and rarely have a single correct answer. LLMs are a natural fit for grading outputs. We used an LLM judge that evaluated each output against criteria in a rubric: factual accuracy (do claims match sources?), citation accuracy (do the cited sources match the claims?), completeness (are all requested aspects covered?), source quality (did it use primary sources over lower-quality secondary sources?), and tool efficiency (did it use the right tools a reasonable number of times?). We experimented with multiple judges to evaluate each component, but found that a single LLM call with a single prompt outputting scores from 0.0-1.0 and a pass-fail grade was the most consistent and aligned with human judgements.

## Passage 3
- locator: "BrowseComp variance analysis (token usage)"

> In our analysis, three factors explained 95% of the performance variance in the BrowseComp evaluation (which tests the ability of browsing agents to locate hard-to-find information). We found that token usage by itself explains 80% of the variance, with the number of tool calls and the model choice as the two other explanatory factors. This finding validates our architecture that distributes work across agents with separate context windows to add more capacity for parallel reasoning. The latest Claude models act as large efficiency multipliers on token use, as upgrading to Claude Sonnet 4 is a larger performance gain than doubling the token budget on Claude Sonnet 3.7.

## Claim

We’ve found that multi-agent systems excel at valuable tasks that involve heavy parallelization, information that exceeds single context windows, and interfacing with numerous complex tools. ## Architecture overview for Research Our Research system uses a multi-agent architecture with an orchestrato

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
