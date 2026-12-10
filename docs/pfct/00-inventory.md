# 00 Inventory: the PFCT kit dissecting itself

## Stack

No root `package.json` or `pyproject.toml`: this is a documents-plus-one-CLI repository. The executable surface is `bin/pfct_check.py` (2,772 lines, stdlib Python + PyYAML) and its 19-command CLI; the test surface is `tests/test_pfct_check.py` (1,828 lines, stdlib unittest). `dspy_spike/` has its own `pyproject.toml` (DSPy spike, offline only). CI is `llocal-ci` from `ci.toml` at the root; there is no database, no web UI, and no deploy target. Stack id `generic` with confidence `inferred` is the honest label: the intake ladder's framework fingerprints do not apply to a protocol kit, and pretending otherwise would invent an adapter that does not exist.

## API surface

The API is the checker CLI. Commands (from `pfct_check.py --help`): intake, phases, lanes, verify, markers, recheck, quality, plans, research, execution, commits, capability, fingerprint, bootstrap, reviews, lengths, secrets, disclosures, all — 19 in total, each also runnable with `--json` for harness consumption. There are no HTTP routes; the "mutating units" in this inventory count files that write (checker, test suite, spike runner: 3), because Phase 1 control idioms (CSRF, RLS) have no referent here and are recorded as measured zeroes rather than omitted.

Dissection (derivation ladder, `DISSECTION.md`): rung 1 explicit modules dominate — `bin/`+`tests/`+`ci.toml` (gate-engine, 3 units), root `*.md` 20 files plus `skills/pfct/SKILL.md` (protocol-docs, 21), `scaffold/` 19 files + `schemas/` 28 files (templates-schemas, 47), the `docs/research/` corpus scoped to 19 authored files excluding archived raw/markdown/extracts (research-archive), and `dspy_spike/` 6 files. Domain units sum to 96; plus 2 unassigned units (`archive/1-manual.txt` provenance, `.gitignore`) equals the 98 total. No aliases needed merging: the top-level layout is the module layout. Cross-domain dependency evidence: 17 protocol files reference `pfct_check` by name (the prompt bundle contract), scaffold/schema files reference it 4 times, research notes 3 times. Hotspots (90-day git churn, intersected with size): `README.md` (12 commits), `docs/findings.md` (10), `tests/test_pfct_check.py` (8 commits, 1,828 lines), `bin/pfct_check.py` (7 commits, 2,772 lines — the largest file and the joint hotspot, which is itself a finding candidate).

## Data layer

None. There is no database: the structured data of this repository is YAML (intake, ledgers, sources registry, claims ledger) and Markdown. `docs/research/sources.yaml` (29 sources) plus raw/markdown/extracts under `docs/research/sources/` is the evidence corpus, not an application data layer, and is counted as research-archive units above excluding the archived bytes themselves. Phase 2 therefore degrades to static-only by construction, recorded in `02-prod-evidence.md`.

Coverage implication: five domains above, of which gate-engine and protocol-docs carry the protocol's correctness, templates-schemas carries target-facing shape risk, and research-archive + dspy-spike are smaller evidence/tooling surfaces. Phase 3 must assign all five (batched only where its bands allow) plus the ten fixed cross-cutting lanes.

## Users (from 00-users.yaml)

Three segments: the operator who commissions and reads runs, the implementing agent (orchestrator plus lane workers), and the target team who executes the resulting plan. The load-bearing pains are already measured in this repository's own findings register: success reported on weak evidence (F-KIT-01, F-KIT-18, F-KIT-31), prior research re-bought or contradicted (F-KIT-33), generated-code slop escaping review (F-KIT-17), and runs dying with context (F-KIT findings on resumability). This run's lanes are expected to re-derive those pains from current evidence rather than inherit them.
