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

Synthesis (after Q1-Q8): what PFCT's protocol should change, derived from all eight questions, with each change traced to a claim id.

## Method

Plan written before searching. One researcher per sub-question (eight after the floor amendment), given this README, `DEEP-RESEARCH.md`, `RESEARCH.md`, and its question only. Researchers write notes only (`q1-architectures.md` to `q5-implementations.md`); the coordinator archives sources centrally into `docs/research/sources/` and merges registers, preserving the single-writer rule for shared registries.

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

## Sources

68 new archived sources (raw bytes, converted markdown, located extracts, sha256 in `docs/research/sources.yaml` and `docs/research/sources/INDEX.md`, ids `src-dr-*`), plus reuse after sha verification by the research gate: `src-wcag22` is not used here; prior corpus reused is methodological (ui-ux Q3 judge evidence, prompting-agents-dspy harness sources) cited in notes where load-bearing. Findings `F-DEEPRES-Q1-01` to `F-DEEPRES-Q8-04` (37 claims) are in `docs/research/findings.yaml`.

PRISMA (this topic): 70 candidate URLs fetched centrally from researchers' lists; excluded 2 at screening (Perplexity pricing JS shell with 77-char markdown; Brave marketing variant lacking the claimed FreshQA/$18 figures); archived 68, plus 1 Perplexity product page added during review repair (69 topic sources). Researcher-level attempts that never reached central archiving (Perplexity Sonar post, OpenAI API deep-research post redirect, guessed slugs) are logged in the q-notes' Negative results.

