# DSPy MIPROv2 optimizer documentation

- locator-scope: archived extract for src-dspy-miprov2
- url: https://dspy.ai/current/api/optimizers/MIPROv2/
- fetched: 2026-12-10
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 12bd9d2196c6f193a6920c664150a99709cc8a42258079695210210021588be3
- raw: docs/research/sources/raw/src-dspy-miprov2.html | markdown: docs/research/sources/md/src-dspy-miprov2.md

## Passage 1
- locator: "dspy.MIPROv2¶"

> (__M__ultiprompt __I__nstruction __PR__oposal __O__ptimizer Version 2) is a prompt optimizer capable of optimizing both instructions and few-shot examples jointly. It does this by bootstrapping few-shot example candidates, proposing instructions grounded in different dynamics of the task, and finding an optimized combination of these options using Bayesian Optimization. It can be used for optimizing few-shot examples & instructions jointly, or just instructions for 0-shot optimization.

## Passage 2
- locator: "How `MIPROv2`"

> works by creating both few-shot examples and new instructions for each predictor in your LM program, and then searching over these using Bayesian Optimization to find the best combination of these variables for your program. If you want a visual explanation check out this twitter thread.

## Claim

MIPROv2 jointly optimizes instructions and few-shot examples by proposing candidates and searching combinations with Bayesian optimization against a metric.

## Stop

API documentation for the optimizer as shipped; says nothing about achievable gains on any specific task.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
