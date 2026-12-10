# A Look Inside DeepSeek Harness: An Agent Runtime Foundation Where Everything Is a Plugin

- locator-scope: archived extract for src-deepseek-harness-analysis
- url: https://torchtree.com/en/post/deepseek-harness-architecture-analysis
- fetched: 2026-12-10
- tier: T3 | kind: press | credibility: 0.45
- sha256: 82981773413ab12154b1ee28782e8e58f502f86b7eea059be7a25362c0877142
- raw: docs/research/sources/raw/src-deepseek-harness-analysis.html | markdown: docs/research/sources/md/src-deepseek-harness-analysis.md

## Passage 1
- locator: "Session Log: What the Model Sees Is What’s Recorded"

> Another core design in dsh is the Session Log. The project stipulates that anything the model sees must be reconstructable from the log, and a runtime invariant asserts this. Therefore, adding a new model-visible input requires adding a new session event: extending `SessionEventMap`

## Passage 2
- locator: "Capability Seams: Swap Backends Without Swapping Products"

> dsh calls its replaceable capabilities “seams.” A seam typically has three layers: a Service Definition that declares the interface, a Service Provider that implements it, and a Consumer (usually a model-facing tool) that uses it.

## Claim

The runtime invariant that anything the model sees must be reconstructable from the append-only session log, capability seams that swap backends without swapping products, and a fail-closed tool pipeline whose safety guards cannot be re-allowed by later plugins define the architecture.

## Stop

Secondary technical analysis of a preview release; treat architectural specifics as reported and re-verify against the repository before load-bearing citation.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
