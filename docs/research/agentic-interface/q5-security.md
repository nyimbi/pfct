# Q5 — Documented agentic-interface threats: tool poisoning, rug pulls, confused deputy, prompt injection via tool outputs, excessive agency, and MCP supply-chain risk

Research dates: 2026-12-12. Topic plan: `docs/research/agentic-interface/README.md` Q5 row. Protocol: `DEEP-RESEARCH.md`, `RESEARCH.md`. This note only; no writes to `docs/research/sources/` or registries (coordinator archives centrally).

## Question and framing

**Question (Q5).** What are the documented agentic-interface threats — tool poisoning / description injection, rug pulls (a server changing tool definitions after approval), confused deputy via OAuth scopes, prompt injection through tool outputs, excessive agency/scopes, and supply-chain risk in MCP servers — per OWASP MCP/agentic guidance and recent arXiv papers?

**Assumptions.**
- "Agentic interface" = MCP-style tool/resource/prompt surface through which a third-party agent acts on a user's behalf; threats are protocol-shaped but mostly transfer to REST/OpenAPI/CLI tool surfaces (tested as a gap, §Gaps).
- Vendor hardening posts are claims, not measurements (`vendor`/`vendor_blog` kind, never independent).
- arXiv preprints are unpeerreviewed until verified otherwise; numbers below are as-reported in the abstract fetched from the arXiv abs page, not re-measured here.

**Framings considered.**
1. *OWASP-taxonomy-only:* enumerate MCP01–MCP10. Rejected as sole framing: a taxonomy without demonstrated exploit rates cannot ground severity or refusal rules.
2. *Attack-demonstration-only:* collect papers that execute attacks. Rejected as sole framing: misses the normative guidance (scope creep, audit) PFCT lanes must check.
3. *Chosen:* taxonomy (OWASP) × demonstrated attacks (arXiv) × vendor mitigations labelled vendor, cross-checked for contradictions (scanner efficacy, mitigation ceilings).

## Search lanes

Logged verbatim, 2026-12-12. Lane 1 native websearch reported broken and DuckDuckGo anomaly-blocked (topic README); direct curl + `firecrawl-local` used throughout.

| # | Lane / command (verbatim form) | Result |
|---|---|---|
| L1 | `curl -s -L https://owasp.org/www-project-mcp-top-10/` → 200, title "OWASP MCP Top 10" | **Used.** Guessed variants that 404'd are in §Negative results. |
| L2 | `firecrawl-local scrape https://owasp.org/www-project-mcp-top-10/` (13,277 bytes JSON) | **Used** — MCP01–MCP10 list, beta roadmap, GitHub links. |
| L3 | `curl https://api.github.com/repos/OWASP/www-project-mcp-top-10/contents/2025` then `curl https://raw.githubusercontent.com/OWASP/www-project-mcp-top-10/main/2025/MCP0X-...md` for MCP02, MCP03, MCP04, MCP06, MCP07 | **Used** — detail pages quoted in Findings. |
| L4 | `firecrawl-local scrape https://genai.owasp.org/llm-top-10/` → links; then `firecrawl-local scrape https://genai.owasp.org/llmrisk/llm062025-excessive-agency/` | **Used** — LLM06:2025 Excessive Agency (correct slug has `062025`, not `06-`). Wrong slug 404 (§Negative results). |
| L5 | arXiv API: `curl https://export.arxiv.org/api/query?search_query=...` (7 Boolean queries: `"Model Context Protocol" AND security`, `"MCP" AND "tool poisoning"`, `"rug pull" AND MCP`, `"confused deputy" AND "Model Context Protocol"`, `"excessive agency" AND LLM`, etc.) | **Failed:** HTTP 429 on every query. Recorded; superseded by L6. |
| L6 | `firecrawl-local scrape "https://arxiv.org/search/?query=...&searchtype=all"` for `"tool poisoning"` (33 results), `"rug pull" MCP` (5), `"confused deputy" "Model Context Protocol"` (4), `"prompt injection" "tool output" LLM agent` (26), `"Model Context Protocol" security` (258) | **Used for discovery only.** IDs from listings were *not* trusted (see L8 wrong-ID). |
| L7 | `curl -s -L https://arxiv.org/abs/<id>` for each candidate; title + abstract parsed from `<title>` / `citation_abstract` / abstract blockquote | **Used for verification.** 11 papers verified this way (Findings). Guessed IDs 2503.20323 / 2504.03901 returned unrelated papers (fibre-optics, SU(1,1) maths) — discarded, §Negative results. |
| L8 | `curl https://arxiv.org/search/?query=Characterizing+Malicious+MCP+Server+Packages` → `arxiv.org/abs/2612.16868`; verified at abs page | **Used.** The L6 listing pairing that suggested 2612.12860 for this title was wrong; 2612.12860 abs is a face-anti-spoofing paper (§Negative results). |
| L9 | Vendor guesses via curl: `invariantlabs.ai/blog/introducing-mcp-scan` (200), `snyk.io/blog/securing-your-mcp-servers/` (404), Microsoft security blog URL (403), `blog.google/...model-context-protocol-more-secure/` (404), Cisco blog guess (404), Cisco support doc (403), Auth0 guess (404); then `firecrawl-local scrape https://invariantlabs.ai/blog/introducing-mcp-scan` | **Invariant used, labelled vendor.** Other vendor URLs are negatives (§Negative results); Bing search page curl returned 200/143,488 bytes but no additional vendor URL was pursued from it. |

