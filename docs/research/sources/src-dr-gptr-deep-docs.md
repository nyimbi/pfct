# Deep Research ✨ NEW ✨

- locator-scope: archived extract for src-dr-gptr-deep-docs
- url: https://raw.githubusercontent.com/assafelovic/gpt-researcher/master/docs/docs/gpt-researcher/gptr/deep_research.md
- fetched: 2026-12-12
- tier: T3 | kind: oss | credibility: 0.5
- sha256: b11c888006bad33770427d415dcd55ac876d409756101820c23f0aff4253c7eb
- raw: docs/research/sources/raw/src-dr-gptr-deep-docs.md | markdown: docs/research/sources/md/src-dr-gptr-deep-docs.md

## Passage 1
- locator: "Configuration"

> excited to implement our own Open source deep research capability! Introducing GPT Researcher's Deep Research - an advanced recursive research system that explores topics with unprecedented depth and breadth. Each deep research takes around 5 minutes to complete and costs around $0.4 (using `o3-mini` on `"high" `reasoning effort) ## How It Works Deep Research employs a fascinating tree-like exploration pattern: 1. **Breadth**: At each level, it generates multiple search queries to explore different aspects of your topic 2. **Depth**: For each branch, it recursively dives deeper, following leads and uncovering connections 3.

## Passage 2
- locator: "Limitations"

> ## Process Flow ## Quick Start ```python from gpt_researcher import GPTResearcher from gpt_researcher.utils.enum import ReportType, Tone import asyncio async def main(): # Initialize researcher with deep research type researcher = GPTResearcher( query="What are the latest developments in quantum computing?", report_type="deep", # This triggers deep research modd ) # Run research research_data = await researcher.conduct_research() # Generate report report = await researcher.write_report() print(report) if __name__ == "__main__": asyncio.run(main()) ``` ## Configuration Deep Research behavior can be customized through several parameters: - `deep_research_breadth`: Number of parallel research paths at each level (default: 4) - `deep_research_depth`: How many levels deep to explore (default: 2) - `deep_research_concurrency`: Maximum number of concurrent research operations (default: 4) - `total_words`: Total words in the generated report (recommended: 2000) You can configure these parameters in multiple ways: 1. **Environment Variables**: ```bash export DEEP_RESEARCH_BREADTH=4 export DEEP_RESEARCH_DEPTH=2 export DEEP_RESEARCH_CONCURRENCY=4 export TOTAL_WORDS=2500 ``` 2. **Config File**: ```yaml deep_research_breadth: 4 deep_research_depth: 2 deep_research_concurrency: 4 total_words: 2500 ``` ```python researcher = GPTResearcher( query="your query", report_type="deep", config_path="path/to/config.yaml" # Configure deep research parameters here ) ``` ## Progress Tracking The `on_progress` callback provides real-time insights into the research process: ```python class ResearchProgress: current_depth: int # Current depth level total_depth: int # Maximum depth to explore current_breadth: int # Current number of parallel paths total_breadth: int # Maximum breadth at each level current_query: str # Currently processing query completed_queries: int # Number of completed queries total_queries: int # Total queries to process ``` ## Error Handling The deep research workflow is designed to be resilient: - Failed queries are automatically skipped - Research continues even if some branches fail - Progress tracking helps identify any issues ## Best Practices 1.

## Claim

excited to implement our own Open source deep research capability! Introducing GPT Researcher's Deep Research - an advanced recursive research system that explores topics with unprecedented depth and breadth. Each deep research takes around 5 minutes to complete and costs around $0.4 (using `o3-mini

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
