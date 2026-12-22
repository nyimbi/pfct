# TRIZ contradictions: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the TRIZ contradiction framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Altshuller's contradiction method states a pain as two parameters that fight each other, then looks for a way out that does not split the difference. For protocol documents the parameters are what the prose must say against what it costs a worker to read it. I used the separation principles (in time, space, condition, whole and parts) and a few inventive principles (segmentation, taking out, prior action), and did not use the full 39 by 39 matrix, whose engineering parameters map poorly onto text.

## Process

I read the lane's Innovation analysis, its pool table and findings F21-1 and F21-2, then `AGENTS.md` (Delegation, context, and effort), section 6 of `PROMPTS.md` and the router part of `prompt.md`. I measured the document sizes with `wc -c`. I then wrote each pain from `00-users.yaml` as a contradiction and tried each separation principle on it.

## Analysis

Two contradictions carry this lane.

First, completeness against context size. Every rule added to stop a failure makes each worker read more. `AGENTS.md` is 39,466 bytes and `PROMPTS.md` 37,068 bytes, roughly 9,900 and 9,300 tokens at four bytes per token. The kit's history shows why rules accrete: F-KIT-25 records eight places where the bundle contradicted its gates, and the repair was more exact prose. Separation on condition resolves part of it: a document may grow, but only against a stated ceiling, so growth becomes a decision someone takes. Separation in space resolves the rest, which `prompt.md` already does by loading one stage prompt at a time.

Second, persistence against context burden (P-4). Carrying full history protects recovery and degrades recall. Segmentation splits them: the worker keeps raw output in its own files and returns a packet. `AGENTS.md` already asks for a condensed handoff listing commands, findings, sources and open questions, but fixes no shape and no size, so the orchestrator cannot refuse an oversized one. The packet candidate closes exactly that gap: taking out the transcript, keeping the decisions.

## Options considered

Summarising documents with a model at load time was weighed and dropped: the summary becomes a second, unreviewed specification. Cutting tables out of `AGENTS.md` trades completeness away, which is the compromise this lens refuses, and the pool records it as rejected under SIT. Time separation (load rules only at the stage that needs them) is already in the router, so it yields no new candidate. A hard token ceiling and a fixed packet shape are the two resolutions that survived.

## Considerations

The bytes-over-four estimate is a proxy, not a tokenizer count, and it will drift on tables and code. A ceiling does not reduce cost by itself; it only stops silent growth. A packet that is too tight can drop the one detail the next lane needs. Both candidates are planned, not built: I saw no ceiling check in `pfct_gates`.

## Outcomes

| Candidate | Verdict |
|---|---|
| Token ceiling per document and per brief, asserted in the bundle test | kept |
| Lane worker handoff capped to a fixed condensed packet shape, never raw transcripts | kept |

Both candidates come straight from separating the requirements. The ceiling answers the first contradiction on condition, and the fixed packet answers the second by segmentation. The rejected alternatives all gave up one side of a contradiction to get the other, which is the reason to drop them under this framework.

## Discussion

This lens was sharp on the two size problems and silent on whether the documents are correct. A third contradiction showed up while reading: rules must be restated where a worker reads them, and every restatement is a place to drift. Separation between whole and parts (one source, quoted by marker) resolves it and is the claims-generation candidate credited to other lenses. Next I would measure how much of a worker's packet is duplicated kernel text.

Not in the pool: report the estimated token size of each worker packet at dispatch time, so the contradiction is visible per lane and as well as per document.

## Diagram

```mermaid
flowchart LR
  A["improve: completeness of rules"] --> C{{"contradiction"}}
  B["worsen: context each worker reads"] --> C
  C --> P1["separate on condition"]
  P1 --> K1["Token ceiling per document"]
  D["improve: recovery after restart"] --> E{{"contradiction"}}
  F["worsen: orchestrator context burden"] --> E
  E --> P2["segmentation and taking out"]
  P2 --> K2["Fixed worker handoff packet"]
```
