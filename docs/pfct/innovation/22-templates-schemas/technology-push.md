# Technology push: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

Cross current capabilities, such as model drafting, agents that edit files, prompt caching and cryptographic ledgers, with each step of J-2, and keep a crossing only where it removes a real pain that older technique could not. The capabilities are those available to an agent running the kit.

## Process

I read the lane's AI-native table, the source id for Anthropic context guidance in `docs/research/sources.yaml`, the lane template's opening, `schemas.py`, and plan items P-319 and P-302. I crossed each capability with seeding, filling, checking and upgrading. I did not fetch the Anthropic source again for this pass.

## Analysis

Prompt caching rewards an unchanged prefix. The lane template currently mixes run-specific slots with invariant instructions from its second line on, so ordering the invariant text first is a cheap edit that the capability makes worthwhile. Whether any cache hit occurs depends on how a harness assembles the prompt, which this kit does not control and has not measured.

Model drafting could tailor a template to a target from its intake: drop the database sections for a library, name the real surfaces. That removes real authoring friction. It also moves judgement about which sections are required from a fixed gate to a generated file, so it stays an assumption with a stated test on three repositories.

Agents that edit files could rewrite templates each run. Rejected: the blank state has to be constant, or neither the canary nor the upgrade report has anything to compare against.

Machine-readable contracts could accompany every example. The kit already generates JSON Schema for nine shapes; a parallel schema for every example would be a second source to keep true.

Ledgers could sign template hashes. Git already provides the history.

The lane's own AI-native table reaches the same place: templates carry no embedded intelligence and cost no model tokens to produce. New capability mostly belongs in the lanes that compile prompts, not here.

## Options considered

I also considered a model that reviews each filled template for substance, which belongs to the review stage and not to this lane, and embedding search over past lanes to suggest content, dropped because it would seed one run with another's claims.

## Considerations

The one kept candidate is rated a delighter on the strength of a cache saving that is unmeasured. Tailoring would need a way to prove it never removes a required section. Every model-in-the-loop idea conflicts with the property that two runs start from identical files.

## Outcomes

| Candidate | Verdict |
|---|---|
| Stable-prefix ordering: invariant instructions first, run-specific fields last, so prompt caches hit | kept |
| Model-drafted target-specific template tailoring from the intake | assumption: probe on three target repos and measure first-pass lane gate failures against the stock template; keep only if failures fall by half |
| JSON Schema files generated alongside every example | rejected because a second parallel schema source drifts; generated headers from gate constants cover it |
| Agent edits the templates per run to fit the repo | rejected because blank state must stay constant; edited templates break the canary and the drift report |
| Signed ledger of template hashes on a blockchain | rejected because a committed hash manifest in git gives the same proof for free |

Only prefix ordering is kept: it uses a model-serving capability without putting a model inside the template. Tailoring waits for evidence, and three crossings were rejected for adding a second source, unstable blank state or redundant proof. Blank state stability is the test each rejected crossing failed or ignored.

## Discussion

A push lens in a deterministic layer mostly produces rejections, and that is the finding. It did surface the only idea that lowers running cost. Not in the pool: order the guidance in stage prompts the same way, which may matter more than the lane template and belongs to lanes 20 and 24.

## Diagram

```mermaid
flowchart LR
  C1["capability: prompt caching"] --> J1["stable prefix ordering, kept"]
  C2["capability: model drafting"] --> J2["tailor template from intake, assumption"]
  C3["capability: file editing agents"] --> J3["rewrite templates per run, rejected"]
  C4["capability: machine schemas"] --> J4["schema beside every example, rejected"]
  C5["capability: signed ledgers"] --> J5["hash ledger, rejected"]
```
