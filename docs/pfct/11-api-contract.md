# Lane 11: API contract (contract ladder)

reviewed: 2026-12-10..2026-12-10. Method: static contract census over the checker CLI. No source edits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 11 from TECHNIQUES.md, adapted to a CLI surface: the ladder stages are the contract stages every checker invocation passes (path resolution, YAML loading with recorded failures, scope/path safety, gate logic, structured or text reporting), counted per subcommand from code.

## Scope and inventory (measured)

- Command surface: 19 subcommands (`bin/pfct_check.py --help`).
- Gate functions: 24 (`rg -c '^def (check_|phase)' bin/pfct_check.py` printed 24: 16 check functions, 8 phase functions).
- HTTP handlers: 0. Command `rg -l 'validateCsrfProtection|withRlsClient' bin tests` printed 0 files.

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| checker (tool) | CLI dispatch | argument parsing and JSON wrapper | bin/pfct_check.py |
| checker (tool) | gate functions | intake and bootstrap path | bin/pfct_check.py |
| checker (tool) | gate functions | execution and recheck path | bin/pfct_check.py |

## Contract ladder (measured)

```bash
rg -n "^def (check_|phase)" bin/pfct_check.py | wc -l
rg -n "load_yaml\\(r" bin/pfct_check.py | wc -l
rg -n "P\\(r\\.root" bin/pfct_check.py | wc -l
python3 bin/pfct_check.py --help 2>&1 | head -5
```

```text
24
96
38
usage: pfct_check.py [-h] [--root ROOT] [--strict] [--force]
                     {intake,phases,lanes,verify,markers,recheck,quality,plans,
                      research,execution,commits,capability,fingerprint,bootstrap,
                      reviews,lengths,secrets,disclosures,all}
```

Stage counts against the 19-command total, from `rg -c '^def (check_|phase)' bin/pfct_check.py` (24 gate functions) and the `python3 bin/pfct_check.py --help` listing quoted above: every command passes path resolution (`--root`), argument validation (argparse choices), and the reporting stage; 16 commands run at least one `check_*` gate function; `bootstrap` and `fingerprint` run no check function (they are the seeding and hashing utilities, reported separately); `all` composes the rest. YAML loading is the input-validation stage: `load_yaml` is called 96 times and every failure appends to the report instead of raising, so malformed artifacts degrade into recorded failures rather than tracebacks. The ladder's shape is therefore wide at input validation and thin at authentication by design: there is no session, so the CSRF and tenant stages of a web ladder measure as structural zeroes, verified by the zero counts in Scope.

## Silent gaps

```bash
rg -n "not bootstrapped; running bootstrap" bin/pfct_check.py
rg -n "shell=True" bin/pfct_check.py
```

```text
1 hit (main dispatch, intake/all path)
1 hit (check_recheck subprocess)
```

Two gaps where a route passes authentication-equivalent stages and then behaves unexpectedly. First, the `intake` and `all` commands silently bootstrap (seed the tree, write intake.yaml baseline, open a ledger run) when `intake.yaml` is absent and the target is a git tree: a *check* command with write side effects, surprising to any caller that expects read-only verification; F11-1 tracks making that behaviour explicit in help text. Second, `recheck` executes `verify_cmd` strings from the findings ledger via a shell: the destructive-pattern refusal added in F-KIT-27 narrows the blast radius, but a non-destructive arbitrary command in a ledger still executes on `recheck`, and the ledger is data a future run may inherit. Both gaps are recorded here and in Findings rather than normalised.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F11-1 | P3 | gate-engine (exp:insider data:operational rev:trivially_reversible blast:feature) | `intake`/`all` bootstrap-seed silently when `intake.yaml` is missing: main dispatch prints "not bootstrapped; running bootstrap" and writes files before checking | `bin/pfct_check.py` help and docstring state the seeding side effect on `intake`/`all`, or seeding moves behind explicit `bootstrap` only | `bin/pfct_check.py --help` text names the side effect, or the dispatch no longer seeds |

## Verification gates

```bash
python3 bin/pfct_check.py --help
python3 bin/pfct_check.py --root . --json lanes | head -c 200; echo
rg -n "shell=True" bin/pfct_check.py
```

## Acceptance criteria

- [ ] The seeding side effect of `intake`/`all` is documented in `--help` or removed.
- [ ] Ladder stage counts re-run match this lane within one revision.

## Deepening pass

F11-1 was confirmed at the dispatch site: the bootstrap branch in `main` runs before `check_intake` when the file is absent, one hop into `cmd_bootstrap` shows the writes (scaffold copy, intake.yaml baseline, ledger). One randomly drawn ladder claim (96 `load_yaml` call sites) was recounted and held at 96. The shell-execution gap was deepened rather than filed: the destructive refusal covers the irreversible patterns, and the residual (arbitrary non-destructive commands from an inherited ledger) is recorded in Silent gaps for lane 20 to own.

## Audit status

Static contract census of the CLI only. No commands were executed against a target beyond the checker itself. No source edits in this lane.

## Self-review

- Re-read: the whole lane, then the main dispatch in bin/pfct_check.py, because the first draft described `intake` as read-only and the dispatch shows the seeding branch before the check runs.
- Changed: corrected the intake description to record the write side effect as a finding instead of presenting the command as a pure check.
- Residual: stage counts for YAML loading count call sites, not runtime paths, so a gate that short-circuits before loading still counts as having the stage in this census.
