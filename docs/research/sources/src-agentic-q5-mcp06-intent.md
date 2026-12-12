# layout: col-sidebar

- locator-scope: archived extract for src-agentic-q5-mcp06-intent
- url: https://raw.githubusercontent.com/OWASP/www-project-mcp-top-10/main/2025/MCP06-2025%E2%80%93Intent-Flow-Subversion.md
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: b8af55de6ee7c3387a18e0c0538a2076a9151b1fcce109bb048d179f1be276c6
- raw: docs/research/sources/raw/src-agentic-q5-mcp06-intent.md | markdown: docs/research/sources/md/src-agentic-q5-mcp06-intent.md

## Passage 1
- locator: "Main text"

> ### References & Further Reading - [GitHub MCP Exploited: Accessing Private Repositories via MCP](https://invariantlabs.ai/blog/mcp-github-vulnerability) — Invariant Labs disclosure of intent subversion via tool poisoning in GitHub MCP server - [Protecting Against Indirect Injection Attacks in MCP](https://developer.microsoft.com/blog/protecting-against-indirect-injection-attacks-mcp) — Microsoft's defense patterns for indirect prompt injection in MCP - [Model Context Protocol Has Prompt Injection Security Problems](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection/) — Simon Willison's analysis of prompt injection as an inherent MCP risk - [Poison Everywhere: No Output from Your MCP Server Is Safe](https://www.cyberark.com/resources/threat-research-blog/poison-everywhere-no-output-from-your-mcp-server-is-safe) — CyberArk on output-based intent subversion vectors - [We Built the S

## Passage 2
- locator: "Detail passage"

> 1. **Intent Flow Integrity & Semantic Anchoring** * Explicitly "anchor" the user's original goal in the system prompt. At every planning step, require the model to output a relevance score comparing the next action to that original anchor. * Implement a **Policy Decision Point (PDP)** that checks proposed tool calls against a whitelist of "Goal-Aligned Actions" (e.g., if the user intent is "Read," the agent is blocked from "Delete" or "Write" tool calls).

## Claim

### References & Further Reading - [GitHub MCP Exploited: Accessing Private Repositories via MCP](https://invariantlabs.ai/blog/mcp-github-vulnerability) — Invariant Labs disclosure of intent subversion via tool poisoning in GitHub MCP server - [Protecting Against Indirect Injection Attacks in MCP](https://developer.mi

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
