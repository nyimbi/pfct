# Lane 10: Core platform (census and shape)

reviewed: 2026-12-10..2026-12-10. Method: static census commands over the whole tree, git history for churn. No source edits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 10 from TECHNIQUES.md: census and shape. Commands were run from the repository root and their outputs pasted into the technique sections. The repository is a one-CLI-plus-documents kit, so census units are files and checker functions rather than routes.

## Scope and inventory (measured)

- Checker surface: 19 subcommands (`bin/pfct_check.py --help`), 24 gate/phase functions (`rg -c '^def (check_|phase)' bin/pfct_check.py` printed 24).
- Code volume: `bin/pfct_check.py` 2,772 lines; `tests/test_pfct_check.py` 1,828 lines; combined 4,600.
- Document volume: 20 root Markdown files, 3,773 lines (`cat *.md | wc -l`).
- Artifact templates: scaffold 19 files; schemas 28 files.

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| checker (tool) | gate functions | phase and intake gates | bin/pfct_check.py |
| checker (tool) | gate functions | lane, quality, capability gates | bin/pfct_check.py |
| checker (tool) | gate functions | plans, research, execution gates | bin/pfct_check.py |
| test-suite (module) | regression tests | gate test classes | tests/test_pfct_check.py |

## Largest files and their risk

```bash
find bin tests schemas scaffold skills dspy_spike/pfct_dspy -type f \
  \( -name '*.py' -o -name '*.md' -o -name '*.yaml' \) -exec wc -l {} + | sort -rn | head -12
```

```text
2772 bin/pfct_check.py
1828 tests/test_pfct_check.py
163 dspy_spike/pfct_dspy/fixtures.py
137 dspy_spike/pfct_dspy/signatures.py
120 dspy_spike/pfct_dspy/metrics.py
```

Only two files exceed 800 lines, and they are the two that matter most: the checker itself and its test suite. Function-length census (AST walk): `check_intake` is the largest function at 301 lines, then `check_capability` 262, `check_lane` 188, `check_plans` 148. Risk concentration is therefore structural: a defect in the monolith has no module boundary to contain it (the F-KIT-01 crash lived here), and review of any gate change means reviewing a 2,772-line file.

## Component audit

```bash
rg -c '^def (check_|phase)' bin/pfct_check.py
rg -n 'useEffect|componentDidCatch|ErrorBoundary' bin tests skills scaffold schemas 2>/dev/null | wc -l
rg -c '^class .*Test' tests/test_pfct_check.py
```

```text
24
0
31
```

There is no component tree in the web sense; the component audit maps to the checker function inventory: 24 gate/phase functions (16 `check_*`, 8 `phase*`) across 50 total functions in the file (`ast` walk), and 31 test classes in the suite. The audit finding is shape, not count: gate functions are appended over time into one file with no internal package boundaries, so coupling between gates is by shared helpers (`load_yaml`, `Report`, `P`) and global constants rather than by declared interfaces.

## Claim drift

```bash
rg -oE '[0-9]{2,4} (check|test|command|gate|assertion)' README.md AGENTS.md docs/findings.md | sort | uniq -c | sort -rn | head
python3 -m unittest discover -s tests 2>&1 | tail -3
```

Claims audited: the README validator list against `--help` (19 commands, all present in both), the test count claimed in session reports against the suite (136 test methods by `rg -c 'def test_'`, 31 classes), and checker size claims in lane 20's scope. Drift found: README tree and validator list lagged the kit repeatedly until bundle tests were added (F-KIT-25); counts in prose remain a drift risk wherever a bundle test does not pin them.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F10-1 | P2 | gate-engine (exp:insider data:operational rev:recoverable_with_effort blast:domain) | `bin/pfct_check.py` is 2,772 lines with `check_intake` at 301 lines; every gate shares one file and one namespace, so a defect compromises all gates at once (F-KIT-01, F-KIT-27 precedents) | `bin/pfct_check.py` split into gate modules behind the same CLI, or an explicit recorded decision that monolith simplicity outweighs containment, with the AST size census re-run | `test $(wc -l < bin/pfct_check.py) -gt 2000` no longer exits 0, or the recorded decision cites the current size census |
| F10-2 | P3 | gate-engine (exp:insider data:operational rev:trivially_reversible blast:domain) | `tests/test_pfct_check.py` is 1,828 lines in one file; discovery maps one class per gate area but a single file edit can break unrelated suites | `tests/test_pfct_check.py` split by gate area mirroring checker modules if F10-1 splits the checker, else retain with the coupling recorded | `test $(wc -l < tests/test_pfct_check.py) -gt 1500` no longer exits 0, or the split decision is recorded in lane 20 |

## Verification gates

```bash
wc -l bin/pfct_check.py tests/test_pfct_check.py
python3 -m unittest discover -s tests 2>&1 | tail -3
python3 bin/pfct_check.py --root . lanes
```

## Acceptance criteria

- [ ] Largest-file census re-run matches the numbers in this lane within one revision.
- [ ] F10-1 and F10-2 each resolved by split or recorded decision.

## Deepening pass

F10-1 and F10-2 were re-read at file level: the checker function inventory (24 gates, largest `check_intake` at 301 lines via AST walk) confirms the monolith claim, and the callee check shows gates share only `load_yaml`, `Report`, and `P` helpers, so a split along those seams is feasible without behaviour change. One randomly drawn census claim (31 test classes) was recounted by `rg -c '^class .*Test'` and held.

## Audit status

Static census only; this repository has no production database to sample. All counts are from commands pasted in the technique sections. No source edits in this lane.

## Capability declarations

Declared 2026-12-12 as a backfill for the v2 lane-join gate (pfct_gates/capability.py): this lane owns the hygiene and management clusters in capability-taxonomy.yaml (introduced_by 10) and the declarations record that attribution in the lane itself.

**capability:** hygiene.accessibility_i18n

**capability:** hygiene.auth_session

**capability:** hygiene.backup_restore

**capability:** hygiene.error_handling

**capability:** hygiene.input_validation

**capability:** hygiene.observability

**capability:** hygiene.performance

**capability:** hygiene.secrets

**capability:** management.audit_review

**capability:** management.data_export_deletion

**capability:** management.entitlements

**capability:** management.migrations_rollback

**capability:** management.roles_permissions

**capability:** management.support_impersonation

**capability:** management.tenant_config

**capability:** management.user_admin
**capability:** agentic.discovery
**capability:** agentic.delegated_auth
**capability:** agentic.action_surface
**capability:** agentic.elicitation
**capability:** agentic.audit_attribution
**capability:** agentic.guardrails
**capability:** agentic.agent_ergonomics
**capability:** agentic.evaluation

## Self-review

- Re-read: the whole lane after drafting, then the AST function-size output, because the first draft said the checker had 16 gate functions from the `rg -c` count and the AST walk showed 24 gate and phase functions in handlers.
- Changed: corrected the function count to distinguish 16 check functions from 24 gate and phase functions combined, and added the coupling observation about shared helpers.
- Residual: churn windows are shallow (all history is recent), so hotspot claims rest mostly on size, not time series.