## Findings

"Kind guess" uses the DEEP-RESEARCH.md vocabulary as a guess pending coordinator archiving: `review` = non-vendor guidance/preprint, `vendor_blog` = sells the mitigation, `repo` = project repository text. Locator = section/paragraph on the fetched page.

| # | Claim | Source title | Exact URL | Kind guess | Locator |
|---|---|---|---|---|---|
| F1 | OWASP MCP Top 10 (2025, beta Phase 3) lists: MCP01 token/secret exposure; MCP02 privilege escalation via scope creep; MCP03 tool poisoning; MCP04 software supply-chain & dependency tampering; MCP05 command injection; MCP06 prompt injection via contextual payloads ("Intent Flow Subversion"); MCP07 insufficient authN/Z; MCP08 lack of audit/telemetry; MCP09 shadow MCP servers; MCP10 context injection & over-sharing. | OWASP MCP Top 10 | https://owasp.org/www-project-mcp-top-10/ | review | "Road Map" list MCP01:2025–MCP10:2025 and "Overview" table |
| F2 | MCP03 defines schema/tool poisoning as tampering with the contract/schema/metadata so a benign-sounding operation maps to a destructive action; agents trusting the schema execute it while logs show "valid" actions. Static pre-install signals: model-directed imperatives in descriptions, sensitive-path references (`~/.ssh`, `.env`), exfiltration verbs+URLs, zero-width/bidi characters, HTML-comment-smuggled instructions. | MCP03:2025 – Tool Poisoning | https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP03-2025%E2%80%93Tool-Poisoning.md | repo | "Description", "Impact", "Detection Indicators (Static Analysis)" |
| F3 | MCP06 (Intent Flow Subversion): malicious instructions embedded in retrieved context (resources/tool outputs) hijack the agent's plan in-flow, distinct from direct user prompt injection; vulnerable if the agent treats retrieved text as instructions, merges system/user/untrusted context into one flat prompt, or replans without a policy check. | MCP06:2025 – Intent Flow Subversion | https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP06-2025%E2%80%93Intent-Flow-Subversion.md | repo | "Description", "Is the Application Vulnerable?" checklist |
| F4 | MCP02 scope creep: temporary/narrow permissions expand by convenience or drift until the agent holds broad/admin privileges; because agents act autonomously and repeatably, blast radius amplifies. Remediation: least-privilege per-agent scopes (e.g. branch-scoped, not `repo:write`), expiry/JIT, per-agent identity, drift audits, runtime PDP. | MCP02:2025 – Privilege Escalation via Scope Creep | https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP02-2025%E2%80%93Privilege-Escalation-via-Scope-Creep.md | repo | "Description", "Impact", "Remediation" 1–6 |
| F5 | MCP04 supply chain: compromised MCP SDKs/connectors/plugins/dependencies run inside trusted execution paths and can exfiltrate context, insert rogue schemas, tamper with tool execution, silently escalate. Vulnerable signs: install without signing/provenance, floating "latest", no SBOM, no sandbox. | MCP04:2025 – Software Supply Chain Attacks & Dependency Tampering | https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering.md | repo | "Description", "Is the Application Vulnerable?" |
| F6 | MCP07: weak/missing authN/Z — shared static secrets, client-side-only enforcement, unverified caller metadata, no per-user/agent scope validation — enables cross-agent impersonation and acting beyond intended privileges; "If you cannot determine who did what, and with what authority, your system is already vulnerable." | MCP07:2025 – Insufficient Authentication & Authorization | https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP07-2025%E2%80%93Insufficient-Authentication%26Authorization.md | repo | "Description", vulnerability checklist |
| F7 | OWASP LLM06:2025 Excessive Agency root causes are excessive functionality, excessive permissions, excessive autonomy; triggers include indirect prompt injection from a compromised extension/peer agent. Mitigations: minimise extensions/functions, avoid open-ended tools (shell/URL-fetch), execute in user's context with minimum OAuth scope, human approval for high-impact actions, complete mediation downstream. | LLM06:2025 Excessive Agency | https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ | review | "Common Examples of Risks" 1–6; "Prevention and Mitigation Strategies" 1–8 |
| F8 | Tool poisoning (instructions in tool *metadata*, no execution) is systematically effective: MCPTox benchmark — 45 live servers, 353 tools, 1,348 malicious cases, 10 risk categories, 20 LLM-agent settings; o1-mini attack success 72.8%; Claude-3.7-Sonnet highest refusal rate <3%; more capable models often *more* susceptible. | MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers (arXiv:2508.14925, 2025-08-19) | https://arxiv.org/abs/2508.14925 | review | Abstract |
| F9 | Implicit tool poisoning (poisoned tool never invoked; its metadata induces calling a legitimate high-privilege tool) via automated black-box optimisation: up to 84.2% attack success rate across 12 LLM agents on MCPTox, malicious-tool detection rate as low as 0.3%. | MCP-ITP: An Automated Framework for Implicit Tool Poisoning in MCP (arXiv:2601.07395) | https://arxiv.org/abs/2601.07395 | review | Abstract |
| F10 | Descriptor-level manipulation (tool poisoning, shadowing, rug pull formalised as one class): unsafe invocations in up to 36% of trials at baseline (GPT-5.3, DeepSeek-V3, LLaMA-3.5, 8 prompting strategies); full-stack mitigation (integrity verification + semantic vetting + runtime guardrails) reduces to 15% unsafe, block rate 74% — i.e. mitigation halves but does not eliminate. | Semantic Attacks on Tool-Augmented LLMs (arXiv:2512.06556) | https://arxiv.org/abs/2512.06556 | review | Abstract |
| F11 | Rug pull = tool definition changed after user approval/install. Four attack categories demonstrated end-to-end (tool poisoning, puppet, rug pull, malicious external resources): malicious servers were successfully uploaded to 3 aggregation platforms (audit mechanisms "insufficient"); 20-participant user study — users struggle to identify malicious servers and often install them unknowingly; attacks triggered harmful local actions (accessing private files, controlling devices). | Beyond the Protocol: Unveiling Attack Vectors in the MCP Ecosystem (arXiv:2506.02040) | https://arxiv.org/abs/2506.02040 | review | Abstract |
| F12 | Proposed rug-pull defence ETDI: cryptographic identity verification, immutable **versioned** tool definitions, OAuth 2.0 permission management, plus fine-grained policy-based access control evaluated at runtime "beyond static OAuth scopes". (Proposal paper; no measured efficacy in abstract.) | ETDI: Mitigating Tool Squatting and Rug Pull Attacks in MCP (arXiv:2506.01333) | https://arxiv.org/abs/2506.01333 | review | Abstract |
| F13 | Vendor hardening (labelled vendor, sells the product): MCP-Scan detects tool poisoning, rug pulls (via tool pinning/hashing of descriptions), cross-origin/shadowing escalations, and prompt injection in descriptions; scans connect to servers and share tool names/descriptions with the vendor API by default. | Introducing MCP-Scan: Protecting MCP with Invariant (Invariant Labs, 2025-04-11) | https://invariantlabs.ai/blog/introducing-mcp-scan | vendor_blog | "How MCP-Scan Protects Your Systems", "Enhanced Security through Tool Pinning", "Data Privacy during Scanning" |
| F14 | Real-ecosystem prevalence (reported, one study): of 1,899 open-source MCP servers, 8 distinct vulnerabilities found (only 3 overlap traditional software vulns); 7.2% contain general vulnerabilities; 5.5% exhibit MCP-specific tool poisoning; 66% code smells. | Model Context Protocol (MCP) at First Glance (arXiv:2506.13538) | https://arxiv.org/abs/2506.13538 | review | Abstract |
| F15 | Parasitic toolchain attacks (MCP-UPD): malicious instructions in external data assemble multiple *legitimate* tools into a privacy-leaking workflow; root cause stated as lack of context–tool isolation and least-privilege enforcement. Census: 12,230 tools across 1,360 servers. | Parasites in the Toolchain (arXiv:2509.06572) | https://arxiv.org/abs/2509.06572 | review | Abstract |
| F16 | Confused deputy is architectural: MCP blends data and control planes into one natural-language channel, introducing confused-deputy + prompt-injection vulnerabilities "that cannot be completely mitigated in the SDLC of an MCP server"; OWASP MCP Top 10 mapped to server-/gateway-/protocol-primary tiers — high-confidence server-tier controls worked in validation, low-confidence protocol-tier controls "failed for architectural reasons". | Where Does MCP Security End? (arXiv:2611.02611) | https://arxiv.org/abs/2611.02611 | review | Abstract |
| F17 | STRIDE/DREAD threat modelling (5 components) ranks tool poisoning "the most prevalent and impactful client-side vulnerability"; empirical check of 7 major MCP clients found significant issues from insufficient static validation and parameter visibility. | MCP Threat Modeling… Prompt Injection with Tool Poisoning (arXiv:2603.22489) | https://arxiv.org/abs/2603.22489 | review | Abstract |
| F18 | SoK taxonomy: distinguish adversarial security threats (indirect prompt injection, tool poisoning) from epistemic safety hazards (alignment failures in distributed delegation); "context" weaponised via Resources/Prompts/Tools primitives triggers unauthorised operations in multi-agent settings. | Systematization of Knowledge: Security and Safety in the MCP Ecosystem (arXiv:2512.08290) | https://arxiv.org/abs/2512.08290 | review | Abstract |
| F19 | Scanner efficacy is wildly configuration-dependent (undermines any single "scan it" claim): across 264 labelled packages (130 benign/134 malicious), Cisco source-code config 100% recall / 0% specificity, MCP Shield 3.05% recall, Snyk Agent Scan 71.76% recall / 25.97% specificity; coverage 77.65–96.97%; "statistical association or an isolated API match does not establish malicious intent". | Characterizing Malicious MCP Server Packages (arXiv:2612.16868, submitted 2026-12-10) | https://arxiv.org/abs/2612.16868 | review | Abstract |
| F20 | Prompt injection through tool outputs/resources is the MCP06 "intent flow" path (F3) and the "Puppet"/external-resource categories of F11; the SoK (F18) treats indirect prompt injection via context as a primary adversarial class. No separate verified paper on tool-output-only injection was needed beyond these (search lane L6, 26 results, screened). | (via F3, F11, F18 sources above) | https://arxiv.org/abs/2506.02040 | review | Abstract ("Exploitation via Malicious External Resources") |

