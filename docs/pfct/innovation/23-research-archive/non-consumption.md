# Non-consumption: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Find who needs the job and uses nothing, name the barrier that blocks them and ask which version of the product removes it. A barrier counts only if removing it would let someone reuse evidence. I looked for barriers, not features.

## Process

I considered who needs reusable evidence but is not served: a repository running PFCT for the first time, a second repository researching the same things, and readers of non-English sources. I checked the lane for any run that cited a non-English source.

## Analysis

The clearest non-consumer is a first-run repository. Its archive is empty, so the fetch-once rule gives it nothing until it has paid for everything. The barrier is time and tokens, and a seeded starter set of widely reused sources would lower it. Whether it does is unknown: it depends on overlap between repositories' citations, which nobody has counted. A second barrier is isolation. Each repository holds its own archive, so two teams reviewing similar products buy the same pages twice. A shared store addressed by sha256 would let a second repository link to existing bytes; the hash already identifies content, as the two duplicate groups inside this registry show. A third barrier is language, for sources a team cannot read. The pool records that no run has cited a non-English source, so translation has no one to serve, and translated text would also break the verbatim quote check, which compares against stored markdown.

## Options considered

Weighed: a hosted archive service for teams without repository space (adds a dependency and an account); a lighter archive mode that stores extracts only (removes the sha-checked bytes that make reuse trustworthy). Both trade away something the current users of the archive depend on.

## Considerations

Every barrier here is inferred; no excluded team has been observed. Shipping third-party pages in a kit raises redistribution rights that I have not checked. A shared store also shares a bad or poisoned page, and the archive treats fetched content as untrusted data.

## Outcomes

| Candidate | Verdict |
|---|---|
| Cross-repo shared archive: sha-addressed store that other repos link into | assumption: probe with two repos and measure how many ids the second run reuses |
| Seeded starter archive of vetted high-reuse sources shipped with the kit | assumption: probe a fresh target repo and count how many of its citations a seed would cover |
| Machine translation of archived sources | rejected because no run has cited a non-English source |

Both surviving ideas are assumptions with probes (two repositories, one fresh target) because their value rests on overlap. Translation lost for lack of any consumer and for breaking quote verification. Neither probe has been run, so neither should be planned as built capability.

## Discussion

This lens reaches outside the single-repository frame the other lenses keep. It is weak on evidence and should not move ahead of its probes. Not in the pool: a manifest-only share, where one repository publishes ids, URLs and hashes but no bytes, so another can fetch once and confirm it got the same page. That avoids redistributing content.

## Diagram

```mermaid
flowchart TD
  B1["barrier: empty archive on first run"] --> S1["seeded starter archive, assumption"]
  B2["barrier: archives isolated per repository"] --> S2["shared sha store, assumption"]
  B3["barrier: sources in another language"] --> S3["machine translation, rejected"]
```
