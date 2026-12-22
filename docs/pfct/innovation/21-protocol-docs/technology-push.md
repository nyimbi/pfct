# Technology push: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the technology push framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Technology push crosses what has recently become possible with each step of the job and keeps a crossing only if it removes a real pain. Capabilities considered: agents that run fixtures, static consistency checking over prose, per-model compilation, structured output formats, voice input and signing. Each was tried against J-1, J-2 and the pains in `00-users.yaml`.

## Process

I read F-KIT-25, F-KIT-15 and F-KIT-23 in the pool evidence and `docs/findings.md`, `prompt.md`'s rule on compiled modules, `EXECUTION.md` (AI slop), and step 5 of the execute brief in `PROMPTS.md`. For each capability I asked which job step changes and what evidence says the step hurts.

## Analysis

Consistency checking. The kit's own register shows contradictions between prose and gates: eight in F-KIT-25. A linter over a closed set of numeric patterns turns that class from a review finding into a failing test. The unlocked job is J-1: a bundle the operator can trust.

Per-model compilation. The capability exists in DSPy-style optimisers; the spike found no adoption for either module on the local model in the recorded runs. It is worth keeping as a routed option with prose as fallback, and the claim that it helps weaker models is stored as an assumption.

Structured erosion checks. Research on long-horizon code drift (src-slopcodebench) names classes of erosion. `EXECUTION.md` defines them and the execute brief tells the worker to audit the diff against that section. The candidate inlines a short checklist so the worker does not rely on opening it.

Schema briefs (XML or JSON): possible, but no measured gate gain, and prose is the source. Voice invocation: J-1 is already one typed sentence. Signed ledgers: git covers it. Each of these three passes the capability test and fails the pain test.

## Options considered

Three crossings survived and three were rejected (schema briefs, voice, signed ledger). I also weighed multimodal review of rendered Markdown, which has no pain behind it, and agent-written briefs, which the lane says already happens and only lacks cost data. The kept items each attach to a logged defect or a cited source.

## Considerations

A closed pattern list misses contradictions phrased another way, so a quiet pass may be wrong. A checklist ticked without thought adds tokens and no quality. Compiled text can overfit its fixtures and go stale when prose changes. The erosion classes may also shift as models change, which would age the list.

## Outcomes

| Candidate | Verdict |
|---|---|
| Contradiction linter: flags two documents that state different rules for one gate or path | kept |
| Compiled per-model prompt variants selected by routing, prose stays the portable source | kept |
| Execution brief carries a slop checklist drawn from measured erosion patterns | kept |
| Rewrite all briefs as XML or JSON schemas | rejected because prose is the portable source and no measured gate delta favours structure |
| Voice invocation of a PFCT run | rejected because operators already invoke in one typed sentence |
| Signed document ledger for provenance | rejected because git history is the versioning record and a ledger adds cost without advantage |
| Compiled variants raise gate pass rate on weaker models | assumption: experiment on the lane 24 fixtures, measure pass rate against the prose baseline |

The kept three attach a capability to a defect the register has seen or a failure class the literature names. The three rejections are all technology looking for a problem, which the pain check in the pool filters out.

## Discussion

The lens is good at naming what became cheap, and weakest at telling whether it helps. It needs the evidence check to be more than a formality. Run next: the compiled variant experiment on the lane 24 fixtures, since that decides the assumption.

Not in the pool: use an agent to propose contradiction patterns from new findings, with a person adding them to the closed list.

## Diagram

```mermaid
flowchart LR
  c1["capability: prose consistency check"] --> j1["trustworthy bundle"] --> k1["Contradiction linter"]
  c2["capability: prompt compilation"] --> j2["cheaper lanes"] --> k2["Compiled variants by routing"]
  c3["capability: erosion measurement"] --> j3["less slop"] --> k3["Slop checklist in execute brief"]
  c4["capability: schemas, voice, signing"] --> x["no pain, rejected"]
```
