# ::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content}

- locator-scope: archived extract for src-agentic-q6-mcp-bench
- url: https://arxiv.org/abs/2508.20453
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: 31fdc517ba436892abe16da8b0cb6d685de9ac25b0f8772bcf60955401a2e6e7
- raw: docs/research/sources/raw/src-agentic-q6-mcp-bench.html | markdown: docs/research/sources/md/src-agentic-q6-mcp-bench.md

## Passage 1
- locator: "Abstract/intro (two-tier framework)"

> And for each driving leg, could you give me the distance, drive time, a rough idea of elevation change, and turn-by-turn directions? I really need actual numbers backed up by real data—no hand-wavy guesses—because I’m sharing this with friends who expect concrete facts. Thanks! through multi-turn interactions with MCP servers, and the resulting trajectories are evaluated with a two-tier framework: (1) rule-based checks for tool validity, schema compliance, runtime success, and dependency order, and (2) rubric-driven LLM-as-a-Judge scoring of task completion, tool usage, and planning effectiveness. To ensure stability, prompt shuffling and score averaging are applied. Our contributions can be summarized as follows: ① A realistic tool-using benchmark that leverages MCP servers to expose 250 tools across 28 servers, enabling both intra-server dependency chains and cross-server orchestration.

## Passage 2
- locator: "Results (schema compliance)"

> Table 3 reports results averaged across settings with single server and multiple servers. We find that schema understanding capabilities remain consistently high for strong models, with o3, gpt-5, gpt-oss-120b, qwen3-235b-a22b-2507, and gpt-4o all surpassing 98% in schema compliance and valid tool naming. However, substantial differences emerge in higher-level reasoning. The strongest models—gpt-5 (0.749), o3 (0.715), and gpt-oss-120b (0.692)—achieve the highest overall scores, reflecting both accurate tool use and robust planning effectiveness. By contrast, smaller models such as llama-3-1-8b-instruct (0.428) lag behind, showing weaker performance in dependency awareness and parallelism despite adequate execution success.

## Passage 3
- locator: "Scale (104 tasks, 20 LLMs)"

> ③ A robust evaluation framework combining rule-based execution checks with rubric-based LLM-as-a-Judge scoring, enabling comprehensive assessment of execution correctness and strategic reasoning. ④ A large-scale empirical study evaluating 20 state-of-the-art LLMs on 104 challenging tasks, revealing persistent weaknesses in agentic capabilities in realistic and complex tool-using scenarios. By bridging the gap between isolated API benchmarks and real-world ecosystems, MCP-Bench provides the standardized and scalable platform for rigorously evaluating the agentic reasoning and tool-use capabilities of LLMs. 3 MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers 2.

## ClaimMCP-Bench (28 live servers, 250 tools, 104 tasks, 20 LLMs) uses a two-tier oracle (rule-based checks plus rubric LLM-as-judge): frontier models exceed 98% schema compliance and valid tool naming, with normalized overall scores gpt-5 0.749, o3 0.715.

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
