# layout: col-sidebar

- locator-scope: archived extract for src-agentic-q5-mcp02-scope
- url: https://raw.githubusercontent.com/OWASP/www-project-mcp-top-10/main/2025/MCP02-2025%E2%80%93Privilege-Escalation-via-Scope-Creep.md
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: 1fe5150d9986202c4eb5fb2472982e1c840842c1cf7bb1902ff76986cb500f36
- raw: docs/research/sources/raw/src-agentic-q5-mcp02-scope.md | markdown: docs/research/sources/md/src-agentic-q5-mcp02-scope.md

## Passage 1
- locator: "Main text"

> 1. Least Privilege by Design Define minimal permissions required per agent before deployment. Document intended actions and map them to explicit scopes. Use fine-grained scopes (e.g., repo:write:branch=feature/* rather than repo:write). 2. Policy-as-Code & Automated Enforcement Encode permission policies as code (Rego, OPA, IAM policies in Terraform) and enforce them in CI/CD pipelines. Reject configurations that violate policy rules during PR checks. 3. Expiry-Based & Just-in-Time (JIT) Access Issue time-limited scopes/tokens for sessions. Require revalidation for long-running or recurring tasks. Use JIT elevation workflows with approval gates for any higher-risk action. 4. Per-Agent Identity & Credential Binding Assign unique identities to agents and bind credentials to the agent and session context (no shared global service accounts). Use token binding or attestation to prevent creden

## Passage 2
- locator: "Detail passage"

> ### References & Further Reading - [MCP Specification — Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices) — Official guidance on principle of least privilege for MCP tools - [Microsoft & Anthropic MCP Servers at Risk of RCE, Cloud Takeovers](https://www.darkreading.com/application-security/microsoft-anthropic-mcp-servers-risk-takeovers) — Dark Reading analysis of privilege escalation via overly broad tool permissions - [Three Flaws in Anthropic MCP Git Server Enable File Access and Code Execution](https://thehackernews.com/2026/01/three-flaws-in-anthropic-mcp-git-server.html) — CVE-2025-68143, CVE-2025-68144, CVE-2025-68145: privilege escalation via path validation bypass - [Securing the Model Context Protocol: Risks, Controls, and Governance](https://arxiv.org/pdf/2511.20920) — Academic analysis of MCP threat models including sco

## Claim

1. Least Privilege by Design Define minimal permissions required per agent before deployment. Document intended actions and map them to explicit scopes. Use fine-grained scopes (e.g., repo:write:branch=feature/* rather than repo:write). 2. Policy-as-Code & Automated Enforcement Encode permission policies as code (Rego,

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
