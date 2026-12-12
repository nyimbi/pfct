# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q4-elicitation-2025-06-18
- url: https://modelcontextprotocol.io/specification/2025-06-18/client/elicitation.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 9766aaa7b31e0c5bb191decf287f8d3a509901738aafe49e15286bc3cd903001
- raw: docs/research/sources/raw/src-agentic-q4-elicitation-2025-06-18.md | markdown: docs/research/sources/md/src-agentic-q4-elicitation-2025-06-18.md

## Passage 1
- locator: "Main text"

> 1. Servers **MUST NOT** request sensitive information through elicitation 2. Clients **SHOULD** implement user approval controls 3. Both parties **SHOULD** validate elicitation content against the provided schema 4. Clients **SHOULD** provide clear indication of which server is requesting information 5. Clients **SHOULD** allow users to decline elicitation requests at any time 6. Clients **SHOULD** implement rate limiting 7. Clients **SHOULD** present elicitation requests in a way that makes it clear what information is being requested and why

## Passage 2
- locator: "Detail passage"

> ```json theme={null} { "jsonrpc": "2.0", "id": 2, "method": "elicitation/create", "params": { "message": "Please provide your contact information", "requestedSchema": { "type": "object", "properties": { "name": { "type": "string", "description": "Your full name" }, "email": { "type": "string", "format": "email", "description": "Your email address" }, "age": { "type": "number", "minimum": 18, "description": "Your age" } }, "required": ["name", "email"] } } } ```

## Claim

1. Servers **MUST NOT** request sensitive information through elicitation 2. Clients **SHOULD** implement user approval controls 3. Both parties **SHOULD** validate elicitation content against the provided schema 4. Clients **SHOULD** provide clear indication of which server is requesting information 5. Clients **SHOUL

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
