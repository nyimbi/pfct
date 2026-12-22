# TRIZ: contradictions: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

A pain is restated as a pair of parameters where improving one worsens the other, then resolved by separation (in time, space, condition, or part and whole) or by an inventive principle. Here the pains are P-2, prior research re-bought or silently relied on, and the two archive findings F23-1 (size) and F23-2 (age).

## Process

I read the lane's pool and findings, RESEARCH.md's freshness table, the retention note in docs/research/README.md and the research gate source in pfct_gates/research.py. I measured the registry and raw directory, then wrote each pain as an improve and worsen pair and picked a separation for each.

## Analysis

Four contradictions come out of this archive. First, keeping every source improves completeness and worsens trust, because a kept page ages. Separation on condition answers it: hashes are checked on every run, age is judged only past a kind's half-life. Second, keeping raw bytes improves evidence integrity and worsens repository weight. The raw directory is 154,540 KB today against a recorded working budget of 25,000 KB, so the trade has already been lost in silence. Segmentation answers it: record the budget as a number the gate reads and leave the bytes alone. Third, a schema that lets each row set its own freshness improves flexibility and worsens consistency. All 482 rows say `stale: false`, set by hand at the 2026-12-14 sweep, which shows what hand-set flags are worth. A default half-life per kind puts the rule in the whole and leaves exceptions to the part. Fourth, more claims improve coverage and worsen coherence: the ledger holds 349 findings, 11 of them `contradicted` with nothing recording what each one opposes. Feedback answers it by surfacing opposed pairs to a person.

## Options considered

Weighed and dropped: blanket expiry of every source after one age (the topic README already rejects it, since a standard does not decay like a vendor page); deleting raw files to shrink the archive (breaks the sha chain); and resolving contradictions by averaging credibility, which DEEP-RESEARCH.md forbids in favour of a contradictions register.

## Considerations

RESEARCH.md gives half-lives of 180 days (vendor, vendor_blog, press), 365 (review, oss, repo) and 730 (regulator). The registry also holds kinds that table omits, such as comparison and review_platform, so a default needs a fallback. The thresholds are stated policy, not measured decay: the corpus was fetched between 2026-12-10 and 2026-12-18, too recent to show any.

## Outcomes

| Candidate | Verdict |
|---|---|
| Stale flag computed at gate time from fetched date, source kind and claim sensitivity | kept |
| Recorded raw-corpus size budget with the measured total, gate warns when exceeded | kept |
| Default half-life per source kind, in the registry schema | kept |
| Contradiction surfacing: claims citing opposed sources are flagged for the ledger | kept |

Each row is one separation above. The half-life default and the computed flag overlap on purpose: one is data in the schema, the other the rule that reads it. Nothing from this lens was rejected; the rejected alternatives above were never pool rows.

## Discussion

The lens is strongest on size, where the measured 154,540 KB contradicts the recorded budget by about six times, a fact the lane's own text (29 sources, a few megabytes) no longer describes. It is weak on the contradiction ledger, because no technical parameter captures what "opposed" means. Not in the pool: separation in space, keeping raw bytes of superseded sources outside the working tree with the hash retained in the registry.

## Diagram

```mermaid
flowchart LR
  I1["improve: completeness of evidence"] --> W1["worsen: trust as pages age"]
  W1 --> P1["separation on condition: judge age past half-life"]
  I2["improve: integrity by keeping raw bytes"] --> W2["worsen: corpus size, 154,540 KB"]
  W2 --> P2["segmentation: recorded budget the gate reads"]
  I3["improve: per-row freshness freedom"] --> W3["worsen: hand-set flags drift"]
  W3 --> P3["prior action: default half-life per kind"]
  I4["improve: 349 findings of coverage"] --> W4["worsen: unlinked contradictions"]
  W4 --> P4["feedback: surface opposed claims"]
```
