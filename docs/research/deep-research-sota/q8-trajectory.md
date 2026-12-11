# Q8 — Trajectory: from RAG through agentic search to deep-research products and benchmarks (2020–2026)

Research dates: 2026-12-12. Protocol: `DEEP-RESEARCH.md`, `RESEARCH.md`. Topic plan: `docs/research/deep-research-sota/README.md` (Q8 row).
Coordinator archives sources centrally; this note carries inline URLs only and writes nothing to `docs/research/sources/`.

## Question and framing

**Question (Q8).** How did the field move from RAG (2023) through agentic search (2024) to deep-research products and benchmarks (2025–2026) — what changed technically, and what is convergence vs fashion?

**Hidden assumptions.**
- "RAG (2023)" in the brief is shorthand: the founding RAG paper is 2020 (fetched, row T1); 2022–2023 is when iterative/agentic retrieval layers were added on top of it. The timeline therefore starts at 2020 and marks the brief's "2023" as the iterative-retrieval era, not RAG's origin.
- Dates are arXiv v1 submission dates unless a row says otherwise. Venue years (e.g. ACL 2023) are not used as timeline dates where an arXiv submitted date was fetched.
- Vendor launch posts are vendor claims (kind `vendor_blog`); arXiv papers are scored `review`; the GitHub repo/API is `repo`/`oss`. Nothing here ranks products.

**Framings considered.**
1. *Product-launch history* (Gemini Dec 2024 → OpenAI Feb 2025 → everyone else): fast, but it dates the idea by its marketing and cannot distinguish convergence from fashion — the exact distinction Q8 asks for. Rejected as primary framing.
2. *Technique trajectory* (chosen): what technically changed at each step — who decides to search, when, against what corpus, producing what artefact, measured how — with dated primary sources per step. Products appear as rows where their technical description is fetched, not as the spine.
3. *Benchmark history alone*: explains measurement, misses the systems being measured. Rejected as primary, kept as the 2025–2026 half of the spine.

**Chosen:** framing 2. The discriminating test for convergence vs fashion used throughout: a practice is convergence if it appears independently in ≥2 fetched primary sources across different years/kinds *and* survives a benchmark/audit row; fashion if it appears in launch copy and benchmark names without a surviving measured effect.

## Search lanes

All fetches 2026-12-12. Built-in `websearch` was not used (coordinator-measured broken, keyless refused — recorded in topic README, not re-tested here). DuckDuckGo and two APIs failed (see Negative results); resolution moved to OpenAlex for ID-finding only, with every load-bearing date then re-verified on the primary page.

| Lane | Query / URL (verbatim) | Tool | Result |
|---|---|---|---|
| L1 direct arXiv | `curl -sL -A "Mozilla/5.0" https://arxiv.org/abs/<id>` for ids 2005.11401, 2210.03629, 2503.09516, 2506.11763, 2508.06600, 2504.12516, 2602.12876, 2402.14207, 2212.10509, 2601.08536, 2512.17776, 2512.20491, 2505.17005 | curl | Dates + abstracts fetched for all 13 correct ids. Three initially-guessed ids (2212.10584, 2402.03216, 2504.02887) fetched *different papers* — discarded, see Negative results. |
| L2 vendor primary | `https://openai.com/index/introducing-deep-research/` ; `https://blog.google/products/gemini/google-gemini-deep-research/` | curl | Both fetched. OpenAI page is the *updated* page (hero date "February 2, 2025", body includes later availability text) — flagged in Findings. Google page carries "Dec 11, 2024". |
| L3 repo primary | `https://api.github.com/repos/assafelovic/gpt-researcher` ; `https://raw.githubusercontent.com/assafelovic/gpt-researcher/master/README.md` | curl | `created_at: 2023-05-12T10:33:54Z`; README architecture section fetched (current version — see Gaps on anachronism). |
| L4 ID resolution | `https://api.openalex.org/works?search=<title>&per-page=3` for BrowseComp, STORM, IRCoT, "DeepResearch Bench II", "deep research agents benchmark 2026", R1-Searcher, agentic-search RL | curl | Resolved BrowseComp→2504.12516, STORM→2402.14207, IRCoT→2212.10509; surfaced DeepResearch Bench II (2601.08536), Step-DeepResearch (2512.20491), DEER (2512.17776), BrowseComp-V3 (2602.12876), R1-Searcher++ (2505.17005). OpenAlex dates were *not* trusted for timeline rows (see Decisions). |
| L5 failed search | `https://html.duckduckgo.com/html/?q=BrowseComp+arxiv+OpenAI+browsing+agents` | curl | No result lines returned (anomaly-blocked/empty). Recorded as negative. |
| L6 failed APIs | `https://export.arxiv.org/api/query?search_query=all:BrowseComp&max_results=5` → HTTP 429; `https://api.semanticscholar.org/graph/v1/paper/search?query=BrowseComp…` → HTTP 429 "Too Many Requests" | curl | Both rate-limited; replaced by L4 + direct abs fetches. |

