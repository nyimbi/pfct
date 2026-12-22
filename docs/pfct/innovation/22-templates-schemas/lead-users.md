# Lead users and workarounds: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

Lead users build their own fixes before a product offers one. The method records the workaround, where it was seen and how widely, and asks what the product would do instead. This kit has one visible user population, its own runs and maintainers.

## Process

I read the lane's pool evidence, `RUN-LOG.md`, the F22-2 history, the pre-commit hook, and plan items P-303, P-313 and P-321. I did not search forums or forks, and I have no interview or usage data, so each workaround below is inferred from how the files work.

## Analysis

Five workarounds are plausible from the artifacts.

An agent copies the visible run skeleton and ignores the comment. F22-2 records the risk: required lines could be missed. The product response is to put them in the skeleton, which the finding history says was done.

A maintainer who wants to know whether a target's templates are stale diffs them by hand against the kit, since nothing else compares them. The product would do the diff and classify each file.

An operator resuming a dead run reconstructs state from markers and notes. P-4 records that session death is expected, at a reported rather than measured strength. A pointer block in the run log writes down what they reconstruct.

An author short of an example copies rows from the exemplar. The product cannot stop copying, but it can notice exemplar text in a real lane.

Someone worried that an example might hold a credential greps it. The secrets gate already scans the tree, so a second scan adds nothing.

None of these carries a count of users. The lens asks for one, and the honest answer is that the number observed is unknown. The pool row that cites rows "seen in runs" for copied exemplar text is a claim I could not confirm from any file I opened.

## Options considered

I considered searching public agent templating projects for scripts people keep beside them, which would be real lead user evidence and was not done. I considered treating the `PFCT_SKIP_HOOK` bypass as a workaround, but it is a designed escape, not something users built.

## Considerations

All five are inferences from design, which is weaker than observation and risks describing the author's own habits. The kit's users are mostly agents, whose shortcuts recur predictably but leave traces only if a run records them. A recorded run could confirm or refute each one.

## Outcomes

| Candidate | Verdict |
|---|---|
| Provenance lines (model, routing, prompts) visible in the RUN-LOG run skeleton, not only in the comment | kept |
| Template upgrade report: show where a target's seeded templates diverge from the kit's, never overwrite | kept |
| RUN-LOG skeleton gains a resume pointer block: last green gate, next action, open lane | kept |
| Exemplar leakage detector: refuse exemplar ids and fictional names inside a real run's docs | kept |
| Secret-pattern scan over all schema examples | rejected because the secrets gate already scans the tree (F-KIT-16, F-KIT-20) and adds no coverage |

Four candidates turn an inferred workaround into a product behaviour. The secret scan was rejected because the workaround it mimics is already served by a gate, per F-KIT-16 and F-KIT-20 as the pool records. Each kept item is cheap enough to build on inferred evidence.

## Discussion

The lens is thin here for lack of users to watch, and its evidence should be treated as weaker than the pool's wording suggests. To run next: record in the run log each time an agent reads the exemplar or edits a seeded template. Not in the pool: ask early target teams which seeded files they changed, the cheapest real lead user signal available.

## Diagram

```mermaid
flowchart LR
  W1["workaround: copy visible skeleton only"] --> C1["provenance lines in skeleton"]
  W2["workaround: hand diff templates"] --> C2["upgrade report"]
  W3["workaround: rebuild state from notes"] --> C3["resume pointer block"]
  W4["workaround: copy exemplar rows"] --> C4["leakage detector"]
  W5["workaround: grep examples for secrets"] --> C5["second scan, rejected"]
```
