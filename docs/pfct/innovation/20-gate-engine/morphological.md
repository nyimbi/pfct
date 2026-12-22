# Morphological analysis: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Break the solution into dimensions, list the values of each, discard incompatible pairs and look for useful combinations nobody has built. I did this on two small fields, falsification testing and verdict storage, instead of one field covering the whole engine.

## Process

I read `GATES` in `cli.py`, the test class names found in `tests/test_pfct_check.py`, `ci.toml` falsify entries and the two pool rows. I chose dimensions, then pruned combinations by hand. I did not enumerate every cell against the existing tests. Incompatible pairs were removed first, so only combinations that could exist were compared.

## Analysis

**Field 1, proving a gate can fail.** Dimension gate: the 17 rows of `GATES`. Dimension mutation operator: delete a file, drop a key, change a vocabulary value, empty a section, corrupt a syntax, make a count disagree. Dimension fixture source: hand written or derived from one golden tree. Dimension assertion: any failure, or the owning gate fails with its own ref prefix.

That is 102 gate by operator cells. Pruning removes impossible pairs: `secrets` has no vocabulary to change, `markers` has no counts. The useful unbuilt combination is derived fixtures with owning-ref assertion across all gates, generated from the registry so a new gate arrives with an empty row that fails a test.

**Field 2, storing verdicts and findings.** Dimension format: YAML, JSON lines, SQLite. Dimension write pattern: rewrite or append. Dimension reader: model, git diff reviewer, query. Dimension location: in the repository or a cache directory.

SQLite with a git diff reviewer is incompatible: a binary file shows no diff. JSON lines, append, diff reviewer, in repository is the journal. YAML with rewrite stays right for findings, which people edit.

Both fields agree that the registry and plain text are the assets to build on.

## Options considered

Options considered beyond the kept cell: property-based random mutation (finds unexpected breaks, gives unstable results), coverage-guided mutation of the engine code itself (tests the tests, needs a dependency), and SQLite for query speed on ledgers that are small. Each was judged on whether it survives review and repeats identically.

## Considerations

The grid's value rests on the mutation operators being the right defect classes, which this analysis asserts without data. F-KIT rows are a better source of operators than invention. Runtime scales with cells, and `recheck` cells execute commands. A generated grid also shows only that a gate fails, not that it fails for the right reason unless the ref is asserted.

## Outcomes

| Candidate | Verdict |
|---|---|
| Gate x defect-class mutation grid generated from the check registry and run against the suite | kept |
| SQLite ledger replacing findings YAML | rejected because additive YAML diffs are reviewed in git and no migration pays for itself |

The mutation grid was kept: it is the combination that is systematic, mechanical and absent. SQLite was rejected when the cross-consistency step showed it cannot coexist with review by diff, which is how this ledger is reviewed.

## Discussion

The lens is cheap for an agent and finds coverage gaps, not new pains. Its pruning step did real work on the storage field.

**Not in the pool:** derive the operator list from the defect register, one operator per class of past escape, so the grid grows when something gets through.

## Diagram

```mermaid
flowchart TD
  D1["dimension: gate, 17 rows"] --> G["mutation grid, owning ref asserted"]
  D2["dimension: mutation operator"] --> G
  D3["dimension: storage format"] --> J["JSON lines appended journal"]
  D4["dimension: reader is git diff"] --> J
  D3 -.->|"SQLite plus diff review"| X["incompatible, rejected"]
```
