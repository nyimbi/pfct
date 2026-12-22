# TRIZ Ideal Final Result: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

The Ideal Final Result states the job as done with no added system or effort, then asks which resources already present get closest. For this lane the job is J-2: an agent produces a gated lane without asking for input, and a blank or broken shape never passes.

## Process

I read the lane's Innovation analysis, the SOTA baseline, the `SchemaSmokeTest` class in `tests/test_pfct_check.py`, `SPECS` in `pfct_gates/schemas.py`, the `WEAK` pattern, and plan items P-302 and P-305. I wrote the ideal first and then walked back to the nearest step the code allows.

## Analysis

The ideal has two parts. A template cannot be submitted unfilled, and an example cannot drift from the gate that reads it. Neither needs a new reviewer or service, because the gates and the examples already sit in one repository.

Today both fall short. Fill-in fields are angle-bracket text such as `<What it is>`. P-305 records that four places each recognise a different slice of that convention, so a field outside them survives. Examples are loaded by `SchemaSmokeTest`, which checks only that YAML parses and that Markdown has two second-level headings. Only the lane exemplar is run through its real gates.

The intermediate step for templates is one token, `{{fill: ...}}`, that a single scan refuses. The token does the detecting: no gate has to understand what a field should contain to know it was never filled. For examples the intermediate step is to hand each file to the function that already validates its real counterpart. The check then costs nothing to maintain beyond a binding table, and a stricter gate automatically tests the example harder.

The ideal itself goes further: the example is produced by the gate, so no second text exists to drift. That is only reachable for headers and column names, not for worked prose such as the exemplar's findings, which someone has to write.

## Options considered

I weighed generating every example from a schema, which is closest to the ideal for YAML and produces examples with no teaching content. I weighed refusing commits that touch a blank template, which the pre-commit hook could do but which runs only for `docs/pfct` and `docs/research` and not the lanes gate. I kept the two candidates that reuse existing checkers.

## Considerations

Running an example through a gate proves it passes that gate, not that the gate is strict. A lenient gate and a matching example agree happily, which is why the inversion lens's mutation test is the needed complement. The sentinel also depends on authors keeping the token when they edit a template, and targets seeded earlier keep the old angle-bracket form.

## Outcomes

| Candidate | Verdict |
|---|---|
| Each schemas/*.example.yaml fed to the gate that owns it, so an example is proven to pass its own checker | kept |
| One grep-able placeholder sentinel for every fill-in field, refused by every gate | kept |

Both candidates come from removing a step between the artifact and its judge. Gate binding lets the existing checker test its own teaching file, and the sentinel lets the blank state announce itself. Neither adds a model call or a runtime dependency.

## Discussion

This lens showed that the two ideals share a shape: make the artifact carry the evidence of its own state. It was weak on coverage tiers and variants, where there is no single ideal. Not in the pool: derive the fill-in list from the gate's failures on a blank file and print it as the authoring checklist, so the checklist cannot disagree with the gate.

## Diagram

```mermaid
flowchart LR
  T1["today: angle brackets, four partial checks"] --> I1["intermediate: one fill token, one scan"] --> D1["ideal: template cannot be submitted unfilled"]
  T2["today: examples only parsed"] --> I2["intermediate: each example fed to its gate"] --> D2["ideal: example cannot drift from checker"]
```
