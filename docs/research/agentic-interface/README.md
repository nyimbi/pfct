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

## Sources

129 new archived sources (raw bytes, converted markdown, located extracts, sha256 in `docs/research/sources.yaml` and `docs/research/sources/INDEX.md`, ids `src-agentic-q1-*` to `src-agentic-q8-*`). Prior corpus reuse: none load-bearing (adjacent ui-ux/deep-research-sota sources were not needed for any cluster definition change). Per-question register rows are in `fragments/`; findings `F-AGENTIC-Q1-01` to `F-AGENTIC-Q8-07` (79 claims) are in `docs/research/findings.yaml`.

PRISMA (this topic): 130 candidate URLs fetched centrally from researchers' finding tables; excluded 1 at screening-to-archive (Salesforce Hosted MCP beta post, HTTP 403 to curl and firecrawl-local; its vendor-program claim is covered by Google/AWS/Cloudflare/Stripe primaries instead); archived 129. Recovery notes: PulseMCP (403 challenge page to curl) and VS Code docs (navigation-heavy conversion) recovered via firecrawl-local; npm/PyPI download figures re-measured by the coordinator from the archived API series (September 2026 npm sum recomputes exactly); MCP spec pages fetched as their published `.md` text. Researcher-level negatives (no BFCL arXiv paper, no published MCP fitness-audit standard, mcp.so count-method silence) are logged in q-notes.

