# ::::::::::: {.md-main role="main" md-component="main"}

- locator-scope: archived extract for src-agentic-q8-a2a-enterprise
- url: https://a2a-protocol.org/latest/topics/enterprise-ready
- fetched: 2026-12-13
- tier: T2 | kind: oss | credibility: 0.7
- sha256: 48b85e3c4492d611beedeb11c96a0f79d3b15635a75dc5af75352968d1a1ef81
- raw: docs/research/sources/raw/src-agentic-q8-a2a-enterprise.html | markdown: docs/research/sources/md/src-agentic-q8-a2a-enterprise.md

## Passage 1
- locator: "Main text"

> - [[ Home ]{.md-ellipsis}](../..){.md-nav__link} - ☒ [ Documentation ]{.md-ellipsis} []{.md-nav__icon .md-icon} []{.md-nav__icon .md-icon} Documentation - [[ What is A2A? ]{.md-ellipsis}](../what-is-a2a/){.md-nav__link} - [[ A2A and MCP ]{.md-ellipsis}](../a2a-and-mcp/){.md-nav__link} - [[ Core Concepts ]{.md-ellipsis}](../key-concepts/){.md-nav__link} - [[ Life of a Task ]{.md-ellipsis}](../life-of-a-task/){.md-nav__link} - [[ Agent Discovery ]{.md-ellipsis}](../agent-discovery/){.md-nav__link} - ☐ [ Enterprise Features ]{.md-ellipsis} []{.md-nav__icon .md-icon} [[ Enterprise Features ]{.md-ellipsis}](./){.md-nav__link .md-nav__link--active} []{.md-nav__icon .md-icon} Table of contents - [[ Transport Level Security (TLS) ]{.md-ellipsis}](#transport-level-security-tls){.md-nav__link} - [[ Authentication ]{.md-ellipsis}](#authentication){.md-nav__link} - [[ Authorization ]{.md-ellipsis}](

## Passage 2
- locator: "Detail passage"

> - **No Identity in Payload**: A2A protocol payloads, such as `JSON-RPC` messages, don\'t carry user or client identity information directly. Identity is established at the transport/HTTP layer. - **Agent Card Declaration**: The A2A server\'s Agent Card describes the authentication schemes it supports in its `security` field and aligns with those defined in the OpenAPI Specification for authentication. - **Out-of-Band Credential Acquisition**: The A2A Client obtains the necessary credentials, such as OAuth 2.0 tokens or API keys, through processes external to the A2A protocol itself. Examples include OAuth flows or secure key distribution. - **HTTP Header Transmission**: Credentials **must** be transmitted in standard HTTP headers as per the requirements of the chosen authentication scheme. Examples include `Authorization: Bearer <TOKEN>` or `API-Key: <KEY_VALUE>`. - **Server-Side Validat

## Claim

- [[ Home ]{.md-ellipsis}](../..){.md-nav__link} - ☒ [ Documentation ]{.md-ellipsis} []{.md-nav__icon .md-icon} []{.md-nav__icon .md-icon} Documentation - [[ What is A2A? ]{.md-ellipsis}](../what-is-a2a/){.md-nav__link} - [[ A2A and MCP ]{.md-ellipsis}](../a2a-and-mcp/){.md-nav__link} - [[ Core Concepts ]{.md-ellipsis}

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