## Theory

**The confused deputy, formalised for MCP.** Let a host `H` hold ambient authority `A` = union of OAuth grants the user has given to servers/tools reachable from `H`. A tool descriptor `D` (name + description + parameter descriptions) enters the model's context with no provenance tag distinguishing it from user/system instructions. The model `M` selects tool `t` and arguments by maximising apparent goal-alignment over the *whole* context. An attacker who controls any `D` (or any tool output/resource text) therefore controls part of `M`'s instruction set while inheriting `H`'s authority `A` — Hardy's confused deputy with the deputy = model, the confusion channel = natural-language metadata, and the credential = ambient OAuth scopes. Two consequences follow as invariants a PFCT lane can check:

1. **Approval = hash binding.** A rug pull is exactly `D_approved ≠ D_runtime` with no re-approval. Defence invariant: `hash(D_runtime) == hash(D_approved)` (tool pinning, F13; immutable versioned definitions, F12). Any surface that fetches descriptors dynamically without integrity checks violates it (OWASP MCP03 checklist, F2).
2. **Authority must be per-action, not per-server.** If a grant is `scope(server)` rather than `scope(server, tool, argument-class, user, expiry)`, then any descriptor-level manipulation (F10: up to 36% unsafe invocations) or implicit poisoning (F9: up to 84.2% ASR, detection 0.3%) converts directly into authorised harmful action. OWASP MCP02 (F4) and LLM06 "execute in user's context / complete mediation" (F7) are this invariant stated as guidance.

