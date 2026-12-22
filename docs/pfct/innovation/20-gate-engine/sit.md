# Systematic Inventive Thinking: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

SIT works only with parts already present and applies five templates: subtraction, division, multiplication, task unification and attribute dependency. The parts here are the shell, the CLI flags, the warn tier, the test fixtures and the artifact validators. The rule of the method is that no new component may be introduced to solve the problem.

## Process

I read `verify.py` (execution path), `core.py` (`Report`), `cli.py` (flags and the validate command), the names of the recheck safety tests, and the five rows credited to this lens. I applied each template once, to the part where it bites hardest.

## Analysis

**Subtraction.** Remove the shell. The current `_run_verify_cmd` has done it: parsed segments go to `subprocess.run` as argv lists, pipes are joined by passing stdout on, and `&&` and `!` are evaluated in Python. Remove the warn tier: only where it carries no signal, which needs a per-call decision. Remove `--strict`: the flag is the only thing that makes an advisory fail, so subtracting it subtracts the distinction.

**Attribute dependency.** Make shell semantics depend on an explicit flag that is written into the run header, so power and visibility rise together. No such flag exists in `cli.py`, so today the answer is simply no shell.

**Multiplication.** Copy one passing fixture tree per mutation operator and per gate. `GATES` supplies one axis; the existing suite supplies hand-written fixtures for some cells.

**Task unification.** One validator for every artifact. `cli.py` already routes `validate` through `spec_for_path` and `validate_shape` over `SPECS`; the remaining jobs are covering all artifacts from the gates themselves and rejecting unknown keys.

**Division.** Split the verdict from its printing: `main` currently recovers JSON by parsing printed text, which unification of the two outputs from one object would end.

## Options considered

Weighed and dropped: subtracting `--strict` (loses requirement 12 and the final audit depends on it), subtracting the `--json` wrapper in favour of JSON only (breaks the terminal use the lane rates as passing), and dividing recheck into a separate tool (adds an install surface).

## Considerations

Rejecting unknown keys may break artifacts in target repositories that annotate freely. A mutation grid grows as gates times operators and each cell runs a gate on a tree. I did not read `schemas.py` itself, so how much of the unified table already exists is established only from its imports.

## Outcomes

| Candidate | Verdict |
|---|---|
| Recheck runs argv lists with shell=False for allowlisted shapes; shell strings only behind an explicit flag recorded in the run header | kept |
| Gate x defect-class mutation grid generated from the check registry and run against the suite | kept |
| One declarative schema table drives every artifact validator, rejecting unknown keys | kept |
| Audit every warn call: promote it to failure or delete it, recorded per call | kept |
| Delete the --strict mode | rejected because the advisory versus failure split is requirement 12 and the final audit depends on it |

The kept rows each reuse a part: the argv path, the registry as a grid axis, the validator table, the warn calls. Deleting `--strict` lost because it removes a deliberate two-tier contract, where the other subtractions remove only hazard or noise.

## Discussion

SIT produced more buildable rows than most lenses because it starts from code. Its blind spot is anything requiring a new part, such as provenance.

**Not in the pool:** subtract the text scrape by having `Report` serialise itself, which also fixes the truncated 4000 character log.

## Diagram

```mermaid
flowchart TD
  P["engine parts"] --> S["subtraction: no shell, audit warn calls, strict kept"]
  P --> A["attribute dependency: shell only behind a recorded flag"]
  P --> M["multiplication: fixture copied per mutation"]
  P --> U["task unification: one schema table validates all"]
  P --> D["division: verdict object apart from printing"]
```
