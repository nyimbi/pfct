# DSPy GEPA optimizer overview (source docs)

- locator-scope: archived extract for src-dspy-gepa
- url: https://raw.githubusercontent.com/stanfordnlp/dspy/main/docs/docs/api/optimizers/GEPA/overview.md
- fetched: 2026-12-10
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: f675bdd378a7c4d94fe6897427994624912d3bb41958a9d485686df10ba5cfef
- raw: docs/research/sources/raw/src-dspy-gepa.md | markdown: docs/research/sources/md/src-dspy-gepa.md

## Passage 1
- locator: "dspy.GEPA: Reflective Prompt Optimizer"

> **GEPA** (Genetic-Pareto) is a reflective optimizer proposed in "GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning" (Agrawal et al., 2025, [arxiv:2507.19457](https://arxiv.org/abs/2507.19457)), that adaptively evolves _textual components_ (such as prompts) of arbitrary systems. In addition to scalar scores returned by metrics, users can also provide GEPA with a text feedback to guide the optimization process. Such textual feedback provides GEPA more visibility into why the system got the score that it did, and then GEPA can introspect to identify how to improve the score. This allows GEPA to propose high performing prompts in very few rollouts.

## Passage 2
- locator: "dspy.GEPA: Reflective Prompt Optimizer"

> **Known limitation:** predictors sharing the same signature can receive each other's reflective examples. Do not rely on correct predictor-specific feedback attribution in that case ([#9974](https://github.com/stanfordnlp/dspy/pull/9974)).

## Claim

GEPA evolves instructions reflectively from execution traces and textual feedback, selecting candidates on a Pareto frontier rather than a single scalar.

## Stop

Overview documentation; benchmark effect sizes live in the linked paper and secondary comparisons, not discharged here.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
