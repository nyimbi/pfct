<!-- docs-qa: ignore-file TY001 TY002 -->
<!-- Dashes sit inside verbatim quoted source text, which RESEARCH.md section 4 requires unaltered. -->
# Web Interface Guidelines, AGENTS.md

- locator-scope: archived extract for src-uiux-q1-vercel-agents
- url: https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/refs/heads/main/AGENTS.md
- fetched: 2026-12-11
- tier: T2 | kind: oss | credibility: 0.7 | publisher_sells: false
- sha256: 35411b4a2dcfa651fd33706a92cc860947364b521643107fbf3116abe3826d44
- raw: docs/research/sources/raw/src-uiux-q1-vercel-agents.md | markdown: docs/research/sources/md/src-uiux-q1-vercel-agents.md

## Passage 1
- locator: ""### Forms", first eight rules"

> - MUST: Hydration-safe inputs (no lost focus/value)
> - NEVER: Block paste in `<input>`/`<textarea>`
> - MUST: Loading buttons show spinner and keep original label
> - MUST: Enter submits focused input; in `<textarea>`, ⌘/Ctrl+Enter submits
> - MUST: Keep submit enabled until request starts; then disable with spinner
> - MUST: Accept free text, validate after—don't block typing
> - MUST: Allow incomplete form submission to surface validation
> - MUST: Errors inline next to fields; on submit, focus first error

## Passage 2
- locator: ""## Design", last rules"

> - MUST: Accessible charts (color-blind-friendly palettes)
> - MUST: Meet contrast—prefer [APCA](https://apcacontrast.com/) over WCAG 2
> - MUST: Increase contrast on `:hover`/`:active`/`:focus`

## Claim

Vercel publishes about 100 terse MUST/SHOULD/NEVER implementation rules for agents, strongest on forms, focus, URL state, content resilience and performance, and it tells agents to prefer APCA over WCAG 2 for contrast.

## Stop

Rules carry no rationale or evidence in this file; no checker ships with it; nothing on direction, critique, usability testing or native platforms.

## Conversion

raw file is markdown; copied unchanged; quotes are verbatim from that conversion.
