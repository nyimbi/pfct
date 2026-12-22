# Analogy across fields: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

State the problem without archive words ("many stored facts, some silently going bad, expensive to check each by hand"), find fields that solved that shape, and borrow the mechanism with its evidence. A borrowing counts only if the mechanism still works on hashed files and text.

## Process

I wrote the abstract problem, chose laboratory notebooks, web archiving, citation-quality scoring in retrieval research and HTTP cache revalidation as source fields, and matched each to a pool row and the lane's current behaviour. I did not re-read the external papers the pool cites.

## Analysis

Laboratory notebooks record failed experiments so nobody repeats them; here, searches that found nothing sit as prose in 15 research notes with almost no bullets, so the source practice becomes a queryable negative-result index. Web archives keep a dated snapshot held by someone else; our raw file is our own copy, which proves what we stored and nothing about what others saw, so a snapshot URL beside each raw file adds an independent witness. Retrieval-research scoring breaks an answer into statements and asks which carry citations (the pool names ALCE) and whether each atomic claim is supported (it names FActScore and VeriScore). The archive today proves a quote exists on a page and that a finding names a source, never that the quote supports the finding. Two borrowings follow: list uncited figure sentences in syntheses, and check entailment per claim. The plan item measured 60 of 97 digit sentences in the sampled synthesis sections without an id. Cache revalidation asks the origin whether content changed; the drift detector borrows that and compares passages.

## Options considered

Weighed: legal chain of custody (the sha chain already covers it); library weeding by circulation (maps to the rejected auto-delete); retraction watch feeds (no source here is a journal corpus large enough to justify one). Each either repeats a control already present or presumes a scale the archive lacks.

## Considerations

The retrieval-research methods were measured on generated answers, not on a hand-curated evidence store, so their reliability does not transfer automatically. A snapshot service may refuse or miss a page. A negative result grows stale like any other evidence, so it needs an expiry.

## Outcomes

| Candidate | Verdict |
|---|---|
| Negative-result index: queries that found nothing are archived so reruns skip dead searches | kept |
| Wayback snapshot URL stored beside each raw source | kept |
| Synthesis gate lists every figure or claim sentence that carries no KC or src id | kept |
| Sentence-level check that each atomic claim is entailed by its archived extract | kept |
| Quote-drift detector: re-fetch each live URL and diff passages against the archived markdown | assumption: re-fetch the 29 sources once and measure the share whose quoted passages changed |

Each kept row imports one mechanism with a clear origin. Drift remains an assumption because the revalidation analogy says how to check, not how often the answer is "changed" for these publishers. Where a borrowed method needs a model, the technology-push lens carries the same row.

## Discussion

This lens supplied the strongest ideas about support quality, which the internal lenses never raise because the gate only knows strings. It is weak where the borrowed evidence is indirect. Not in the pool: a notebook-style expiry date on each negative result, which the plan for the index should carry so an old empty search is retried.

## Diagram

```mermaid
flowchart LR
  L["source: lab notebooks"] --> N["negative result index"]
  W["source: web archives"] --> S["snapshot URL beside raw file"]
  R["source: citation scoring research"] --> U["uncited sentence list"]
  R --> E["claim entailment check"]
  C["source: cache revalidation"] --> D["quote drift detector, assumption"]
```
