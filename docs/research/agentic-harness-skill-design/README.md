# Agentic engineering, prompt engineering, harness design, skill design

**Question:** what does current practice say about (a) agentic engineering patterns, (b) prompt engineering for long-horizon agents, (c) harness design around the model, and (d) skill design and packaging, and which of it should PFCT adopt?

**Queries run (2026-12-10):** "Agent Skills specification SKILL.md progressive disclosure Anthropic agentskills.io"; "Anthropic building effective agents workflows agents harness design patterns"; "\"harness engineering\" AI agents 2026 control loop deterministic guardrails evaluation". Earlier related research: `../prompting-agents-dspy/` (context engineering, judge bias, injection, DSPy compilation) and `../ai-native-platforms/` (token economics, routing, evaluation).

## Findings

**Skills are the distribution format for agent capability.** The Agent Skills specification (agentskills.io) defines the now-standard shape: a folder with `SKILL.md` carrying YAML frontmatter (`name` required, max 64 chars, matching the directory; `description` required, max 1024 chars stating what the skill does *and when to use it*), Markdown body, and optional scripts/references/assets. Loading is three-stage progressive disclosure: discovery loads only name+description at startup, activation reads the full body on a task match, and execution pulls references or scripts only as needed. That is exactly the context-economics argument for packaging PFCT as a skill instead of a prompt an operator must remember to paste: the trigger lives in the always-loaded metadata, the workflow costs context only when activated, and the fourteen kit documents stay on disk as references.

**Workflows before agents, patterns before frameworks.** Anthropic's effective-agents guidance distinguishes workflows (LLMs routed through predefined code paths) from agents (LLMs directing their own process), and recommends starting with the simplest composition that works: prompt chaining, routing, parallelization, orchestrator–subagent, evaluator–optimizer. PFCT's architecture already embodies this: the deterministic kernel (`pfct_check.py` gates) *is* the workflow, and the LLM agent operates inside it with judgment calls at defined points. The guidance validates the split and warns against autonomous loops where a predefined path suffices.

**Harness engineering is the reliability discipline.** Current practice (deepset's failure taxonomy; the Harness Effect analysis archived earlier) treats the system around the model — guardrails, context assembly, tool contracts, evaluation loops, state management — as where reliability is actually produced. PFCT is a harness: deterministic kernel, permission allowlist, structured feedback, resumable state (markers, ledgers, RUN-LOG), and provenance records. Two harness gaps were real: gate output was human text an orchestrating harness must scrape, and there was no skill packaging for discovery. Both are fixed in the kit (see Decisions in `../../findings.md` F-KIT-26): `--json` machine-readable gate results, and `skills/pfct/SKILL.md`.

**Prompt engineering at harness scale is compilation plus evaluation.** The long-horizon lesson from the prompting research applies unchanged: instructions are versioned artifacts, tuned per model by optimizers against gate outcomes (DSPy spike), delivered through the skill or prompt bundle, and revised when gate failures cluster. Structure (Question / Read first / Do / Must contain / Standard / Do not) and few-shot exemplars remain the portable form; compiled variants are the tuned form.

## Sources

All sources archived per `RESEARCH.md` section 4 under `../sources/`; fetched 2026-12-10. Claims KC-19 to KC-21 in `../findings.yaml`.

| Source | URL | Kind | Credibility | Archive (extract) | Supports |
|---|---|---|---|---|---|
| Agent Skills specification | agentskills.io/specification | regulator | 0.90 | `sources/src-agentskills-spec.md` | SKILL.md frontmatter constraints, three-stage progressive disclosure |
| Anthropic, Building effective agents | anthropic.com/engineering/building-effective-agents | vendor | 0.60 | `sources/src-anthropic-effective-agents.md` | workflows vs agents, composable patterns, start-simple guidance |
| Harness Engineering (deepset) | deepset.ai/blog/harness-engineering | vendor_blog | 0.35 | `sources/src-deepset-harness.md` | reliability from the system around the model; failure classification |
| The Harness Effect (earlier note) | arxiv.org/abs/2607.06906 | review | 0.70 | `sources/src-harness-effect.md` | harness as the token-economics lever |

## Limitations

BCG's harness-engineering piece was bot-blocked (403) at fetch and is not cited. The Agent Skills spec page converts mostly to tables, so its extract quotes are thinner than other sources (490 quoted chars); the format claims themselves are short and directly checkable against the archived raw. Skill-discovery behaviour varies by harness implementation; the specification describes the intended three stages, not a guarantee every client implements all three.
