# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q2-security-bp
- url: https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: c57e9587b63901c0d0f73e72a2ad0efd53b90f1e2bb8e16eb2216b02ceac942f
- raw: docs/research/sources/raw/src-agentic-q2-security-bp.md | markdown: docs/research/sources/md/src-agentic-q2-security-bp.md

## Passage 1
- locator: "Main text"

> * **Security Control Circumvention** * The MCP Server or downstream APIs might implement important security controls like rate limiting, request validation, or traffic monitoring, that depend on the token audience or other credential constraints. If clients can obtain and use tokens directly with the downstream APIs without the MCP server validating them properly or ensuring that the tokens are issued for the right service, they bypass these controls. * **Accountability and Audit Trail Issues** * The MCP Server will be unable to identify or distinguish between MCP Clients when clients are calling with an upstream-issued access token which may be opaque to the MCP Server. * The downstream Resource Server's logs may show requests that appear to come from a different source with a different identity, rather than the MCP server that is actually forwarding the tokens. * Both factors make inci

## Passage 2
- locator: "Detail passage"

> 1. A user authenticates normally through the MCP proxy server to access the third-party API 2. During this flow, the third-party authorization server sets a cookie on the user agent indicating consent for the static client ID 3. An attacker later sends the user a malicious link containing a crafted authorization request which contains a malicious redirect URI along with a new dynamically registered client ID 4. When the user clicks the link, their browser still has the consent cookie from the previous legitimate request 5. The third-party authorization server detects the cookie and skips the consent screen 6. The MCP authorization code is redirected to the attacker's server (specified in the malicious `redirect_uri` parameter during [dynamic client registration](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md#dynamic-client-registration)) 7. The attacker e

## Claim

* **Security Control Circumvention** * The MCP Server or downstream APIs might implement important security controls like rate limiting, request validation, or traffic monitoring, that depend on the token audience or other credential constraints. If clients can obtain and use tokens directly with the downstream APIs wi

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
