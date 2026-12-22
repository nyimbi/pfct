# Systematic Inventive Thinking: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

Systematic Inventive Thinking works inside the existing parts with five patterns: subtraction, division, multiplication, task unification and attribute dependency. The parts here are templates, the exemplar, the run log, the config files, seeding and the gates. Each pattern is applied to parts the lane already has.

## Process

I read the lane inventory, `bootstrap.py`, `scaffold/docs/pfct/RUN-LOG.md`, the `coverage:` checks in `lanes.py`, and plan items P-303, P-309, P-310, P-312, P-313, P-324 and P-326. I applied each pattern to each part and kept what changed behaviour. Rejections are recorded beside the keeps so the limits are visible.

## Analysis

Subtraction. Remove the exemplar and let gate errors teach: the errors name missing headings but cannot show a worked candidate pool, so this is rejected. Remove silent acceptance of unknown config keys: `check_quality` reads keys with `get`, so `competitor_cout` leaves the default in force without a word. Removing that silence is kept.

Division. Split the template check out of the gates into a comparison command a maintainer runs when wanted. It reports and never writes.

Multiplication. Copy the exemplar and change the copy: a library lane and a document set lane, because the one exemplar is a service with a deep tier, and a document set has no prod database or HTTP surface to imitate.

Task unification. The run log also becomes the restart record, with last green gate, next action and open lane. The lane template's footer also becomes the list of gates to run. A bolder unification, letting seeding also upgrade old templates, would destroy operator edits and is rejected.

Attribute dependency. Required sections should depend on `coverage:`. Today the value is checked only for presence, so a light lane owes every heading a deep one does. P-309 makes a closed set of headings optional by tier. The same pattern could tie template length to tier.

## Options considered

Besides the two rejections I considered dividing each template into one file per section, dropped because an agent would then read many files to see one lane, and multiplying the gates into a strict and a lenient pass, dropped because a lenient pass invites claiming its result.

## Considerations

Tiering creates an incentive to declare `light` to avoid work, so the optional set must stay small and explicit. The run log pointer is only useful if someone updates it mid-run, and a stale pointer is worse than none. Two more exemplars triple the text that must change whenever the lane shape does.

## Outcomes

| Candidate | Verdict |
|---|---|
| Exemplar variants across target type and coverage tier (service, library, document set; light, standard, deep) | kept |
| Lane template sections vary with the declared coverage tier, so light lanes skip deep-only sections | kept |
| Template upgrade report: show where a target's seeded templates diverge from the kit's, never overwrite | kept |
| RUN-LOG skeleton gains a resume pointer block: last green gate, next action, open lane | kept |
| Config files (quality.yaml, sensitivity.yaml) reject unknown keys with a did-you-mean hint | kept |
| Lane template ships a self-check footer listing the gate commands that must pass before signoff | kept |
| Delete the lane exemplar and rely on the checker's errors | rejected because the exemplar is the gate-tested teaching artifact and errors alone lose the worked pool |
| Overwriting upgrade of seeded templates in targets | rejected because it violates copy-missing and destroys operator and prior-run files |

Six kept candidates come from five patterns: variants by multiplication, tiered sections by dependency, the upgrade report by division, the resume block and self-check footer by unification, unknown-key refusal by subtraction. The two rejections show where subtraction and unification go too far.

## Discussion

The lens produced the widest spread in this lane, and its failures are informative: both rejected ideas remove something that protects the user. It does not ask whether a change is needed. Not in the pool: tie the required diagram count to tier, so a light lane with no control flow does not draw one for the gate.

## Diagram

```mermaid
flowchart LR
  P["templates, exemplar, run log, config, seeding"] --> S["subtraction: drop silent unknown keys, kept"]
  P --> S2["subtraction: drop exemplar, rejected"]
  P --> D["division: separate upgrade report"]
  P --> M["multiplication: library and docset exemplars"]
  P --> T["task unification: resume block, self check footer"]
  P --> T2["task unification: overwriting upgrade, rejected"]
  P --> A["attribute dependency: sections follow coverage"]
```
