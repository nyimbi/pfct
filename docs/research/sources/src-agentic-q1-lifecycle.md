# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-lifecycle
- url: https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 62b7546db8fe8b62a2d17716921e2a08e3b3319def35702162fb9ef3756b2296
- raw: docs/research/sources/raw/src-agentic-q1-lifecycle.md | markdown: docs/research/sources/md/src-agentic-q1-lifecycle.md

## Passage 1
- locator: "Main text"

> | Category | Capability | Description | | - | - | - | | Client | `roots` | Ability to provide filesystem [roots](https://modelcontextprotocol.io/specification/2025-11-25/client/roots.md) | | Client | `sampling` | Support for LLM [sampling](https://modelcontextprotocol.io/specification/2025-11-25/client/sampling.md) requests | | Client | `elicitation` | Support for server [elicitation](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation.md) requests | | Client | `tasks` | Support for [task-augmented](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks.md) client requests | | Client | `experimental` | Describes support for non-standard experimental features | | Server | `prompts` | Offers [prompt templates](https://modelcontextprotocol.io/specification/2025-11-25/server/prompts.md) | | Server | `resources` | Provides readable [resources](h

## Passage 2
- locator: "Detail passage"

> ```json theme={null} { "jsonrpc": "2.0", "id": 1, "result": { "protocolVersion": "2025-11-25", "capabilities": { "logging": {}, "prompts": { "listChanged": true }, "resources": { "subscribe": true, "listChanged": true }, "tools": { "listChanged": true }, "tasks": { "list": {}, "cancel": {}, "requests": { "tools": { "call": {} } } } }, "serverInfo": { "name": "ExampleServer", "title": "Example Server Display Name", "version": "1.0.0", "description": "An example MCP server providing tools and resources", "icons": [ { "src": "https://example.com/server-icon.svg", "mimeType": "image/svg+xml", "sizes": ["any"] } ], "websiteUrl": "https://example.com/server" }, "instructions": "Optional instructions for the client" } } ```

## Claim

| Category | Capability | Description | | - | - | - | | Client | `roots` | Ability to provide filesystem [roots](https://modelcontextprotocol.io/specification/2025-11-25/client/roots.md) | | Client | `sampling` | Support for LLM [sampling](https://modelcontextprotocol.io/specification/2025-11-25/client/sampling.md) req

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
