# Morphological analysis: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Split the archive's intake-to-reuse process into dimensions, list values for each, remove incompatible pairs and inspect what is left for unused combinations. The aim is compatible combinations that the current registry does not use. Combinations are judged on fit, not popularity.

## Process

I chose four dimensions from the registry and RESEARCH.md: how a page is fetched, how it is converted, how the passage is extracted and how freshness is set. I listed three values each (81 combinations) and pruned by hand. I did not enumerate all of them in a file, a shortcut relative to the brief's ask for completeness.

## Analysis

Fetch: plain HTTP, scrape service, manual upload. Convert: pandoc, trafilatura or readability, service markdown. Extract: hand-typed, span-generated, model-written. Freshness: hand flag, computed from kind, never. Cross-consistency removes several pairs: model-written extracts cannot coexist with a verbatim quote guarantee unless checked afterwards; span-generated extracts cannot coexist with an unrecorded converter, since a different conversion moves the offsets; computed freshness cannot coexist with a row lacking a kind. The registry today is plain or service fetch, unrecorded converter, hand-typed extract and hand flag. The survivors worth noting are versioned converter plus span extract plus computed freshness, which no row uses. Two dimensions are missing a record: converter identity, and a default for freshness per kind. RESEARCH.md names converters only in passing, and no registry key stores one. The kinds comparison and review_platform have no threshold in its table, so a default must cover kinds not listed. The registry has 2 comparison rows and 4 review_platform rows that fall there now.

## Options considered

Weighed: a trigger dimension (commit, run start, schedule), dropped because no scheduler exists; a payment dimension, irrelevant to an archive; model-written extracts, removed by the quote rule. Each would add combinations without changing what the archive can guarantee. I kept the four that the registry already touches.

## Considerations

Four dimensions with three values is small, and the choice of dimensions decides what appears. Existing rows cannot be backfilled truthfully with a converter, so unknown must be a legal value. Pruning was by judgment, and a different pruner could keep other pairs.

## Outcomes

| Candidate | Verdict |
|---|---|
| Converter name and version recorded per markdown conversion so reconversion is reproducible | kept |
| Default half-life per source kind, in the registry schema | kept |

Both rows fill a missing record that the compatible combination needs. Neither is new behaviour on its own; they are the preconditions that let computed freshness and generated extracts be trusted. Neither was rejected, and both have a gate-level first test in the pool.

## Discussion

The lens found dependencies between other lenses' rows, which a flat pool hides: converter provenance should precede span extraction in the plan. It is weak at proposing anything large. Not in the pool: recording the fetch method per row alongside converter, since a js_only or scrape_markdown exception is really a statement about that dimension.

## Diagram

```mermaid
mindmap
  root((dimension choices))
    dimension fetch
      plain HTTP
      scrape service
      manual upload
    dimension converter
      recorded with version
      unrecorded today
    dimension extract
      hand typed today
      span generated
    dimension freshness
      hand flag today
      half life per kind
```
