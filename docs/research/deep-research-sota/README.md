# Deep research: state of the art

Audit trail for the research behind PFCT's deep-research protocol (`DEEP-RESEARCH.md`, `RESEARCH.md`, `prompts/research.md`, `skills/pfct-deep-research/`). Protocol: `DEEP-RESEARCH.md` and `RESEARCH.md`. Research dates: 2026-12-12 onward. Part of the research-on-research series; siblings: `prompting-agents-dspy/`, `agentic-harness-skill-design/`, `ui-ux/`.

## Market definition

**Question.** What is the current state of the art in deep research (as practised by frontier systems, measured by benchmarks, and implemented in open-source agents), and which of its practices should PFCT's protocol adopt, adapt, or continue to refuse?

**Hidden assumptions.**
- Deep research is now a product category (OpenAI, Google, Perplexity, Anthropic-adjacent tools), not only a prompting technique.
- Benchmarks exist that measure end-to-end research quality (answer correctness, citation support), not only search recall.
- PFCT's protocol makes specific bets (archived evidence, claims ledger, depth review, synthesis documents); SOTA evidence may confirm, sharpen, or overturn each bet.
- Search infrastructure available to this session is constrained (built-in websearch keyless-refused, DuckDuckGo anomaly-blocked, Firecrawl cloud sign-in wall on 2026-12-12 per ui-ux-viz negatives); researchers therefore lean on direct known-URL fetches and `firecrawl-local` scrape, and log every lane honestly.

**Framings considered.**
1. *Vendor systems only:* how OpenAI/Gemini/Perplexity build theirs. Fast, but vendor blogs are marketing-shaped and self-graded.
2. *Evaluation first:* what benchmarks and citation-accuracy studies say actually works and where systems hallucinate. Decides which vendor claims to believe.
3. *Open implementations:* what STORM, GPT-Researcher, LangChain Open Deep Research, and SmolAgents do in code that can be read. Engineers' evidence, weaker on measured quality.

**Chosen:** 2, then 1, then 3. Evaluation evidence decides which practices deserve adoption; vendor system descriptions supply the architecture patterns to test against that evidence; open implementations supply mechanism detail and failure lessons. Framing 1 alone was rejected because vendor self-report cannot distinguish convergence from marketing.

## Sub-questions

| # | Sub-question | What it settles | Depends on |
|---|---|---|---|
| Q1 | How are frontier deep-research systems architected (planning, parallel browsing/searching, synthesis, report writing), per their publishers' primary descriptions? | The architecture patterns to adopt or refuse | none |
| Q2 | How is deep-research quality measured (BrowseComp, DeepResearch Bench, GAIA, FACTS-style grounding, citation precision/recall), and where do systems measurably fail or hallucinate? | Which vendor claims are believable; where verification earns its cost | none |
| Q3 | What retrieval techniques matter (query decomposition and reformulation, parallel and iterative search, source selection/reranking, search-API infrastructure), per recent papers and practitioner evidence? | Search-stage rules for the protocol | none |
| Q4 | What synthesis and verification practices work (claim-level citation checking, outline-first writing, self-critique and revision loops, evidence tables), per papers and system descriptions? | Verification-loop design beyond PFCT's current depth review | none |
| Q5 | What do open-source deep-research implementations (STORM, GPT-Researcher, Open Deep Research, SmolAgents) do in code, and what failure lessons are documented? | Mechanism detail and anti-patterns | Q1-Q4 |
| Q6 | What does deep research cost (tokens, latency, price per task), and when is it worth more than plain search or single-shot RAG, per published measurements? | Economics and the worth-it threshold | Q1, Q2 |
| Q7 | How do systems coordinate researchers and humans (supervisor patterns, user-approved plans, clarification, stopping decisions), and what evidence exists on coordination failure modes? | Coordination and oversight rules | Q1, Q5 |
| Q8 | How did the field move from RAG (2023) through agentic search (2024) to deep-research products and benchmarks (2025-2026) — what changed technically, and what is convergence vs fashion? | Trajectory; which practices are durable | Q1-Q5 |

Q6 to Q8 were added 2026-12-12 under the new eight-question floor (DEEP-RESEARCH.md stage 2; pfct-deep-research skill), which the initial five-question decomposition did not meet.

Q6, synthesis: what PFCT's protocol should change, derived from Q1 to Q5, with each change traced to a claim id.

## Method

Plan written before searching. One researcher per sub-question, given this README, `DEEP-RESEARCH.md`, `RESEARCH.md`, and its question only. Researchers write notes only (`q1-architectures.md` to `q5-implementations.md`); the coordinator archives sources centrally into `docs/research/sources/` and merges registers, preserving the single-writer rule for shared registries.

**Prior corpus first.** `prompting-agents-dspy/` (DSPy compilation, harness evidence), `agentic-harness-skill-design/` (harness architecture), and `unhobbling-harnesses/` already archive adjacent evidence; reuse by id after sha256 verification by the research gate. Do not refetch those.

**Source classes per sub-question** (at least one independent of any vendor):

| Sub-question | Classes |
|---|---|
| Q1 | Publishers' primary system descriptions (OpenAI, Google, Perplexity, Anthropic), reputable technical press with named sourcing |
| Q2 | Peer-reviewed / arXiv benchmark and citation-accuracy papers (BrowseComp, DeepResearch Bench, FACTS grounding, VeriScore-class), benchmark leaderboards with stated method |
| Q3 | Recent arXiv/conference work on agentic search and query reformulation, search-infrastructure providers' technical docs treated as vendor claims |
| Q4 | Papers on citation verification, self-critique/revision loops, and report generation in research agents; systems' own verification descriptions as vendor claims |
| Q5 | The projects' own repositories and papers (STORM, GPT-Researcher, Open Deep Research, SmolAgents) — primary code/docs |

**Inclusion.** Primary sources with stated method; papers with stated evaluation; system cards and engineering blogs treated as vendor claims (scored as such). Published 2024 onward for systems/benchmarks, foundational work labelled as such. **Exclusion.** Listicles and SEO roundups as evidence; vendor quality claims without a benchmark behind them; any single source used alone for a protocol change.

**Archiving.** `RESEARCH.md` section 4 (raw, markdown, located extracts, sha256, INDEX, registry). Claims land in `docs/research/findings.yaml` as `F-DEEPRES-Q1-01` … after synthesis. Inline URLs in the synthesis per the DEEP-RESEARCH.md rule added 2026-12-12.

## Search lanes

Lane 1 (this session): direct known-URL fetches (curl) and `firecrawl-local scrape` with local Chrome for JS pages; DuckDuckGo HTML via curl where not anomaly-blocked; built-in websearch and Firecrawl cloud search were unavailable on 2026-12-12 (keyless/sign-in walls, logged in ui-ux-viz negatives). Each researcher logs its queries verbatim in its note.

## Status

Plan written 2026-12-12. Researcher notes: `q1-architectures.md` to `q8-trajectory.md`, in progress (Q6-Q8 added under the eight-question floor). Synthesis: `SYNTHESIS.md`. Protocol amendments derived from Q6 land in `DEEP-RESEARCH.md`, `RESEARCH.md`, `prompts/research.md`, and `skills/pfct-deep-research/SKILL.md`, each naming its claim ids.
