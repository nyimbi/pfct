# Code Hotspots: Where Complexity and Churn Meet

- locator-scope: archived extract for src-hotspots-kmaxat
- url: https://kmaxat.com/blog/code-hotspots.html
- fetched: 2026-12-10
- tier: T3 | kind: press | credibility: 0.55
- sha256: 8fcc1d0dbd44d9d3c3b4de2bb00388232cd5d2f8b4fce57235201745feebdda5
- raw: docs/research/sources/raw/src-hotspots-kmaxat.html | markdown: docs/research/sources/md/src-hotspots-kmaxat.md

## Passage 1
- locator: "Code Hotspots: Where Complexity and Churn Meet"

> **In short:** A hotspot is a file that is both large and frequently changed. I selected hotspots from 18 months of history in five JavaScript projects, then watched an untouched six-month holdout. 325 of 1,809 files caught 446 of 701 later likely bug-fix touches, 3.54 times their share of files. Four repositories produced a sharp shortlist. ESLint barely did, at 1.31 times.

## Passage 2
- locator: "A test with a clock in it"

> I split time instead. For webpack, ESLint, Prettier, Rollup and Vite, I took the 24 months before the pinned commit used in the earlier posts. The first 18 months are training. File size comes from the tree at that cutoff, and non-merge commits provide the revision count. The last six months are a holdout that cannot affect hotspot selection.

## Claim

Files that are both large and frequently changed attracted a disproportionate share of later bug-fix touches in holdout observation across five JavaScript projects.

## Stop

Five JavaScript repositories with the author's selection method; transfer to other stacks is plausible, not proven here.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