| Question | Sources archived | Independent of vendor? |
|---|---|---|
| Q1 MCP spec | src-agentic-q1-spec-index, architecture, basic-index, lifecycle, tools, sampling, elicitation, transports, authorization, changelog-2025-11-25, tasks, pagination, sdk, servers-readme, registry-about, registry-readme, clients, schema-ts, changelog-2026-07-28, transports-2026 | yes (spec project primaries) |
| Q2 delegated auth | src-agentic-q2-security-bp, authorization-2025-06-18, oauth21-draft, rfc9700, rfc7636, rfc8693, rfc7009, rfc7662, rfc8707, cimd-draft, identity-chaining, cloudflare-auth | yes (IETF primaries; Cloudflare labelled vendor) |
| Q3 tool design | src-agentic-q3-tool-count, rewrite-desc, rest-to-mcp, mcp-universe, taubench, robustness, mcp-injector, agentrobust, anthropic-tools, jlowin-stop | yes (measured studies; vendor threshold claims labelled) |
| Q4 elicitation | src-agentic-q4-elicitation-2025-06-18, sep1036, mrtr-2026, elicitation-2026, fastmcp-elicitation, python-sdk-elicitation, vscode-mcp, langchain-hitl, langgraph-interrupts, openai-agents-hitl (+ Q1 elicitation/tasks cross-cited) | yes (spec primaries; framework docs labelled vendor) |
| Q5 security | src-agentic-q5-owasp-top10, mcp03-poisoning, mcp06-intent, mcp02-scope, mcp04-supplychain, mcp07-authz, llm06-agency, mcptox, implicit-poisoning, semantic-attacks, beyond-protocol, etdi, invariant-scan, first-glance, parasites, where-ends, threat-modeling, sok, malicious-packages | yes (OWASP + measured attack studies) |
| Q6 evaluation | src-agentic-q6-mcp-bench, mcptoolbench, osworld-mcp, osworld, webarena, appworld, stabletoolbench, toolllm, api-bank, mcpevol, error-messages, careful-bench, agent-smith, mcpzoo, sandscope, gorilla (MCP-Universe/tau-bench/injector cross-cited from Q3) | yes (benchmark primaries; two vendor-authored flagged in notes) |
| Q7 adoption | src-agentic-q7-registry-api, digitalapplied, npm-downloads, pypi-mcp, mcp-aaif-blog, anthropic-mcp-news, anthropic-integrations, claude-marketplace, openai-apps, microsoft-enterprise, google-mcp, google-quota, stripe-mcp, cloudflare-13, cloudflare-detect, aws-agentcore, github-mcp-repo, awesome-mcp, smithery-servers, smithery-future, pulsemcp, glama, mcp-so | mixed (measured APIs + labelled vendor programs; directory counts method-flagged) |
| Q8 trajectory | src-agentic-q8-changelog-2025-03-26, a2a-release-v010, changelog-2025-06-18, a2a-changelog, mcp-governance, registry-preview, anthropic-skills, mcp-anniversary, mcp-roadmap-2026, a2a-v10-blog, a2a-whatsnew-v1, mcp-2026-blog, discover-2026, aaif-a2a, a2a-cli, a2a-enterprise, a2a-discovery, fastmcp-openapi, agentskills (+ Q7 anthropic-mcp-news cross-cited) | yes (maintainer/standards primaries) |

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| The eight agentic clusters stand unchanged (discovery, delegated_auth, action_surface, elicitation, audit_attribution, guardrails, agent_ergonomics, evaluation); evidence refines their frontier citations, not their wording | F-AGENTIC-Q1-06/07 (discovery+auth), Q3-03/04 (action surface), Q4-01..08 (elicitation), Q2-06 + Q5-01 MCP08 (audit), Q5-01..14 (guardrails), Q3-01/02 + Q6-07 (ergonomics), Q6-01..10 (evaluation) | Adding protocol-specific clusters (MCP-only, A2A-only) | A fitness property emerges that no cluster question covers (named trigger: a new transport class with distinct trust properties) |
| Mechanism-neutral evaluation confirmed: MCP, A2A, OpenAPI-converted surfaces, CLIs and skills all satisfy the same cluster questions when they carry discovery, delegated scoped auth, gated elicitation and attributable audit | F-AGENTIC-Q8-04/06/07, Q3-09 | Prescribing MCP as the scored interface | A mechanism proves unable to express a cluster property (e.g. no elicitation channel) — scored absent for that cluster, not waived |
| Delegated_auth frontier = OAuth 2.1 resource-server model with mandatory RFC 8707 audience binding, no token passthrough, short-lived sender-constrained/rotated refresh; revocation/introspection presence scored as differentiator, not parity, because the MCP spec does not require them | F-AGENTIC-Q2-01/05/06/07/10 | Treating any bearer-token acceptance as parity | MCP spec makes introspection/revocation MUSTs |
| Evaluation cluster requires an executed check with named instrument and denominators (agent completes a core job through the interface; reliability is pass^k-style, not single-shot) | F-AGENTIC-Q3-05, Q6-01..06/10 | Asserted fitness from spec conformance alone | A maintained public fitness-audit standard appears (none found, F-AGENTIC-Q6-10) |
| Adoption evidence is urgency context only, never a scoring input: directory counts have no census and vendor download counts expire within a year | F-AGENTIC-Q7-02/03/08 | Scoring platforms by registry presence | A method-stated census exists |

## Rejected options

- **Protocol-prescriptive clusters:** MCP's own 2026-07-28 redesign deletes sessions/initialize and moves Tasks to an extension (F-AGENTIC-Q1-09) — any cluster worded around 2025-11-25 mechanics would already be stale; the cluster questions are mechanism properties, so they survive spec churn.
- **Auto-converted OpenAPI surfaces at parity by default:** measured evidence says 92% of REST-to-MCP servers are bare wrappers exposing a median 19% of operations, and the FastMCP author warns converted servers degrade agents (F-AGENTIC-Q3-03, Q3-09). Conversion is a bootstrap path, scored on its measured completion like any surface.
- **Scanner verdicts as the evaluation instrument:** the same labelled corpus yields 100% recall/0% specificity and 3.05% recall from different instruments (F-AGENTIC-Q5-13, Q6-10). PFCT's executed check states its instrument; a vendor scan badge does not discharge any cluster.
- **Composite-surface optimism from adoption counts:** Glama's 143k auto-ingested listings versus the official registry's ~48k entries versus Smithery's 215 curated servers are three different objects (F-AGENTIC-Q7-08/09); none measures fitness of any platform under evaluation.

