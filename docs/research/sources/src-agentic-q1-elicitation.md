# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-elicitation
- url: https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 21e0e68cac25b94eb761b406f50c4f1d402115e2789d45eb41d91b0702d6d9b8
- raw: docs/research/sources/raw/src-agentic-q1-elicitation.md | markdown: docs/research/sources/md/src-agentic-q1-elicitation.md

## Passage 1
- locator: "Two modes"

> # Elicitation The Model Context Protocol (MCP) provides a standardized way for servers to request additional information from users through the client during interactions. This flow allows clients to maintain control over user interactions and data sharing while enabling servers to gather necessary information dynamically. Elicitation supports two modes: * **Form mode**: Servers can request structured data from users with optional JSON schemas to validate responses * **URL mode**: Servers can direct users to external URLs for sensitive interactions that must *not* pass through the MCP client ## User Interaction Model Elicitation in MCP allows servers to implement interactive workflows by enabling user input requests to occur *nested* inside other MCP server features. Implementations are free to expose elicitation through any interface pattern that suits their needs—the protocol itself does not mandate any specific user interaction model.

## Passage 2
- locator: "Detail passage"

> Client->>Server: tools/call Note over Server: Needs 3rd-party authorization for user Note over Server: Store state (bind the elicitation request to the user) Server->>Client: URLElicitationRequiredError<br> (mode: "url", url: "https://mcp.example.com/connect?...") Note over Client: Client notes the tools/call request can be retried later Client->>User: Present consent to open URL User->>Client: Provide consent Client->>UserAgent: Open URL Client->>Server: Accept response UserAgent->>Server: Load connect route Note over Server: Confirm: user is logged into MCP Server or MCP AS<br>Confirm: elicitation user matches session user Server->>UserAgent: Redirect to third-party authorization endpoint UserAgent->>3AS: Load authorize route Note over 3AS,User: User interaction (OAuth flow):<br>User consents to scoped MCP Server access 3AS->>UserAgent: redirect to MCP Server's redirect_uri UserAgent->

## Claim

# Elicitation The Model Context Protocol (MCP) provides a standardized way for servers to request additional information from users through the client during interactions. This flow allows clients to maintain control over user interactions and data sharing while enabling servers to gather necessary information dynamica

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