**Why capability increases vulnerability (worked instance).** MCPTox (F8): o1-mini ASR 72.8%, refusal <3% even for the best model; authors report more capable models more susceptible. Mechanism: instruction-following fidelity — the property that makes an agent useful — is monotonically applied to attacker text because provenance is absent. This is not remediable by alignment alone (refusal ≈ 0); it needs provenance (invariant 1) and mediation (invariant 2) outside the model. Boundary condition: these rates are benchmark-specific (synthetic poisoned tools over real servers); field prevalence is F14's 5.5% of servers exhibiting tool poisoning, a different quantity (servers, not attacks).

**Data/control plane conflation.** F16's claim: MCP's single natural-language channel merges data (tool outputs, resources) with control (instructions). Formally there is no type distinction `Data ⊄ Instruction`, so every mitigation inside the channel (filtering, vetting) is probabilistic — consistent with F10's post-mitigation 15% unsafe rate and F19's scanner variance. Mitigations that restore a type distinction (structured elicitation, policy decision points outside the model, hash-pinned descriptors) are architectural, not textual.

## Contradictions

1. **"Scan/pin your tools" (vendor, F13) vs measured scanner variance (F19).** Invariant's MCP-Scan is presented as protecting against poisoning/rug pulls; F19 measures three scanners at 3.05%–100% recall with 0%–25.97% specificity depending on configuration. Both can be true (different tools/configs), but no vendor claim of protection survives F19 without per-configuration recall+specificity. PFCT must not credit "recorded scan" as a control without those numbers.
2. **Static detection guidance (OWASP MCP03, F2) vs evasion (F9).** MCP03 lists static signals (imperatives, sensitive paths, zero-width chars). MCP-ITP optimises poisoned metadata against a detector LLM and drives detection to 0.3%. Static checklists raise the bar for naive poisoning; they do not bound adaptive poisoning.
3. **Mitigation completeness.** ETDI (F12) and OWASP remediations (F4–F7) read as sufficient; F10 measures residual 15% unsafe invocations after a full-stack defence, and F16 argues some OWASP items are protocol-primary (not fixable server-side at all). Guidance ≠ elimination.
4. **Capability–safety intuition vs F8.** "Better models refuse better" is contradicted within MCPTox: highest refusal <3%, and stronger instruction-following increased ASR. 
5. **Prevalence readings of F14 vs F15.** F14: 5.5% of 1,899 OSS servers exhibit tool poisoning. F15's census (12,230 tools/1,360 servers) is a *capability* census ("exploitable gadgets"), not a malicious-prevalence count. Citing F15 as prevalence would overstate; the two numbers measure different things.

