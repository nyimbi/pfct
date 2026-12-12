# layout: col-sidebar

- locator-scope: archived extract for src-agentic-q5-mcp07-authz
- url: https://raw.githubusercontent.com/OWASP/www-project-mcp-top-10/main/2025/MCP07-2025%E2%80%93Insufficient-Authentication%26Authorization.md
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: f46951bcad33029fa21fc7ce78298162920bf758a833a94196a99d511fd69870
- raw: docs/research/sources/raw/src-agentic-q5-mcp07-authz.md | markdown: docs/research/sources/md/src-agentic-q5-mcp07-authz.md

## Passage 1
- locator: "Main text"

> ### References & Further Reading - [MCP Specification — Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices) — Official guidance on authentication, authorization, and transport security - [MCP Security Vulnerabilities: How to Prevent Prompt Injection and Tool Poisoning](https://www.practical-devsecops.com/mcp-security-vulnerabilities/) — Analysis finding 38% of MCP servers lack authentication entirely - [Microsoft & Anthropic MCP Servers at Risk of RCE, Cloud Takeovers](https://www.darkreading.com/application-security/microsoft-anthropic-mcp-servers-risk-takeovers) — Authorization bypass leading to cloud account compromise - [Systematic Analysis of MCP Security](https://arxiv.org/html/2508.12538v1) — Academic analysis of authentication and authorization gaps across MCP implementations - [Securing the Model Context Protocol: Risks, Co

## Passage 2
- locator: "Detail passage"

> ### How to Prevent (Secure Implementation Guidance) 1. Strong Authentication for All Entities - Require mutual TLS (mTLS) between MCP clients, agents, and servers. - Use short-lived, scoped tokens (JWT/OAuth2-style) tied to specific sessions and permissions. - Enforce token binding to agent identity (e.g., signed agent attestation). - Validate every token on the server side — never trust client-provided claims.

## Claim

### References & Further Reading - [MCP Specification — Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices) — Official guidance on authentication, authorization, and transport security - [MCP Security Vulnerabilities: How to Prevent Prompt Injection and Tool Poiso

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
