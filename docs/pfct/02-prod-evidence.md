# 02 Production evidence (degraded: static-only by construction)

This repository has no production database and no deployed service: it is a documents-plus-CLI kit whose "production" is other repositories' PFCT runs. There is therefore no read-only evidence session to open, and Phase 2 is degraded to static evidence by construction, recorded in intake unknowns U-01. This is not missing access; it is the absence of the thing Phase 2 measures.

## Session list

None. No credential rung applied (intake attempts: pass absent, repo absent), and no local Postgres/Redis substrate is required by the kit's own gates (the test suite uses temp directories and real `git` subprocesses only).

## Fixture register

Not applicable in the database sense. The fixture-shaped content in this tree is the archived research corpus under `docs/research/sources/` (vendor pages fetched as evidence, counted in 00-inventory as research-archive units excluding archived bytes) and the synthetic trees the test suite builds in temp directories. Neither is presented as production data anywhere in the kit.

## Freshness register

Version-control freshness substitutes for row freshness: `git log --since=90.days` shows all history inside 90 days (the repository's git history begins with the kit's own development on 2026-12-10). Hotspot churn from that log is recorded in 00-inventory.md per domain.

## What could not be reached

No production database, object storage, queue, or deployed instance exists for this repository. The deployed surface is the GitHub remote (`origin/main`), whose state is verified by `git ls-remote` equivalence with local HEAD rather than by querying a service. Any future database-backed component in this kit would reopen Phase 2 at standard coverage.
