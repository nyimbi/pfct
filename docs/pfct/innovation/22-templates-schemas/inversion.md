# Inversion and pre-mortem: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

Ask what would guarantee the worst failure, then invert each cause into a capability. For this lane the worst failure is P-1: a run reports success on weak evidence because a form, an example or a gate let emptiness or borrowed text through.

## Process

I read the F22 and F-KIT records on placeholders and research floors in `findings.yaml`, `substance()` and `WEAK` in `core.py`, `SchemaSmokeTest`, `TemplateInvariantTest`, the rest of the pool loop in `lanes.py`, and plan items P-305, P-307, P-308, P-321, P-322 and P-324. Nothing was executed; each failure is argued from the code as read.

## Analysis

To guarantee false success I would do the following.

Let a blank template pass. `TemplateInvariantTest` checks that two templates have the right structure. Nothing asserts the other half, that they fail while blank. The canary inverts this by requiring the expected failure.

Let a placeholder hide outside the sections that are checked. A table cell in the unit registry is outside them. One token refused everywhere closes it.

Keep a gate rule that can never fire. Passing the exemplar says nothing about that. Deleting each required part and demanding a named failure does.

Copy the exemplar. It passes the gate by construction, so its billing findings pasted into a real lane would also satisfy it. A detector that matches long exemplar fragments inverts this.

Pre-write prose above the floor in a research topic template. Then the floor measures the kit, not the run.

Misspell a config key, so a stricter threshold silently does not apply.

Let example prose decay until the examples teach the habits the docs gate refuses.

Each cause is a form of the same mistake: treating the presence of text as evidence of work. The counters do not judge quality. They make specific kinds of emptiness impossible to mistake for work.

The inverse failure, a gate that refuses a legitimate value, is the last row and remains an assumption to probe.

## Options considered

I considered scoring template fill quality with a model, dropped here because it judges rather than proves and belongs in review. I considered forbidding all angle brackets, dropped because real content holds type signatures and markup. The retained counters are all deterministic.

## Considerations

Every counter can be gamed by paraphrase. The leakage detector's 30 character minimum misses short copies. New refusals can break runs that pass today, and the config key sets must include every legitimate key or the fix becomes a new failure.

## Outcomes

| Candidate | Verdict |
|---|---|
| Blank-state canary: run every scaffold template through its gate and require the expected failure, never a pass | kept |
| One grep-able placeholder sentinel for every fill-in field, refused by every gate | kept |
| Exemplar mutation test: delete each required section or column in turn and assert the gate fails for that reason | kept |
| Exemplar leakage detector: refuse exemplar ids and fictional names inside a real run's docs | kept |
| Research topic README template whose execution sections cannot hold placeholder prose | kept |
| Config files (quality.yaml, sensitivity.yaml) reject unknown keys with a did-you-mean hint | kept |
| Template and schema prose pass kept to the docs-qa gate in the schema-smoke test | kept |
| Config unknown-key refusal costs no legitimate override | assumption: test by feeding every key in the three config examples through the loader and probing for false refusals |

Seven kept candidates and one assumption follow from seven ways to fake success and one way to overcorrect. The canary and mutation test check the gates themselves, the others check the artifacts. The config key assumption is the one place where a fix could itself cause harm.

## Discussion

This lens produced the lane's strongest set, because templates exist to be refused when empty. It is blind to cost and convenience. Not in the pool: a canary for the minimal dishonest fill, one that replaces each token with filler long enough to pass, to show how far the floors can be trusted.

## Diagram

```mermaid
flowchart LR
  F1["failure: blank passes"] --> C1["cause: fail side untested"] --> K1["blank state canary"]
  F2["failure: placeholder survives"] --> C2["cause: partial patterns"] --> K2["one sentinel"]
  F3["failure: rule never fires"] --> C3["cause: pass side only"] --> K3["exemplar mutation"]
  F4["failure: borrowed evidence"] --> C4["cause: exemplar passes"] --> K4["leakage detector"]
  F5["failure: stub clears floor"] --> C5["cause: template prose"] --> K5["topic template"]
  F6["failure: typo ignored"] --> C6["cause: tolerant reads"] --> K6["unknown key refusal"]
```
