# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-pagination
- url: https://modelcontextprotocol.io/specification/2025-11-25/server/utilities/pagination.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 6c1e106b5d4eca8dc040871d0f5f3c8f86441c0a344d8793009aabe8a6d62d06
- raw: docs/research/sources/raw/src-agentic-q1-pagination.md | markdown: docs/research/sources/md/src-agentic-q1-pagination.md

## Passage 1
- locator: "Main text"

> 3. Clients **MUST** treat cursors as opaque tokens: * Don't make assumptions about cursor format * Don't attempt to parse or modify cursors * Don't persist cursors across sessions

## Passage 2
- locator: "Detail passage"

> * The **cursor** is an opaque string token, representing a position in the result set * **Page size** is determined by the server, and clients **MUST NOT** assume a fixed page size

## Claim

3. Clients **MUST** treat cursors as opaque tokens: * Don't make assumptions about cursor format * Don't attempt to parse or modify cursors * Don't persist cursors across sessions

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
