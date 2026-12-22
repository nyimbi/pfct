# Non-consumption: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the non-consumption framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Christensen's non-consumption asks who needs the job and uses no product at all, what stops them, and what version would remove the barrier. For this lane the job is a trustworthy completeness verdict (J-1). The non-consumers considered are operators who never start a run, and readers who cannot use the documents. No person was interviewed; the barriers are reasoned from the documents.

## Process

I read `prompt.md` (two path resolution, branch creation, working at scale), the README Quickstart, the lane's Internationalization row, F-KIT-34, and the three pool rows naming this lens. I listed what a cautious operator has to accept before the first run and checked which of it is shown in advance.

## Analysis

Barrier 1, unknown price. The router asks for at least 20 new capabilities per domain and tells the agent to work until a command passes or a stopping rule applies. Nothing shows the operator a time or token estimate first. An operator with a budget does not start. Candidate: a preflight estimate built from past run headers. Those headers read unmeasured today, so the first estimates would have to say so.

Barrier 2, unknown fit. The kit relies on harness features such as subagents, goals and skill discovery, and F-KIT-34 showed it depended on the maintainer's setup. A person cannot tell whether their harness will manage it without spending the run. Candidate: a dry run on a tiny fixture repo before real spend.

Barrier 3, language. The documents are English only (lane UI/UX table). No operator in `00-users.yaml` needs another language, so a translation would serve a non-consumer nobody has identified. Rejected, with the limitation recorded.

## Options considered

Weighed: a hosted service that removes setup entirely (the business model lens has no buyer evidence); a smaller "lite" run that reviews one domain, which changes the product promise of covering the whole domain; the estimate and dry run; translation. The first two were not pooled by this lens.

## Considerations

Estimates from two or three runs are weak and may be read as quotes. A dry run exercises only the steps it scripts, so a harness can pass it and still misread a later instruction. Non-consumers were not observed. A barrier that is only reasoned about may not be the one that actually stops people.

## Outcomes

| Candidate | Verdict |
|---|---|
| Preflight estimate: expected stages, time and token cost shown before the run starts | kept |
| Dry-run on a tiny fixture repo proving the kit works in the operator's harness before real spend | kept |
| Translate protocol documents | rejected because no operator in 00-users.yaml needs it and English-only is a recorded limitation |

Two kept candidates remove the price and fit barriers before the first run. Translation was rejected because the barrier it removes blocks no identified user. Both kept items are preconditions for trying the kit and do not change what it delivers.

## Discussion

This lens asked who never arrives, which the internal lenses skip. Its evidence is the weakest of any here. Next, ask five likely operators what stops them; that also tests the pricing assumption.

Not in the pool: publish one complete example run's RUN-LOG and report, so a prospective operator sees the output before committing.

## Diagram

```mermaid
flowchart LR
  n["non-consumers of J-1"] --> b1["barrier: unknown cost and time"] --> k1["Preflight estimate"]
  n --> b2["barrier: will it work in my harness"] --> k2["Dry run on tiny fixture"]
  n --> b3["barrier: English only"] --> x["translation, rejected"]
```
