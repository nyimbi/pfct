# Q4: Building dense operational surfaces — tables, virtualization, density tokens, keyboard

## Question and framing

What is the state of the art in building dense operational surfaces in code (tables, virtualisation, row height and target size together, keyboard navigation, sticky headers, column control, density as a token, performance budgets for long lists)? Depends on Q1-Q3.

## Search lanes

- Direct fetch (2026-12-12): NN/g data tables (find/compare/edit tasks, adjacency); Carbon data-table usage (density sizes); TanStack Virtual docs landing (virtualization mechanics).
- Attempted and failed: Material data-tables pages (m3 URL 404; m2 URL 200 but JS-shell markdown of 34 chars — dropped from archive); MUI data-grid density page (404 at guessed slug — dropped). Carbon + NN/g carry the density-token and table-task claims.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-DENSITY-Q4-01 | Tables beat cards for comparison: adjacent points seen simultaneously, no eye travel or memory storage | src-uidensity-q4-nng-data-tables |
| F-DENSITY-Q4-02 | Related columns adjacent; human-readable first-column identifiers; default column order by user importance | src-uidensity-q4-nng-data-tables |
| F-DENSITY-Q4-03 | Density as token scale: Carbon rows 24px xs (highly dense) / 32px sm / 40px md default / 48px lg / 64px xl multi-line, toolbar matched to row size | src-uidensity-q4-carbon-data-table |
| F-DENSITY-Q4-04 | Virtualization renders the viewport window, estimates offscreen sizes for immediate full-range scroll, refines with measurements | src-uidensity-q4-tanstack-virtual |

## Theory

Table comparison cost is a memory argument: with adjacent related columns, comparison operands are co-visible, so working-memory load is ~0 chunks for the operand pair; with cards or scattered columns, operands must be held in memory (bounded ~4 chunks, ui-ux Q2) or re-fixated serially. Row height binds against target size: WCAG 2.5.8 AA minimum is 24x24 CSS px (src-wcag22), which is exactly Carbon's xs row height (24px) — the densest token still satisfies AA for row targets, but interactive elements inside the row (buttons, checkboxes) must independently meet 24px or qualify for exceptions, so density tokens and target checks are separate executed checks, not one. Virtualization cost identity: DOM nodes drop from O(rows) to O(viewport rows + overscan), paid for with estimation error in scroll positions until measured — the scroll-contract tradeoff TanStack documents.

## Contradictions

Density vs target size: xs rows (24px) sit exactly at the AA target floor, and row height is not a target size — inline controls inside the row need independent 24px checks; the resolution is per-element target checks inside dense rows, not row-height inflation (synthesis version governs).

## Gaps

Sticky-header and column-control behaviour not separately fetched (Carbon usage page covers toolbar/batch patterns partially); long-list performance budgets (frame-time for scroll) not measured in this corpus — TanStack mechanics are documented, magnitudes are not.

## Quantities

Carbon sizes in px/rem (24/1.5, 32/2, 40/2.5, 48/3) — normative token values from the design system, quoted as such.

## Decisions

- Brief build rules: real tables (not card grids) for compare/edit jobs; related columns adjacent, human-readable IDs first; density as persisted token scale with 40px-equivalent default and per-element 24px target checks inside dense rows; virtualize lists beyond viewport-scale row counts with estimated scroll ranges. Evidence: F-DENSITY-Q4-01 to 04.

## Rejected options

- Card/module grids for comparison-heavy operational data: rejected (F-DENSITY-Q4-01).
- Material/MUI density pages as exemplars: rejected on availability (404/JS-shell fetches dropped).

## Negative results

Material data-tables (m3 404; m2 JS shell, 34-char markdown — dropped). MUI density slug guess (404). Both recorded 2026-12-12.

## Depth review

Specificity 3 (px values, task taxonomy); Independence 2 (NN/g studies + two vendor/OSS systems); Corroboration 2; Contradiction 2 (density/target tension named); Completeness 2 (scroll budgets unmeasured); Actionability 3. Weakest claim: F-DENSITY-Q4-04 magnitudes (TanStack landing page is mechanics, not benchmarks). What would change it: a virtualization performance measurement. Fixed during this pass: Material/MUI drops recorded instead of padded.
