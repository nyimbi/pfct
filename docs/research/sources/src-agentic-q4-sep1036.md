# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q4-sep1036
- url: https://modelcontextprotocol.io/seps/1036-url-mode-elicitation-for-secure-out-of-band-intera.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 6e28b9232011f26c8f6522f1a40410840cf33d5247406fa5ea4b596721c4dcb2
- raw: docs/research/sources/raw/src-agentic-q4-sep1036.md | markdown: docs/research/sources/md/src-agentic-q4-sep1036.md

## Passage 1
- locator: "Main text"

> 1. Sensitive data collection: API keys, passwords, and other credentials must never transit through intermediary systems. 2. External authorization: MCP servers often need to access third-party APIs on behalf of users. The MCP authorization specification only covers client-to-server authorization, not server-to-third-party authorization. The [Security Best Practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices.md) document explicitly forbids token passthrough, requiring a secure mechanism for external (3rd-party) OAuth flows. This was a particularly important motivating factor emerging from discussions in #234 and #284. 3. Payment and Subscription Flows: Financial transactions require PCI compliance and secure payment processing that cannot be achieved through in-band data collection.

## Passage 2
- locator: "Detail passage"

> URL elicitation is fundamentally different from [MCP authorization](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization.md). URL elicitation is not for authorizing the MCP client's access to the MCP server (that's handled directly by MCP authorization). Instead, it's used when the MCP server needs to obtain sensitive information or third-party authorization on behalf of the user. The MCP client's bearer token remains unchanged, and the client's only responsibility is to provide the user with context about the elicitation URL the server wants them to open.

## Claim

1. Sensitive data collection: API keys, passwords, and other credentials must never transit through intermediary systems. 2. External authorization: MCP servers often need to access third-party APIs on behalf of users. The MCP authorization specification only covers client-to-server authorization, not server-to-third-p

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
