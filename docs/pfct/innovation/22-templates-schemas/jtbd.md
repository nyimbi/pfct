# Outcome-driven jobs to be done: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

The lens scores each step of a job by how important the outcome is and how well it is served today, and targets the important, badly served steps. The job is J-2 from `00-users.yaml`, with J-1 and J-3 touched. The scores below are my judgment, not survey data.

## Process

I read `00-users.yaml`, the lane's UI/UX and Innovation sections, `bootstrap.py`, the pool parser in `lanes.py`, the scaffold lane template's pool table, and plan items P-306, P-309, P-314, P-316, P-317 and P-325. I then walked the steps an implementing agent takes from seeding to signoff and scored satisfaction from 1 to 5.

## Analysis

Seeding is well served: it takes no interaction and `copy_missing` leaves existing files alone. I score it 5.

Learning the shape of an artifact is poorly served. Bootstrap copies only the `*.schema.json` files into the target, so the worked examples stay in the kit and an agent must know where the kit is and how files are named. I score it 2. A command that prints the example by name serves it.

Writing the pool is worse. The template's pool table has the right header and one placeholder row, while the gate wants at least 40 candidates and every lens heard from. The distance between that row and a passing table is the job's hardest step. I score it 2, and a skeleton row per lens shortens it.

Writing a lane of the right depth is middling: `coverage:` is checked for presence only, so light lanes carry deep sections. I score it 3.

Recording findings and plan items is middling too. The findings example does not show every status, and the plan item exemplar predates some of the rules the plans gate now applies, per P-317.

Fixing a failed gate is the last step. Messages name what is missing without showing the correct line. I score it 2.

First-pass gate success is the outcome the whole job is measured by, and nobody has measured it, so it stays an assumption.

## Options considered

I weighed a single large worked example covering every artifact, dropped because it costs context on every read. I weighed filling templates automatically from the inventory, which serves speed and risks asserting results a run did not earn, against the blank state rule. Six kept rows and one assumption remain.

## Considerations

Satisfaction scores are unvalidated and come from reading the code. The job performer is an agent, so ergonomics here means context cost and failure clarity, not clicks. The skeleton must not let half-filled rows count towards the floor of 40, which P-306 has to prevent through the fill token.

## Outcomes

| Candidate | Verdict |
|---|---|
| Innovation pool table skeleton (exact header, one row per lens) in `scaffold/docs/pfct/_templates/lane.md` so the pool is born in gate shape | kept |
| Lane template sections vary with the declared coverage tier, so light lanes skip deep-only sections | kept |
| Schema scaffold command printing the minimal gate-passing example for any artifact name | kept |
| Findings example set with one row per status and disposition so agents copy the right shape | kept |
| Plan-item exemplar with exact algorithm, acceptance command and context citation filled to the PLAN gate floor | kept |
| Gate error messages quote the offending template line and the example line to copy | kept |
| Measured first-pass gate pass rate for a lane filled from the skeleton alone | assumption: measure over five runs how many gate attempts a lane needs; target one attempt |

The low scores map directly to candidates: the schema command, the pool skeleton, better error hints, the findings example set, the plan item exemplar and tiered sections. First-pass pass rate is kept as an assumption because it is a measure to take, not a thing to build.

## Discussion

Walking the job exposed that the shape examples are absent from the target, which no other lens stated as a job step. The lens is weak on threats to trust, such as copied exemplar text, since no user wants that step. Not in the pool: have bootstrap seed the lane exemplar into the target as read-only reference, weighed against the leakage risk it raises.

## Diagram

```mermaid
journey
  title J-2 job steps with satisfaction scored by judgment
  section Start the job
    Seed templates: 5: Agent
    Learn artifact shape: 2: Agent
  section Write
    Fill the candidate pool: 2: Agent
    Size the lane to coverage: 3: Agent
    Record findings and items: 3: Agent
  section Close
    Fix a failed gate: 2: Agent
```
