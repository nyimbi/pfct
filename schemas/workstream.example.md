# W-01: Integrity and access control

Workstream from `docs/pfct/91-workstreams.md`. Tasks reference plan item ids from
`docs/plans/pfct/plan.yaml`. A task without a plan item is not schedulable.

## Scope

Close every access-control finding before any capability work starts, because
capability work inherits whatever the access model already gets wrong.

## Tasks

| Task | Plan item | Depends on | Exit test |
|---|---|---|---|
| T-01-1 | P-001 | none | `rg -L 'validateCsrfProtection' apps/web/app/api/billing --glob 'route.ts' \| wc -l` prints 0 |
| T-01-2 | P-003 | P-001 | `psql "$PFCT_DB_URL" -tAc "SELECT count(*) FROM billing.refunds WHERE operator_id IS NULL"` prints 0 |

## Exit criteria

- Every finding in this workstream has a plan item whose exit test passes.
- No plan item in a later workstream depends on an open item here.

## Notes from delivery

This section is preserved across regeneration. Put status, blockers, and
decisions here, not in the generated tables above.
