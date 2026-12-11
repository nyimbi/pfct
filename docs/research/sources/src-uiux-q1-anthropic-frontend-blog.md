<!-- docs-qa: ignore-file TY001 TY002 -->
<!-- Dashes sit inside verbatim quoted source text, which RESEARCH.md section 4 requires unaltered. -->
# Improving frontend design through Skills

- locator-scope: archived extract for src-uiux-q1-anthropic-frontend-blog
- url: https://claude.com/blog/improving-frontend-design-through-skills
- fetched: 2026-12-11
- tier: T2 | kind: vendor | credibility: 0.5 | publisher_sells: false
- sha256: ba775e50af6a4d874c08bc3286023ac0104ffe6cb62b0789b6d32b6f5a96af9d
- raw: docs/research/sources/raw/src-uiux-q1-anthropic-frontend-blog.html | markdown: docs/research/sources/md/src-uiux-q1-anthropic-frontend-blog.md

## Passage 1
- locator: "opening section, "The issue? Distributional convergence.""

> The issue? Distributional convergence. During sampling, models predict tokens based on statistical patterns in training data. Safe design choices–those that work universally and offend no one–dominate web training data. Without direction, Claude samples from this high-probability center.

## Passage 2
- locator: "section "A general-purpose prompt", Motion bullet inside the frontend_aesthetics prompt"

> - Motion: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions.

## Claim

Anthropic attributes generic AI interfaces to distributional convergence and offers a roughly 400-token steering prompt, supported only by before and after example screenshots, with no measured evaluation.

## Stop

Vendor post about its own model; no sample, no raters, no usability outcome; the motion advice it gives was later reversed in the skill itself.

## Conversion

trafilatura 2.0.0 extract(output_format=markdown, include_formatting, favor_recall); quotes are verbatim from that conversion.
