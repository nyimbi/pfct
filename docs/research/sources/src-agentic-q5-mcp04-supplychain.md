# layout: col-sidebar

- locator-scope: archived extract for src-agentic-q5-mcp04-supplychain
- url: https://raw.githubusercontent.com/OWASP/www-project-mcp-top-10/main/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering.md
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: 89c6921309eda354b795327a7668b2ac0b7851287706443502026f9bfb124b67
- raw: docs/research/sources/raw/src-agentic-q5-mcp04-supplychain.md | markdown: docs/research/sources/md/src-agentic-q5-mcp04-supplychain.md

## Passage 1
- locator: "Main text"

> #### Scenario 4 — Dependency Confusion An attacker publishes a dependency to a public registry with the same name as an internal MCP plugin. Because developers rely on default resolution behavior, their agents pull the attacker’s version giving attackers execution access.

## Passage 2
- locator: "Detail passage"

> ### References & Further Reading * [https://genai.owasp.org/llmrisk/llm032025-supply-chain/](https://genai.owasp.org/llmrisk/llm032025-supply-chain/) * [https://atlas.mitre.org/techniques/AML.T0010](https://atlas.mitre.org/techniques/AML.T0010)

## Claim

#### Scenario 4 — Dependency Confusion An attacker publishes a dependency to a public registry with the same name as an internal MCP plugin. Because developers rely on default resolution behavior, their agents pull the attacker’s version giving attackers execution access.

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
