# ui-ux-pro-max issue #428: --design-system returns a light palette for a dark style, plus a contradictory anti-pattern

- locator-scope: archived extract for src-uiux-q1-uupm-issue-428
- url: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/428
- fetched: 2026-12-11
- tier: T3 | kind: repo | credibility: 0.3 | publisher_sells: false
- sha256: b89f81f32aa291f05ca9a4efc279a68dcf90b46aad1ddc4f7945a35bd426fce5
- raw: docs/research/sources/raw/src-uiux-q1-uupm-issue-428.json | markdown: docs/research/sources/md/src-uiux-q1-uupm-issue-428.md

## Passage 1
- locator: "section "## Summary""

> For a dark-mode query, `--design-system` returns three mutually contradictory pieces of advice in a single output: a **dark** style, a **light** palette, and an anti-pattern telling you not to use dark mode.

## Passage 2
- locator: "section "## Actual""

> Style, palette and anti-patterns appear to be resolved independently, so they can disagree. Following the output literally produces near-invisible text: `Foreground #020617` on `Background #F8FAFC` is a light theme, while every effect and style keyword describes a dark one.

## Claim

The retrieval design of ui-ux-pro-max resolves style, palette and anti-patterns independently, so one output can contradict itself.

## Stop

One reproduced case on commit 5c0946f; closed later; frequency of such contradictions is not measured.

## Conversion

GitHub REST API JSON (gh api repos/nextlevelbuilder/ui-ux-pro-max-skill/issues/428); markdown is title, url, dates and body verbatim; quotes are verbatim from that conversion.
