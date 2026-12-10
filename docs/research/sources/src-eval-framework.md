# LLM Evaluation Framework for Production Apps

- locator-scope: archived extract for src-eval-framework
- url: https://domino.ai/blog/llm-evaluation-framework
- fetched: 2026-12-10
- tier: T3 | kind: press | credibility: 0.55
- sha256: 48ec8aaa611ef611010bc8f856897e43ccfb71652c86ff6d1138a8c9e9ba05a1
- raw: docs/research/sources/raw/src-eval-framework.html | markdown: docs/research/sources/md/src-eval-framework.md

## Passage 1
- locator: "Building an LLM evaluation framework that works in production"

> A continuous evaluation system has a measurement layer and an action layer. The measurement layer combines offline tests, which catch regressions before a change ships, online scoring, which detects degradation after release, and automated judging, which extends both to production volume. The action layer, made up of validation, guardrails, and human review, decides what happens when a measurement fails.

## Passage 2
- locator: "Online evaluation of live production traffic"

> Online evaluation scores real requests and responses as they happen, using automated metrics, sampled human review, or both. A live query has no pre-written reference answer, so online evaluation relies on reference-free metrics, which judge a response without comparing it against a gold answer. These metrics ask whether the response stays grounded in the retrieved context, follows the required format, avoids restricted content, and matches what the user actually asked.

## Claim

Production LLM evaluation combines offline regression tests, online scoring, and automated judging as the measurement layer, with validation, guardrails, and human review as the action layer.

## Stop

Vendor practitioner framework; the patterns transfer, the platform-specific tooling recommendations do not.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
