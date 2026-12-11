<!-- docs-qa: ignore-file TY001 TY002 -->
<!-- Dashes sit inside verbatim quoted source text, which RESEARCH.md section 4 requires unaltered. -->
# frontend-design SKILL.md (current, commit 41bbe19d, 2026-09-03)

- locator-scope: archived extract for src-uiux-q1-frontend-design-upstream
- url: https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md
- fetched: 2026-12-11
- tier: T2 | kind: oss | credibility: 0.7 | publisher_sells: false
- sha256: d91970639e9f5c37682ac7ab60094d35f1c7c1f38d731bd56396563aee10c1d3
- raw: docs/research/sources/raw/src-uiux-q1-frontend-design-upstream.md | markdown: docs/research/sources/md/src-uiux-q1-frontend-design-upstream.md

## Passage 1
- locator: ""## Process: plan, review against the brief, build, critique", list of clustered traits"

> For calibration, AI-generated design right now clusters around some traits:
> 1. a warm cream background (near #F4F1EA) with a high-contrast serif display and a terracotta or warm-clay accent (often near #D97757 — Anthropic's own Claude-interaction accent, so on a user's brief it reads as a tell);
> 2. a near-black background with a single bright acid-green or vermilion accent;
> 3. a broadsheet-style layout with hairline rules, zero border-radius, and dense newspaper-like columns;
> 4. the SaaS-card kit: content chopped into identical rounded cards, one border-radius on everything regardless of hierarchy, the same soft grey shadow (rgba(0,0,0,.1)) under each, and gradient washes as decoration;
> 5. template chrome that appears whatever the subject: a tracked-out ALL-CAPS eyebrow label above every heading; meta strings joined with middle dots ('A · B · C'); labels built as 'WORD — fragment' with a spaced em dash; tinted near-black (#0B0B0B, #111) standing in for black; a monospace face for small data labels; a '→' appended to link and button text.
>
> All traits are legitimate for some briefs, but they are defaults rather than choices, and they appear regardless of subject. Where the brief pins down a visual direction, follow it exactly — the brief's own words always win, including when it asks for one of these looks. Where it leaves an axis free, don't spend that freedom on one of these defaults.

## Passage 2
- locator: ""## Restraint and self-critique", whole paragraph"

> Spend your boldness in one place. Let one element be the memorable thing, keep everything around it quiet and disciplined, and cut any decoration that does not serve the brief. Build to a quality floor without announcing it: responsive down to mobile, visible keyboard focus, reduced motion respected, visually accessible, harmonious color palettes. Critique your own work as you build, taking screenshots to review if your environment supports it — a picture is worth 1000 tokens. Consider Chanel's advice: before leaving the house, take a look in the mirror and remove one accessory. Human creatives have memory and always try to do something new, so if you have a space to quickly jot down notes about what you've tried, it can help you in future passes.

## Claim

The current Anthropic skill steers direction by naming the clusters AI-generated design falls into, requires a written token plan reviewed against the brief before code, and leaves the quality floor (responsive, focus, reduced motion, contrast) as an unverified one-line instruction.

## Stop

The skill states no evidence for its trait list or its rules (line length under 80 characters, no all caps labels) and includes no executed check, no state coverage, and no usability or reliability evaluation.

## Conversion

raw file is markdown; copied unchanged; quotes are verbatim from that conversion.
