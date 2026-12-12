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

## Passage 3
- locator: "Confused Deputy Problem (attack conjunction)"

> ### Confused Deputy Problem Attackers can exploit MCP proxy servers that connect to third-party APIs, creating "[confused deputy](https://en.wikipedia.org/wiki/Confused_deputy_problem)" vulnerabilities. This attack allows malicious clients to obtain authorization codes without proper user consent by exploiting the combination of static client IDs, dynamic client registration, and consent cookies. #### Terminology **MCP Proxy Server** : An MCP server that connects MCP clients to third-party APIs, offering MCP features while delegating operations and acting as a single OAuth client to the third-party API server. **Third-Party Authorization Server** : Authorization server that protects the third-party API. It may lack dynamic client registration support, requiring the MCP proxy to use a static client ID for all requests.

## Passage 4
- locator: "Token Passthrough (definition)"

> MCP proxy servers implementing OAuth flows **MUST**: * Generate a cryptographically secure random `state` value for each authorization request * Store the `state` value server-side (in a secure session store or encrypted cookie) **only after** consent has been explicitly approved * Set the `state` tracking cookie/session **immediately before** redirecting to the third-party identity provider (not before consent approval) * Validate at the callback endpoint that the `state` query parameter exactly matches the stored value in the callback request's cookies or in the request's cookie-based session * Reject any callback requests where the `state` parameter is missing or does not match * Ensure `state` values are single-use (delete after validation) and have a short expiration time (e.g., 10 minutes) The consent cookie or session containing the `state` value **MUST NOT** be set until **after** the user has approved the consent screen at the MCP server's authorization endpoint. Setting this cookie before consent approval renders the consent screen ineffective, as an attacker could bypass it by crafting a malicious authorization request. ### Token Passthrough "Token passthrough" is an anti-pattern where an MCP server accepts tokens from an MCP client without validating that the tokens were properly issued *to the MCP server* and passes them through to the downstream API. #### Risks Token passthrough is explicitly forbidden in the [authorization specification](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md) as it introduces a number of security risks, that include: * **Security Control Circumvention** * The MCP Server or downstream APIs might implement important security controls like rate limiting, request validation, or traffic monitoring, that depend on the token audience or other credential constraints.

## Claim

* **Security Control Circumvention** * The MCP Server or downstream APIs might implement important security controls like rate limiting, request validation, or traffic monitoring, that depend on the token audience or other credential constraints. If clients can obtain and use tokens directly with the downstream APIs wi

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
