# The Harness Effect: How Orchestration Design Sets the Token Economics of Enterprise Agentic AI

- locator-scope: archived extract for src-harness-effect
- url: https://arxiv.org/abs/2607.06906
- fetched: 2026-12-10
- tier: T2 | kind: review | credibility: 0.7
- sha256: bfeb504690c205d9930cefd1ef6c36e0eadaf664fa64f57cdd8a086e252e919d
- raw: docs/research/sources/raw/src-harness-effect.html | markdown: docs/research/sources/md/src-harness-effect.md

## Passage 1
- locator: "Title:The Harness Effect: How Orchestration Design Sets the Token Economics of Enterprise Agentic AI"

> View PDF HTML (experimental)Abstract:Agentic AI development today runs on token maxing: buying capability with tokens -- longer reasoning traces, more turns, wider tool payloads, bigger replayed contexts -- so tokens per task grow faster than task value. Falling per-token prices mask the pattern; total spend rises anyway. We argue the decisive lever against token maxing is the harness: the orchestration layer that assembles context, exposes tools, sequences turns, delegates work, and carries enterprise observability and governance. We isolate it with a controlled swap: 22 locked evaluation tasks, six foundation models (Claude Sonnet 4.6, Gemini 3.1, Gemini Flash 3.5, Qwen 3.6, GLM 5.1, Palmyra X6), changing only the orchestration layer -- a frozen conventional production loop versus the Writer Agent Harness. Holding models constant, the harness cuts blended cost per task 41% ($0.21->$0.12), median wall-clock 44% (48s->27s), and tokens per task 38% (14.2k->8.8k), with task-completion quality at parity (0.78->0.81, directional at this sample size). Efficiency is model-invariant -- every model gets cheaper (33-61%) -- while quality gains are capability-dependent: a model's gain correlates almost perfectly with its baseline strength (r=0.99, n=6), a phenomenon we term harness leverage. Quality per dollar rises 82%; task-completions per million tokens rise from 54.9 to 92.0. On this

## Passage 2
- locator: "Title:The Harness Effect: How Orchestration Design Sets the Token Economics of Enterprise Agentic AI"

> View PDF HTML (experimental)Abstract:Agentic AI development today runs on token maxing: buying capability with tokens -- longer reasoning traces, more turns, wider tool payloads, bigger replayed contexts -- so tokens per task grow faster than task value. Falling per-token prices mask the pattern; total spend rises anyway. We argue the decisive lever against token maxing is the harness: the orchestration layer that assembles context, exposes tools, sequences turns, delegates work, and carries enterprise observability and governance. We isolate it with a controlled swap: 22 locked evaluation tasks, six foundation models (Claude Sonnet 4.6, Gemini 3.1, Gemini Flash 3.5, Qwen 3.6, GLM 5.1, Palmyra X6), changing only the orchestration layer -- a frozen conventional production loop versus the Writer Agent Harness. Holding models constant, the harness cuts blended cost per task 41% ($0.21->$0.12), median wall-clock 44% (48s->27s), and tokens per task 38% (14.2k->8.8k), with task-completion quality at parity (0.78->0.81, directional at this sample size). Efficiency is model-invariant -- every model gets cheaper (33-61%) -- while quality gains are capability-dependent: a model's gain correlates almost perfectly with its baseline strength (r=0.99, n=6), a phenomenon we term harness leverage. Quality per dollar rises 82%; task-completions per million tokens rise from 54.9 to 92.0. On this

## Claim

Buying capability with ever-longer traces and replayed contexts (token maxing) grows spend faster than task value; the harness layer that assembles context, exposes tools, and sequences turns is the decisive lever on token economics.

## Stop

Preprint argument with enterprise framing; the token-maxing diagnosis is structural, specific savings figures are deployment-dependent.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