## Negative results

Not fetched after named attempts (2026-12-13): Salesforce Hosted MCP beta post (HTTP 403 to curl and firecrawl-local — excluded, vendor-program coverage rests on fetched Google/MCP-blog/Cloudflare/AWS primaries); PulseMCP initially 403 (recovered via firecrawl-local at 21,439 servers vs researcher's 21,443 on 2026-12-12); VS Code MCP docs navigation-heavy under trafilatura/pandoc (recovered via firecrawl-local; live page no longer carries the Autopilot wording the Q4 note recorded from its fetch — Q4 F12's VS Code specifics rest on the q-note session, the archived page supports input-request existence only). Search-lane negatives recorded by researchers and confirmed: no arXiv paper for BFCL itself (Gorilla is the citable predecessor); no published MCP fitness-audit standard; no method-stated ecosystem census (official registry API exposes no total); no completed pure-PQ-style precedent is claimed here either — adoption evidence is vendor-program-shaped throughout. Live-count drift between researcher fetch (2026-12-12) and coordinator archive (2026-12-13) is recorded per figure in claims (Glama 142,532→143,151; PulseMCP 21,443→21,439; PyPI last_month 374,265,292→375,049,598). mcp.so reconciliation: Q1's curl read 21,181 servers (counts updated 2026-12-11) and the archived page states 21,189 updated 2026-12-12; Q7's “no total in either scrape” negative is superseded by the archive as a scrape artifact.

## Citation discharge

```
Requirement: a platform fit for third-party agents needs a discoverable capability catalog (tools/resources/prompts or equivalent) with machine-readable schemas and paginated listing (F-AGENTIC-Q1-04, Q3-03).
Conditions: (1) a third-party agent plausibly acts for the platform's users; (2) the interface is the agent's only practical surface (no human UI fallback for the job).
Discharge: PFCT-evaluated platforms with (1) are scored on the discovery and action_surface clusters from the live interface — catalog fetched, schemas validated, a core job completed as an agent.
Derivation: design.md agentic surface + review dogfood already require exactly this executed check; the clusters' frontier citations now point at the archived spec/study primaries.
Stop: a platform with no plausible agent user records not_applicable_reason at parity (CAPABILITY.md escape) — the requirement does not manufacture agent surfaces nobody needs.
```

```
Requirement: delegated authority must be scoped, audience-bound and non-passthrough (F-AGENTIC-Q2-05/06/07): the agent acts as itself for a user, never with the user's raw token forwarded downstream.
Conditions: (1) the interface acts on user data or capability; (2) more than one user or tenant exists.
Discharge: PFCT platforms meeting (1)(2) are scored on delegated_auth from the auth flow itself (discovery challenge, scope challenge handling, aud validation, passthrough absence) — all decidable from the live interface plus spec-conformance evidence.
Derivation: review.md agentic dogfood authenticates under a delegated scope as its second step; findings name the confused-deputy/token-passthrough failure modes from Q2/Q5.
Stop: single-user local tools with environment credentials (the stdio SHOULD NOT model, F-AGENTIC-Q1-07) do not trigger OAuth requirements.
```

```
Requirement: fitness is measured, not asserted: an executed agent check with a named instrument, explicit denominators, and reliability (multi-trial) scoring (F-AGENTIC-Q6-01..06, Q3-05).
Conditions: (1) any agentic cluster is scored parity-or-better; (2) the score will be relied on by a reader.
Discharge: parity claims in the capability model attach the executed-check evidence (probe-style job completion through the agent interface, instrument named); asserted conformance without execution scores partial at best.
Derivation: CAPABILITY.md already requires measured proof for parity-or-better on hygiene/management/agentic entries; Q6 supplies the instrument-denominator discipline (TCSR vs correctness, solvable-pass denominators, final-state-plus-collateral oracles).
Stop: absent/below-parity entries need no executed check — the plan item schedules building the surface and its check together.
```

