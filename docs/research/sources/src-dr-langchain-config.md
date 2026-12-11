# src-dr-langchain-config

- locator-scope: archived extract for src-dr-langchain-config
- url: https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/src/open_deep_research/configuration.py
- fetched: 2026-12-12
- tier: T2 | kind: oss | credibility: 0.7
- sha256: 61e1a62ada20d16cb7b876c10b15a3ddb71f61248a53a05d7511ca6930af98da
- raw: docs/research/sources/raw/src-dr-langchain-config.py | markdown: docs/research/sources/md/src-dr-langchain-config.md

## Passage 1
- locator: "Configuration defaults"

> metadata={ \"x_oap_ui_config\": { \"type\": \"boolean\", \"default\": True, \"description\": \"Whether to allow the researcher to ask the user clarifying questions before starting research\" } } ) max_concurrent_research_units: int = Field( default=5, metadata={ \"x_oap_ui_config\": { \"type\": \"slider\", \"default\": 5, \"min\": 1, \"max\": 20, \"step\": 1, \"description\": \"Maximum number of research units to run concurrently. This will allow the researcher to use multiple sub-agents to conduct research. Note: with more concurrency, you may run into rate limits.\" } } ) \# Research Configuration search_api: SearchAPI = Field( default=SearchAPI.TAVILY, metadata={ \"x_oap_ui_config\": { \"type\": \"select\", \"default\": \"tavily\", \"description\": \"Search API to use for research.

## Passage 2
- locator: "Budgets"

> NOTE: Make sure your Researcher Model supports the selected search API.\", \"options\": \[ {\"label\": \"Tavily\", \"value\": SearchAPI.TAVILY.value}, {\"label\": \"OpenAI Native Web Search\", \"value\": SearchAPI.OPENAI.value}, {\"label\": \"Anthropic Native Web Search\", \"value\": SearchAPI.ANTHROPIC.value}, {\"label\": \"None\", \"value\": SearchAPI.NONE.value} \] } } ) max_researcher_iterations: int = Field( default=6, metadata={ \"x_oap_ui_config\": { \"type\": \"slider\", \"default\": 6, \"min\": 1, \"max\": 10, \"step\": 1, \"description\": \"Maximum number of research iterations for the Research Supervisor. This is the number of times the Research Supervisor will reflect on the research and ask follow-up questions.\" } } ) max_react_tool_calls: int = Field( default=10, metadata={ \"x_oap_ui_config\": { \"type\": \"slider\", \"default\": 10, \"min\": 1, \"max\": 30, \"step\": 1, \"description\": \"Maximum number of tool calling iterations to make in a single researcher step.\" } } ) \# Model Configuration summarization_model: str = Field( default=\"openai:gpt-4.1-mini\", metadata={ \"x_oap_ui_config\": { \"type\": \"text\", \"default\": \"openai:gpt-4.1-mini\", \"description\": \"Model for summarizing research results from Tavily search results\" } } ) summarization_model_max_tokens: int = Field( default=8192, metadata={ \"x_oap_ui_config\": { \"type\": \"number\", \"default\": 8192, \"description\": \"Maximum output tokens for summarization model\" } } ) max_content_length: int = Field( default=50000, metadata={ \"x_oap_ui_config\": { \"type\": \"number\", \"default\": 50000, \"min\": 1000, \"max\": 200000, \"description\": \"Maximum character length for webpage content before summarization\" } } ) research_model: str = Field( default=\"openai:gpt-4.1\", metadata={ \"x_oap_ui_config\": { \"type\": \"text\", \"default\": \"openai:gpt-4.1\", \"description\": \"Model for conducting research.

## Claim

metadata={ \"x_oap_ui_config\": { \"type\": \"boolean\", \"default\": True, \"description\": \"Whether to allow the researcher to ask the user clarifying questions before starting research\" } } ) max_concurrent_research_units: int = Field( default=5, metadata={ \"x_oap_ui_config\": { \"type\": \"sl

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
