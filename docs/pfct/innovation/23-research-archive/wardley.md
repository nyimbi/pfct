# Wardley mapping: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Start at the user need (a verdict resting on evidence that can be re-derived), chain the components that serve it and place each on the evolution axis from genesis to commodity. Build on commodities and spend design effort where components are still young. Positions are my judgment.

## Process

I took components from the lane's architecture diagrams and the pool: hash storage, citation scanning, index generation, freshness policy, entailment checking and cross-repo sharing. I placed each by how settled the technique is, not by how finished the kit's version is.

## Analysis

The need is a trustworthy verdict (J-1), served through claims, then located passages, then stored pages, then raw bytes. Hashing raw bytes is a commodity, and so is scanning text for identifiers. That makes both generated indexes cheap: a reverse index from source to citing files, and a topic table with claim count and oldest source. Neither needs invention; the kit's work is deciding what counts as a citation. Content-addressed shared storage is also a commodity as a technique, so a cross-repo store is not a technical risk; its risk is that no second repository has tried to reuse an id. Freshness policy by kind sits in custom-built territory: the thresholds are the kit's own guesses, recorded in RESEARCH.md. Claim-to-passage entailment with a recorded judge is nearer genesis, and it is where the archive could differ from a folder of saved pages. So the strategy is to take the commodity pieces quickly and spend judgement on the two young ones.

## Options considered

Weighed: a hosted vector store (product stage, adds a service dependency and is rejected under technology push); blockchain timestamps (commodity elsewhere, solves no observed problem here); writing a custom content-addressed store when git and a sha field already cover it.

## Considerations

Evolution stages are estimates and no market data was gathered. The map puts the need at the top but has one user group evidenced only by the kit's own documents. A commodity technique can still be a custom integration when the citation conventions are local.

## Outcomes

| Candidate | Verdict |
|---|---|
| Generated reverse index: source id to every note, lane and claim that cites it | kept |
| Generated research index: per topic claim count, oldest source and status in one table | kept |
| Cross-repo shared archive: sha-addressed store that other repos link into | assumption: probe with two repos and measure how many ids the second run reuses |

The two indexes follow directly from the commodity placement. The shared archive is commodity in technique yet an assumption in demand, so it waits for a two-repository probe. The young components, entailment and freshness policy, carry rows from other lenses, so this lens adds no duplicate of them.

## Discussion

This lens is the only one that says where not to invest, which the others, being generators, do not. It is weak on time: it does not say when the kit's freshness guesses become settled. Not in the pool: treating the stored page converter as a commodity to pin to one tool, which would make the converter-provenance row nearly free and remove the variation it exists to record.

## Diagram

```mermaid
quadrantChart
  title Archive value chain
  x-axis "genesis --> commodity"
  y-axis "hidden --> visible to user"
  quadrant-1 use as is
  quadrant-2 invest here
  quadrant-3 watch
  quadrant-4 plumbing
  "Trusted verdict": [0.55, 0.95]
  "Claim entailment": [0.2, 0.7]
  "Freshness policy": [0.35, 0.6]
  "Topic index": [0.75, 0.65]
  "Reverse index": [0.8, 0.45]
  "Shared sha store": [0.72, 0.3]
  "Sha256 of raw bytes": [0.95, 0.12]
```
