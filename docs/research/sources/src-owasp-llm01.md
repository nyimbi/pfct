# LLM01:2026 Prompt Injection

- locator-scope: archived extract for src-owasp-llm01
- url: https://genai.owasp.org/llm2026/llm012026-prompt-injection/
- fetched: 2026-12-10
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 2d1dbf336f4beabeed5dd43126e6910d0555ea3ca5ce37920a2685cbe0f0c0d5
- raw: docs/research/sources/raw/src-owasp-llm01.html | markdown: docs/research/sources/md/src-owasp-llm01.md

## Passage 1
- locator: "document body"

> A **prompt-injection vulnerability** occurs when input to a large language model (LLM), whether direct user input, retrieved content, tool output, image, audio, or video content, intermediate reasoning, or persistent memory, alters the model’s behavior in ways the application developer did not intend. LLMs make no architectural distinction between “instructions” and “data” (both are tokens on the same stream), so there is no clean equivalent to parameterized queries (NCSC, 2025). Inputs need not be human-readable, need not arrive directly from a user, and need not be visible in the rendered interface to influence the model.

## Passage 2
- locator: "document body"

> Prompt-injection vulnerabilities exist in how models process input and how that input can force the model to pass data or instructions incorrectly to other parts of the system. Three deployment-time properties make this worse. First, **context-window pooling:** the model treats system prompt, user input, retrieved documents, tool outputs, conversation history, and memory as a single token stream, with no enforced trust boundary. Second, **memory persistence:** an injection that writes to long-term memory, a RAG corpus, a vector store, or a hosted memory service taints every subsequent session that reads from that store. Third, **agentic execution:** when the model’s output drives tool calls (file system, shell, email, cloud APIs, MCP servers, sub-agents), the blast radius extends from the chat surface to whatever the agent’s tools can reach, and tool outputs re-enter the context window, enabling chained or self-replicating effects.

## Claim

LLMs make no architectural distinction between instructions and data, so prompt-injection defense must be architectural (constrain privilege and tool reach) rather than interceptive.

## Stop

Covers input-boundary attacks; output handling and excessive agency are separate OWASP entries and are not discharged here.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
