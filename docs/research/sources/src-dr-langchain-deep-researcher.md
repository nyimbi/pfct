# src-dr-langchain-deep-researcher

- locator-scope: archived extract for src-dr-langchain-deep-researcher
- url: https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/src/open_deep_research/deep_researcher.py
- fetched: 2026-12-12
- tier: T2 | kind: oss | credibility: 0.7
- sha256: af128d5d8773008d021b6ef7562e9fb90a45f7eb5e886483d1e6e835223275e0
- raw: docs/research/sources/raw/src-dr-langchain-deep-researcher.py | markdown: docs/research/sources/md/src-dr-langchain-deep-researcher.md

## Passage 1
- locator: "Supervisor loop"

> lead_researcher_prompt, research_system_prompt, transform_messages_into_research_topic_prompt, ) from open_deep_research.state import ( AgentInputState, AgentState, ClarifyWithUser, ConductResearch, ResearchComplete, ResearcherOutputState, ResearcherState, ResearchQuestion, SupervisorState, ) from open_deep_research.utils import ( anthropic_websearch_called, get_all_tools, get_api_key_for_model, get_model_token_limit, get_notes_from_tool_calls, get_today_str, is_token_limit_exceeded, openai_websearch_called, remove_up_to_last_ai_message, think_tool, ) \# Initialize a configurable model that we will use throughout the agent configurable_model = init_chat_model( configurable_fields=(\"model\", \"max_tokens\", \"api_key\"), ) async def clarify_with_user(state: AgentState, config: RunnableConfig) -\> Command\[Literal\[\"write_research_brief\", \"\_\_end\_\_\"\]\]: \"\"\"Analyze user messages and ask clarifying questions if the research scope is unclear.

## Passage 2
- locator: "Termination"

> Args: state: Current agent state containing user messages config: Runtime configuration with model settings and preferences Returns: Command to either end with a clarifying question or proceed to research brief \"\"\" \# Step 1: Check if clarification is enabled in configuration configurable = Configuration.from_runnable_config(config) if not configurable.allow_clarification: \# Skip clarification step and proceed directly to research return Command(goto=\"write_research_brief\") \# Step 2: Prepare the model for structured clarification analysis messages = state\[\"messages\"\] model_config = { \"model\": configurable.research_model, \"max_tokens\": configurable.research_model_max_tokens, \"api_key\": get_api_key_for_model(configurable.research_model, config), \"tags\": \[\"langsmith:nostream\"\] } \# Configure model with structured output and retry logic clarification_model = ( configurable_model .with_structured_output(ClarifyWithUser) .with_retry(stop_after_attempt=configurable.max_structured_output_retries) .with_config(model_config) ) \# Step 3: Analyze whether clarification is needed prompt_content = clarify_with_user_instructions.format( messages=get_buffer_string(messages), date=get_today_str() ) response = await clarification_model.ainvoke(\[HumanMessage(content=prompt_content)\]) \# Step 4: Route based on clarification analysis if response.need_clarification: \# End with clarifying question for user return Command( goto=END, update={\"messages\": \[AIMessage(content=response.question)\]} ) else: \# Proceed to research with verification message return Command( goto=\"write_research_brief\", update={\"messages\": \[AIMessage(content=response.verification)\]} ) async def write_research_brief(state: AgentState, config: RunnableConfig) -\> Command\[Literal\[\"research_supervisor\"\]\]: \"\"\"Transform user messages into a structured research brief and initialize supervisor.

## Claim

lead_researcher_prompt, research_system_prompt, transform_messages_into_research_topic_prompt, ) from open_deep_research.state import ( AgentInputState, AgentState, ClarifyWithUser, ConductResearch, ResearchComplete, ResearcherOutputState, ResearcherState, ResearchQuestion, SupervisorState, ) from o

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
