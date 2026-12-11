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

`dimension` is `coverage` (a user can do a job end to end), `correctness` (the default: risky paths behave), or `architecture` (a structural rule the design relies on); `delight` is still accepted for older runs. How the product looks and feels is judged by a reviewer, not probed (`vision.md`). Every run prints a score per dimension next to its first-run baseline.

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
| It passes but has never failed | Advisory here; `score` fails it. Break the code once (revert the feature, inject the fault), run `score`, then restore, to prove the check can catch it |
| The command text changed | It has to be proven again; its baseline is kept, because the baseline describes the product at the start |

## The loop

1. List the risky surfaces from the running code.
2. Write an invariant for each, and run `probe` before fixing anything, so the ledger records the failure.
3. Fix failures in severity order. Rerun until they pass and the repository's own tests stay green.
4. Ask what class of defect the current invariants would miss, and add one for it.

The work is done when every invariant passes and a fresh adversarial pass cannot write a new one that fails.

## Limits

An invariant covers only what its command exercises. A missing feature shows up only if someone wrote a `coverage` check for it; a clumsy or ugly screen shows up in the reviewer's verdicts. A check that fails only because its test file does not exist yet has been seen to fail, but that proves less than a check seen to catch a real fault; when it matters, prove it again by breaking the feature it tests.
