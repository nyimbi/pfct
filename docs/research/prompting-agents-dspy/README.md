# Prompting, agents, judging, injection defense, and prompt compilation

**Question:** what does current evidence say about (a) context engineering and prompt structure, (b) multi-agent orchestration, (c) LLM-as-judge failure modes, (d) prompt-injection defense for coding agents, and (e) programmatic prompt optimization (DSPy)?

**Queries run (2026-12-10):** "Anthropic context engineering multi-agent orchestration best practices LLM agents"; "LLM-as-judge bias self-preference position bias calibration mitigation research"; "indirect prompt injection coding agents defense OWASP LLM01 guidance"; "DSPy GEPA MIPROv2 prompt optimization signatures assertions backtracking latest"; "OpenAI prompting guide reasoning models agent best practices 2025 2026"; "PRISMA-S search reporting systematic review protocol pre-registration inclusion criteria".

## Findings

**Attention is the scarce resource; curate context, externalize to files.** Anthropic's context-engineering guidance (read in full): good context is the smallest high-signal token set; long contexts degrade recall (context rot) even before the window fills; write structured notes to files, retrieve just-in-time, and let subagents return condensed results rather than raw dumps. Direct consequence for PFCT: lane workers return handoffs, raw output stays in lane files, and the orchestrator's context carries decisions. This shaped `AGENTS.md` (Delegation, context, and effort).

**Multi-agent only where it pays.** Anthropic's 2026 multi-agent guidance (read in full for this note): orchestrator-subagent wins under context pollution, parallelizable subtasks, and specialization; otherwise a well-prompted single agent matches it at a fraction of the tokens (their observed overhead: 3-10x). PFCT's lane delegation is justified by the first condition (dozens of lanes pollute one context); intake, ledgers, and gates stay single-writer orchestrator work.

**Generators must not grade themselves uncritically.** The judge-bias literature (self-preference, position, and verbosity biases in LLM-as-judge) is why `VERIFY.md` now names four failure modes and why PFCT requires blind re-derivation for P0s, `leads` claims, and competitor selection, with the reviewer recorded honestly (`self` / `self:<model>` / `second-opinion:<id>`).

**Prompt injection has no architectural fix; defense is procedural.** OWASP LLM01:2026 is explicit: models do not separate instructions from data, so prevention is intrinsic-boundary impossible today; constrain privilege, assume bypass, and treat retrieved content as untrusted. For a coding agent with shell access reading repos, DB rows, and web pages, PFCT's answer is the Untrusted content section: content is quoted and verified as claims, redirection attempts are logged, credentials are never disclosed on a document's say-so.

**Prompts are compiled artifacts, not prose to hand-tune.** DSPy's model (primary docs read for this note): declare Signatures (typed inputs/outputs), score with a metric, and let an optimizer compile the actual instructions and few-shot examples. MIPROv2 searches instructions and demos jointly by Bayesian optimization; GEPA (ICLR 2026) evolves instructions from natural-language failure feedback on a Pareto frontier and, per secondary benchmarking (treated here as reported, not measured), beats MIPROv2 by over 10% at a fraction of rollouts. DSPy 3.5 removed `dspy.Assert`; `Refine` is the supported best-of-N pattern. PFCT's spike (`dspy_spike/`) tests this against the kit's own gates as the metric.

## AI-generated code degradation (slop)

SlopCodeBench (36 problems, 196 checkpoints, 15 agents) measures two degradation forms over long-horizon iterative extension: structural erosion (complexity concentrating until the module fights every next change) and verbosity (redundant code accumulating because each step adds and nothing removes). No evaluated agent fully solves any problem end-to-end. Attribute-level studies of LLM vs human code reach the same shape of conclusion: quality is an empirical, per-attribute question (complexity, duplication, defect indicators), not a blanket verdict. PFCT's countermeasures follow directly: per-item smallest diffs against a declared scope, search-first reuse, marker/dead-code gates on every done commit, assertion-weakening detection, and dedup audits at platform level. See `EXECUTION.md` (AI slop) and finding F-KIT-17 in `../findings.md`; claim KC-18 in `../findings.yaml`.

## Sources

All sources archived per `RESEARCH.md` section 4 under `docs/research/sources/` (raw bytes, converted markdown, located extract, sha256 in `sources.yaml`); fetched 2026-12-10. Claims ledger: `docs/research/findings.yaml`.

| Source | URL | Kind | Credibility | Archive (extract) | Supports |
|---|---|---|---|---|---|
| Anthropic, Effective context engineering for AI agents (2025-09-29) | anthropic.com/research/effective-context-engineering-for-ai-agents | vendor | 0.60 | `sources/src-anthropic-context.md` | attention budget, context rot, filesystem externalization, few-shot practice |
| Anthropic, Building multi-agent systems (2026-01-23) | claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them | vendor | 0.60 | `sources/src-anthropic-multiagent.md` | orchestrator-subagent conditions, 3-10x token overhead, context protection |
| OWASP GenAI, LLM01:2026 Prompt Injection | genai.owasp.org/llm2026/llm012026-prompt-injection/ | regulator | 0.90 | `sources/src-owasp-llm01.md` | no instruction/data boundary; architectural defense posture |
| Self-Preference Bias in LLM-as-a-Judge (arXiv:2410.21819) | arxiv.org/html/2410.21819v1 | review | 0.70 | `sources/src-judge-bias.md` | self-preference, position, verbosity biases |
| DSPy documentation, MIPROv2 | dspy.ai/current/api/optimizers/MIPROv2/ | vendor | 0.60 | `sources/src-dspy-miprov2.md` | joint instruction+demo Bayesian optimization |
| DSPy GEPA overview (source docs) | github.com/stanfordnlp/dspy (docs/api/optimizers/GEPA/overview.md) | vendor | 0.60 | `sources/src-dspy-gepa.md` | reflective evolution, Pareto selection, feedback metric |
| MIPROv2 vs GEPA comparison (2026-06-24) | particula.tech/blog/dspy-gepa-vs-miprov2-automatic-prompt-optimization | press | 0.45 | `sources/src-gepa-compare.md` | optimizer comparison; benchmark numbers treated as reported (KC-05, unresolved) |

## Limitations

Judge-bias and OpenAI prompting guides were snippet-level in the original session; the arXiv HTML is now archived, OpenAI guides remain unarchived pointers and carry no load-bearing claim here. GEPA-vs-MIPROv2 effect sizes rest on one secondary comparison plus primary optimizer docs; the kit's own spike (`dspy_spike/`) measures them locally rather than trusting this table (claim KC-05 stays unresolved until then).
