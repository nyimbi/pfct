# Kano: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

As generator: list the must-be expectations of any evaluation pipeline and record those missing, plus delighters from adjacent tools. As classifier: sort by how the operator would react to absence and presence. The classes are my judgment; no users were surveyed.

## Process

I checked the lane's SOTA requirements against `run.json`'s keys, `run_spike.py`, `verify.py`'s RUN-LOG check and the README adoption rule. A requirement counted as met only where I could point to the line or key that meets it. Items with no such line were listed as gaps.

## Analysis

Missing must-be items, found by checking claims against files:

Adoption is enforced. It is not: the rule is prose, and the `verify` gate only looks for the `prompts:` label.

Results state how they were produced. `run.json` holds model, URL, DSPy version and times. It holds no seed, temperature or token cap, although the lane's requirement 18 says seeds and temperatures are recorded. The seed 9 and the temperatures live only in source code, so a changed argument leaves no trace.

Bad configuration is refused before spending. No validation of the URL or ranges exists.

Performance items: how much better compiled prompts are, how fast a run is, how wide the interval is.

Delighters: a reviewer comparison on a real lane, prompts that recompile themselves as a proposal, and a judge that understands the weakest point. None is missed by anyone today.

A cross family judge is classed performance: more reliable grading is better, and its absence is tolerable because the checker metric exists.

Ordering follows: must-be before performance before delighters, and no compiled prompt should be adopted while the first two musts are absent.

## Options considered

- Adoption gate (kept, must-be).
- Judge (kept, performance).
- Config and provenance validation (kept, must-be).
- Treat a results viewer as a must-be. Dropped: JSON is enough for one reader. Each was judged by what the operator would conclude from a run if the item were absent.

## Considerations

Classes drift: a second model will make per family records a must-be. Strict validation may refuse legitimate local endpoints. A gate that only checks a record exists can be satisfied by a fabricated record. The must-be class rests on reading the lane's own requirements, which a user might weigh differently.

## Outcomes

| Candidate | Verdict |
|---|---|
| Adoption gate: pfct_check refuses a compiled prompt in PROMPTS.md unless held-out delta exceeds measured variance | kept |
| Cross-family judge for rubric-graded prompt quality, with position-swap | kept |
| Seed, temperature and endpoint validated by schema before a run is accepted | kept |

The must-be test produced the gate and the validation row from gaps between stated requirements and files. The judge was surfaced as an adjacent delighter and classed as performance. No candidate from this lens was rejected. The assumption rows carry no class, since classes apply to kept rows only.

## Discussion

Kano was effective as an audit of claimed properties: the missing seed and temperature record is the clearest finding. It does not rank within a class. Not in the pool as a separate row: correcting the lane's requirement 18, or making it true by writing seed, temperatures and `max_tokens` into `results`, a few lines in `run_spike.py`.

## Diagram

```mermaid
mindmap
  root((kano))
    must-be
      adoption gate
      validated seed temperature endpoint
    performance
      cross family judge
    delighter
      shadow run
      proposed recompilation
```
