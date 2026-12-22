# Kano model: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Kano sorts features by user reaction: must-be (absence unacceptable, presence unnoticed), performance (more is better) and delighter (unexpected). As a generator, list must-bes of adjacent tools that this one lacks. The classes below are my judgment unless they match the pool column.

## Process

I compared the engine with what I know mature linters and test runners do (remedy hints, rule explanation, versioned output, resumable or incremental runs), checked `cli.py` for `next`, `explain` and resume (none present), and read the pool's Kano column for the eight credited rows.

## Analysis

**Generator.** A linter user expects a way to ask why a rule exists, a suggestion for fixing it, and the tool version in the output. The engine prints a `[ref]` prefix and a message. It has no `explain`, no structured remedy and no version or source identity in the report. Its schema checking covers shapes through `validate`, while rejecting unknown keys everywhere is the next expectation.

**Classification, as the pool records it.** Must-be: resume after a dead session, one schema table with unknown keys rejected. Performance: the noqa burn-down, the run header. Delighter: the one next fix per failure, `explain`.

Two classes look arguable to me. The pool calls a next-command hint a delighter while its own lens note says mature linters do this and absence is a must-be failure; I would class it must-be for an agent that cannot ask anyone. The burn-down is invisible to users, so it sits outside Kano more than in performance: it protects the must-be of correct verdicts.

Delighters decay. `explain` is common enough elsewhere that it will be expected before long.

## Options considered

Also weighed: coloured output (no user for it), tunable floors (a performance feature for someone who wants green, harmful to the verdict) and a runtime budget (indifferent to users until speed degrades, then must-be). Each was placed by asking what an agent would do if it were missing.

## Considerations

No user was asked, so no class is validated by a Kano questionnaire. The persona that matters, an agent, may react to hints more strongly than a human would, or follow a wrong hint more blindly. The adjacent tool comparison rests on my general knowledge, not on pages opened for this file.

## Outcomes

| Candidate | Verdict |
|---|---|
| `all` resumes at the first unmet gate after a dead session instead of restarting | kept |
| Every failure prints a single next command or file edit that would clear it | kept |
| Burn down the six noqa-guarded gate functions into named section helpers, one gate per change | kept |
| An `explain` command, given a check id, prints the spec section, the rule's reason and a passing and failing example | kept |
| Run header records tool version, git sha and a hash of the gate sources | kept |
| One declarative schema table drives every artifact validator, rejecting unknown keys | kept |
| Gate runtime budget enforced as a regression check | assumption: measure run-to-run variance of each gate over 20 runs; a budget is viable only if noise is under 20 percent |
| User-tunable gate floors in a config file | rejected because tunable floors invite weakening, the pattern F-KIT-28 removed |

The kept rows fill gaps against adjacent tools or protect verdict correctness. The budget stays an assumption pending variance data. Tunable floors were rejected: satisfying the request would damage the must-be that a verdict means something.

## Discussion

Kano was the only lens that argued with the pool's own labels. It is weak at invention beyond what neighbours already do.

**Not in the pool:** print the engine version and gate source hash in every report, a must-be in neighbouring tools and cheaper than the RUN-LOG header rule.

## Diagram

```mermaid
flowchart TD
  M["must-be: resume, strict schema table"]
  P["performance: noqa burn-down, run header"]
  D["delighter: next fix hint, explain"]
  A["assumption: runtime budget"]
  X["rejected: tunable floors"]
  D -->|"decays to"| P -->|"decays to"| M
```
