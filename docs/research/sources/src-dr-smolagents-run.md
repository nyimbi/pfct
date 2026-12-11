# src-dr-smolagents-run

- locator-scope: archived extract for src-dr-smolagents-run
- url: https://raw.githubusercontent.com/huggingface/smolagents/main/examples/open_deep_research/run.py
- fetched: 2026-12-12
- tier: T2 | kind: oss | credibility: 0.6
- sha256: dbcbb3eed0eb6aa1551bfea08bad2b858826771a660d7a501b00e45fa9756cb4
- raw: docs/research/sources/raw/src-dr-smolagents-run.py | markdown: docs/research/sources/md/src-dr-smolagents-run.md

## Passage 1
- locator: "Manager agent"

> import ( ArchiveSearchTool, FinderTool, FindNextTool, PageDownTool, PageUpTool, SimpleTextBrowser, VisitTool, ) from scripts.visual_qa import visualizer from smolagents import ( CodeAgent, GoogleSearchTool, \# InferenceClientModel, LiteLLMModel, ToolCallingAgent, ) load_dotenv(override=True) login(os.getenv(\"HF_TOKEN\")) append_answer_lock = threading.Lock() def parse_args(): parser = argparse.ArgumentParser() parser.add_argument( \"question\", type=str, help=\"for example: \'How many studio albums did Mercedes Sosa release before 2007?\'\" ) parser.add_argument(\"\--model-id\", type=str, default=\"o1\") return parser.parse_args() custom_role_conversions = {\"tool-call\": \"assistant\", \"tool-response\": \"user\"} user_agent = \"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0\" BROWSER_CONFIG = { \"viewport_size\": 1024 \* 5, \"downloads_folder\": \"downloads_folder\", \"request_kwargs\": { \"headers\": {\"User-Agent\": user_agent}, \"timeout\": 300, }, \"serpapi_key\": os.getenv(\"SERPAPI_API_KEY\"), } os.makedirs(f\"./{BROWSER_CONFIG\[\'downloads_folder\'\]}\", exist_ok=True) def create_agent(model_id=\"o1\"): model_params = { \"model_id\": model_id, \"custom_role_conversions\": custom_role_conversions, \"max_completion_tokens\": 8192, } if model_id == \"o1\": model_params\[\"reasoning_effort\"\] = \"high\" model = LiteLLMModel(\*\*model_params) text_limit = 100000 browser = SimpleTextBrowser(\*\*BROWSER_CONFIG) WEB_TOOLS = \[ GoogleSearchTool(provider=\"serper\"), VisitTool(browser), PageUpTool(browser), PageDownTool(browser), FinderTool(browser), FindNextTool(browser), ArchiveSearchTool(browser), TextInspectorTool(model, text_limit), \] text_webbrowser_agent = ToolCallingAgent( model=model, tools=WEB_TOOLS, max_steps=20, verbosity_level=2, planning_interval=4, name=\"search_agent\", description=\"\"\"A team member that will search the internet to answer your question.

## Passage 2
- locator: "Search agent"

> PageDownTool, PageUpTool, SimpleTextBrowser, VisitTool, ) from scripts.visual_qa import visualizer from smolagents import ( CodeAgent, GoogleSearchTool, \# InferenceClientModel, LiteLLMModel, ToolCallingAgent, ) load_dotenv(override=True) login(os.getenv(\"HF_TOKEN\")) append_answer_lock = threading.Lock() def parse_args(): parser = argparse.ArgumentParser() parser.add_argument( \"question\", type=str, help=\"for example: \'How many studio albums did Mercedes Sosa release before 2007?\'\" ) parser.add_argument(\"\--model-id\", type=str, default=\"o1\") return parser.parse_args() custom_role_conversions = {\"tool-call\": \"assistant\", \"tool-response\": \"user\"} user_agent = \"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0\" BROWSER_CONFIG = { \"viewport_size\": 1024 \* 5, \"downloads_folder\": \"downloads_folder\", \"request_kwargs\": { \"headers\": {\"User-Agent\": user_agent}, \"timeout\": 300, }, \"serpapi_key\": os.getenv(\"SERPAPI_API_KEY\"), } os.makedirs(f\"./{BROWSER_CONFIG\[\'downloads_folder\'\]}\", exist_ok=True) def create_agent(model_id=\"o1\"): model_params = { \"model_id\": model_id, \"custom_role_conversions\": custom_role_conversions, \"max_completion_tokens\": 8192, } if model_id == \"o1\": model_params\[\"reasoning_effort\"\] = \"high\" model = LiteLLMModel(\*\*model_params) text_limit = 100000 browser = SimpleTextBrowser(\*\*BROWSER_CONFIG) WEB_TOOLS = \[ GoogleSearchTool(provider=\"serper\"), VisitTool(browser), PageUpTool(browser), PageDownTool(browser), FinderTool(browser), FindNextTool(browser), ArchiveSearchTool(browser), TextInspectorTool(model, text_limit), \] text_webbrowser_agent = ToolCallingAgent( model=model, tools=WEB_TOOLS, max_steps=20, verbosity_level=2, planning_interval=4, name=\"search_agent\", description=\"\"\"A team member that will search the internet to answer your question.

## Claim

import ( ArchiveSearchTool, FinderTool, FindNextTool, PageDownTool, PageUpTool, SimpleTextBrowser, VisitTool, ) from scripts.visual_qa import visualizer from smolagents import ( CodeAgent, GoogleSearchTool, \# InferenceClientModel, LiteLLMModel, ToolCallingAgent, ) load_dotenv(override=True) login(o

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
