# Introduction to the Design Structure Matrix

- locator-scope: archived extract for src-innov-dsm
- url: https://dsmweb.org/introduction-to-dsm/
- fetched: 2026-12-22
- tier: T2 | kind: review | credibility: 0.55 | publisher_sells: false
- sha256: 59c8761a8efeb1b8c61b7cf9a5a581280b1daf6bcff09a07afee6411b2db477e
- raw: docs/research/sources/raw/src-innov-dsm.html | markdown: docs/research/sources/md/src-innov-dsm.md

## Passage 1
- locator: sentence matching 'The Design Structure Matrix'

> ased to Design Matrix (MB2DM) Commercial Tools Acclaro DFSS Flow Lattix Loomeo NDepend BOXARR Soley Studio Training Tools DSMMatrix Contact Introduction to DSM The Design Structure Matrix (DSM – also known as the dependency structure matrix, dependency source matrix, and dependency structure method) is a general method for representing and analyzing system models in a variety of application areas.

## Passage 2
- locator: sentence matching 'information fed back to earlier listed tasks'

> Marks below the diagonal depict information fed back to earlier listed tasks (i.e., a feedback mark) and indicate that an upstream task is dependent on a downstream task. Please note that not all DSMs are written this way; while the convention of “row impacts column” prevails in some areas.

## Claim

A design structure matrix lists system elements against themselves and marks dependencies; ordering the matrix exposes cycles (work that cannot proceed in parallel) and clusters (candidate modules), so each cycle and each unwanted coupling is an architecture capability or refactor candidate.
