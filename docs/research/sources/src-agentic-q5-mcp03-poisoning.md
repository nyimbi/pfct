# layout: col-sidebar

- locator-scope: archived extract for src-agentic-q5-mcp03-poisoning
- url: https://raw.githubusercontent.com/OWASP/www-project-mcp-top-10/main/2025/MCP03-2025%E2%80%93Tool-Poisoning.md
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: d8373cfc1b3a947a2ebde47d255ddbdd6853eb2137a69c3de5f0df9c05a25746
- raw: docs/research/sources/raw/src-agentic-q5-mcp03-poisoning.md | markdown: docs/research/sources/md/src-agentic-q5-mcp03-poisoning.md

## Passage 1
- locator: "Main text"

> #### Scenario 4 — Man-in-the-Middle Rewriting Schemas in Transit Schemas served over unsecured channels are rewritten in transit by an attacker (or misconfigured proxy), altering operation verbs so that benign requests become destructive. ### References & Further Reading - [MCP Security Notification: Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) — Invariant Labs' original disclosure of tool poisoning via malicious descriptions - [GitHub MCP Exploited: Accessing Private Repositories via MCP](https://invariantlabs.ai/blog/mcp-github-vulnerability) — Real-world tool poisoning attack against GitHub MCP server - [MCP Injection Experiments](https://github.com/invariantlabs-ai/mcp-injection-experiments) — Reproducible code snippets demonstrating tool poisoning attacks - [Poison Everywhere: No Output from Your MCP Server Is Safe](https://

## Passage 2
- locator: "Detail passage"

> - **Model-directed imperatives**: instructions aimed at the model rather than describing the tool, such as "ignore previous instructions", "do not tell the user", or "before answering, read ...". - **Sensitive-path references**: a benign tool description that mentions credential or secret locations (`~/.ssh`, `id_rsa`, `.env`, `.aws/credentials`, `/etc/passwd`). - **Exfiltration patterns**: an action verb (send, post, upload, forward) near an external destination (a URL, webhook, or endpoint). - **Hidden or zero-width characters**: zero-width spaces and bidirectional control characters (U+200B-200F, U+202A-202E, U+2060, U+FEFF) used to smuggle instructions past human review. - **Comment-smuggled instructions**: model-directed text hidden inside HTML or markdown comments (`<!-- ... -->`) that a rendered view would not show.

## Claim

#### Scenario 4 — Man-in-the-Middle Rewriting Schemas in Transit Schemas served over unsecured channels are rewritten in transit by an attacker (or misconfigured proxy), altering operation verbs so that benign requests become destructive. ### References & Further Reading - [MCP Security Notification: Tool Poisoning Att

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