## Findings

Timeline rows are the load-bearing claims. One row = one claim. `Date basis` states exactly what was fetched; rows whose date could not be read off a fetched page would be marked **undated** — none of the rows below is undated, because every date was re-read on its primary page (the failures that forced this are in Negative results).

| # | Date (basis) | Development | What changed technically | Source (title — URL — kind — locator) |
|---|---|---|---|---|
| T1 | 2020-05-22 (arXiv "[Submitted on 22 May 2020 (v1)]") | RAG: parametric seq2seq + non-parametric dense Wikipedia index; two formulations — same passages across the sequence vs different passages per token | The fixed pipeline everything later modifies: retrieve once from a fixed corpus, then generate. Retrieval is a preprocessing step, not a decision the model makes mid-generation. | "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" — https://arxiv.org/abs/2005.11401 — `review` — submission line + Abstract ("models which combine pre-trained parametric and non-parametric memory") |
| T2 | 2022-10-06 (arXiv v1; rev. 2023-03-10) | ReAct: interleaved reasoning traces and actions; on HotpotQA/Fever it interacts with a Wikipedia API | Search becomes an *action inside* a reasoning trajectory. The model decides the next action after seeing prior observations. This is the template both IRCoT and later agents inherit. | "ReAct: Synergizing Reasoning and Acting in Language Models" — https://arxiv.org/abs/2210.03629 — `review` — submission line + Abstract ("generate both reasoning traces and task-specific actions in an interleaved manner") |
| T3 | 2022-12-20 (arXiv v1; rev. 2023-06-23) | IRCoT: retrieval interleaved with individual CoT sentences; "what to retrieve depends on what has already been derived" | Retrieval trigger moves from the original question to intermediate reasoning sentences. Fetched effect sizes: retrieval up to +21 points, downstream QA up to +15 points across HotpotQA/2WikiMultihopQA/MuSiQue/IIRC, gains also OOD and with Flan-T5-large without training. Prompting-only; no weights change. | "Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions" — https://arxiv.org/abs/2212.10509 — `review` — submission line + Abstract paras 2–4 |
| T4 | 2023-05-12 (GitHub API `created_at`) | GPT-Researcher repo created; README (current version, fetched) describes planner → execution agents → publisher aggregating a cited report, "parallelized agent work" | The OSS product shape: plan (generate research questions) and execute (gather) as separate roles, run in parallel, then publish. **Caveat:** the fetched README describes the *current* architecture; it is not evidence the May-2023 commit had this shape. Date claim rests on `created_at` only. | "assafelovic/gpt-researcher" — https://github.com/assafelovic/gpt-researcher — `repo` — API JSON `created_at: 2023-05-12T10:33:54Z`; README.md § Architecture via https://raw.githubusercontent.com/assafelovic/gpt-researcher/master/README.md |
| T5 | 2024-02-22 (arXiv v1; rev. 2024-04-08) | STORM: pre-writing stage — discover diverse perspectives, simulate multi-perspective expert conversations grounded on internet sources, curate into an outline; FreshWiki evaluation | Research-before-writing becomes an explicit stage with its own artefact (outline) and its own evaluation. Fetched effect: vs an outline-driven RAG baseline, +25% absolute "organized", +10% breadth of coverage (authors' FreshWiki/outline assessment). Also names failure modes that persist: "source bias transfer and over-association of unrelated facts" (Wikipedia-editor feedback). | "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models" — https://arxiv.org/abs/2402.14207 — `review` — submission line + Abstract |
| T6 | 2024-12-11 (page date "Dec 11, 2024") | Google launches Gemini Deep Research: model proposes a multi-step plan for user revision/approval, then iteratively searches ("searching, finding interesting pieces… starting a new search based on what it's learned"), exports a sourced report to a Google Doc | First paired vendor launch in this timeline. Two durable elements enter product copy: (a) user-approved plan before searching, (b) search–learn–search loop over the *live* web, report as the output artefact. Vendor claim, not independently measured here. | "Try Deep Research and Gemini 2.0 Flash Experimental" — https://blog.google/products/gemini/google-gemini-deep-research/ — `vendor_blog` — byline date "Dec 11, 2024" + body paras on plan approval and iterative browsing |
| T7 | 2025-02-02 (hero date on fetched page; see caveat) | OpenAI launches Deep Research in ChatGPT: "a new agentic capability that conducts multi-step research on the internet", powered by an o3 version "optimized for web browsing and data analysis", "find, analyze, and synthesize hundreds of online sources" into an analyst-level report, "pivoting as needed" | The category name stabilises. Technically (per vendor): a reasoning model fine-tuned for browsing replaces prompt-only loops — planning/pivoting is inside the model's reasoning, and the output is a long cited report, not a QA answer. **Caveat:** the fetched page has been updated since launch (body text covers later regional availability); only the hero date + launch description are treated as launch evidence. | "Introducing deep research" — https://openai.com/index/introducing-deep-research/ — `vendor_blog` — hero block "February 2, 2025 / Release" + intro paras |
| T8 | 2025-03-12 (arXiv v1; rev. 2025-08-05) | Search-R1: RL extension where the LLM autonomously generates (multiple) search queries during step-by-step reasoning with real-time retrieval; retrieved-token masking for stable RL; simple outcome-based reward | The search policy itself becomes *trained*, not prompted. Fetched effect (authors, 7 QA datasets, vs RAG baselines under same setting): +41% for Qwen2.5-7B, +20% for Qwen2.5-3B. | "Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning" — https://arxiv.org/abs/2503.09516 — `review` — submission line + Abstract |
| T9 | 2025-04-16 (arXiv v1) | BrowseComp: 1,266 questions requiring "persistently navigating the internet in search of hard-to-find, entangled information"; answers short and easily verifiable | Measurement moves from lookup to *persistence*: the benchmark's own abstract says it sidesteps true user-query distribution/long answers and measures "persistence and creativity in finding information". Short-answer verifiability is a deliberate design trade, and later benchmarks (T11+) exist partly to undo it. | "BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents" — https://arxiv.org/abs/2504.12516 — `review` — submission line + Abstract |
| T10 | 2025-05-22 (arXiv v1) | R1-Searcher++: SFT cold-start then RL for "dynamic knowledge acquisition"; outcome-supervision reward for using *internal* knowledge, plus a memorization mechanism assimilating retrieved information | Second independent RL-search datapoint (converges with T8 on RL-trained query generation) and a new technical concern: when to search at all vs answer from parameters, and whether retrieved facts should be internalised. | "R1-Searcher++: Incentivizing the Dynamic Knowledge Acquisition of LLMs via Reinforcement Learning" — https://arxiv.org/abs/2505.17005 — `review` — submission line + Abstract |
| T11 | 2025-06-13 (arXiv v1) | DeepResearch Bench: 100 PhD-level tasks across 22 fields; reference-based report-quality assessment with adaptive criteria + citation count/accuracy framework; open-sourced | Evaluation artefact changes from short answer (T9) to long report: quality judged against references, and retrieval quality proxied by *effective citation count and citation accuracy*. | "DeepResearch Bench: A Comprehensive Benchmark for Deep Research Agents" — https://arxiv.org/abs/2506.11763 — `review` — submission line + Abstract |
| T12 | 2025-08-08 (arXiv v1) | BrowseComp-Plus: BrowseComp rebuilt on a fixed, curated corpus with human-verified supporting docs and mined negatives; critiques live-API benchmarks as unfair/unreproducible | The corpus pendulum swings back: 2024–25 products search the live web (T6–T7), but controlled measurement needs a frozen corpus (T1's fixed index returns as an *evaluation* requirement). Fetched numbers: Search-R1+BM25 3.86% accuracy vs GPT-5 55.9% on this benchmark (authors' runs). | "BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent" — https://arxiv.org/abs/2508.06600 — `review` — submission line + Abstract |
| T13 | 2025-12-23 (arXiv v1; rev. 2025-12-29) | Step-DeepResearch: end-to-end agent trained via data synthesis on "atomic capabilities" (planning, report writing) + progressive path agentic mid-training → SFT → RL; Checklist-style judger; new ADR-Bench for Chinese-domain scenarios | By late 2025 "deep research agent" is a *training recipe* for a 32B model, not a loop around a frozen model. Fetched vendor-side numbers: 61.4% on Scale AI Research Rubrics; claims parity with closed OpenAI/Gemini systems on ADR-Bench (authors' evaluation — vendor claim, not independent). | "Step-DeepResearch Technical Report" — https://arxiv.org/abs/2512.20491 — `review` (authors' tech report; treat scores as vendor claims) — submission line + Abstract |
| T14 | 2026-01-13 (arXiv v1; rev. 2026-09-10) | DeepResearch Bench II: 132 tasks / 22 domains; 9,430 fine-grained binary rubrics from expert investigative articles (information recall, analysis, presentation); >400 human-hours of expert review. Finding: "even the strongest models satisfy fewer than 50% of the rubrics" | The 2026 audit row: expert-derived, verifiable rubrics replace LLM-defined/coarse criteria, and the strongest systems fail over half of them. This is the fetched contradiction to T6–T7 launch claims (see Contradictions). | "DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Reports" — https://arxiv.org/abs/2601.08536 — `review` — submission line + Abstract |
| T15 | 2026-02-13 (arXiv v1; rev. 2026-02-24) | BrowseComp-V³: 300 multimodal questions, evidence interleaved across text and images, publicly-searchable-evidence requirement, subgoal-driven process evaluation; proposes OmniSeeker agent. Finding: "even state-of-the-art models achieve only 36% accuracy" | Frontier effort moves to multimodal browsing — and scores collapse (36%), i.e. the 2026 extension is measuring a capability that does not yet exist at text-browsing levels. | "BrowseComp-V³: A Visual, Vertical, and Verifiable Benchmark for Multimodal Browsing Agents" — https://arxiv.org/abs/2602.12876 — `review` — submission line + Abstract |

Supporting fetched row (not load-bearing for the trajectory, used in Contradictions): DEER (arXiv 2512.17776, submitted 2025-12-19, rev. 2026-07-13) — expert taxonomy (7 dimensions, 25 subdimensions, 101 rubric items) plus claim verification of cited *and uncited* claims; finding that systems "produce structurally plausible, evidence-citing reports, but still struggle to fully satisfy expert-level user requests and achieve logical completeness". https://arxiv.org/abs/2512.17776 — `review` — submission line + Abstract.

## Theory

Four technical variables change monotonically-ish across T1–T15; each is a place where "convergence vs fashion" can be tested rather than asserted.

**1. Who decides to search (the control variable).**
T1: nobody — retrieval is fixed pre-processing. T2/T3: the reasoning trace decides, via interleaving (prompting only). T4/T5: a planner/architecture decides (separate planner role, curated outline). T6: user approves the plan, then the loop decides. T7: the reasoning model's own pivoting decides. T8/T10/T13: a *trained* policy decides, optimised by outcome reward with retrieved-token masking (T8) or internal/external knowledge rewards (T10). Control migrates foundation→model→training-objective. Convergence evidence: T3, T8, T10, T13 independently make the next search depend on what the previous search returned — that dependency, not any brand, is the through-line.

**2. Corpus (what is searched).**
Fixed index (T1 Wikipedia) → live web APIs (T6, T7, T9) → fixed curated corpus again (T12), now for fairness rather than necessity. T12's abstract states the reason explicitly: live APIs are "dynamic and opaque", hindering "fair comparisons and reproducibility" and isolating the retriever. The pendulum is evaluation-driven, which is why T1 and T12 rhyme.

**3. Output artefact (what a "result" is).**
Short answer (T1–T3 QA, T9 BrowseComp by design) → long cited report (T4 publisher, T5 article, T6/T7 products) → report judged by expert rubrics + citation accuracy (T11, T14, DEER). T9's abstract concedes the trade: short verifiable answers measure persistence but "sidestep… generating long answers". The 2025–26 benchmarks are largely the bill for that sidestep coming due.

**4. Training (whether weights change).**
Prompting-only through T7 products-as-described (T7 vendors an "optimized" model but publishes no recipe) → RL on search trajectories (T8, Mar 2025; T10, May 2025) → full capability-targeted training path (T13, Dec 2025: atomic-capability data synthesis → mid-training → SFT → RL → checklist judger). The 18 months from T8 to T13 are the clearest "technical change" interval in the timeline; pre-2025 progress was architecture/prompting around frozen models.

**Convergence (survives independent replication + an audit row):**
- Interleaved search–reason loops where retrieval depends on intermediate findings (T2, T3, T6, T7, T8, T10).
- Plan/outline before or alongside searching (T4 planner, T5 outline, T6 user-approved plan).
- The long, cited report as the product artefact (T4–T7, T11, T14).
- Citation-groundedness as a measured quantity, not a UI decoration (T11 citation accuracy; DEER claim verification including uncited claims).
- Persistence as the discriminating capability (T9's design premise; T14's <50% rubric result shows it is still the bottleneck).

**Fashion (present in naming/copy, weak or absent in fetched measured effects):**
- The label "deep research" itself: OSS systems with planner/executor/report shape existed from 2023 (T4) and STORM's pre-writing system from Feb 2024 (T5); the term's product meaning was set by Dec 2024/Feb 2025 launches (T6/T7). The label arrived ~1–2 years after the mechanisms.
- Analyst-grade quality claims ("comprehensive report at the level of a research analyst", T7; "hours of research… in just minutes", T6) vs T14's fetched finding that the strongest agents satisfy <50% of expert rubrics, and DEER's "structurally plausible… still struggle to fully satisfy expert-level user requests". The gap between launch copy and 2026 audit is the fashion residual.
- Benchmark proliferation as a genre: BrowseComp (Apr 2025), BrowseComp-Plus (Aug 2025), DeepResearch Bench (Jun 2025), DRB-II (Jan 2026), DEER (Dec 2025), BrowseComp-V³ (Feb 2026) — six fetched benchmarks in ten months, each motivated by a predecessor's insufficiency (T12 on T9, T14 on T11). Some of this is genuine measurement progress (rubric granularity: 100 tasks → 132 tasks/9,430 rubrics); some is the field minting a benchmark per paper. The fetched abstracts support the first reading for T12/T14 (explicit predecessor critiques) and leave the rest undecided.
- Multimodal deep research as a 2026 frontier (T15): real work, but the fetched headline number (36% for SOTA) marks it as aspiration measured, not capability delivered.

## Contradictions

| # | Claim A | Claim B | Assessment |
|---|---|---|---|
| C1 | T7 (OpenAI, Feb 2025): report "at the level of a research analyst"; T6 (Google, Dec 2024): "hours of research at your fingertips in just minutes" | T14 (DRB-II, Jan 2026): "even the strongest models satisfy fewer than 50% of the rubrics"; DEER: systems "still struggle to fully satisfy expert-level user requests and achieve logical completeness" | Not a logical contradiction (different dates, different bars: analyst-grade marketing vs expert-article rubrics), but the trajectory's central tension: launch claims were made against no fetched expert-rubric bar, and when that bar arrived (2026) the systems scored <50%. Treat T6/T7 quality language as vendor_blog throughout — which this note does. |
| C2 | T9 BrowseComp scores agents on live-web browsing with short verifiable answers | T12 BrowseComp-Plus: live-API evaluation is unfair and unreproducible; on a fixed corpus Search-R1+BM25 scores 3.86% (vs GPT-5 55.9%) | T12 does not refute T9's existence; it refutes comparability of T9-era numbers across time/systems. Any cross-year score trend built on live-web benchmarks inherits API drift — the trajectory therefore reports benchmark *designs*, never a merged score trend. |
| C3 | T8 Search-R1: +41% (7B) / +20% (3B) over RAG baselines on QA datasets | T12: the same Search-R1 (paired with BM25) at 3.86% on BrowseComp-Plus | Both are authors'/benchmark numbers on different tasks (multi-step QA vs hard entangled browsing). The contradiction dissolves into a scope lesson: RL-trained search gains measured on QA-style tasks (T8) do not linearly transfer to persistence-style tasks (T9/T12). Neither number is used outside its row. |
| C4 | T5 STORM: +25% organized / +10% breadth vs outline-driven RAG baseline (FreshWiki) | T14/DEER (2026): report quality failures are about recall, analysis, logical completeness — and <50% rubric satisfaction | Different decades of the output artefact: T5's gains are about *organization/breadth* of the pre-writing stage; T14 measures *content* against expert articles. T5's win does not predict T14 performance; organization was solved earlier than completeness, which is itself a finding about what the field optimised first. |

## Gaps

- **Perplexity Deep Research and other 2025 launches: undated here.** No Perplexity (or Anthropic/xAI) launch page was fetched, so no date is asserted for them. The timeline's product rows are Google and OpenAI only. A coordinator pass with a fetched Perplexity page would complete the product set.
- **GPT-Researcher anachronism (T4).** `created_at` dates the repo (2023-05-12), but the fetched README describes the current architecture. No early-2023 commit/tag was fetched, so "planner/executor shape in May 2023" is *not* claimed. What would settle it: earliest release notes or a 2023 commit tree.
- **OpenAI page drift (T7).** The fetched page is post-launch-edited; the hero date "February 2, 2025" is the launch evidence, but body sentences about later availability were not used. A dated launch snapshot (e.g. archived February 2025 version) would harden T7.
- **Citation-accuracy magnitudes.** T11's abstract introduces effective citation count/accuracy but the fetched abstract carries no numbers; DRB-II/DEER rubric counts are fetched, their per-system scores are not (abstracts only). No citation-error rate is asserted anywhere in this note.
- **Costs/latency/pricing** are out of Q8 scope (sibling Q6) and were not fetched; no worth-it threshold is derived here.
- **2023 "RAG in production" adoption** (the brief's "(2023)" anchor as a usage claim) was not fetched and is not asserted; T1–T3 cover the technique lineage instead.
- **IRCoT/ReAct-era breadth:** only the two named papers were fetched (per brief, "only where fetched"). The wider 2023 iterative-retrieval literature (e.g. FLARE-, ITER-RETGEN-class work) is unexamined; gaps there do not affect the dated spine but bound the era's completeness.

## Quantities

| Quantity | Value | Unit / scope | Source row | Date |
|---|---|---|---|---|
| IRCoT retrieval gain | up to 21 | points, multi-step QA (4 datasets) | T3 abstract | 2022-12-20 |
| IRCoT downstream QA gain | up to 15 | points, same datasets | T3 abstract | 2022-12-20 |
| STORM organization gain | +25 | % absolute, FreshWiki outline assessment vs outline-driven RAG baseline | T5 abstract | 2024-02-22 |
| STORM breadth-of-coverage gain | +10 | % (as reported), same assessment | T5 abstract | 2024-02-22 |
| BrowseComp size | 1,266 | questions | T9 abstract | 2025-04-16 |
| Search-R1 gain (Qwen2.5-7B) | +41 | % over RAG baselines, 7 QA datasets, authors' setting | T8 abstract | 2025-03-12 |
| Search-R1 gain (Qwen2.5-3B) | +20 | % over RAG baselines, same setting | T8 abstract | 2025-03-12 |
| DeepResearch Bench size | 100 tasks / 22 fields | PhD-level tasks | T11 abstract | 2025-06-13 |
| BrowseComp-Plus: Search-R1+BM25 | 3.86 | % accuracy | T12 abstract | 2025-08-08 |
| BrowseComp-Plus: GPT-5 | 55.9 | % accuracy | T12 abstract | 2025-08-08 |
| Step-DeepResearch (32B) | 61.4 | % on Scale AI Research Rubrics (authors' run) | T13 abstract | 2025-12-23 |
| DeepResearch Bench II size | 132 tasks / 22 domains / 9,430 rubrics | binary rubrics; >400 human-hours of expert review | T14 abstract | 2026-01-13 |
| DRB-II strongest-system rubric satisfaction | <50 | % of rubrics | T14 abstract | 2026-01-13 |
| BrowseComp-V³ size / SOTA accuracy | 300 questions / 36 | questions; % accuracy, state-of-the-art models | T15 abstract | 2026-02-13 |
| GPT-Researcher repo creation | 2023-05-12 | `created_at` timestamp | T4 GitHub API | 2023-05-12 |

No quantity above is merged across benchmarks; each is scoped to its row's task and authors.

## Decisions

1. **arXiv v1 submission date is the timeline date.** Where a paper was revised (T3 rev. 2023-06-23, T8 rev. 2025-08-05, T14 rev. 2026-09-10), the v1 date opens the row and the revision is noted. Rationale: the question asks when the technique entered the record.
2. **OpenAlex was used only to resolve arXiv IDs, never for dates.** Its STORM/IRCoT entries carry venue-year placeholders (2024-01-01, 2023-01-01) that would have misdated T3/T5 by months; every timeline date was re-read on the fetched arXiv/vendor/repo page.
3. **Vendor launch posts are `vendor_blog` and never load-bearing for measured effects.** T6/T7 rows assert only what launched and how the vendor describes the mechanism; all effect sizes come from `review` rows.
4. **No score-trend line is drawn.** Live-web benchmarks (T9) and fixed-corpus benchmarks (T12) measure different things (C2); the trajectory is a sequence of designs and mechanisms, not a rising curve.
5. **2026 follow-ups included only where fetched on arXiv** (T14, T15, plus DEER as supporting). OpenAlex-surfaced 2026 items without a fetched primary page (e.g. MM-BrowseComp's EMNLP landing) were excluded rather than dated from a search index.
6. **The brief's "RAG (2023)" is treated as the iterative-retrieval era**, with RAG's 2020 origin fetched and rowed (T1) so the misdating is visible rather than silently inherited.

## Rejected options

- **Guessed arXiv IDs as evidence.** Three guessed IDs (2212.10584, 2402.03216, 2504.02887) resolved to unrelated papers (a quantum-circuits paper, M3-Embedding, a qualitative-coding paper). All three fetches were discarded; IDs were then resolved via OpenAlex (L4) and re-verified by title on the abs page. Recorded here because the failure mode — a plausible-looking ID carrying a wrong date into the timeline — is exactly what Q8's "flag anything you cannot date" instruction guards against.
- **OpenAlex `publication_date` as timeline evidence.** Rejected per Decision 2 (venue-year placeholders).
- **Product-launch framing as the spine** (Framing 1). Rejected: it would date "deep research" to Dec 2024/Feb 2025 and erase T2–T5, making convergence indistinguishable from launch timing.
- **DuckDuckGo / arXiv-API / Semantic-Scholar search lanes.** Not rejected on merit — attempted and failed (L5, L6); replaced by L4+direct fetch. Logged so the lane is re-runnable.
- **Inferring a Perplexity/Anthropic launch date from memory.** Rejected outright: undated-by-fetch items are listed under Gaps, never rowed.

## Negative results

- **DuckDuckGo HTML search returned no results** for `BrowseComp arxiv OpenAI browsing agents` (2026-12-12, curl) — consistent with the coordinator's anomaly-block note. Search-engine discovery was unavailable; ID resolution fell back to OpenAlex.
- **`export.arxiv.org` API: HTTP 429** for title searches — arXiv API lane unavailable this session.
- **Semantic Scholar API: HTTP 429** ("Too Many Requests") for paper search — unavailable without a key.
- **Three fetched arXiv pages were the wrong papers** (guessed IDs, see Rejected options): 2212.10584 = "Volume-law to area-law entanglement transition…", 2402.03216 = "M3-Embedding…", 2504.02887 = "Processes Matter: How ML/GAI Approaches Could Support Open Qualitative Coding…". Their submission dates were *not* used for any timeline row.
- **No fetched page supports a merged "deep research quality is improving by X% per year" claim.** Benchmark redesigns between years (C2) make the quantity undefined on current evidence; the absence is recorded rather than filled with a trend line.
- **No fetched primary page for Perplexity Deep Research** was obtained in this pass; its launch date is a gap, not a negative claim about its existence.

## Depth review

Scores are pre-repair → post-repair where a repair was made during this pass (0–3 per `DEEP-RESEARCH.md` stage 9).

| Axis | Score | Sentence |
|---|---|---|
| Specificity | 3 | Every row carries a day-level date read off a fetched page, named effect sizes with units/scopes (Quantities), and exact URLs with locators. |
| Independence | 2 | Sources span `review` (arXiv), `vendor_blog` (Google/OpenAI), and `repo` (GitHub), with the 2026 audit rows (T14, DEER) independent of both vendors. Not 3: the two vendor rows are the vendors' own launch copy, and T13's scores are author-run — both flagged in-row, neither load-bearing for measured effects. |
| Corroboration | 2 | The trajectory's spine claims (interleaving, plan-first, report artefact, RL-trained search) each rest on ≥2 rows from different years/kinds. Individual effect sizes rest on single abstracts (authors' own evaluations) — stated in-row, capped accordingly. |
| Contradiction | 3 | Four contradictions registered with both sides cited (C1–C4); C1 (launch copy vs DRB-II <50%) is carried into the fashion/convergence split rather than averaged away. |
| Completeness | 2 | The dated spine covers every item in the brief plus fetched 2026 follow-ups (T14, T15, DEER). Not 3: Perplexity/other launches unfetched (Gap), GPT-Researcher early-shape unverified (Gap), 2023 production-RAG adoption out of fetched scope. |
| Actionability | 3 | The convergence list names five durable practices with their row evidence, and the fashion list names what to discount in vendor copy — directly consumable by the Q6 synthesis/protocol amendments. |

**Weakest claim.** T4's join of a 2023-05-12 repo-creation date with the *current* README's planner/executor/publisher architecture. The date is solid (`created_at`); the architecture description is from a README fetched in 2026 and may postdate the creation by years. As written, T4 claims the repo and today's described architecture, not that the May-2023 code had that shape — but the row is still the weakest in the table because a careless downstream citation could compress it into "planner/executor deep research existed in May 2023".

**What evidence would change a conclusion.** (a) A fetched early GPT-Researcher release/commit showing the 2023 architecture — would either harden T4 into a true 2023 mechanism row or move the planner/executor shape later, weakening the "label arrived after mechanisms" fashion claim for that row. (b) A dated Perplexity launch page — would add a product row and might reorder T6–T7. (c) Per-system DRB-II/DEER score tables — would let C1 be stated per-system instead of "strongest <50%". (d) An independent (non-author) replication of Search-R1's +41% — would promote T8's effect from authors' claim to corroborated.

**What I did not check, and why.** Perplexity/Anthropic/xAI launches (no fetched page this pass; search lanes broken — see Gaps); pricing/cost (Q6's scope); per-system benchmark tables (abstracts-only fetch depth, sufficient for a trajectory question); the wider 2023 iterative-retrieval literature beyond ReAct/IRCoT (brief-scoped to "only where fetched").

**What I fixed after asking the three questions above.** (1) Replaced all OpenAlex placeholder dates with arXiv-page submission dates after noticing STORM/IRCoT venue-year artefacts (Decision 2). (2) Downgraded T4's claim so the 2023 date attaches only to repo creation, with the anachronism caveat in-row. (3) Quarantined the three wrong-paper fetches into Negative results instead of silently discarding them. (4) Removed any implied cross-benchmark score trend (Decision 4) after C2/C3 showed the numbers are incommensurable. No scores above were raised by repair except Specificity/Contradiction, which improved because the wrong-date rows were caught and re-fetched before writing (pre-repair Specificity would have been 1: three misdated rows).
