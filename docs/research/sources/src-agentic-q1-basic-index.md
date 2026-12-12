# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-basic-index
- url: https://modelcontextprotocol.io/specification/2025-11-25/basic/index.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: f15c33a2b26fc22c3ec0ee5ab25112768ce67b7ff46e0d917301b3be373a2a0f
- raw: docs/research/sources/raw/src-agentic-q1-basic-index.md | markdown: docs/research/sources/md/src-agentic-q1-basic-index.md

## Passage 1
- locator: "Main text"

> * Treat icon metadata and icon bytes as untrusted inputs and defend against network, privacy, and parsing risks. * Ensure that the icon URI is either a HTTPS or `data:` URI. Clients **MUST** reject icon URIs that use unsafe schemes and redirects, such as `javascript:`, `file:`, `ftp:`, `ws:`, or local app URI schemes. * Disallow scheme changes and redirects to hosts on different origins. * Be resilient against resource exhaustion attacks stemming from oversized images, large dimensions, or excessive frames (e.g., in GIFs). * Consumers **MAY** set limits for image and content size. * Fetch icons without credentials. Do not send cookies, `Authorization` headers, or client credentials. * Verify that icon URIs are from the same origin as the server. This minimizes the risk of exposing data or tracking information to third-parties. * Exercise caution when fetching and rendering icons as the p

## Passage 2
- locator: "Detail passage"

> 1. **Default dialect**: When a schema does not include a `$schema` field, it defaults to [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/schema) 2. **Explicit dialect**: Schemas MAY include a `$schema` field to specify a different dialect 3. **Supported dialects**: Implementations MUST support at least 2020-12 and SHOULD document which additional dialects they support 4. **Recommendation**: Implementors are RECOMMENDED to use JSON Schema 2020-12.

## Claim

* Treat icon metadata and icon bytes as untrusted inputs and defend against network, privacy, and parsing risks. * Ensure that the icon URI is either a HTTPS or `data:` URI. Clients **MUST** reject icon URIs that use unsafe schemes and redirects, such as `javascript:`, `file:`, `ftp:`, `ws:`, or local app URI schemes. 

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
