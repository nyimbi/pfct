# 99 Roadmap

## Priority table

| Rank | Item | Effort | Exit criterion |
|---:|---|---|---|
| 1 | P-001 Allowlist-shaped recheck execution | medium | recheck refuses non-allowlist commands in tests |
| 2 | P-002 Structured exit evidence token | low | done item without exit token fails execution gate in tests |
| 3 | P-003 Checker monolith split-or-record decision | medium | wc -l per module under 2,000 or decision recorded in lane 10 |
| 4 | P-004 RUN-LOG skeleton provenance + token line | low | template carries visible provenance and tokens lines |
| 5 | P-005 Schema smoke coverage | low | every schemas/*.yaml loaded by tests |
| 6 | P-006 Spike lockfile and offline tests | low | uv.lock or exact pins present; spike tests pass offline |
| 7 | P-007 Spike preflight probe | low | dry run prints preflight verdict before baselines |
| 8 | P-008 Findings-load hoist in check_execution | low | single load site serves execution checks |
| 9 | P-009 Archive freshness marking | low | stale flags computed or sweep recorded with date |
| 10 | P-010 Archive retention budget note | low | measured total recorded in research index |
| 11 | P-011 Skill activation check record | low | RUNBOOK records activation check per harness upgrade |
| 12 | P-012 TECHNIQUES drift guard | low | bundle test pins technique commands or acceptance recorded |
| 13 | P-013 Intake side-effect documentation | low | --help states seeding behaviour |
| 14 | P-014 Spike metrics fallback warning | low | fallback prints recorded warning |
| 15 | P-015 Local CI invocation and archive cadence record | low | RUNBOOK documents llocal-ci invocation and the research-gate cadence in one section |
| 16 | P-016 Test-file split decision | low | split done or acceptance recorded in lane 10 |
| 17 | P-017 Rendered-review trigger record | low | lane 19 verdict re-argued at next run |

## Phases

Phase A (gate safety): P-001, P-002, P-008. Phase B (measurement): P-004, P-009, P-010, P-011. Phase C (structure decisions): P-003, P-016. Phase D (tail): P-005, P-006, P-007, P-012, P-013, P-014, P-015, P-017. Every finding from this run appears in exactly one item above; ordering is dependency first (P-001 bounds inherited-ledger execution for all later runs), then measurement, then structure, then tail.

## Reading the order

Ranks 1 and 2 are the only items that change what a future run can execute or assert; they are sequenced first regardless of effort. Rank 3 is the only structural decision (split or record) and is placed after ranks 1 and 2 so the split, if chosen, wraps the new execution path rather than the old one. Ranks 4 through 11 are measurement and coverage records: each converts a discipline the protocol already states into a field a gate can check, and each is sized low because the underlying data (fetch dates, du totals, template lines) already exists in the tree. Ranks 12 through 17 are single-file tail items with disjoint file sets; they may execute in any relative order without affecting one another, and a partial run that stops inside this band loses nothing already landed, because every item lands as its own commit on the run branch.
