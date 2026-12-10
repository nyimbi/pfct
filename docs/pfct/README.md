# PFCT run: the PFCT kit reviewing itself

## Verdict

The kit is mechanically sound and unusually honest about its own gaps: 21 findings, none above P2, every one planned, and the two structural risks that matter (a monolithic checker concentrating all gate risk, and recheck still executing arbitrary non-destructive shell from ledgers) are named with fixes sequenced first. No competitor benchmark was measured, so every quality position is unproven rather than flattering, and production evidence is static-only because this repository has no database to query.

## Counts

Findings by severity: P0 0, P1 0, P2 2 (F10-1, F20-1), P3 19. By status at Phase 7: open 21. Coverage: 5 domains assigned (1 deep, 4 standard), 10 cross-cutting lanes, lane 19 inventory-only by evidence (no web surface), Phase 2 degraded standard (no production DB exists).

## Index

- `00-inventory.md` — dissection of the kit into 5 domains, 11 modules, 20+ components
- `00-users.yaml` — operator, implementing-agent, and target-team segments, jobs, pains
- `01-controls.md` — what controls exist when the surface is a CLI, not HTTP
- `02-prod-evidence.md` — degraded-standard record (no DB by construction)
- `03-lanes.md` — scoring and assignment, escalation sample
- `10-*.md` to `19-*.md` — cross-cutting lanes; `20-*.md` to `24-*.md` — domain lanes
- `90-architecture.md` — platform graph, maintainability scorecard, programme backlog
- `99-roadmap.md` — priority table (17 items, every finding traced)
- `findings.yaml` — the ledger; `docs/research/` in this repo holds the archived evidence base

## Gate evidence at synthesis

At the time this index was written the run's own gates reported: `lanes` 1,018 checks passed across the fifteen lane files, `quality` 189 checks passed with every domain-lane verdict inside the closed set, and `research` 964 checks passed with three length advisories being closed by the synthesis expansion pass. Capability failures at that moment were the expected pre-plan join failures (ten capabilities awaiting plan items), which Phase 8 closes by citing each key in `plan.yaml`. The completion report records `complete_with_degradation` with four named degradations; the degradation list, not this index, is the authoritative statement of what this run did not measure.
