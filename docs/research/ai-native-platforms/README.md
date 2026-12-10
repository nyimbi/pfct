# AI-native platforms: embedding intelligence per component

**Question:** how should each module/domain/component/subcomponent be analysed for embedding intelligence: where intelligence replaces or extends capability, how token economics bound the design, how real user value is proven, and what guardrails make it safe to ship?

**Queries run (2026-12-10):** "AI-native software platform design token efficiency context engineering cost"; "LLM routing cascade small models frontier cost quality production"; "LLM application evaluation guardrails human in the loop production best practices". Earlier related research is in `prompting-agents-dspy.md` (context engineering, orchestration, judging, injection).

## Findings

**Token economics are set by the harness, not the model.** The Harness Effect analysis names the anti-pattern "token maxing": buying capability with longer traces, more turns, wider tool payloads, and bigger replayed contexts, so tokens per task grow faster than task value while falling per-token prices mask the rise. The decisive lever is the orchestration layer that assembles context, exposes tools, sequences turns, and delegates work. For PFCT this becomes a per-component design obligation: state what context is assembled, which model tier answers first, and the token budget per interaction, or the embedding is not designed.

**Route by expected adequacy, escalate on confidence.** Smart model routing formalizes what production systems converge on: frontier prices sit an order of magnitude above task-adequate smaller models, so each request should go to the cheapest model expected to answer it adequately, with escalation when confidence or quality checks fail. PFCT's AI-native table therefore records routing per component (local small model first, frontier on low confidence, deterministic path where no model is needed), with local-first also serving the data-boundary rule for personal data.

**Evaluation is a measurement layer plus an action layer.** Production evaluation practice combines offline regression tests (catch before ship), online scoring (detect degradation after release), and automated judging at volume; the action layer (validation, guardrails, human review) decides what happens on failure. Every PFCT AI embedding therefore names its golden evaluation set, re-scored on model or prompt change, its human approval point, and its deterministic fallback. An embedding without an evaluation set is a demo, not a capability.

**Value must be named before intelligence is embedded.** Token spend buys nothing without a job or pain it serves. PFCT grounds each row in a `00-users.yaml` id; realm-expanding capabilities (operating on unstructured input, natural-language operation, anomaly surfacing) outrank mere automation of clicks the deterministic UI already reaches, and deterministic mechanisms (idempotency stores, closed code sets, transaction-enforced caps) stay deterministic.

## PFCT itself

Applied reflexively, the framework above is now PFCT's execution contract (`AGENTS.md`, AI-native execution): deterministic gates and scripts first (the deterministic layer), model judgment routed by tier with local-first default and frontier escalation on low confidence (routing), worker packets by reference and research reuse instead of re-derivation (context assembly), compiled prompts per model family exported as plain text for OpenCode agents (compilation, via the DSPy spike), and gate outcomes feeding prompt revision (evaluation loop, with kit prompt defects tracked in `../findings.md`). Provenance is enforced by the `verify` gate: a run header without `model:`/`routing:`/`prompts:` lines fails. The remaining gap is measurement: token spend per lane and routing accuracy in real runs are not yet recorded anywhere, so the economics above are designed, not yet calibrated.

## Sources

All sources archived per `RESEARCH.md` section 4 under `docs/research/sources/`; fetched 2026-12-10. Claims ledger entries KC-15 to KC-17 in `docs/research/findings.yaml`.

| Source | URL | Kind | Credibility | Archive (extract) | Supports |
|---|---|---|---|---|---|
| The Harness Effect (arXiv:2607.06906) | arxiv.org/abs/2607.06906 | review | 0.70 | `sources/src-harness-effect.md` | token maxing diagnosis; harness as token-economics lever |
| Smart Model Routing for Order-of-Magnitude LLM Cost Reduction (arXiv:2611.15911) | arxiv.org/abs/2611.15911 | review | 0.70 | `sources/src-model-routing.md` | cost-quality routing to cheapest adequate model |
| LLM Evaluation Framework for Production Apps (Domino) | domino.ai/blog/llm-evaluation-framework | press | 0.55 | `sources/src-eval-framework.md` | measurement layer (offline/online/judging) and action layer (guardrails, human review) |
| Anthropic, Effective context engineering (earlier note) | anthropic.com/research/effective-context-engineering-for-ai-agents | vendor | 0.60 | `sources/src-anthropic-context.md` | attention budget, just-in-time retrieval, externalized context |
| OWASP LLM01:2026 Prompt Injection (earlier note) | genai.owasp.org/llm2026/llm012026-prompt-injection/ | regulator | 0.90 | `sources/src-owasp-llm01.md` | untrusted model inputs; guardrails must assume injection reaches the model |

## Limitations

The two arXiv sources are preprints read at abstract depth (their HTML full texts were not archived); load-bearing claims drawn from them are capped at `reported` in the claims ledger. Routing savings figures are workload-dependent; PFCT records budgets and routing rules per component rather than importing savings percentages. The kit's own DSPy compilation spike (`dspy_spike/`) is the measured local counterpart for prompt-level token economics; its optimizer results were still in flight when this note was written.