## Depth review

| Axis | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Synthesis |
|---|---|---|---|---|---|---|---|---|---|
| Specificity | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 3 |
| Independence | 3 | 3 | 2 | 2 | 2 | 3 | 2 | 2 | 2 |
| Corroboration | 3 | 3 | 1 | 2 | 1 | 2 | 2 | 2 | 2 |
| Contradiction | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Completeness | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 2 | 1 |
| Actionability | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |

Re-scored after independent review (2026-12-13): corroboration drops where a single study carries a load-bearing number (Q3-01 shortlist, Q5-08/09 attack rates, Q7-01 secondary registry figures); completeness drops for the audit-exportability and idempotency/versioning evidence gaps named in the synthesis Implications. Post-review (2026-12-13): Q7 corroboration raised from 1 to 2 after the full registry enumeration (348,118 entries / 90,908 unique names) corroborated the secondary figures' magnitude and superseded Q7-02's session count.

**Weakest claim.** F-AGENTIC-Q7-02 was closed post-review by full coordinator enumeration (2026-12-13: 348,118 entries / 90,908 unique names incl. c+i shards; summary in `fragments/registry-enumeration-2026-12-13.json`). The weakest remaining claims are the single-source load-bearers the review named (F-AGENTIC-Q3-01 shortlist study, Q5-08/Q5-09 attack benchmarks, Q7-01 secondary registry synthesis) — honestly labelled `reported`, with corroboration scored 1 for Q7 in the table above on that basis (the completed enumeration corroborates Q7-01's order of magnitude and supersedes its exact figures for Dec 13).

**What would change the conclusion.** Archiving a fuller registry enumeration (or an official total) upgrades Q7-02; a shipped pure converted-OpenAPI surface measured at parity would soften Q3-09's bootstrap-only verdict.

**Not checked.** Salesforce Hosted MCP primary (403-blocked, excluded); VS Code Autopilot wording (live page changed since Q4 fetch; archived page supports input-request existence only); MCP client conformance census (none published); HSM/KMS-style per-service agent auth variants beyond fetched vendor pages.

**Fixed during research.** RFC-style miscitations avoided by title-check (2026-07-28 MCP revision treated as breaking change, not patch); Glama/PulseMCP/PyPI live-count drift recorded per figure instead of silently harmonised; npm September 2026 figure coordinator-recomputed from the archived daily series (exact match); MCPTox-style attack rates kept with denominators and model labels, never averaged across studies.

## Independent review

`REVIEW.md` (2026-12-13): verdict "sound with repairs". 20 claim-to-source pairs checked hostilely (16 fully verified; npm Sep 2026 independently re-summed); 12 defects repaired, chiefly rebuilding three junk/truncated extracts (implicit-poisoning ASR, DigitalApplied registry card, appended normative passages for RFC 8707/token-passthrough/MRTR/error-recovery), archiving the MCP-Bench full text so its 104-task/>98% figures are verifiable, rewording the registry-enumeration and npm ancillary-month claims to session-sourced honesty, reconciling the mcp.so count contradiction (21,181 Dec-11 curl vs 21,189 archived Dec-12; Q7 negative superseded), stating the audit_attribution and agent_ergonomics mappings as partial with named evidence gaps, flagging the revocability parity-bar decision, re-scoring the depth review, and adding worked formal instances (pass^k, confused-deputy conjunction). Residual: registry totals session-sourced; no threshold rests on them alone.

## Status

Research executed 2026-12-12/13: notes `q1-mcp.md` to `q8-trajectory.md`, `SYNTHESIS.md`, registers merged into `docs/research/sources.yaml`/`findings.yaml` (129 sources, 79 claims). Cluster refinement (Q9): the eight clusters stand unchanged; frontier citations updated in the synthesis mapping. Independent review: `REVIEW.md`.
