# Systematic Inventive Thinking: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Work only with parts the archive already has: apply subtraction, division, multiplication, task unification and attribute dependency to the registry, raw files, extracts, claims ledger and gate. The rule is that no new component may be introduced to make a pattern work.

## Process

I listed those five parts from the lane's unit registry and architecture diagrams, applied each pattern to each part, and kept the combinations that named a real defect or measurement. I read the gate functions that would take the second jobs.

## Analysis

Subtraction: remove the hand-written extract and generate it from spans; remove duplicate raw files and let equal hashes share one; remove uncited sources from view by reporting them. Automatically deleting them was the same subtraction taken too far. Division: split reporting from judging. A commit that adds forty sources currently passes or fails the gate and says nothing about what arrived, so a separate diff report lists sources, kind, ceiling and bytes without blocking. Multiplication: copy the judge and change it, which shows up under technology push as a second verifier. Task unification: give the claims ledger a second job of invalidating plans, since plan items cite `src-` ids and the plans gate already checks those ids exist. Attribute dependency: make a claim's status depend on its sources' age and hash, two attributes that are independent today. Of the 349 findings, 319 read `supported` with no link to whether their evidence is still good.

## Options considered

Weighed: subtracting the raw bytes entirely and keeping only hashes (the hash then verifies nothing); subtracting the markdown conversion (quote checks need it); dividing the archive per topic (breaks reuse by id across topics, so no). Each removes something a gate check depends on.

## Considerations

The raw-bytes-immutable rule limits subtraction: dedupe must preserve one canonical blob and record aliases. F-KIT-18, a finding about silent disappearance of work items, is cited by the pool as the reason deletion is wrong; it concerns findings and dispositions, so the analogy to sources is by extension.

## Outcomes

| Candidate | Verdict |
|---|---|
| Content-addressed dedupe: sources with equal sha256 share one raw blob | kept |
| Claims auto-downgrade to unresolved when a supporting source goes stale or fails its sha | kept |
| Unused-source report: registered sources no note or claim cites | kept |
| Archive diff report on every commit: sources added, kind, ceiling, bytes | kept |
| Stale-source flags propagate to the plan items whose claims depend on them | kept |
| Located extracts generated from the quoted spans, ending hand-maintained extracts | kept |
| Auto-delete sources uncited for 90 days | rejected because the raw-bytes-immutable rule forbids it and F-KIT-18 shows silent removal loses evidence |

Six kept rows each come from one pattern on one part, and five of them are also found by another lens. The auto-delete rule lost because it breaks immutability and a citation scan can be wrong, turning a false unused entry into lost evidence.

## Discussion

SIT was good at second jobs for existing files and poor at anything needing new data, such as the cost ledger. It also shows one rejection is dangerous and tempting, which is worth keeping in the pool as a record. Not in the pool: multiplication on the registry itself, a shadow copy carrying computed staleness for one run so the effect of new half-lives can be seen before they are adopted.

## Diagram

```mermaid
flowchart TD
  S["subtraction"] --> S1["generated extracts, shared raw blob, unused report"]
  S --> S2["auto delete uncited, rejected"]
  D["division"] --> D1["diff report apart from pass or fail"]
  M["multiplication"] --> M1["second verifier, see technology push"]
  T["task unification"] --> T1["claims ledger also flags plan items"]
  A["attribute dependency"] --> A1["claim status depends on source age and sha"]
```
