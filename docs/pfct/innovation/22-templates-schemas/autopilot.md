# Autopilot: sell the work, not the tool: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

For each step, ask whether it is intelligence (rules applied correctly) or judgement, and who does it now. Intelligence steps become work the product does whole. Judgement stays with a person, and the decision is recorded. Here the work is the upkeep and use of forms and examples.

## Process

I read the lane, `bootstrap.py`, the pre-commit hook under `scaffold/hooks`, `schemas.py`, and plan items P-312, P-314 and P-320. I sorted the steps of the template lifecycle and set a current and target level for each. The levels I assign are my judgment from the code and plan.

## Analysis

The performer today is an agent with a human operator behind it, so autonomy here means how little either must read or remember.

Seeding is already fully automatic: bootstrap copies missing files, installs schemas and a hook, and reports. What it lacks is proof a person can trust unseen. A hash manifest supplies that record.

Learning a shape is assisted at best. An agent reads prose or goes looking in the kit. A command that returns the gate-passing example by name makes it a lookup.

Knowing which function judges which example is manual. An index generated from a header line makes it automatic and testable.

Checking is partly automatic. The hook runs `verify`, `document`, `research` and `lengths` on staged artifacts. It does not run `lanes`, so a malformed lane is still caught only when someone invokes the gate.

Changing templates is judgement: what a good lane asks for is a design decision. Letting an agent rewrite them per run is rejected, since the party being checked would be editing the form it is checked against. A person decides changes to the kit, and git records the decision.

Upgrading a target's templates is also judgement, because an edit may be deliberate. The product should prepare the comparison and leave the change to a human.

So the target is full automation for seeding and lookup, and a prepared decision for any change of content.

## Options considered

I considered auto-merging kit template updates where the target copy is unedited, which the manifest would make safe to detect, and left it out because the pool rejects overwriting and the saving is small. I also considered adding `lanes` to the hook, noted below.

## Considerations

Printed examples contain fictional values, so lookup creates a new way to commit invented content, which the leakage detector must cover. A manifest is only evidence if it was written by the same run that claims it. The hook can be bypassed with `PFCT_SKIP_HOOK=1` by design.

## Outcomes

| Candidate | Verdict |
|---|---|
| Schema scaffold command printing the minimal gate-passing example for any artifact name | kept |
| Each schema header names the gate function that validates it, giving a traceable schema-to-checker index | kept |
| Scaffold hash manifest so bootstrap proves copy-missing left every existing file byte-identical | kept |
| Agent edits the templates per run to fit the repo | rejected because blank state must stay constant; edited templates break the canary and the drift report |

The schema command, the header index and the hash manifest each automate an intelligence step and leave a record. Per-run template editing was rejected because it automates the one step that should not be. It lost because the gate, not the agent, must own the definition of a complete form.

## Discussion

This lens drew the line between shape and content cleanly: automate lookup and proof, keep authorship of the form with people. It has little to say about template quality. Not in the pool: run the `lanes` gate from the pre-commit hook for staged lane files, probably in warning mode while lanes are half written.

## Diagram

```mermaid
stateDiagram-v2
  state "Seed files automatic today" as A
  state "Seed with hash proof target" as B
  state "Look up shape by hand today" as C
  state "Print example by name target" as D
  state "Human decides template changes" as H
  state "Agent edits templates rejected" as R
  A --> B
  C --> D
  B --> H
  D --> H
  H --> R
```
