# Autopilot: sell the work, not the tool: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Split each step into intelligence (rules applied correctly) and judgment (deciding what good is), ask who does it today, and set a target level of autonomy. Levels used here: manual, assisted, automated with approval, unattended. The question for each step is what evidence would let a person stop checking it.

## Process

I walked the README run commands and adoption rule, `mine_cases.py` (which insists on human confirmation), and the security contract in the lane that keeps DSPy out of target runs. I then marked each step as intelligence or judgment and noted which of them has any code today.

## Analysis

Today one operator does everything by hand: notice a model or rubric change, run the compile, run the held-out test, read JSON, decide, edit docs.

Intelligence steps: noticing that an input changed (hashable), running compile and evaluation, computing the delta and applying the stated rule. These can run unattended overnight, and the expanded run's six hours are exactly the work to move off the operator's day.

Judgment steps: confirming mined labels, and accepting a new prompt that will steer severity calls in other people's repositories. These stay with a human, recorded with the reason.

Target: automated with approval. A nightly job proposes a diff; the operator accepts or declines; the decision is kept. Full autonomy is ruled out by the evidence, since a module's verdict can turn on one case out of twelve.

The autonomy boundary also runs the other way. PFCT itself runs autonomously in target repositories, but DSPy does not go there: compiled output is text the run consumes.

## Options considered

- Recompile nightly, operator accepts a diff (kept).
- Auto merge on a held-out win (rejected).
- Run DSPy inside PFCT target runs (rejected).
- Alert only, no compile. Weaker: the operator still runs it.
- Trigger on input hashes instead of a clock. A refinement of the kept row, since most nights nothing changes.

## Considerations

A nightly run on a laptop class local endpoint competes with other work and may not be on. Accepting diffs unread would be auto merge by habit, so the proposal must show the deciding numbers and case count. Nothing of this exists in the repository today.

## Outcomes

| Candidate | Verdict |
|---|---|
| Nightly recompilation on kit change, delivered as a diff the operator accepts | kept |
| DSPy inside PFCT target runs | rejected because the lane security contract forbids DSPy at runtime and it would add a dependency to every target repository |
| Auto-merge compiled prompts when held-out wins | rejected because eight-case val sets are too small to trust without an operator reading the diff |

The split put repetition with the machine and acceptance with the person. Auto merge lost because the validation sets are too small to trust unread. In target DSPy lost to the lane's security contract and the extra dependency in every repository.

## Discussion

The lens clarified that the human's scarce input is labels, more than run clicking, so the next automation target should be the labelling queue. Not in the pool: recording each accept or decline with the reason in a file, which would be the data that could later justify more autonomy. It is weak where, as here, the job runs rarely enough that automation may not repay its upkeep.

## Diagram

```mermaid
stateDiagram-v2
  [*] --> Manual
  Manual --> Proposed : nightly job on input hash change
  Proposed --> HumanReview : human reads delta and case count
  HumanReview --> Adopted : accept
  HumanReview --> Prose : decline
  Adopted --> Proposed : model or brief changes
```
