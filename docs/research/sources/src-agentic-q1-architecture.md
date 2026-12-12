# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-architecture
- url: https://modelcontextprotocol.io/specification/2025-11-25/architecture/index.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: ca15b7a16748e80e119849f467abe6963b2c8a18b4d9feaa8c0781d6cebf8007
- raw: docs/research/sources/raw/src-agentic-q1-architecture.md | markdown: docs/research/sources/md/src-agentic-q1-architecture.md

## Passage 1
- locator: "Main text"

> * Implemented [server features](https://modelcontextprotocol.io/specification/2025-11-25/server.md) must be advertised in the server's capabilities * Emitting resource subscription notifications requires the server to declare subscription support * Tool invocation requires the server to declare tool capabilities * [Sampling](https://modelcontextprotocol.io/specification/2025-11-25/client/sampling.md) requires the client to declare support in its capabilities

## Passage 2
- locator: "Detail passage"

> 3. **Servers should not be able to read the whole conversation, nor "see into" other servers** * Servers receive only necessary contextual information * Full conversation history stays with the host * Each server connection maintains isolation * Cross-server interactions are controlled by the host * Host process enforces security boundaries

## Claim

* Implemented [server features](https://modelcontextprotocol.io/specification/2025-11-25/server.md) must be advertised in the server's capabilities * Emitting resource subscription notifications requires the server to declare subscription support * Tool invocation requires the server to declare tool capabilities * [Sam

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
