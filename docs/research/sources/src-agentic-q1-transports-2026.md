# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-transports-2026
- url: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: c146222ea437e5ff273b1952ec2d57d79022bfbcf2153b068656f644bdbb9ac2
- raw: docs/research/sources/raw/src-agentic-q1-transports-2026.md | markdown: docs/research/sources/md/src-agentic-q1-transports-2026.md

## Passage 1
- locator: "Main text"

> Custom transports that run over a reliable bidirectional byte stream (e.g., Unix domain sockets or TCP) **SHOULD** reuse the [stdio framing](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio.md) rather than defining a new one: the stdio binding is just newline-delimited JSON-RPC over a byte stream, and only its process-lifecycle rules are specific to standard streams.

## Passage 2
- locator: "Detail passage"

> Implementers who choose to support custom transports **MUST** preserve the JSON-RPC message format, the [message patterns](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns.md), and the per-request metadata model. Custom transports **SHOULD** document their connection establishment, message framing, and cancellation patterns to aid interoperability.

## Claim

Custom transports that run over a reliable bidirectional byte stream (e.g., Unix domain sockets or TCP) **SHOULD** reuse the [stdio framing](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio.md) rather than defining a new one: the stdio binding is just newline-delimited JSON-RPC over a byt

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
