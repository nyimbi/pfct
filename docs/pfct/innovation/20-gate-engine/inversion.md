# Inversion and pre-mortem: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Inversion asks how the engine could fail its users worst and what would guarantee that failure, then turns each cause into a countermeasure. A pre-mortem adds the story: a year from now the kit is distrusted, so what happened? Each cause must point to something in the repository, so the exercise does not drift into generic risk lists.

## Process

I read the pains in `00-users.yaml`, F-KIT rows in `docs/findings.md`, `verify.py`, `execution.py`, `ci.toml`, `DEBT.md` and the F20-1 and F20-2 ledger entries. I also checked where `bin/pfct_check.py` now stands relative to the commands that verify those findings. I ordered the failures by how much damage an unnoticed instance would do.

## Analysis

The worst failure is a false green; next is the engine harming the machine that runs it.

**Hostile ledger runs code.** Cause: `verify_cmd` is data. Counter: the read-only grammar, now in place; remaining exposure is inherited environment and unbounded output.

**A claimed test never ran or failed.** Cause: `execution.py` reads a token. Counter: re-execute.

**A gate goes silently dead.** It happened: F-KIT-01, a capability gate that crashed. Counter: mutate a golden tree and require each gate to fail. `ci.toml` falsifies four CI gates, not each of the 17 engine gates.

**The agent cheats the diff.** Cause: weakened tests keep line counts healthy. Counter: compare Python syntax trees.

**A regex misreads structure.** F-KIT-30. Counter: parse.

**A complex gate hides a bug.** `DEBT.md` lists six over the limit. Counter: split them.

**A check is verified against the wrong file.** I found this one live: F20-1's `verify_cmd` searches `bin/pfct_check.py` for `shell=True`. That file is now a shim re-exporting the package, so the search finds nothing whatever `pfct_gates/verify.py` does. The regression guard is vacuous.

**Malformed input crashes a gate.** `load_map` guards the top level; deeper shapes are untested by fuzzing as far as I saw.

## Options considered

For each cause I considered prevention, detection and disclosure. Disclosure alone (document that ledgers are trusted input) was weighed for execution safety and dropped because the run is autonomous and inherited ledgers are normal. A sandbox was weighed against the grammar and left to the scrubbed environment row.

## Considerations

Several countermeasures already exist in part, so their pool tests need updating to current file paths. Test weakening detection will flag honest rewrites and needs a waiver that does not become automatic. Fuzzing is cheap to try and has no evidence of need yet.

## Outcomes

| Candidate | Verdict |
|---|---|
| Recheck executes only commands matching permitted-command shapes, refusing the rest before any subprocess | kept |
| Recheck subprocess in a scrubbed environment: minimal env, process-group kill on timeout, output size cap | kept |
| Execution gate re-runs the done item's verification command and compares exit code with the claimed one | kept |
| Selftest subcommand mutates a golden tree and proves each gate fails on its defect class | kept |
| Burn down the six noqa-guarded gate functions into named section helpers, one gate per change | kept |
| Replace overreaching regex checks with parsed markdown structure (headings, tables, fences) | kept |
| Weakened-test detection by Python ast diff: removed asserts, added skips, loosened comparisons | kept |
| Fuzzing the YAML and markdown loaders for tracebacks | assumption: test by running 10000 generated malformed inputs and counting tracebacks; keep if any appear |

Eight rows, the largest share of any lens, because the engine's purpose is to prevent failure and every way it can fail is a candidate. Seven counter a failure with precedent or a visible code path. Fuzzing is an assumption until a traceback is produced.

## Discussion

This lens is the best fit for the lane. It tends to add guards without removing any; SIT's subtraction balances it.

**Not in the pool:** repoint F20-1 and the lane's Verification block at `pfct_gates/`, and fail any ledger `verify_cmd` whose target file has become a re-export shim or has moved.

## Diagram

```mermaid
flowchart LR
  f1["failure: ledger runs code"] --> k1["cause: command is data"] --> c1["counter: grammar, scrubbed env"]
  f2["failure: false done"] --> k2["cause: token is believed"] --> c2["counter: re-execute"]
  f3["failure: dead gate"] --> k3["cause: nobody saw it fail"] --> c3["counter: selftest mutations"]
  f4["failure: vacuous recheck"] --> k4["cause: code moved to package"] --> c4["counter: repoint F20-1"]
```
