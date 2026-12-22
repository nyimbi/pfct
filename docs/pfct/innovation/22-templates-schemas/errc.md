# Blue Ocean: eliminate, reduce, raise, create: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

I list the factors on which template systems compete, decide which to eliminate, reduce, raise or create, and compare against what project generators and issue templates usually offer. No benchmark row exists for template systems, as the lane's quality bar says, so the canvas is my judgment.

## Process

I read the lane's quality bar and UI/UX table, `bootstrap.py`, `scaffold/docs/pfct/RUN-LOG.md`, the `WEAK` pattern and `substance()` in `core.py`, the F22-2 record, and plan items P-303, P-305 and P-322. I then sorted each factor into one of the four actions. Current behaviour was read from those files, not run.

## Analysis

The usual factors are ease of scaffolding, customisability, interactivity, guidance text and the fill-in experience.

Eliminate guidance that exists only inside comments. F22-2 was exactly that: the provenance lines a gate required sat in a comment block, so a copied skeleton missed them. The finding is marked fixed, and the visible `## Run` section now carries `model:`, `routing:`, `prompts:` and a tokens line. P-303 records the remaining hole on the reading side.

Reduce stub prose. Any placeholder sentence long enough to clear a section's character floor lets a blank section look written. The topic README template should hold a floor in an instruction line and one fill token, and nothing else that counts.

Raise refusal of blank content. This is where the kit already differs from generators: `substance()` fails short or deferring sections. Raising it means a template whose execution sections cannot pass while unfilled.

Create nothing interactive. A wizard is the obvious new factor for human-facing generators, and it is wrong here: J-1 asks for a verdict with nothing to fill in, and the authors are agents that read files. The more useful new factor is proof that a template is honest when blank, which comes from the inversion lens.

The result is a canvas that is low on interaction and customisation by choice and high on refusal.

## Options considered

I weighed eliminating the guidance comments altogether, dropped because agents need the contract at the point of use. I weighed offering customisable sections per team, dropped because gates match fixed headings. I recorded the wizard and rejected it, and kept the two changes to visible text.

## Considerations

Reducing stub prose depends on the floors in instruction lines staying equal to the floors in the gate, which only a render step guarantees. Moving lines from comment to body makes them part of the artifact, so older run logs that kept them in comments would start failing once P-303 lands.

## Outcomes

| Candidate | Verdict |
|---|---|
| Provenance lines (model, routing, prompts) visible in the RUN-LOG run skeleton, not only in the comment | kept |
| Research topic README template whose execution sections cannot hold placeholder prose | kept |
| Interactive template wizard UI | rejected because J-1 wants nothing to fill in and agents read files, not wizards |

The visible provenance lines come from eliminate, and the research topic template from reduce and raise together. The wizard came from create and was rejected because it serves a person filling a form, and this product's job is to remove the form.

## Discussion

The lens was most useful for saying no: the attractive new factor, interactivity, conflicts with a measured job. It is weak without competitor data, so none of the raise claims can support a leading verdict. Not in the pool: benchmark two project generators on whether an untouched scaffold passes its own checks.

## Diagram

```mermaid
flowchart TB
  G["ERRC grid for templates"] --> E["eliminate: comment only guidance"]
  G --> R["reduce: stub prose above floors"]
  G --> U["raise: refusal of blank sections"]
  G --> C["create: interactive wizard, rejected"]
  E --> K1["visible provenance lines, kept"]
  R --> K2["research topic template, kept"]
  U --> K2
```
