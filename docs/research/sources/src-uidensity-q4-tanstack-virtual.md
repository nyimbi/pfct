# TanStack Virtual documentation: windowing long lists

- locator-scope: archived extract for src-uidensity-q4-tanstack-virtual
- url: https://tanstack.com/virtual/latest
- fetched: 2026-12-12
- tier: T3 | kind: oss | credibility: 0.6
- sha256: 4a9ff5971408455bd5b5c02c8678273b18f5185ea8322688980e73906e1b8a1c
- raw: docs/research/sources/raw/src-uidensity-q4-tanstack-virtual.html | markdown: docs/research/sources/md/src-uidensity-q4-tanstack-virtual.md

## Passage 1
- locator: "Introduction"

> # Virtual Render only what matters, without surrendering the scroll surface. Virtual calculates what belongs in the viewport, measures what cannot be predicted, and keeps the scroll contract stable while your product owns every element. dom budget - total rows - 100,000 - mounted - 10 - visible range - 1–6 - overscan - 4 each side full scroll range 4,200,000px Dynamic measurement ## The hard part starts when rows are not the same height. An estimate makes the full scroll range available immediately.

## Passage 2
- locator: "Estimates"

> Virtual calculates what belongs in the viewport, measures what cannot be predicted, and keeps the scroll contract stable while your product owns every element. dom budget - total rows - 100,000 - mounted - 10 - visible range - 1–6 - overscan - 4 each side full scroll range 4,200,000px Dynamic measurement ## The hard part starts when rows are not the same height. An estimate makes the full scroll range available immediately. Real measurements refine that model as content enters the window—without turning every offscreen item into a DOM node. estimated - anchor - row 241 - block size - 256px - correction - pending End-anchored lists ## Chat turns scrolling into a contract. A chat viewport follows new messages only when the reader is already at the end. Loading older history must preserve the current message.

## Claim

Virtualization renders only the viewport window, estimates offscreen sizes so the full scroll range exists immediately, and refines with real measurements without turning every offscreen item into a DOM node.

## Stop

Library documentation landing page; mechanics claims are verifiable in code, performance magnitudes are not stated here.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
