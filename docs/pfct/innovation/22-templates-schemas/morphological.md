# Morphological analysis: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

Break the solution into parameters, list values for each, strike incompatible pairs, and look for useful unused combinations. For a template set the parameters are target type, coverage tier, delivery of the shape and how it is checked. The method follows Zwicky's field of combinations, pruned by hand.

## Process

I read the lane, the exemplar's place in `TemplateInvariantTest`, the `coverage:` check in `lanes.py`, and plan items P-309, P-310 and P-323. I set the parameters, pruned pairs by hand and compared what remained with what exists. I did not enumerate all combinations of the four dimensions.

## Analysis

Dimensions and values:

Target type: service, library, document set.
Coverage tier: light, standard, deep.
Shape delivery: seeded blank template, worked exemplar, printed on demand.
Check: structure only, substance floor, diagram freshness.

The first two dimensions alone give nine cells. Today one is filled with a worked example: the service at deep tier. The gate does not vary by either, so every other cell borrows that one.

Pruning: a document set with prod database evidence cannot coexist; a light lane with full theory and deep passes is a contradiction of terms; diagram freshness without diagrams is empty. Document set at deep tier is possible but unlikely.

Filling all remaining cells with exemplars would multiply upkeep. The planned choice covers three cells on a diagonal: service deep (existing), library standard and document set light. Each value of each of those two dimensions appears once, which is the cheapest design that shows every value.

The diagonal has a cost: an author of a deep library lane has no direct example and must combine two.

The diagram dimension crossed with tier exposes the second row. A light lane may legitimately lack rendered diagrams, yet the lane gate as read today requires two mermaid blocks and their SVG files of every domain lane. Any new freshness rule must be checked against light lanes before it is made to fail.

## Options considered

Other combinations considered: a printed skeleton per type and tier, cheap if rendered from shared constants and worth revisiting after P-304; and one exemplar with marked optional parts, which saves upkeep and makes the leakage and mutation tests harder to reason about.

## Considerations

The values are my choice, and a different split, for instance by data sensitivity, would give other cells. Only three parameters have any code behind them. The diagonal is a sample, not the full search the method asks for, because most cells differ only in which sections are omitted.

## Outcomes

| Candidate | Verdict |
|---|---|
| Exemplar variants across target type and coverage tier (service, library, document set; light, standard, deep) | kept |
| Rendered-diagram check does not break light-coverage lanes | assumption: probe a light-tier lane with diagrams absent and confirm the gate stays quiet |

The variants candidate is the diagonal of type against tier. The diagram check is kept as an assumption because the combination of light tier and diagram rule has not been tried. The second row stays unproven until a light lane is actually run through the new check.

## Discussion

The lens shows that two exemplars are enough to display every value and not every pair, a limit the pool row does not state. It adds nothing on drift or honesty. Not in the pool: print a lane skeleton for any type and tier from shared constants, giving nine cells with no hand-written files.

## Diagram

```mermaid
flowchart LR
  D1["dimension: target type"] --> V1["service, library, docset"]
  D2["dimension: coverage tier"] --> V2["light, standard, deep"]
  V1 --> X["chosen: service deep, library standard, docset light"]
  V2 --> X
  D3["dimension: diagram check"] --> Y["light lane probe, assumption"]
  V2 --> Y
```
