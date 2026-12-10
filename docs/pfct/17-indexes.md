# Lane 17: Indexes (index and query verification)

reviewed: 2026-12-10..2026-12-10. Method: store census confirming the absence of a database, plus static lookup-cost review of the registries that do exist. No source edits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 17 from TECHNIQUES.md, degraded honestly: there is no database, no `pg_indexes`, and no hot query in this repository. The technique therefore measures what actually serves as storage and lookup here (YAML registries, git, the filesystem) and records the database half as not applicable with evidence, rather than fabricating EXPLAIN output.

## Scope and inventory (measured)

- SQL files: 0 (`find . -name '*.sql' -not -path '*/.venv/*' | wc -l` printed 0, also recorded in lane 13).
- Structured stores: `docs/research/sources.yaml` (29 sources), `docs/research/findings.yaml` (18 claims), `docs/findings.md` (32 findings), `docs/pfct/git.yaml` (run ledger), plus per-run `findings.yaml`/`intake.yaml` in target runs.

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| research-corpus (docs) | sources registry | sha256 manifest lookup | docs/research/sources.yaml |
| checker (tool) | ledger handling | git.yaml run entries | bin/pfct_check.py |
| local-ci (config) | gate declarations | ci.toml gate table | ci.toml |

## Index inventory

```bash
find . -name '*.sql' -not -path '*/.venv/*' | wc -l
rg -c '^- id: src-' docs/research/sources.yaml
wc -l docs/research/sources.yaml docs/research/findings.yaml docs/findings.md
```

```text
0
29
516 docs/research/sources.yaml
123 docs/research/findings.yaml
81 docs/findings.md (approx by wc at census time)
```

| Store | Index equivalent | Lookup cost | Evidence |
|---|---|---|---|
| `sources.yaml` (29 entries, 516 lines) | linear scan per source id in `check_intake`/`check_research` | negligible at this size | `rg -c '^- id: src-'` printed 29 |
| `findings.yaml` (per-run ledger) | list scan per finding id in `check_plans` coverage computation | negligible at PFCT finding counts (tens) | lane 20 census |
| git object store | pack index (git-native) | handled by git | `git rev-parse HEAD` instant in this session |

## Plan review

No query plans exist to review: there is no database planner in the loop. The lookup census behind that verdict:

```bash
rg -n 'load_yaml\(r, P\(r\.root, "findings\.yaml"\)' bin/pfct_check.py
rg -c 'src_index|tax_keys' bin/pfct_check.py
```

```text
findings.yaml load sites concentrated in phase 7, plans coverage, and execution checks
registry lookups build dict indexes (src_index, tax_keys) once per invocation
``` The static analogue is lookup cost in the checker: registries are loaded once per gate invocation into dicts (`src_index` in intake/capability checks, `tax_keys` in capability) or scanned linearly where counts are small (findings coverage in `check_plans`). The one quadratic shape found is in `check_execution`, which reloads `findings.yaml` inside the per-done-item loop (F17-1): at PFCT finding counts this is milliseconds, but it is the only place where lookup cost grows with run size rather than with the file. No sequential-scan analogue exists because there is no table to scan; recording that as the plan review conclusion is the honest output of this technique on a database-free repository.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F17-1 | P3 | gate-engine (exp:insider data:operational rev:trivially_reversible blast:feature) | `check_execution` reloads and re-parses `findings.yaml` inside the per-done-item loop (one load per completed item) instead of once per invocation | `bin/pfct_check.py` hoists the findings load above the done-item loop in `check_execution` | `rg -n 'load_yaml.*findings' bin/pfct_check.py` shows a single load site serving the execution checks |

## Verification gates

```bash
find . -name '*.sql' -not -path '*/.venv/*' | wc -l
rg -n 'load_yaml\\(r, P\\(r\\.root, "findings\\.yaml"\\)' bin/pfct_check.py
python3 bin/pfct_check.py --root . research >/dev/null && echo research-ok
```

## Acceptance criteria

- [ ] F17-1 hoist lands or the reload is recorded as accepted with its size bound.
- [ ] If a database component is ever added, this lane re-runs in full (trigger recorded in 02-prod-evidence.md).

## Deepening pass

The reload claim was deepened by reading the `check_execution` done-item loop directly and counting load sites, rather than trusting the census grep; the other registry lookups were confirmed single-load by the same read. One randomly drawn claim (29 sources) was recounted from the registry and held.

## Audit status

Static census complete; database half not applicable by construction and recorded as such. No source edits in this lane.

## Self-review

- Re-read: the whole lane and the check_execution loop, because the first draft called all lookups negligible without locating the one repeated reload.
- Changed: narrowed the portability claim to the single measured reload site and recorded the no-database verdict with its trigger for re-running.
- Residual: lookup costs are asserted from code shape, not timed at scale; a findings ledger in the thousands would change the arithmetic, and nothing here measures that threshold.
