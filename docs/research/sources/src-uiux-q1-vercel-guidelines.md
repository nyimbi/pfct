# Web Interface Guidelines

- locator-scope: archived extract for src-uiux-q1-vercel-guidelines
- url: https://vercel.com/design/guidelines
- fetched: 2026-12-11
- tier: T2 | kind: vendor | credibility: 0.5 | publisher_sells: false
- sha256: 9885b42f69c782b5795a49187559029b8d850f0457314745846feffd0588a6ee
- raw: docs/research/sources/raw/src-uiux-q1-vercel-guidelines.html | markdown: docs/research/sources/md/src-uiux-q1-vercel-guidelines.md

## Passage 1
- locator: ""## Interactions", first rules"

> **Keyboard works everywhere.**All flows are keyboard-operable & follow the WAI-ARIA Authoring Patterns.**Clear focus.**Every focusable element shows a visible, unobscured focus ring. Prefer`:focus-visible`
>
> over`:focus`
>
> to avoid distracting pointer users. Set`:focus-within`
>
> for grouped controls. Sticky headers, footers, banners, & overlays never cover the focused element.**Manage focus.**Use focus traps, move & return focus according to the WAI-ARIA Patterns.**Match visual & hit targets.**Exception: if the visual target is < 24px, expand its hit target to ≥ 24px. On mobile, the minimum size is 44px.

## Passage 2
- locator: ""## Design""

> **Layered shadows.**Mimic ambient + direct light with at least two layers.**Crisp borders.**Combine borders & shadows; semi-transparent borders improve edge clarity.**Nested radii.**Child radius ≤ parent radius & concentric so curves align.**Hue consistency.**On non-neutral backgrounds, tint borders/shadows/text toward the same hue.**Accessible charts.**Use color-blind-friendly palettes.**Minimum contrast.**Prefer APCA over WCAG 2 for more accurate perceptual contrast.

## Claim

The human-facing version carries the same rules with one-line reasons, including the APCA preference.

## Stop

Vercel design team guidance; cites no studies; reasons are assertions.

## Conversion

trafilatura 2.0.0 extract(output_format=markdown, include_formatting, favor_recall); quotes are verbatim from that conversion.
