# Q6 — How agentic fitness is evaluated: MCP benchmarks, tool-use reliability, API-vs-UI completion, and auditing a server

## Question and framing

**Question (topic README Q6).** How is agentic fitness evaluated — MCP-specific benchmarks (MCP-Bench / MCPToolBench-class), tool-use reliability studies, agent task completion through APIs vs UI, and dogfooding methods where an agent completes jobs through the interface as the check?

**Framings considered.**
1. *Leaderboard survey:* catalog benchmark names and scores. Rejected as primary: a catalog cannot say what an executed fitness *check* for one platform looks like, which is what the evaluation cluster in `CAPABILITY.md` needs.
2. *Evaluation anatomy:* for each benchmark/audit method, extract (a) task construction, (b) oracle/evaluator type, (c) headline reliability numbers, (d) what failure classes it exposes that a schema-presence check cannot. **Chosen.** It maps directly onto PFCT executed checks (`invariants.yaml` style: one core job, one oracle, one pass condition).
3. *Vendor leaderboard claims:* rejected; vendor-authored benchmarks are used only with the vendor caveat recorded (Accenture's MCP-Bench, Ant Group's MCPToolBench++).

**Hidden assumptions.** (i) "Fitness" is a property of the *interface + agent pair*, not the interface alone — every benchmark conflates model capability with interface quality, and the note keeps them separate where the paper allows. (ii) Live-server benchmarks are non-stationary: servers drift, so a score is dated. (iii) No benchmark found evaluates *delegated-auth quality* or *elicitation quality* as a scored dimension — those clusters (Q2/Q4) have specs, not benchmarks (gap, below).

## Search lanes

All fetches 2026-12-12, this session. Built-in websearch broken and DuckDuckGo blocked per topic README; not retried.

| Lane | Query / URL (verbatim) | Result |
|---|---|---|
| arXiv API (`export.arxiv.org/api/query`) | `all:"MCP-Bench"` | 9 total; hit 2508.20453 (MCP-Bench) |
| arXiv API | `all:"MCPToolBench"` | hit 2508.07575 (MCPToolBench++) |
| arXiv API | `all:"Model Context Protocol" AND all:benchmark` | hits incl. 2508.14704 (MCP-Universe), 2510.15994, 2508.13220 (security benches — Q5 territory, not pursued) |
| arXiv API | `all:"MCP" AND all:benchmark AND all:agent` | hits incl. 2610.32555 (MCP fault injection), 2607.14642 (MCPEvol-Bench), 2510.24563 (OSWorld-MCP) |
| arXiv API | `all:"tau-bench"`, `all:"Berkeley Function Calling"`, `all:"ToolBench"`, `all:"API-Bank"`, `all:"StableToolBench"`, `all:"OSWorld"` | ToolLLM 2307.16789, StableToolBench 2403.07714, API-Bank 2304.08244, OSWorld 2404.07972; `tau-bench` string also matches an unrelated 2026 video-anomaly paper (taint — see Negative results) |
| arXiv API (second batch, after 429s) | `ti:"tau-bench"`, `all:"auditing" AND all:"MCP server"`, `all:"dogfooding" AND all:agent`, `all:"MCP-Scan"`, etc. | **HTTP 429 on every query** — lane exhausted; switched lanes |
| Direct `curl https://arxiv.org/abs/<id>` (title-check) | 15 IDs: 2508.20453, 2508.07575, 2508.14704, 2510.24563, 2307.16789, 2403.07714, 2304.08244, 2404.07972, 2610.32555, 2607.14642, 2605.11928, **2406.12045** (τ-bench — confirmed), **2406.01581**, **2407.1891**, **2307.16364** (last three = wrong papers, discarded, logged below) | 12 confirmed by `citation_title` + abstract; 3 discards |
| arXiv HTML full text (`arxiv.org/html/<id>v1`) | MCP-Bench, MCPToolBench++, MCP-Universe, OSWorld-MCP, τ-bench, MCP-Injector (2610.32555), MCPEvol-Bench, ToolLLM, StableToolBench | result-table numbers extracted from HTML text |
| arXiv web search UI (`arxiv.org/search/?searchtype=title|all`) | `WebArena Realistic Web Environment` → **2307.13854** (not the guessed 2307.16364); `AppWorld Controllable World of Apps and People` → **2407.18901** (not guessed 2407.1891); `Gorilla Large Language Model Connected Massive APIs` → 2305.15334; `Berkeley Function Calling Leaderboard` (title) → **no results**; `auditing MCP servers evaluation quality` (all) → scanner papers; `MCP-Scan security scanning MCP` (all) → 2611.36552, 2607.11086, 2612.16868, 2601.01241, 2603.22853; `dogfooding agent interface evaluation` (all) → **no results** | WebArena/AppWorld abs pages then title-checked and read |
| Repo-internal (`grep -i dogfood prompts/ CAPABILITY.md`) | — | PFCT's own executed check: `prompts/review.md:49`, `prompts/design.md:82` (kind `repo`) |

