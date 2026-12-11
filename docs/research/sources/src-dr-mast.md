# Why Do Multi-Agent LLM Systems Fail?

- locator-scope: archived extract for src-dr-mast
- url: https://arxiv.org/abs/2503.13657
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 252e1c7721675e902c6ebd8f757134830ff99ef4258898935923e6164fb80183
- raw: docs/research/sources/raw/src-dr-mast.html | markdown: docs/research/sources/md/src-dr-mast.md

## Passage 1
- locator: "Failure mode rates"

> Failures in FC1 occur during execution but often reflect flaws in pre-execution design choices regarding system architecture, prompt instructions, or state management. These include failing to follow task requirements (FM-1.1, 11.8%) or agent roles (FM-1.2, 1.5%), step repetitions (FM-1.3, 15.7%), context loss (FM-1.4, 2.80%), or not recognizing task completion (FM-1.5, 12.4%). While FM-1.1 and FM-1.2, disobey specifications, may seem like general instruction-following limitation, we identify deeper causes: (1) flaws in MAS design regarding agent roles and workflow, (2) poor user prompt specifications, or (3) limitations of the underlying LLM. We posit that a well-designed MAS should interpret high-level objectives with minimal but clear user input to mitigate the impact of points (2) and (3).

## Passage 2
- locator: "Intervention gains"

> For example, the CPO agent in ChatDev can exhibit ‘Failure Mode 1.2 - Disobey Role Specification’ by terminating conversation without the CEO agent’s consensus. We demonstrate that a straightforward system workflow adjustment ensuring the CEO had the final say contributed to a +9.4% increase in overall task success rate. While such MAST-guided interventions demonstrate improvements, achieving robust MAS reliability often requires more than isolated fixes, pointing towards the need for more complex solutions and fundamental MAS redesigns. | MAS | Benchmark | LLM | Annotation | Trace # | | ChatDev | ProgramDev | GPT-4o | HE, HA, LA | 30 | | MetaGPT | ProgramDev | GPT-4o | HE, HA, LA | 30 | | HyperAgent | SWE-Bench Lite | Claude-3.7-Sonnet | HE, HA, LA | 30 | | AppWorld | Test-C | GPT-4o | HE, HA, LA | 30 | | AG2 (MathChat) | GSM-Plus | GPT-4 | HE, HA, LA | 30 | | Magentic-One | GAIA | GPT-4o | HE, HA, LA | 30 | | OpenManus | ProgramDev | GPT-4o | HE, HA, LA | 30 | | ChatDev | ProgramDev-v2 | GPT-4o | LA | 100 | | MetaGPT | ProgramDev-v2 | GPT-4o | LA | 100 | | MetaGPT | ProgramDev-v2 | Claude-3.7-Sonnet | LA | 100 | | ChatDev | ProgramDev-v2 | Qwen2.5-Coder-32B-Instruct | LA | 100 | | MetaGPT | ProgramDev-v2 | Qwen2.5-Coder-32B-Instruct | LA | 100 | | ChatDev | ProgramDev-v2 | CodeLlama-7b-Instruct-hf | LA | 100 | | MetaGPT | ProgramDev-v2 | CodeLlama-7b-Instruct-hf | LA | 100 | | AG2 (MathChat) | OlympiadBench | GPT-4o | HE, LA | 206 | | AG2 (MathChat) | GSMPlus | Claude-3.7-Sonnet | HE, LA | 193 | | AG2 (MathChat) | MMLU | GPT-4o-mini | HE, LA | 168 | | Magentic-One | GAIA | GPT-4o | HE, LA | 165 | These findings suggest MAST reflects fundamental design challenges inherent in current MAS, not just artifacts of specific MAS implementation.

## Passage 3
- locator: "Termination failures"

> Thus, robust solutions will likely involve a combination of improved MAS architecture and model-level advancements in communicative intelligence. FC3 failures are related to the quality control of the final output, including premature termination (FM-3.1, 6.20%), no or incomplete verification (FM-3.2, 8.20%), or incorrect verification (FM-3.3, 9.10%). These highlight challenges in ensuring output correctness and reliability. Systems with explicit verifiers like MetaGPT and ChatDev generally show fewer total failures (Figure 4), indicating explicit checks help. However, the presence of a verifier is not a silver bullet, as overall MAS success rates can still be low.

## Claim

MAST (1,642 traces, 7 frameworks): step repetition 15.7% of traces, premature termination 6.2%, unaware-of-termination 12.4%; role-spec fixes +9.4% success (ChatDev) and high-level verification +15.6% (ProgramDev) — general multi-agent traces, transfer is inference.

## Stop

Frameworks are general-purpose MAS on coding/math/agent benchmarks, not deep-research systems; rates are % of traces exhibiting each mode (modes co-occur).

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
