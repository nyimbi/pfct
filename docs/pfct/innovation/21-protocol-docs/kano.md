# Kano as a generator: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the Kano model framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Kano sorts features by reaction: must-bes are unnoticed when present and unacceptable when absent, performance features are better the more there is, delighters are unexpected. As a generator it lists the must-bes and delighters of adjacent products and takes those this kit lacks. Classes are my judgment from the lane's evidence; no survey was run.

## Process

I read the lane's SOTA baseline (which cites skill registry and code review practice), `skills/pfct/SKILL.md`, the bundle test `test_skill_activation_triggers`, the `EXECUTION.md` slop section, and the pool rows naming Kano. I compared what a skill registry and a code review product give with what these documents give.

## Analysis

Must-be, from skill registries: a skill appears when a user asks for it. The bundle test today only asserts that the description contains two recorded phrases. It does not score whether unrelated requests stay out, so activation is still an assertion (F21-2).

Performance, from the same ecosystem and from prompt practice: fewer tokens per unit of guidance (ceiling), and each prohibition justified (the basis tag). More of either is better, and nobody is delighted.

Delighter, from compilers and code review tools: a failure that tells you which section to reread. From review tools, an erosion checklist at the point of work; the pool classes it performance, and I agree, since workers now expect it from the execution brief.

Against this lane, the missing must-be is activation coverage with negatives. The other items are performance or delighter and can follow. Delighters here will decay: a remedy index is today unusual for a prompt kit and normal for a compiler.

## Options considered

Weighed: version badges and changelogs per document (no user wants them, git carries versions); worked examples for every brief (performance, but costly in tokens, not pooled here); the five pooled items. All five survived, spread across the three classes. Kano classes differ, but each item has a named failure behind it.

## Considerations

Lexical overlap between phrasing and description is only a proxy for a live harness's routing. A basis tag proves an id exists, not that it justifies the rule. A token ceiling bounds size, not clarity. Class assignments rest on one reading.

## Outcomes

| Candidate | Verdict |
|---|---|
| Skill activation fixtures: operator phrasings run against the skill description, asserted in the bundle test | kept |
| Every MUST sentence names the finding or policy that justifies it | kept |
| Token ceiling per document and per brief, asserted in the bundle test | kept |
| Gate failure to remedy index: each failure id points at the document section to reread | kept |
| Execution brief carries a slop checklist drawn from measured erosion patterns | kept |

Five kept candidates, none rejected. The classes set order: activation first as a must-be, then ceiling and basis tag, then the remedy index and checklist. None was rejected because each answers an expectation from an adjacent product. The order of building is a separate choice.

## Discussion

Kano gave a priority order that the other lenses did not. It is weak without user reactions, and a real survey could move the ceiling to indifferent for operators who never see tokens. Next, ask operators which of these they would miss.

Not in the pool: a delighter borrowed from linters, a one-line fix suggestion on each gate failure.

## Diagram

```mermaid
quadrantChart
  title Candidates by Kano class, placement is judgment
  x-axis "effort to notice when present" --> "noticed when present"
  y-axis "low harm if absent" --> "high harm if absent"
  quadrant-1 performance
  quadrant-2 must-be
  quadrant-3 indifferent
  quadrant-4 delighter
  "Skill activation fixtures": [0.2, 0.85]
  "Token ceiling": [0.62, 0.62]
  "MUST basis tag": [0.55, 0.7]
  "Failure remedy index": [0.8, 0.3]
  "Slop checklist": [0.68, 0.55]
```
