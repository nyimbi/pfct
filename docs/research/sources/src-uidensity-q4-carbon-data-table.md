# Carbon Design System: data table usage and density sizes

- locator-scope: archived extract for src-uidensity-q4-carbon-data-table
- url: https://carbondesignsystem.com/components/data-table/usage/
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 29a62c270e515de3da51ca53d8fd33a1609f428eef783798bd39959ef2ba48bc
- raw: docs/research/sources/raw/src-uidensity-q4-carbon-data-table.html | markdown: docs/research/sources/md/src-uidensity-q4-carbon-data-table.md

## Passage 1
- locator: "Size table"

> Rows can be selectable, expandable, and modified to show alternating zebra stripe background colors.**Pagination table bar**: an optional component that lets a user navigate data as pages when the amount of data it too large to be shown at once. Size | Height (px/rem) | Use case | |---|---|---| Extra small (xs) | 24 / 1.5 | Use for highly dense layouts where maximizing information within limited space is a priority. | Small (sm) | 32 / 2 | Use for compact interfaces that require reduced component height while maintaining comfortable readability and interaction. | Medium (md) | 40 / 2.5 | Use as the default and most commonly used size. Use when no specific density or spacing requirements exist. | Large (lg) | 48 / 3 | Use in spacious layouts where increased emphasis and easier interaction are important.

## Passage 2
- locator: "Row size guidance"

> | Large (lg) | 48 / 3 | Use in spacious layouts where increased emphasis and easier interaction are important. | Extra large (xl) | 64 / 4 | Use to provide greater visual spacing, support easier scanning, and accommodate rows containing multiple lines of information. | The column header row `.cds--data-table thead` should always match the row size of the table. Extra large row heights are only recommended if your data is expected to have 2 lines of content in a single row. Two heights are available to be paired with the row heights of the data table. The tall toolbar should only be paired with the large and extra large row heights and the small toolbar should only be used with the small and extra small row heights. ### Placement Data tables should be placed in a page’s main content area and given plenty of space to display data without truncation.

## Claim

Carbon defines five data-table sizes from 24px extra-small for highly dense layouts through 40px medium (default) and 48px large to 64px extra-large for multi-line rows, tying density to a token choice rather than ad-hoc spacing.

## Stop

Vendor design-system documentation; sizes are authority by adoption, not measured reading-performance outcomes.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
