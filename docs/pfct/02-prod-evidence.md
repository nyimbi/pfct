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

## Equivalence checks performed in place of a session

Three mechanical substitutes for production reads were executed during this run and their outputs recorded in the lane evidence: `git ls-remote origin main` agreed with local HEAD at intake (`01a540f`), proving the pushed tree equals the reviewed tree; the test suite ran against temp directories and real `git` subprocesses with no database substrate (`python3 -m unittest discover -s tests` printed OK, 136 test methods); and the research gate verified 29 archived sources against sha256 registry values with zero mismatches. Each substitute measures the property Phase 2 exists to establish (the reviewed tree is the deployed tree, the gates run on real objects, the evidence bytes are intact) through the only surfaces this repository actually has.

## Re-review triggers

This degraded verdict expires on any of: a database-backed component landing in the tree (any `*.sql` file or ORM dependency), a hosted deployment target appearing in configuration, or the kit acquiring a package lockfile plus service manifest. The trigger is recorded here rather than in a monitoring rule because the kit has no scheduler; the next PFCT run re-derives Phase 2 from `IN intake.yaml` unknowns, where U-01 carries this same disposition forward until one of the triggers fires.
