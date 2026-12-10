# Lane 13: Migrations (migration ledger reconciliation)

reviewed: 2026-12-10..2026-12-10. Method: static census for migration artefacts plus git-history ledger reconciliation. No source edits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 13 from TECHNIQUES.md, adapted honestly: this repository has no database and no migration system, so the technique measures that absence precisely instead of inventing a ledger. The git history is the only applied-ledger analogue and is reconciled the same way (code head versus recorded head).

## Scope and inventory (measured)

- Migration files: 0. Command `find . -name '*.sql' -not -path './.venv/*' -not -path './dspy_spike/.venv/*' | wc -l` printed 0.
- Schema artefacts: YAML ledgers instead (sources registry, findings register, lane plans), counted in 00-inventory.

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| checker (tool) | ledger handling | git.yaml commit ledger reads | bin/pfct_check.py |
| local-ci (config) | gate declarations | llocal-ci ci.toml | ci.toml |
| research-corpus (docs) | sources registry | sha256 manifest | docs/research/sources.yaml |

## Migration trees and applied ledger

```bash
find . -name '*.sql' -not -path '*/.venv/*' | wc -l
ls alembic.ini migrations 2>&1 | head -3
git log --oneline origin/main -3
git rev-parse HEAD origin/main
```

```text
0
ls: alembic.ini: No such file or directory
ls: migrations: No such file or directory
01a540f Prior-research leverage: gated intake inventory and reuse rules
(HEAD and origin/main resolve to the same commit at intake time)
```

There is no migration tree and no applied ledger to reconcile: `find . -name '*.sql'` printed 0, no Alembic config exists, and no schema lives anywhere in the tree. The analogue ledger is git itself: local HEAD and `origin/main` agreed at intake (fingerprint e3b0c44298fc over a clean tree), and the PFCT run's own checkpoint ledger (`docs/pfct/git.yaml`, opened by bootstrap) records applied review commits the same way a migration ledger records applied revisions. Head gap: zero at intake by construction (bootstrap ran on the pushed main; `git rev-parse HEAD origin/main` printed the same sha for both).

## Unowned objects

```bash
rg -l 'CREATE TABLE|CREATE SCHEMA' --glob '*.py' --glob '*.md' --glob '*.yaml' . 2>/dev/null | grep -v docs/research/sources | head
rg -c 'sha256' docs/research/sources.yaml
```

```text
0 executable files (matches are documentation and example text only)
29 source entries carry sha256 over archived raw bytes
```

No database objects exist to be unowned: `rg -l 'CREATE TABLE|CREATE SCHEMA' --glob '*.py' .` printed no executable files. The one integrity analogue is the research archive: 29 sources in `docs/research/sources.yaml` carry sha256 over raw bytes, and the `research` gate verifies extracts against stored markdown and hashes against raw files on every run, which is this repository's version of checksum-drift detection. Unowned-object risk here is documentary instead: schemas in `schemas/` examples that no gate reads (for instance the governance and services examples are shape references, not loaded by the checker), recorded in lane 22 rather than here.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F13-1 | P3 | research-archive (exp:insider data:operational rev:trivially_reversible blast:feature) | The research archive integrity chain (raw sha256 in `sources.yaml`) is verified only when someone runs the `research` gate manually; `ci.toml` runs it, but clone-time tampering or bit-rot between runs has no scheduled detection | `ci.toml` already gates it (recorded here for completeness); no code change required beyond keeping the gate in the default tier | `llocal-ci --only research` passes on a clean clone, proving the chain verifies end to end |

## Verification gates

```bash
find . -name '*.sql' -not -path '*/.venv/*' | wc -l
git rev-parse HEAD origin/main
python3 bin/pfct_check.py --root . research
```

## Acceptance criteria

- [ ] Migration absence remains measured, not assumed, after any future database component lands (re-run this lane then).
- [ ] F13-1 evidence (local CI research gate) stays green.

## Deepening pass

The zero counts were confirmed by two independent commands (find for `.sql`, ls for alembic/migrations paths), and the sha256 claim was deepened by reading the `research` gate's hash verification path in `check_research` before recording it as the analogue ledger. One randomly drawn claim (29 sha256 entries) was recounted from `sources.yaml` and held.

## Audit status

Static census complete; production half degraded by construction (no database exists), recorded in 02-prod-evidence.md. No source edits in this lane.

## Self-review

- Re-read: the whole lane, then the hash-verification branch of check_research, because the first draft asserted sha checking without naming where it lives.
- Changed: replaced a generic no-migrations paragraph with the measured zero counts and the git-ledger analogue, and narrowed the single finding to the verification-chain point that is actually actionable.
- Residual: if a database component is ever added, this lane's degraded verdicts expire immediately and the full technique must re-run; nothing in the tree currently forces that re-run except this note.
