# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q4-elicitation-2026
- url: https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 70ea1fd0890ccaf30ee54e5ae88af759b84f23b6a53b9733e5536c47077b754b
- raw: docs/research/sources/raw/src-agentic-q4-elicitation-2026.md | markdown: docs/research/sources/md/src-agentic-q4-elicitation-2026.md

## Passage 1
- locator: "Main text"

> 1. **MUST NOT** automatically pre-fetch the URL or any of its metadata. 2. **MUST NOT** open the URL without explicit consent from the user. 3. **MUST** show the full URL to the user for examination before consent. 4. **MUST** open the URL provided by the server in a secure manner that does not enable the client or LLM to inspect the content or user inputs. For example, on iOS, [SFSafariViewController](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller) is good, but [WkWebView](https://developer.apple.com/documentation/webkit/wkwebview) is not. 5. **SHOULD** highlight the domain of the URL to mitigate subdomain spoofing. 6. **SHOULD** have warnings for ambiguous/suspicious URIs (i.e., containing Punycode). 7. **SHOULD NOT** render URLs as clickable in any field of an elicitation request, except for the `url` field in a URL elicitation request (with the restri

## Passage 2
- locator: "Detail passage"

> 1. **The third-party credentials MUST NOT transit through the MCP client**: The client must never see third-party credentials to protect the security boundary 2. **The MCP server MUST NOT use the client's credentials for the third-party service**: That would be [token passthrough](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md#token-passthrough), which is forbidden 3. **The user MUST authorize the MCP server directly**: The interaction happens outside the MCP protocol, without involving the MCP client 4. **The MCP server is responsible for tokens**: The MCP server is responsible for storing and managing the third-party tokens obtained through the URL mode elicitation (in other words, the MCP server must be stateful).

## Claim

1. **MUST NOT** automatically pre-fetch the URL or any of its metadata. 2. **MUST NOT** open the URL without explicit consent from the user. 3. **MUST** show the full URL to the user for examination before consent. 4. **MUST** open the URL provided by the server in a secure manner that does not enable the client or LLM

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
