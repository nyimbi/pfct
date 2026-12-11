# pfct probe: check what the platform does

The phase gates check that the analysis was written. `probe` checks that statements about the platform are true, by running them.

## Write an invariant

An invariant is one sentence about the platform and a command that exits 0 when the sentence holds. Put them in `docs/pfct/invariants.yaml` in the target repository:

```yaml
invariants:
  - id: INV-001
    statement: Every role policy applies to the versioned API paths
    severity: P1
    dimension: correctness
    run: python3 -m pytest -q tests/ci/test_versioned_path_policies.py
```

`severity` is `P0` to `P3`. Good invariants cover the surfaces where a defect costs most: safety actions, authorization, evidence and audit records, and failure handling ("a failed operation never reports success").

`dimension` is `coverage`, `correctness` (the default), `architecture` or `delight`; `vision.md` explains each. Every run prints a score per dimension next to its first-run baseline, and names the dimensions that have no checks.

## Run it

`$KIT` is the path to this kit.

```bash
python3 "$KIT/bin/pfct_check.py" probe --root /path/to/repo
```

Failures print most severe first. The commands come from the target repository and run in a shell, so probe only repositories you trust. `probe` is not part of `all` for that reason.

## What the ledger enforces

`probe` writes `docs/pfct/probe-ledger.json`. Commit it.

| Situation | Result |
|---|---|
| The command exits non-zero | Failure |
| It passed before and fails now | Failure, marked as a regression |
| The command cannot be found or times out | Failure, and it does not count as having seen the check fail |
| An invariant was deleted from the file | Failure |
| It passes but has never failed | Advisory: break the code once to prove the check can catch it |
| The command text changed | Its history is discarded and it has to be proven again |

## The loop

1. List the risky surfaces from the running code.
2. Write an invariant for each, and run `probe` before fixing anything, so the ledger records the failure.
3. Fix failures in severity order. Rerun until they pass and the repository's own tests stay green.
4. Ask what class of defect the current invariants would miss, and add one for it.

The work is done when every invariant passes and a fresh adversarial pass cannot write a new one that fails.

## Limits

An invariant covers only what its command exercises. A missing feature or a clumsy screen shows up only if someone wrote a `coverage` or `delight` check for it.