| Question | Sources archived (of the topic's set) | Independent of vendor? |
|---|---|---|
| Q1 architectures | src-dr-openai-launch, src-dr-openai-system-card, src-dr-google-launch, src-dr-gemini-overview, src-dr-perplexity-launch, src-dr-perplexity-computer, src-dr-anthropic-multi-agent | no (vendor primaries, labelled; independence supplied by Q2) |
| Q2 evaluation | src-dr-browsecomp, src-dr-deepbench, src-dr-deepbench2, src-dr-gaia, src-dr-facts, src-dr-alce, src-dr-factscore, src-dr-safe, src-dr-veriscore, src-dr-reasons, src-dr-walters, src-dr-mtbench, src-dr-position-bias, src-dr-assistantbench, src-dr-hle | yes (papers; BrowseComp/OpenAI and FACTS/Google downgraded to vendor kind in notes) |
| Q3 retrieval | src-dr-react, src-dr-ircot, src-dr-flare, src-dr-self-rag, src-dr-adaptive-rag, src-dr-search-r1, src-dr-hybrid-deep-searcher, src-dr-argus, src-dr-reform-repro, src-dr-reformir, src-dr-qpp-utility, src-dr-rerank-before-reason, src-dr-soars, src-dr-questions-gambit, src-dr-tavily-search, src-dr-tavily-extract, src-dr-exa-deep, src-dr-exa-search, src-dr-brave-docs | yes for papers; provider docs labelled vendor |
| Q4 verification | src-dr-alce, src-dr-longcite, src-dr-veriscore, src-dr-verifastscore, src-dr-ewe, src-dr-facts, src-dr-storm-paper, src-dr-self-refine, src-dr-self-correct (+ vendor pages labelled) | yes (papers) |
| Q5 implementations | src-dr-storm-readme, src-dr-storm-paper, src-dr-gptr-readme, src-dr-gptr-deep-docs, src-dr-langchain-readme, src-dr-langchain-config, src-dr-langchain-deep-researcher, src-dr-langchain-prompts, src-dr-smolagents-run, src-dr-hf-blog | no (projects' own code; mechanism claims rest on code) |
| Q6 economics | src-dr-langchain-readme, src-dr-browsecomp, src-dr-deepbench, src-dr-openai-launch, src-dr-openai-pro-tiers, src-dr-o3-deep-research-pricing, src-dr-o4mini-deep-research-pricing, src-dr-perplexity-launch, src-dr-gemini-subscriptions | mixed (measured table + labelled vendor pricing) |
| Q7 coordination | src-dr-google-launch, src-dr-openai-launch, src-dr-anthropic-multi-agent, src-dr-langchain-prompts, src-dr-langchain-deep-researcher, src-dr-langchain-config, src-dr-costorm, src-dr-mast, src-dr-storm-paper | yes (MAST + papers; vendor systems labelled) |
| Q8 trajectory | src-dr-rag-2020, src-dr-react, src-dr-ircot, src-dr-storm-paper, src-dr-google-launch, src-dr-openai-launch, src-dr-search-r1, src-dr-r1-searcher-plus, src-dr-browsecomp, src-dr-browsecomp-plus, src-dr-deepbench, src-dr-deepbench2, src-dr-deer, src-dr-step-deepresearch, src-dr-browsecomp-v3 | yes (dated primaries) |

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| Eight-question floor adopted here (Q6-Q8 added mid-run): economics, coordination, trajectory join architectures/evaluation/retrieval/verification/implementations | F-DEEPRES-Q6-01, F-DEEPRES-Q7-01, F-DEEPRES-Q8-01 (the added questions carried load-bearing findings) | Original five-question decomposition | Two consecutive topics where questions 6-8 produce no load-bearing claim |
| Retrieval discipline added to DEEP-RESEARCH stage 4: iterate conditioned on derivations; reformulation as budgeted selection; rerank before reasoning spend; coordinate parallel search against duplication | F-DEEPRES-Q3-01 to Q3-04 | One-shot search per sub-question; unbounded reformulation | A replication shows one-shot matching iterative on multi-hop research tasks |
| Claim-level verification added to synthesis stage: decompose claims, entailment-check against extracts, keep support/correctness/completeness separate, revision needs external feedback | F-DEEPRES-Q4-01 to Q4-06, F-DEEPRES-Q2-02 | Depth review alone as the verification step | A checker study shows frontier judges reliably exceeding the measured agreement rates |
| Delegation packets must carry objective + output format + tool guidance + boundaries (anti-duplication) | F-DEEPRES-Q7-02, F-DEEPRES-Q7-04 | Question-only packets | — (mechanism, not a measured bet) |
| Cost recorded per topic (tokens/dollars where measurable); routing expensive work to cheaper tiers; no turn budgets | F-DEEPRES-Q6-01, F-DEEPRES-Q6-02 | Fixed tool-call caps (removed 2026-12-12); ignoring cost | Measured cost tables stop being published |
| Vendor benchmark numbers always dated, scoped, and kind-downgraded (BrowseComp/OpenAI, FACTS/Google); no cross-benchmark score trends | F-DEEPRES-Q2-01 to Q2-04, F-DEEPRES-Q8-03, F-DEEPRES-Q1-04 | Treating vendor tables as neutral measurement | Independent replications confirm the specific numbers |

## Rejected options

- **Vendor architecture descriptions as quality evidence:** Q1's primaries are all vendor claims; quality adjudication belongs to Q2's independent benchmarks, and the two contradicted each other where both exist (F-DEEPRES-Q1-04).
- **A provider recommendation (Tavily vs Exa vs Brave):** no independent benchmark was found through any lane used; the protocol adopts search *techniques*, not a vendor (F-DEEPRES-Q3-05).
- **Turn/tool-call budgets as quality guards:** removed from the skill this session at the owner's direction; the fetched evidence binds cost through recording and routing (Q6), and stopping through information sufficiency (Q7), not counts.
- **Averaging Self-Refine vs Huang et al.:** the split (feedback externality × task verifiability) is recorded as the finding, not a winner (F-DEEPRES-Q4-04).

## Negative results

Not fetched after named attempts (2026-12-12): Perplexity Sonar announcement (no canonical post located; slug guesses 404); OpenAI API deep-research post (redirects to general guide); Perplexity pricing page content (JS shell, 77-char markdown — dropped from archive); Brave marketing-page numbers (fetched variant lacks the FreshQA/$18 claims — dropped, claim recorded as vendor-unconfirmed); BrowseComp-Plus via arXiv API (429s; fetched via abs page under Q8 instead); live December 2026 leaderboards (none fetched — all numbers are dated paper snapshots); any independent Tavily/Exa/Brave benchmark (none found); any production deep-research system's own citation existence-audit (none published in fetched set).

## Citation discharge

```
Requirement: report completeness and citation support are different quantities, both measurable and both low (src-dr-deepbench2: best system 45.40% of 9,430 rubrics; recall 39.98% vs presentation 89.16%).
Conditions: (1) synthesis claims completeness from citation counts; (2) no rubric/recall measurement exists.
Discharge: PFCT syntheses claim completeness of coverage (1); citation counts alone were the available proxy (2).
Derivation: synthesis stage now requires claim-level support checks AND a completeness statement scoped by rubrics/sub-questions answered — support precision never substitutes for recall (F-DEEPRES-Q2-02).
Stop: Bench II rubrics are expert-report-derived for its 132 tasks; PFCT topics are not expert-report tasks, so the transfer is the measurement discipline (separate the quantities), not the percentages.
```

```
Requirement: subagents given short instructions performed the exact same searches (duplication); the fix is objective + output format + tool guidance + clear boundaries per subagent (src-dr-anthropic-multi-agent; corroborated by redundancy rates in src-dr-mast).
Conditions: (1) parallel delegation; (2) packets under-specify partition/output.
Discharge: PFCT research (this topic included) delegates per sub-question in parallel (1); earlier packets specified question + output path but not boundaries/tool guidance explicitly (2 partially).
Derivation: DEEP-RESEARCH stage 3 delegation packets and the pfct-deep-research skill now require the four packet elements; the coordinator re-checks overlap at synthesis (F-DEEPRES-Q7-02).
Stop: Anthropic's case is one vendor's internal anecdote; MAST rates are general multi-agent traces, not deep-research-specific — the rule is cheap insurance, labelled as such.
```

```
Requirement: intrinsic self-correction without external feedback degrades verifiable reasoning, while oracle/external-feedback correction improves it (src-dr-self-correct vs src-dr-self-refine, split by feedback source and task type).
Conditions: (1) revision loop uses only the model's own judgement; (2) task has a verifiable answer.
Discharge: synthesis revision passes in a PFCT run are self-critique (1) on claims that are checkable against extracts (2).
Derivation: verification must be externalised — entailment checks against archived extracts, judge ensembles, or a fresh-context reviewer — before revision is trusted (F-DEEPRES-Q4-04).
Stop: open-ended judged-quality writing (Self-Refine's tasks) is the boundary where self-revision retains value; the rule binds factual synthesis claims.
```

## Depth review

| Axis | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Synthesis |
|---|---|---|---|---|---|---|---|---|---|
| Specificity | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Independence | 0 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 |
| Corroboration | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Contradiction | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Completeness | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Actionability | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 3 |

**Synthesis axis sentences.** Specificity 3: every synthesis claim carries ids, numbers, and dates. Independence 2: Q1's vendor-only lane (score 0 in its note) is discharged at topic level by Q2's independent benchmarks, not by Q1 itself. Corroboration 2: verification rules rest on multiple papers; cost rests on one measured table. Contradiction 3: registers in q-notes plus the independent review. Completeness 2: Sonar primaries and live leaderboards absent. Actionability 3: amendments applied with claim traces.

**Weakest claim.** F-DEEPRES-Q1-02 (Anthropic's token-usage-explains-80%-variance analysis, three factors jointly 95% on their internal eval) rests on one vendor's undisclosed internal analysis; it is not used in any protocol rule and is retained only as a labelled vendor claim.

**What would change the conclusion.** An independent replication of the token-variance result, or a fetched primary for BrowseComp-Plus's full results table, would harden Q2/Q6 numbers; a provider benchmark (any lane) would unblock a search-vendor recommendation.

**Not checked.** Perplexity Sonar primaries; live leaderboards at fetch date; full-text tables inside arXiv PDFs for several Q2/Q3 papers (abstracts + HTML where available); non-English deep-research systems.

**Fixed during research.** Wrong-paper fetches discarded on inspection (Q8's three wrong arXiv IDs, Q2's wrong DOI guesses corrected via EuropePMC); vendor-vs-code concurrency discrepancy recorded instead of averaged (Q5); the eight-question floor applied mid-run by adding Q6-Q8 rather than rationalising the original five.

## Independent review

`REVIEW.md` (2026-12-12): verdict "not sound as archived", repaired to sound. The hostile spot-check verified registry linkage, 136/136 verbatim quotes, and the LangChain cost arithmetic, but found the core defect that the archive held arXiv abstract pages while researchers read full texts — Bench II percentages, BrowseComp calibration, FACTS judge spread, ALCE agreement, Huang degradation numbers, and all MAST rates were in neither extract nor markdown. Repairs applied: 14 papers re-archived as full texts (HTML, or PDF via pdftotext for FACTS/ALCE/VeriScore) with extracts rebuilt around the cited numbers, Perplexity product page archived for the 36.4% figure, phantom stage-9 amendment actually added, skill packet contradiction and missing cost rule fixed, eight-question floor labelled editorial, log-law and strength-label overstatements corrected, timeline rows pointed at claims. Residual: Q1 remains vendor-only inside its note (discharged by Q2), cost rests on one measured table, MAST transfer stays labelled inference.

## Status

Plan written 2026-12-12. Research executed 2026-12-12: notes `q1-architectures.md` to `q8-trajectory.md`, `SYNTHESIS.md`, registers merged into `docs/research/sources.yaml`/`findings.yaml` (68 sources, 37 claims). Protocol amendments derived from the synthesis land in `DEEP-RESEARCH.md`, `prompts/research.md`, and `skills/pfct-deep-research/SKILL.md`, each naming its claim ids. Independent review: `REVIEW.md`.