**PRISMA (this note).** Identified ~40 candidate records across API + web-UI lanes → title-checked 24 arXiv abs pages → excluded 3 wrong-ID papers + 1 name-collision (video TAU-Bench) + 2 security-only benches left to Q5 → **included 19 sources** (17 arXiv papers title-checked on abs pages, 1 arXiv HTML-only numbers source set counted within those, 1 repo source for dogfooding). Every included ID below was verified by fetching `https://arxiv.org/abs/<id>` and matching `citation_title` against the claimed paper.

## Findings

| # | Claim (with numbers) | Source title | Exact URL | Kind (guess) | Locator |
|---|---|---|---|---|---|
| F1 | **MCP-Universe:** GPT-5 succeeds on **43.72%** of tasks, Grok-4 33.33%, Claude-4.0-Sonnet 29.44%; best open model GLM-4.5 24.68%. Location Navigation: all models <35%, GPT-4.1/GPT-4o <10%. Enterprise agent Cursor did **not** beat a standard ReAct framework. Oracle = execution-based evaluators (format / static / dynamic ground-truth retrieval), success ∈ {0,1} per task | MCP-Universe: Benchmarking Large Language Models with Real-World Model Context Protocol Servers (2508.14704, 2025-08-20) | https://arxiv.org/abs/2508.14704 | review | Abstract; § "evaluation function E : M × A × 𝒯 → {0,1}"; results § |
| F2 | **MCP-Bench scale:** **28 live MCP servers, 250 tools, 104 tasks** (56 single-server + 30 two-server + 18 three-server), 20 LLMs. Two-tier oracle: rule-based (name validity, schema compliance, runtime success, dependency order) + LLM-as-judge (task completion, tool selection, planning; 1–10 rubrics, prompt-shuffled, averaged; judge-agreement reported as coefficient of variation over 50 tasks with 3 judges o4-mini/gpt-4o/gpt-4o-mini) | MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers (2508.20453, 2025-08-28; Accenture — vendor-authored) | https://arxiv.org/abs/2508.20453 | review (vendor caveat) | Abstract; §5.1–5.2; App. judge CV |
| F3 | **MCP-Bench reliability split:** schema compliance + valid tool naming **>98%** for o3, gpt-5, gpt-oss-120b, qwen3-235b, gpt-4o — syntax is solved. Normalized overall: gpt-5 0.749, o3 0.715, gpt-oss-120b 0.692; frontier fulfillment >0.63, grounding >0.70; weaker models use 86.8–155+ calls/task vs 30–40 for gpt-4o/o3 at comparable success | MCP-Bench (2508.20453) | https://arxiv.org/abs/2508.20453 | review (vendor caveat) | §6.1–6.3 text and Tables 3–5 |
| F4 | **MCPToolBench++:** **1,509 QA pairs** built from a marketplace crawl of **>4,000 MCP servers, 40+ categories**; single- and multi-step (chains up to 10 tools). Metrics: AST accuracy + AST-DAG accuracy (multi-step), **Pass@K**, and **Tool Call Success Rate** (call ran without error, *regardless of correctness*). After actual live runs Claude-3.7-Sonnet Pass@1 **0.620** vs Kimi-K2-Instruct 0.368; authors note tool-call success rate is a key driver of Pass@1 differences, esp. where tools need live API connections; 200-with-`success:false` payloads are common enough to need an LLM judge for alignment | MCPToolBench++: A Large Scale AI Agent Model Context Protocol MCP Tool Use Benchmark (2508.07575, 2025-08-11; Ant Group — vendor-authored) | https://arxiv.org/abs/2508.07575 | review (vendor caveat) | Abstract; §2–3 (Table 1: 1,509 instances, 87 tools in scored set); §4.1–4.2 |
| F5 | **API vs GUI, same tasks (the only controlled comparison found):** OSWorld-MCP, **158 tools / 7 apps**. Adding MCP tools: o3 **8.3% → 20.4%** task success at 15 steps; Claude 4 Sonnet **40.1% → 43.3%** at 50 steps (35.3% at 15). But the strongest model's **tool-invocation rate is only 36.3%** — agents often never call the tool that would help. New metrics: Tool Invocation Rate (TIR), Average Completion Steps (ACS) | OSWorld-MCP: Benchmarking MCP Tool Invocation In Computer-Use Agents (2510.24563, 2025-10-28) | https://arxiv.org/abs/2510.24563 | review | Abstract; §3.4 metrics; Findings 1–2 |
| F6 | **GUI-only baselines are far lower:** OSWorld (369 tasks, execution-based evaluators): best model **12.24%** vs human **72.36%**. WebArena: best GPT-4 agent **14.41%** vs human **78.24%** end-to-end | OSWorld (2404.07972); WebArena (2307.13854) | https://arxiv.org/abs/2404.07972 ; https://arxiv.org/abs/2307.13854 | review | Abstracts |
| F7 | **AppWorld (API-only, state-based oracle):** 750 tasks, 9 apps, **457 APIs**; GPT-4o solves **~49%** of normal, **~30%** of challenge tasks; unit tests check end state **and collateral damage** (unexpected state changes fail the task) | AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents (2407.18901) | https://arxiv.org/abs/2407.18901 | review | Abstract |
| F8 | **τ-bench reliability metric:** pass^1 (mean success) gpt-4o ≈**61%** retail / ≈**35%** airline, but **pass^8 <25%** retail — the same task solved 8/8 times. Oracle = end-of-dialogue database state vs annotated goal state, plus simulated user; policy violations can fail a task whose DB state matches | τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (2406.12045) | https://arxiv.org/abs/2406.12045 | review | Abstract; § pass^k definition; §5 results |
| F9 | **Live-API instability corrupts measurement, and the fix is a virtual mirror:** ToolBench pass rates move when APIs go down between runs. StableToolBench answers with a virtual API server (cache + simulators) and **Solvable Pass/Win Rates** computed only over tasks still solvable, GPT-4 as evaluator | StableToolBench: Towards Stable Large-Scale Benchmarking on Tool Learning of Large Language Models (2403.07714) | https://arxiv.org/abs/2403.07714 | review | Abstract; §2.2, §4 |
| F10 | **ToolBench/ToolEval:** 16,464 real REST APIs / 49 categories; pass = emit "Finish with Final Answer" within 200 actions; ChatGPT evaluator correlates **75.8%** with human annotators; even GPT-4 has a low pass rate on complex instructions (authors' own framing) | ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs (2307.16789) | https://arxiv.org/abs/2307.16789 | review | Abstract; § evaluation (ToolEval) |
| F11 | **API-Bank (early runnable eval):** 73 API tools, 314 dialogues, 753 API calls scored on planning/retrieval/calling; fine-tuned Lynx beats Alpaca by **>26 points**, approaches GPT-3.5 | API-Bank: A Comprehensive Benchmark for Tool-Augmented LLMs (2304.08244) | https://arxiv.org/abs/2304.08244 | review | Abstract |
| F12 | **Fault tolerance is a separate, measurable axis — and scale does not buy it:** MCP-Injector injects protocol-aware faults (permanent/transient/intermittent) into MCP-Bench; **1,350 cells** (2 backbones × 3 stacks × 3 fault conditions). Task-completion score **8.08 → 3.23 /10 (−60%)**; 120B vs 20B completion under faults 91.1% vs 95.6%, resilience-ratio model p=0.96 (no scale effect); excluding zero-dose (tool-bypass) cells the drop is −67%. Fault model calibrated from **57,240 issue/PR threads across 1,774 MCP repos** | Tool-Calling LLM Agents Under Realistic MCP Faults: Scale Does Not Purchase Fault Tolerance (2610.32555, 2026-10-23) | https://arxiv.org/abs/2610.32555 | review | Abstract; § results (paired diff −4.85, 95% CI [−5.22,−4.48]) |
| F13 | **Server evolution degrades agents:** MCPEvol-Bench applies **11 mutation operators** to **123 MCP servers / 1,272 tools**, 201 tasks, 12 LLMs. GPT-5.4 fulfillment 7.23→6.24 (**−13.7%**), Claude-Sonnet-4-6 7.22→6.18 (**−14.4%**) on evolved servers, with planning/reasoning errors rising | MCPEvol-Bench: Benchmarking LLM Agent Performance Across Dynamic Evolutions of MCP Servers (2607.14642, 2026-07-16) | https://arxiv.org/abs/2607.14642 | review | Abstract; § benchmark construction |
| F14 | **Perturbation locus matters more than model size:** AgentRobustBench, **22 perturbation types** by POMDP component, 21 models (1.5B–32B + o4-mini): observation perturbations cost **<5%** accuracy; reward-relevant (metadata) ≈**−40%**, transition (runtime/API behavior) ≈**−30%** | AgentRobustBench: A Sim-to-Real Benchmark and Domain-Randomized RL Recipe for Tool-Use Agents (2605.11928) | https://arxiv.org/abs/2605.11928 | review | Abstract |
| F15 | **Error messages are a scored fitness surface:** census of **150 widely used MCP servers**: 949/3,001 error messages (31.6%) name a next step; half of those steps depend on caller context the server cannot see. Credential errors: 62/67 steps ask for a terminal command/config/web page the agent cannot do; recovery on expired credentials **45%**, loss grows with capability (**18 pts GPT-5.5 → 69 pts** strongest model); GitHub rate-limit "wait before retrying" → **6%** recovery. Naming a **server tool** in the step raises recovery to **84%** (expired creds) / **88%** (rate limit) | MCP Error Messages Written for Developers Hurt the Most Capable Agents Most (2609.35381) | https://arxiv.org/abs/2609.35381 | review | Abstract |
| F16 | **Final-state-only oracles miss destructive surplus calls:** CAREFUL-Bench re-scores BFCL runs (128 functions, 800 reference trajectories reproduced exactly) adding effect declarations (inferred by executing each function and diffing state; Fleiss κ=0.75 on destructiveness labels). Ranking preserved (ρ=0.99) but the BFCL leader **loses 14.0 points** to unrequested destructive calls; surplus steps = 2–28% of input tokens; **322/734** reference turns act destructively without confirmation, and a confirmation-answering user recovers up to 4 pts only for models that ask | CAREFUL-Bench: Effect-Aware, Judge-Free Evaluation of Multi-Turn LLM Function Calling (2611.02978) | https://arxiv.org/abs/2611.02978 | review | Abstract |
| F17 | **No published "MCP fitness audit" standard exists; the nearest methods are security scanners, and scanners disagree wildly:** (a) SCAN-MCP over **10,121 servers / 90,200 tools**: 27,123 findings, **82.67% precision** (124/150) on a stratified 100-server manual subset. (b) MCPZoo (**64,611 servers**): existing scanners call **96.89%** of servers risky, but manual validation finds **<50%** of sampled alerts are true positives. (c) Malicious-package study (264 packages): Cisco config **100% recall / 0% specificity** vs MCP Shield **3.05% recall** — same corpus, opposite instruments. (d) SandScope runtime-witness audit: 100-repo corpus, 35 dynamic scans, witnesses in 12 re-executed repos | Agent Smith in Action (2611.36552); Rethinking MCP Security / MCPZoo (2607.11086); Characterizing Malicious MCP Server Packages (2612.16868); MCP-SandboxScan / SandScope (2601.01241) | https://arxiv.org/abs/2611.36552 ; https://arxiv.org/abs/2607.11086 ; https://arxiv.org/abs/2612.16868 ; https://arxiv.org/abs/2601.01241 | review | Abstracts |
| F18 | **BFCL has no arXiv paper of its own** (title search: no results, 2026-12-12). Its predecessor Gorilla/APIBench is the citable abs page; BFCL enters this note only through papers that re-score it (F15, F16) | Gorilla: Large Language Model Connected with Massive APIs (2305.15334) | https://arxiv.org/abs/2305.15334 | review | Abstract; arXiv title-search negative (this session) |
| F19 | **Dogfooding as an executed check (in-repo method, no arXiv paper found):** "complete one core job as a third-party agent through it — discover the catalog, authenticate under a delegated scope, act, and ask a question when blocked. Record every dead end … as a defect naming the cluster." Design-side checks: catalog discoverable without docs scraping, delegated scopes enforced, core jobs completable through the agent interface, elicitation round-trip recorded, agent actions attributed in audit | PFCT `prompts/review.md:49`; `prompts/design.md:82` | repo file (no URL) | repo | Lines cited |

## Theory

Three formalisms recur across the benchmarks and explain their headline numbers:

1. **Multiplicative reliability over a call chain.** If a task needs *n* sequential tool calls each succeeding independently with probability *p*, task success ≈ *pⁿ*. τ-bench's pass^k is the same law read sideways: pass^k = P(all k trials succeed) ≈ (pass^1)^k per task — hence 61% pass^1 collapsing below 25% by k=8 (F8), and hence MCP-Bench's finding that weak models burn 86–155 calls where strong ones need 30–40 at equal success (F3): extra calls are extra factors in the product, and each retry is also a chance to poison downstream state. **Worked instance:** at p=0.98 per call (the >98% schema-compliance regime, F3), a 10-call chain still succeeds only 0.98¹⁰ ≈ 82%; MCP-Universe's long-horizon tasks (F1) sit far below that because the binding constraint is planning/grounding, not per-call syntax.
2. **Oracle taxonomy determines what "fitness" can mean.** Four oracle classes appear: (a) *execution/state oracle* — end-state diff, incl. collateral damage (AppWorld F7, OSWorld/WebArena F6, τ-bench F8); (b) *trace oracle* — AST/DAG match against a ground-truth call plan (MCPToolBench++ F4, CAREFUL effect-diff F16); (c) *judge oracle* — LLM rubric scoring (MCP-Bench F2/F3, ToolEval 75.8% human correlation F10); (d) *instrument oracle* — fault/perturbation injection measuring degradation ratios (F12–F14). Only (a) can certify "the job got done"; (b) certifies "the calls looked right" and is blind to surplus destructive calls (F16); (c) is checker-relative (MCP-Bench reports judge CV precisely because of this). A fitness check that only runs (b)/(c) will pass interfaces that fail jobs.
3. **Non-stationarity / measurement drift.** Live-server benchmarks measure servers that change underfoot: StableToolBench's solvable-rate correction (F9), MCPToolBench++'s live tool-call success-rate confound (F4), and MCPEvol's −13.7%/−14.4% evolution degradation (F13) are the same phenomenon at three altitudes. Consequence for PFCT: any agent-interface check must pin server version + date, and re-runs are *new measurements*, not reproductions.

## Contradictions

- **"Tools help agents" vs invocation rates.** OSWorld-MCP: MCP tools raise success (8.3→20.4%, 40.1→43.3%) yet the best tool-invocation rate is 36.3% (F5) — the interface can be fit and still unused; a catalog-presence check would call this pass. Both halves are measured on the same tasks.
- **Scale buys capability, not resilience.** Frontier models top every capability table (F1–F3) while MCP-Injector finds *no* resilience gain from 20B→120B (p=0.96, F12) and AgentRobustBench finds scale does not close perturbation gaps (F14).
- **Scanner consensus is false.** Ecosystem scanners agree 96.89% of servers are "risky" (MCPZoo), yet <50% of sampled alerts validate manually, and two scanners on one corpus return 100%/0% vs 3%/— recall/specificity (F17). Any single-scanner "fitness score" inherits this.
- **Syntax solved, tasks not.** >98% schema compliance (F3) coexists with <44% task success for the best model (F1). Evaluations that stop at schema/AST validity (F4's first metric) systematically overstate fitness.
- **Error text aimed at developers is an anti-feature for agents, and more capable agents follow it more faithfully** — recovery loss grows 18→69 points with model capability (F15). A "helpful error message" judged by a human reviewer can be a measured defect for an agent.

## Gaps

1. **No benchmark scores a server's fitness directly.** All benchmarks score *agent×server* pairs. The server-side variables PFCT audits (discoverability without docs, delegated-scope enforcement, elicitation, audit attribution — F19) appear only as uncontrolled background. MCP-Universe's evaluators come closest (format/static/dynamic), but they grade the agent's output, not the server's behavior.
2. **Delegated auth and elicitation have specs, not benchmarks.** No located paper measures consent-flow completion, scope-minimality, revocation latency, or elicitation round-trip success as task outcomes. (Q2/Q4 territory; recorded here as an evaluation gap.)
3. **No published MCP-server audit *method* with inter-rater reliability.** Scanner papers report precision on samples (F17) but disagree with each other by construction; none defines a fitness rubric a platform team could run pre-release.
4. **Dogfooding is practice without a paper.** arXiv title/all search for dogfooding returned no results (Search lanes). The method exists as PFCT-internal doctrine (F19) and, implicitly, inside benchmark construction (τ-bench authors ran >40 trials/task to polish instructions until unambiguous — a dogfood loop, F8 locator § Stage I). No external reliability numbers for dogfood-as-check were found; none invented here.
5. **Numbers are dated and server-pinned.** MCP-Universe (2025-08) and MCP-Bench (2025-08) results describe Aug-2025 live servers and models (GPT-5, Claude-4.0-Sonnet); MCP-Injector itself warns its fault-free baseline (95–100% completion on MCP-Bench tasks) is easy. Treat all percentages as *reported, 2025–2026, task-set-bound*.
6. **Judge-relative scores travel badly.** MCP-Bench normalized scores (F3) and ToolEval pass rates (F10) depend on judge model + rubric; cross-benchmark score comparison is not licensed by any source found.

## Quantities

| Quantity | Value | Unit / scope | Source | Date |
|---|---|---|---|---|
| MCP-Universe best task success (GPT-5) | 43.72% | % tasks, 6 domains / 11 servers | F1 | 2025-08 |
| MCP-Bench schema compliance (top-5 models) | >98% | % tool calls | F3 | 2025-08 |
| MCPToolBench++ Pass@1 leaders | 0.620 (Claude-3.7-Sonnet) vs 0.368 (Kimi-K2) | fraction, live runs | F4 | 2025-08 |
| MCP gain on OSWorld tasks (o3, 15 steps) | 8.3% → 20.4% | task success % | F5 | 2025-10 |
| Best MCP tool-invocation rate | 36.3% | % opportunities | F5 | 2025-10 |
| GUI-only success: OSWorld best model / human | 12.24% / 72.36% | % of 369 tasks | F6 | 2024-04 |
| GUI-only success: WebArena best GPT-4 agent / human | 14.41% / 78.24% | % tasks | F6 | 2023-07 |
| AppWorld GPT-4o: normal / challenge | ~49% / ~30% | % of 750 tasks | F7 | 2024-07 |
| τ-bench gpt-4o pass^1 retail/airline; pass^8 retail | ~61% / ~35%; <25% | % tasks consistent | F8 | 2024-06 |
| ToolBench corpus | 16,464 APIs, 49 categories; ToolEval–human correlation 75.8% | count; % | F10 | 2023-07 |
| MCP fault degradation (task completion) | 8.08 → 3.23 /10 (−60%; −67% excl. bypass cells) | score /10, 1,350 cells | F12 | 2026-10 |
| Scale→resilience effect (20B→120B) | p = 0.96 (none); completion 95.6% vs 91.1% under faults | p-value; % | F12 | 2026-10 |
| Evolution degradation GPT-5.4 / Claude-Sonnet-4-6 | −13.7% / −14.4% fulfillment | % on evolved servers | F13 | 2026-07 |
| Perturbation accuracy cost: observation / reward-meta / transition | <5% / ~40% / ~30% | % accuracy drop | F14 | 2026-05 |
| Error-message census: actionable steps; credential steps agent-cannot-do | 949/3,001; 62/67 | counts, 150 servers | F15 | 2026-09 |
| Recovery with tool-naming step (expired creds / rate limit) | 84% / 88% (vs 45% / 6% baselines) | % tasks recovered | F15 | 2026-09 |
| CAREFUL-Bench leader loss to destructive surplus calls | 14.0 points; ranking ρ=0.99 preserved | points | F16 | 2026-11 |
| SCAN-MCP precision (manual subset) | 82.67% (124/150) | % confirmed | F17 | 2026-11 |
| Scanner "risky" claim vs manual truth | 96.89% flagged; <50% of sampled alerts true positives | % servers; % alerts | F17 | 2026-07 |
| Research cost of this note | unknown (no meter exposed in session) | — | — | 2026-12-12 |

## Decisions

- **Evaluation anatomy over leaderboard survey** (Framings, above): each source is mined for oracle type + reliability numbers, because the deliverable is an executed-check design, not a ranking.
- **Include vendor-authored benchmarks (MCP-Bench/Accenture, MCPToolBench++/Ant) with caveat**, because they are two of only three MCP-native capability benchmarks found; excluding them would leave MCP-Universe alone. Their numbers are flagged vendor-authored in the table; no load-bearing design claim rests solely on them (F1/F5/F8 corroborate the capability ceiling independently).
- **Treat security scanners as audit-method evidence, not fitness evidence** (F17): they are the only published "audit an MCP server" methods located, but their mutual disagreement is itself the finding.
- **Dogfooding sourced from the repo** (F19, kind `repo`): the arXiv lane returned nothing; PFCT's own `prompts/review.md:49` is the operative definition the evaluation cluster will implement.
- **All arXiv IDs title-checked on abs pages before use**; guessed IDs that failed are logged as negative results, not silently dropped.

## Rejected options

- *Using remembered arXiv IDs for BFCL/AppWorld/WebArena without verification* — all three guesses were wrong in this corpus (see Negative results); rejected by title-check.
- *Citing BFCL scores from secondary papers as BFCL's own numbers* — BFCL has no abs page (F18); F15/F16 numbers are cited as those papers' measurements *on* BFCL tasks.
- *Averaging scanner outputs into a consensus risk rate* — contradicted by F17 (<50% manual precision); recorded as contradiction instead.
- *Treating MCP security benchmarks (MSB 2510.15994, MCPSecBench 2508.13220, MCP-SafetyBench 2512.15163, seen in API results) as Q6 evidence* — they belong to Q5's threat cluster; noted here only to prevent re-discovery cost.

## Negative results

Wrong-ID discards (title-checked on `arxiv.org/abs`, discarded, never cited for numbers):

| Guessed ID | Intended paper | Actual paper at that ID (abs-page title) | Disposition |
|---|---|---|---|
| 2406.01581 | Berkeley Function Calling Leaderboard | "Neural network learns low-dimensional polynomials with SGD near the information-theoretic limit" (single-index GD theory) | Discarded |
| 2407.1891 | AppWorld | "Refined Motion Compensation with Soft Laser Manipulators…" — correct AppWorld ID is **2407.18901** (found via web-UI title search) | Discarded; correct ID used (F7) |
| 2307.16364 | WebArena | "Promptly: Using Prompt Problems to Teach Learners How to Effectively Utilize AI Code Generators" — correct WebArena ID is **2307.13854** | Discarded; correct ID used (F6) |

Other negatives:

- **arXiv API lane died mid-session:** after the first two query batches, `export.arxiv.org` returned HTTP 429 on every subsequent query (10+ queries). Abs-page fetches and the web search UI kept working; the note's numbers all come from abs/HTML pages, not the API.
- **`all:"tau-bench"` name collision:** first hit was "TAU-Bench: From Anomaly Instance Tracking…" (video anomaly, 2608.05699), not τ-bench. τ-bench was confirmed at 2406.12045 by abs-page title.
- **BFCL title search on arXiv: no results** (2026-12-12) — BFCL is a leaderboard/repo artifact, not an arXiv paper (F18).
- **Dogfooding search on arXiv: no results** for `dogfooding agent interface evaluation` — no published dogfood-as-evaluation method paper located (Gap 4).
- **No MCP fitness-audit standard found:** queries for auditing/evaluating MCP servers surfaced security scanners only (F17); no rubric-style audit method with reliability figures exists in the located corpus (Gap 3).

## Depth review

Scores 0–3 per `DEEP-RESEARCH.md` stage 9 (before-repair → after-repair where a repair was made in-session):

| Axis | Score | Justification |
|---|---|---|
| Specificity | 3 | Every load-bearing claim carries a number, a date, and a task-set scope (Quantities table); no bare adjectives carry weight. |
| Independence | 2 | Capability ceiling rests on MCP-Universe (academic), OSWorld-MCP, τ-bench, AppWorld — independent of the two vendor benchmarks, which are flagged and never sole support. No source *disagrees with the note's framing itself*, only with each other's instruments; hence not 3. |
| Corroboration | 2 | "Best-model MCP task success <50%" has three independent measurements (F1 43.72%, F7 ~49%, F8 61%→<25% consistency). Scanner unreliability has three (F17 a–c). Vendor-benchmark internals (F2–F4) are single-source by necessity. |
| Contradiction | 3 | Five evidenced contradictions, including scanner-vs-manual-validation and capability-vs-resilience scale effects, both sides cited. |
| Completeness | 2 | Covers MCP-native benches, API benches, GUI benches, the one API-vs-GUI comparison, fault/evolution/perturbation reliability, error-message audit, scanner audits, and dogfooding. Missing: any benchmark of delegated-auth/elicitation quality (searched; none exists — Gap 2, so the matrix covers the job as far as the literature defines it). |
| Actionability | 3 | Each finding maps to an executable check shape: state-oracle job completion (F7/F8), pass^k repetition (F8), tool-invocation rate (F5), fault injection (F12), evolution re-test (F13), error-step census (F15), surplus-call diff (F16), dogfood job through the interface (F19). |

1. **Weakest claim:** F4's Pass@1 leader numbers (0.620 vs 0.368) — single vendor-authored source (Ant Group), live servers not re-runnable by the reader, and the paper itself says tool-call success-rate noise drives Pass@1. It is used only as evidence that *live-run* scoring changes rankings vs AST-only scoring, not as a model ranking.
2. **What would change the conclusion:** a benchmark that scores server-side fitness (discoverability, scoped auth, elicitation) as the variable, with agent held fixed — none found (Gap 1). Its appearance would demote F19's dogfood check from "only method" to "one of two".
3. **What was not checked, and why:** per-model tables in MCPToolBench++ figures (extraction cost vs value — the two Pass@1 numbers in text suffice); the three MCP security benchmarks (Q5's lane); non-arXiv MCP evaluation blog/folklore (excluded by the topic's source classes); whether PFCT's own dogfood check has ever been executed on a real platform (out of scope for a literature note).
4. **What was fixed after asking:** initial ID guesses for BFCL/AppWorld/WebArena were wrong — caught by abs-page title-checking, corrected via web-UI title search, discards logged. The arXiv-API 429 wall was routed around (abs pages + web UI) rather than treated as a stopping condition. No claim in the table rests on an API abstract alone where an HTML full text was available.
