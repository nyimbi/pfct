# argus

- locator-scope: archived extract for src-dr-argus-full
- url: https://arxiv.org/html/2605.16217
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: dd212fbd1e689afdb1ac5c1cc5e9facd430eedad7483e8380f2f10fd11875b61
- raw: docs/research/sources/raw/src-dr-argus-full.html | markdown: docs/research/sources/md/src-dr-argus-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Deep research agents have achieved remarkable progress on complex information seeking tasks. Even long ReAct style rollouts explore only a single trajectory, while recent state of the art systems scale inference time compute via parallel search and aggregation. Yet deep research answers are composed of complementary pieces of evidence, which parallel rollouts often duplicate rather than complete, yielding diminishing returns while pushing the aggregation context toward the model’s limit. We propose Argus, an agentic system in which a Searcher and a Navigator cooperate to treat deep research as assembling a jigsaw from complementary evidence pieces, rather than brute forcing the whole answer in parallel. The Searcher collects evidence traces for a given sub-query through ReAct-style interaction. The Navigator maintains a shared evidence graph, verifying which pieces are still missing, dispatching Searchers to gather them, and reasoning over the completed graph to produce a source-traced final answer. We train the Navigator with reinforcement learning to verify, dispatch, and synthesize, while independently training the Searcher to remain a standard ReAct agent. The resulting Navigator supports rollouts with a single Searcher or many in parallel without retraining. With both Searcher and Navigator built on a 35B-A3B MoE backbone, Argus gains \$5.5\$ points with a single Searcher and \$12.7\$ points with \$8\$ parallel Searchers, averaged over eight benchmarks. With \$64\$ Searchers it reaches \$86.2\\%\$ on BrowseComp, surpassing every proprietary agent we benchmark, while the Navigator’s reasoning context stays under \$21.5\$ K tokens.

## Passage 2
- locator: "opening prose, paragraph 2"

> Deep research agents have become a primary testbed for agentic LLM capabilities, answering complex information-seeking questions through iterative search and reasoning over web sources \[1, 2, 3, 4\]. Even with long ReAct-style rollouts, a single trajectory explores only one sequential path through the search space, limited by what one actor can find in one pass. The current state of the art therefore scales inference-time compute in parallel: \$K\$ trajectories are sampled independently and then aggregated through majority voting \[5\], best-of- \$N\$ selection \[6, 7, 8\], or LLM-based synthesis \[9, 10\]. Yet these gains saturate at small \$K\$ . Deep research answers are composed of complementary pieces of evidence, which parallel rollouts often duplicate rather than complete. Each additional trajectory thus yields diminishing information gains while pushing the aggregation context toward the model’s limit.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
