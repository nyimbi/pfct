# Working backwards: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Write the release note for the archive a year from now, then the hard questions a user would ask. Every weak answer becomes a candidate. The release is a tool for finding gaps, not a commitment to ship. Weak means no mechanism answers it.

## Process

I drafted a release paragraph and questions from the two findings and the P-2 pain, answered each against what the gate and the registry do today, and matched the weak answers to pool rows. No user was asked for questions.

## Analysis

Release, imagined: "Ask the archive what it already knows. It returns the passage, its age and whether it still verifies, warns before it outgrows its budget and tells you when a page has moved on." Questions and today's answers. How do I find what exists? By searching 482 files: weak, so lookup. Is it still current? A hand-typed `stale: false` on all 482 rows: weak, and refreshing is a person re-fetching pages, so a refresh agent. How big will it get? The recorded budget is 25,000 KB and the raw directory holds 154,540 KB, about six times over, with no warning from the gate: weak, so a budget the gate reads. Does lookup actually work? No answer, because no question set exists, so the eval set. Can I trust a passage? Yes, sha and quote checks run on every pass, the one strong answer. What did reuse save? No record. Who decided a source deserves 0.6? Usually nobody recorded it. These two questions are answered by rows from other lenses.

## Options considered

Weighed: a release centred on automatic refresh (promises what no scheduler can deliver); one centred on team sharing (no second repository to show it). Both promise behaviour the kit cannot demonstrate today. Both would read well and mislead. Neither was kept.

## Considerations

The release is my own fiction and no user has reacted to it. The budget figure in the README is out of date, so any new budget is a decision for the owner, not for this lens. Harder questions from an outsider would likely differ.

## Outcomes

| Candidate | Verdict |
|---|---|
| Recorded raw-corpus size budget with the measured total, gate warns when exceeded | kept |
| Reuse lookup command: topic keyword returns ids, age, sha status and the located passage | kept |
| Scheduled refresh agent re-fetches stale sources, reruns quote checks and files a finding on drift | kept |
| Archive eval set of questions with known answers from archived sources | assumption: write 20 questions, run them against the archive, probe how often the right id is found |

The three kept rows answer the weakest questions. The eval set is an assumption: it is how the lookup answer would be tested, and it needs 20 hand-written questions. The budget row answers the question whose current answer is most clearly wrong.

## Discussion

Writing the questions surfaced that the retention note is stale: some pool cells quote newer figures that the README I read does not contain. The lens is weak at ranking the questions. Not in the pool: an FAQ item about what happens when a source is wrong rather than old, which contradiction surfacing covers only for claims that disagree.

## Diagram

```mermaid
flowchart LR
  P["release: archive that answers, ages and warns"] --> Q1["how do I find it"] --> W1["lookup command"]
  P --> Q2["is it current"] --> W2["refresh agent"]
  P --> Q3["how big will it get"] --> W3["budget warning"]
  P --> Q4["does lookup work"] --> W4["eval set, assumption"]
```
