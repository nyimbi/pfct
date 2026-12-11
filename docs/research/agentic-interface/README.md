# Agentic interface fitness for PFCT

Audit trail for the research behind PFCT's agentic-access capability family (`CAPABILITY.md` eight agentic clusters, `prompts/design.md` agentic surface, `prompts/review.md` agentic dogfood). Protocol: `DEEP-RESEARCH.md` and `RESEARCH.md`. Research dates: 2026-12-12 onward. Part of the capability series; siblings: `ui-ux/`, `modern-web/`, `deep-research-sota/`.

## Market definition

**Question.** What does it take for a platform to be fit for third-party agents acting on a user's behalf — discovering capabilities, authenticating under delegation, doing core jobs, asking questions, and being audited — and how should PFCT evaluate that fitness without prescribing a protocol (MCP, API, CLI, or other)?

**Hidden assumptions.**
- Agents are becoming real users of platforms (frontier labs ship agent substrates; marketplaces list MCP servers), so "agent-accessible" is becoming a platform quality axis like accessibility or observability.
- No single mechanism is mandated: MCP, REST/OpenAPI, CLIs, and event streams can all satisfy fitness questions; the evaluation targets capabilities, not brands.
- Delegated authority is the hard part: an agent acting for a user needs scoped, revocable, attributable credentials — the confused-deputy and consent problems are security problems first.

**Framings considered.**
1. *Protocol survey:* catalog MCP/A2A/OpenAPI-for-agents mechanisms. Useful map, but a survey cannot rank fitness.
2. *Fitness questions from evidence:* derive what agents demonstrably need (discovery, auth, elicitation, idempotency, audit) from specs, security research, and measured agent-task performance. Chosen as primary.
3. *Adoption evidence:* who ships agent surfaces and what breaks in practice. Supplies grounding and urgency, kept secondary because vendor adoption claims are marketing-shaped.

**Chosen:** 2, then 1, then 3. Fitness questions become the cluster definitions; protocol surveys supply the mechanism options the brief may point at; adoption evidence decides whether the family is table-stakes or differentiating over time.

## Sub-questions

| # | Sub-question | What it settles | Depends on |
|---|---|---|---|
| Q1 | What does the MCP specification and ecosystem provide today (tools/resources/prompts, transports, sampling, elicitation, roots), per primary spec and registry evidence? | The mechanism inventory and its maturity | none |
| Q2 | How is delegated agent authentication done and attacked (OAuth 2.1 flows for MCP, token exchange, scopes, consent, audience restriction, revocation), per specs and security analyses? | The delegated_auth cluster definition | Q1 |
| Q3 | What makes tools/APIs work for agents (granularity, schema design, idempotency, pagination, machine-readable errors, versioning, OpenAPI-to-tools conversion), per measured agent-task studies? | agent_ergonomics and action_surface definitions | Q1 |
| Q4 | How do agents ask questions mid-task (MCP elicitation, structured clarifications, async callbacks, human approval for irreversible actions), per specs and implementations? | The elicitation cluster definition | Q1 |
| Q5 | What are the documented agentic-interface threats (tool poisoning, rug pulls, confused deputy, prompt injection via tool output, scope creep), per OWASP MCP guidance and recent papers? | The guardrails cluster and refusal list | Q2, Q3 |
| Q6 | How is agentic fitness evaluated (agent-task benchmarks for MCP/API use, tool-use reliability studies, dogfooding methods)? | The evaluation cluster: what an executed check looks like | Q1-Q5 |
| Q7 | What adoption/market evidence exists (MCP server registries and counts, platform agent programs, agent traffic/pricing) — is agent access table-stakes or differentiating in 2026? | Importance trajectory for the family | Q1 |
| Q8 | How are MCP, A2A, OpenAPI-for-agents, and CLI surfaces converging or diverging, and which fitness properties are protocol-independent? | Mechanism-neutral cluster wording; what endures | Q1-Q7 |

Q9, synthesis: refinement of the eight agentic clusters and their frontier citations, derived from Q1 to Q8.

## Method

Plan written before searching. One researcher per sub-question, given this README, `DEEP-RESEARCH.md`, `RESEARCH.md`, and its question only. Researchers write notes only (`q1-mcp.md` to `q8-trajectory.md`); the coordinator archives sources centrally into `docs/research/sources/` and merges registers (single-writer rule).

**Prior corpus first.** `docs/research/ui-ux/` Q3 (AI judges, agent usability testing), `deep-research-sota/` Q7 (coordination, delegation packets, MAST), and `modern-web/` (native platform mechanisms) already archive adjacent evidence; reuse by id after sha verification by the research gate. Do not refetch those.

**Source classes per sub-question** (at least one independent of any vendor):

| Sub-question | Classes |
|---|---|
| Q1 | MCP specification (modelcontextprotocol.io / spec repo), registry evidence (Smithery/mcp.so counts as reported), Anthropic/Google/Microsoft primary posts labelled vendor |
| Q2 | IETF/OAuth specs and MCP auth spec, security analyses (OWASP, ranked researchers), vendor identity docs as vendor claims |
| Q3 | Agent-task performance studies (arXiv), tool-design research, provider docs (OpenAPI generators) as vendor claims |
| Q4 | MCP elicitation spec, human-in-the-loop agent papers, implementation docs |
| Q5 | OWASP MCP Top 10 / agentic AI threats, tool-poisoning and prompt-injection papers (arXiv), MCP security advisories |
| Q6 | Agent/MCP benchmarks (MCP-Bench-class, tool-use reliability studies), evaluation methodology papers |
| Q7 | Registry counts, platform program announcements (labelled vendor), analyst/press with named sourcing |
| Q8 | Standards-body and maintainer primaries for MCP/A2A/OpenAPI, convergence analyses |

**Inclusion.** Primary specs and papers with stated method; maintained OSS registries; vendor posts labelled as vendor claims. 2024 onward for ecosystem facts, foundational auth specs excepted and labelled. **Exclusion.** Listicles as evidence; adoption counts without a stated counting method; any single source alone for a cluster definition change.

**Archiving.** `RESEARCH.md` section 4 (raw, markdown, located extracts, sha256, INDEX, registry). Claims land in `docs/research/findings.yaml` as `F-AGENTIC-Q1-01` … after synthesis. Inline URLs in the synthesis per DEEP-RESEARCH.md.

## Search lanes

Lane 1 (this session): direct known-URL fetches (curl; raw.githubusercontent.com works well) and `firecrawl-local scrape` for JS pages. Built-in websearch and Firecrawl cloud search were unavailable on 2026-12-12 (keyless/sign-in walls, logged in ui-ux-viz negatives); DuckDuckGo anomaly-blocked after early queries. Each researcher logs queries and fetches verbatim in its note. No tool-call budget: stopping is evidence-driven.

## Status

Plan written 2026-12-12. The eight-cluster family already landed in CAPABILITY.md and the capability gate (protocol decision preceding this evidence, per owner direction); this research grounds its frontier citations and may refine cluster wording at synthesis. Researcher notes: `q1-mcp.md` to `q8-trajectory.md`, in progress. Synthesis: `SYNTHESIS.md`.
