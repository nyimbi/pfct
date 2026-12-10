# Unhobbling Agent Harnesses: Anti-Patterns, Cost Benchmarks, and Static Audit Architecture

- locator-scope: archived extract for src-unhobbling
- url: https://agentspulse.github.io/tutorials/unhobbling-agent-harnesses/
- fetched: 2026-12-10
- tier: T3 | kind: press | credibility: 0.45
- sha256: 680a100c59ce25bae6e0c84b4efc935e132f23df7c080ef97167caac3f15a004
- raw: docs/research/sources/raw/src-unhobbling.html | markdown: docs/research/sources/md/src-unhobbling.md

## Passage 1
- locator: "document body"

> repository. On Anthropic’s own 44-ticket support-desk test with Claude Opus 5.5, leaving yesterday’s safeguards in place inflated cost per ticket by **11% to 89%** without improving accuracy—and an undersized 6,000-token countdown dropped late-shift ticket resolution from **100% to 41%**.

## Passage 2
- locator: "document body"

> **Unhobbling agent harnesses** means stripping out outdated prompts, review loops, and rigid scaffolding written for weaker models once a stronger model handles those jobs on its own. Anthropic engineer Lance Martin formalized this shift on December 8, 2026 in *Unhobbling agent harnesses*, pairing nine named anti-patterns with two open-source static audit guides (`harness-audit`

## Claim

Keeping safeguards written for older models on frontier models raised cost per task 11-89% with no accuracy gain in Anthropic's self-reported benchmark, and the remedy is a static audit classifying harness components into four buckets with one-change-at-a-time ablation testing.

## Stop

Secondary synthesis of Anthropic's playbook and audit rulebooks with self-reported toy-benchmark figures and no independent reproduction; percentages are directional, not transferable constants.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