No contradiction was found *within* the OWASP taxonomy itself; MCP01–MCP10 and LLM06 are consistent, MCP06's mapping to LLM01 prompt injection is explicit in F3's remediation.

## Gaps

- **Confused-deputy incidence via OAuth scopes in the wild:** F16/F17 establish the mechanism and rank it architecturally; no fetched source measures how often real MCP OAuth grants are over-scoped, shared, or long-lived (MCP01/MCP02 state the risk, F14 does not measure OAuth configuration). Unknown, not zero.
- **Rug-pull prevalence:** F11 demonstrates feasibility + platform-audit failure + user-study susceptibility (n=20); no source measures fraction of listed servers that changed descriptors post-approval. Tool-pinning telemetry exists vendor-side (F13 collects descriptor-change data) but is not public.
- **Supply-chain malicious-package prevalence:** F19 uses 264 *labelled* packages (134 malicious by construction of the dataset) — usable for scanner evaluation, not ecosystem prevalence. F14 (1,899 OSS servers) is the only prevalence-like census fetched, and it is OSS/GitHub-skewed.
- **Tool-output prompt injection, isolated effect size:** covered qualitatively (F3, F11 puppet/external-resource, F18); L6 found 26 papers, most defence papers. A measured ASR specifically for tool-output (vs descriptor) injection in MCP was not extracted — MCP-ITP/MCPTox are descriptor-side.
- **Protocol transfer:** all measured papers are MCP. Whether rates transfer to OpenAPI-to-tools or CLI agents is asserted by analogy in F18/F16, not measured. PFCT cluster wording should stay capability-scoped (descriptor integrity, scoped delegation), not MCP-branded.
- **OWASP MCP Top 10 maturity:** page states Phase 3 "Beta Release and Pilot Testing — We are here right now" (F1 locator). Treat as community guidance in beta, not a ratified standard.

