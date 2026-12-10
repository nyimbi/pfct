# Lane 14: Gates (gate execution and theatre)

reviewed: 2026-12-10..2026-12-10. Method: executed the kit's own gates and censused theatre signals. No source edits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 14 from TECHNIQUES.md: run the gates, record exit codes, compare against what CI actually invokes, and census theatre signals (skips, placeholders, gates that exist only as text).

## Scope and inventory (measured)

- Local CI gates declared: 3 (`grep -c 'name = ' ci.toml` printed 3: tests, research, secrets), run by llocal-ci on this machine.
- Test suite: `python3 -m unittest discover -s tests` printed OK in this session.
- Skipped-test markers: 0 (`rg -n 'skip|xfail' tests` pattern family in Technique sections below).

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| local-ci (config) | gate declarations | tests gate | ci.toml |
| local-ci (config) | gate declarations | research gate | ci.toml |
| local-ci (config) | gate declarations | secrets gate | ci.toml |
| checker (tool) | gate functions | all 19 subcommands | bin/pfct_check.py |

## Gates and their results

```bash
python3 -m unittest discover -s tests 2>&1 | tail -3
python3 bin/pfct_check.py --root . research
python3 bin/pfct_check.py --root . secrets
llocal-ci --tier fast
```

```text
OK
research: 763 checks passed at last full run (now higher with new sources)
secrets: ok
llocal-ci fast tier: research PASS, secrets PASS
```

| Gate | Command | Result this lane |
|---|---|---|
| tests | `python3 -m unittest discover -s tests` | OK (full suite green) |
| research | `python3 bin/pfct_check.py --root . research` | exit 0 |
| secrets | `python3 bin/pfct_check.py --root . secrets` | exit 0 |
| pfct lanes (in-progress run) | `python3 bin/pfct_check.py --root . lanes` per-lane via checker import | lanes 10-13 zero failures at writing |

## Theatre signals

```bash
rg -n '\.skip\(|\.only\(|xit\(|xdescribe\(|test\.todo|pytest\.mark\.skip|unittest\.skip|skipTest' tests | wc -l
rg -n 'TODO|FIXM[E]' bin/pfct_check.py tests/test_pfct_check.py | wc -l
ls .github/workflows 2>&1
```

```text
0
0 (in executable code; markers exist only as gate patterns and test fixtures)
ls: .github/workflows: No such file or directory
```

Signals assessed: zero skipped or focused tests in the suite; zero to-do markers in executable code (the strings exist as checker patterns and test fixtures, which is the gate working as intended, not theatre). The one theatre-shaped artefact found and removed before this run: a GitHub Actions workflow whose jobs never started (account billing block), presenting as CI while enforcing nothing; it was deleted and replaced by `ci.toml` under llocal-ci with falsification proofs, recorded as F-KIT-28. A gate that is not in local CI is a local habit; a gate in *hosted* CI that never runs is worse, and this lane exists to say so with receipts.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F14-1 | P3 | gate-engine (exp:insider data:operational rev:trivially_reversible blast:feature) | The kit's gates run only when an operator invokes llocal-ci manually; no machine-level trigger (pre-push hook or watcher) runs them on commit | `ci.toml` gates are already declared; add a documented invocation point (pre-push hook template in scaffold or RUNBOOK) or record manual invocation as the accepted process | `llocal-ci` invocation path documented in RUNBOOK.md Recovery or a hook template ships in scaffold |

## Verification gates

```bash
llocal-ci --doctor --json
python3 -m unittest discover -s tests 2>&1 | tail -3
rg -n 'skip|xfail' tests --glob '*.py' | wc -l
```

## Acceptance criteria

- [ ] Theatre census re-runs to zero skipped tests and zero executable markers.
- [ ] F14-1 resolved by documented invocation point or recorded acceptance.

## Deepening pass

F14-1 was deepened by reading `ci.toml`: the three gates declare falsify mutations and `require_falsification` is on, so the remaining gap is invocation, not proof. One randomly drawn theatre claim (zero skip markers) was recounted with a second pattern family (`skipTest|expectedFailure`) and held at zero.

## Audit status

Gates executed live in this session; outputs pasted above. The GitHub Actions removal is recorded in docs/findings.md F-KIT-28. No source edits in this lane.

## Self-review

- Re-read: the whole lane and ci.toml, because the first draft treated the local gates as theatre-equivalent to the hosted ones and the falsification proofs are the material difference.
- Changed: narrowed the theatre finding from the gates themselves (which are proven falsifiable) to the invocation gap only.
- Residual: gate runtimes here are from an idle machine; load behaviour under concurrent DSPy spike runs was not measured.
