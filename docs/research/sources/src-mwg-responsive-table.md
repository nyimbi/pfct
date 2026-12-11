# Modern Web Guidance: Responsive tables (sticky context, container queries)

- locator-scope: archived extract for src-mwg-responsive-table
- url: https://github.com/GoogleChrome/modern-web-guidance/blob/main/guides/ui-atoms/responsive-table.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: b1b1c84034398b83cda29a04fbd152c94aced38b11151791b3eb1c9d05af7666
- raw: docs/research/sources/raw/src-mwg-responsive-table.md | markdown: docs/research/sources/md/src-mwg-responsive-table.md

## Passage 1
- locator: "Recommended Approach"

> # Responsive tables Large data tables often become unreadable on small screens as columns overflow or shrink beyond legibility. This guide demonstrates how to use **sticky positioning** to keep headers visible during scrolling and how to transform the table into a mobile-friendly "stacked" layout when space is limited. ## Recommended Approach The core of a responsive table is maintaining the relationship between data cells and their headers. 1. **Semantic Foundation**: Use standard `<table>` elements with `<thead>`, `<tbody>`, and `<th>` elements. 2. **Sticky Context**: Apply `position: sticky` to both column headers and row headers.

## Passage 2
- locator: "Adaptive Transformations"

> **Sticky Context**: Apply `position: sticky` to both column headers and row headers. This ensures that no matter how far a user scrolls in any direction, they never lose the context of what the data represents. 3. **Adaptive Transformations**: Use `@container` queries instead of `@media` queries. This allows the table to adapt based on its own width (e.g., when placed in a sidebar or a narrow dashboard widget) rather than the entire viewport. 4. **Label Injection**: In the stacked layout, the `<thead>` is hidden, and accessible headers are injected into each cell using `::before` pseudo-elements and CSS variables. 5. **Legible Cells**: Keep long cell text on one line instead of letting columns shrink below legibility.

## Claim

Responsive tables keep header context with sticky positioning and adapt by container query (the table's own width), not viewport media queries alone.

## Stop

Guide addresses presentation adaptation; sortable-table behaviour is a sibling guide not archived here.

## Conversion

Source is a markdown guide file in the GoogleChrome/modern-web-guidance repository (skill version 2026_11_26-0b45137d retrieved 2026-12-12); raw and stored markdown are the same bytes, quotes verbatim, whitespace collapsed.