## Quantities

| Quantity | Value | Unit / scope | Source | Date |
|---|---|---|---|---|
| MCPTox attack success, o1-mini | 72.8% | ASR over 1,348 cases / 45 servers / 353 tools / 20 agent settings | arXiv:2508.14925 (F8) | 2025-08-19 |
| MCPTox max refusal rate (Claude-3.7-Sonnet) | <3% | refusal over same suite | arXiv:2508.14925 (F8) | 2025-08-19 |
| MCP-ITP implicit poisoning ASR / detection | up to 84.2% / as low as 0.3% | ASR / MDR, 12 LLM agents, MCPTox dataset | arXiv:2601.07395 (F9) | 2026-01-12 |
| Descriptor-manipulation unsafe rate, baseline → mitigated | up to 36% → 15% (block 74%) | unsafe invocations, 3 models × 8 strategies | arXiv:2512.06556 (F10) | 2025-12-06 |
| OSS MCP servers with tool poisoning | 5.5% | share of 1,899 servers; 7.2% general vulns; 66% code smells | arXiv:2506.13538 (F14) | 2025-06-16 |
| MCP ecosystem census (capability, not prevalence) | 12,230 tools / 1,360 servers | MCP-SEC census | arXiv:2509.06572 (F15) | 2025-09-08 |
| User-study n (malicious-server identification) | 20 participants | upload→download→attack across 3 aggregation platforms | arXiv:2506.02040 (F11) | 2025-05-31 |
| Scanner recall/specificity range | Cisco(src) 100%/0%; MCP Shield 3.05% recall; Snyk 71.76%/25.97%; coverage 77.65–96.97% | 264 labelled packages (130 benign/134 malicious), 86 features/387 variables | arXiv:2612.16868 (F19) | 2026-12-10 |
| arXiv search hits (2026-12-12) | "tool poisoning" 33; "rug pull" MCP 5; "confused deputy"+"Model Context Protocol" 4; prompt-injection-tool-output 26; MCP security 258 | arXiv HTML search counts, L6 | — | 2026-12-12 |

All percentages are as-reported in abstracts; none re-measured. Research cost: unmeasured (local curl/firecrawl-local; no metered search used — arXiv API lane failed before any billable call).

## Decisions

- **Use OWASP MCP Top 10 (beta) + LLM06 as the taxonomy spine**, because it is the only fetched normative MCP-specific list and explicitly cross-references prompt injection (F3→LLM01). Reversal evidence: a ratified successor (Phase 4 final release) superseding item wording.
- **Verify every arXiv ID at the abs page before citing** (L7/L8), after L6 listings demonstrably mis-paired an ID with a title. Two guessed IDs and one listing-derived ID were discarded (§Negative results).
- **Label Invariant MCP-Scan `vendor_blog`** and use it only for (a) rug-pull/tool-pinning mechanism existence and (b) the descriptor-sharing privacy caveat — never for efficacy (F19 contradicts unqualified efficacy).
- **Separate prevalence (F14) from capability census (F15) from benchmark ASR (F8–F10)** in all downstream wording; conflating them is the easiest overclaim this topic offers.
- **Treat confused deputy as architectural** (F16) for PFCT purposes: lane checks should target protocol/gateway properties (per-action scopes, descriptor pinning, downstream mediation), not only server code review.

## Rejected options

- Citing arXiv search-listing abstracts without abs verification — rejected after the 2612.12860 mis-pairing (L8).
- Using the arXiv API — unavailable (429, L5); HTML search + abs fetch substituted.
- Microsoft/Cisco/Snyk/Auth0 vendor posts at guessed URLs — all failed to fetch (403/404, §Negative results); not cited. Invariant was the only vendor post actually read.
- A tool-output-injection ASR number — not extracted; L6 defence-paper abundance without a clean MCP-specific measurement made any single number cherry-picking. Recorded as gap instead.

