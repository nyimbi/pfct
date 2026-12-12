# The MCP registry provides MCP clients with a list of MCP servers, like an app store for MCP servers.

- locator-scope: archived extract for src-agentic-q1-registry-readme
- url: https://raw.githubusercontent.com/modelcontextprotocol/registry/main/README.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 095d6d095a2ccff110e12791cf9fe931522dd6a438d1d26e376f268fb5562e20
- raw: docs/research/sources/raw/src-agentic-q1-registry-readme.md | markdown: docs/research/sources/md/src-agentic-q1-registry-readme.md

## Passage 1
- locator: "Main text"

> ``` ├── cmd/ # Application entry points │ ├── publisher/ # Server publishing tool │ ├── registry/ # Registry API server │ └── usage-collector/ # Daily usage collector for the hosted instance ├── data/ # Seed data ├── deploy/ # Deployment configuration (Pulumi) ├── docs/ # Documentation ├── internal/ # Private application code │ ├── api/ # HTTP handlers and routing │ ├── auth/ # Authentication (GitHub OAuth, JWT, namespace blocking) │ ├── config/ # Configuration management │ ├── database/ # Data persistence (PostgreSQL) │ ├── importer/ # Seed data import │ ├── malware/ # OSV.dev malware checks (on publish and the daily sweep) │ ├── service/ # Business logic │ ├── telemetry/ # Metrics and monitoring │ ├── usage/ # Usage collection for the hosted instance │ └── validators/ # Input validation ├── pkg/ # Public packages │ ├── api/ # API types and structures │ │ └── v0/ # Version 0 API types │

## Passage 2
- locator: "Detail passage"

> **2025-09-08 update**: The registry has launched in preview 🎉 ([announcement blog post](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/)). While the system is now more stable, this is still a preview release and breaking changes or data resets may occur. A general availability (GA) release will follow later. We'd love your feedback in [GitHub discussions](https://github.com/modelcontextprotocol/registry/discussions/new?category=ideas) or in the [#registry-dev Discord](https://discord.com/channels/1358869848138059966/1369487942862504016) ([joining details here](https://modelcontextprotocol.io/community/communication)).

## Claim

``` ├── cmd/ # Application entry points │ ├── publisher/ # Server publishing tool │ ├── registry/ # Registry API server │ └── usage-collector/ # Daily usage collector for the hosted instance ├── data/ # Seed data ├── deploy/ # Deployment configuration (Pulumi) ├── docs/ # Documentation ├── internal/ # Private applicati

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