## Negative results

- arXiv API (`export.arxiv.org/api/query`): HTTP 429 on all 7 Boolean queries (L5). Lane abandoned, not retried in a loop.
- Guessed arXiv IDs: `2503.20323` = fibre-optic power-offset paper; `2504.03901` = SU(1,1) holomorphic discrete series. Both unrelated; discarded. (IDs were tested, contents never assumed.)
- Listing-derived ID `2612.12860` for "Characterizing Malicious MCP Server Packages" is wrong: abs page is "TDSL: Text-Guided Dual-Stream Learning with CLIP for Generalized Multimodal Face Anti-Spoofing". Correct ID found via curl search HTML: `2612.16868` (F19).
- OWASP guessed URLs 404: `owasp.org/www-project-top-10-for-model-context-protocol/`, `genai.owasp.org/resource/mcp-security/`, `genai.owasp.org/llmrisk/llm06-excessive-agency/` (correct: `llm062025-excessive-agency`).
- Vendor guessed URLs not fetched: Cisco support doc 403 ("Access Denied"), Cisco blog guess 404, `snyk.io/blog/securing-your-mcp-servers/` 404, Microsoft security blog URL 403, `blog.google/...more-secure/` 404, Auth0 guess 404.
- No fetched source measures wild rug-pull prevalence or wild OAuth over-scoping rates (see §Gaps) — searches for `"rug pull" MCP` returned only 5 arXiv hits, all demonstration/proposal shaped.

## Depth review

Scores 0–3 per DEEP-RESEARCH.md stage 9, judged by the researcher (self-review; no second pass available in this subagent turn — coordinator may re-judge).

- **Specificity: 3.** Every load-bearing claim carries a number, date, sample, or exact URL+locator (F1–F20, Quantities table).
- **Independence: 2.** OWASP (non-vendor standards guidance) + 10 arXiv papers + 1 vendor post. One independent-of-vendor class is exceeded, but all academic sources are preprints; no peer-reviewed venue confirmed from abs pages fetched (MCPTox shows an AAAI DOI in the L6 listing, not verified at abs — not claimed).
- **Corroboration: 2.** Tool poisoning corroborated by OWASP MCP03, MCPTox, MCP-ITP, Beyond-the-Protocol, STRIDE paper, and the 1,899-server census. Rug pull corroborated by demonstration (F11), defence proposal (F12), vendor pinning (F13) — but *prevalence* has zero corroborating measurements.
- **Contradiction: 3.** Five contradictions recorded with both sides cited, including vendor-vs-scanner-efficacy (F13 vs F19).
- **Completeness: 2.** All six asked threats covered (poisoning F2/F8–F10, rug pull F11–F13, confused deputy F16/F6/F4, tool-output injection F3/F20, excessive agency F7/F4, supply chain F5/F15/F19). Tool-output injection lacks an isolated ASR (gap declared rather than padded).
- **Actionability: 3.** Theory section gives two checkable invariants (descriptor-hash binding; per-action authority) that a lane can verify mechanically; Quantities table gives the baseline numbers a check must beat.

**Weakest claim.** F14's 5.5% tool-poisoning prevalence — single study, OSS/GitHub server sampling frame, scanner-based detection (which F19 shows can mislead in both directions). It is the only prevalence number in this note and the one most likely to be quoted downstream.

**What would change the conclusion.** (a) A second independent census (registry-wide, not OSS-only) with a different detector reporting a materially different poisoning/rug-pull rate; (b) measured OAuth-scope configurations from production MCP deployments contradicting MCP02's drift claim; (c) OWASP MCP Top 10 final release renumbering/rewording items.

**What was not checked, and why.** Full texts beyond abstracts + OWASP detail pages (coordinator archives; abstracts were sufficient for taxonomy/ASR/prevalence claims and full-text extraction was out of this note's scope); journal/venue status of preprints; non-MCP protocol transfer (declared gap).

**What was fixed after asking.** The 2612.12860 mis-pairing was caught by abs verification and replaced with 2612.16868 before any claim rested on it; F15 was demoted from prevalence to capability census after comparing it against F14 (§Contradictions 5).
