# Lead users and workarounds: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Look for people who built their own fix, record the workaround, where it was seen and how many show it, and ask what the product should do instead. Treat counts with care. A workaround counts as evidence only when a record shows someone actually did it.

## Process

I searched the lane and F-KIT-14 in docs/findings.md for evidence of hand-built fixes. No external users or forums were searched, so the only population is the kit's own maintainers. The search stayed inside this repository. Forum counts were not attempted.

## Analysis

The pool credits this lens with one observation: maintainers hand-archived pages before F-KIT-14. F-KIT-14 as I read it says something narrower: the kit's own research was not archived at all per its protocol, sources were cited from snippets, and it lived only in chat history until 2026-12-10, after which `docs/research/sources/` gained raw files, extracts and hashes. So the workaround evidenced in the finding is citation by live link and memory, and the fix was manual archiving after the fact. Either way the need it shows is the same: a citation that survives the page changing or vanishing. Our own raw copy covers "what did we read", but a reader outside the repository may doubt a copy we hold ourselves. A third-party snapshot URL beside each raw source gives an independent witness without moving any bytes. None of the 482 rows carries one today. The count is one repository and one team, which is the weakest base of any lens here.

## Options considered

Weighed: browser extension style capture tools (no evidence anyone here used one); treating the URL-in-notes habit of other repositories as a workaround (that is ordinary practice, not a user-built fix). Neither shows a person building their own fix for this need.

## Considerations

The pool row's phrase "hand-archived" goes further than the finding text supports, and I could not find another record of it. Snapshot services can refuse pages, and saved URLs for existing rows would have to be gathered later or left unknown.

## Outcomes

| Candidate | Verdict |
|---|---|
| Wayback snapshot URL stored beside each raw source | kept |

The candidate stands on the need to survive link change, which F-KIT-14 and the synthesis (links rot, pages change) both support, rather than on a proven user workaround. The reviewer should weigh it with analogy, which found the same row.

## Discussion

The lens produced little here and says so: an internal tool three weeks old has few outside users to observe. Running it again on repositories that adopt the kit would be the useful next step, looking for hand-written source lists or bookmark folders beside their research notes. Not in the pool: nothing further I can ground.

## Diagram

```mermaid
flowchart LR
  W["workaround: cite a live link and recall from chat"] --> N["need: citation that survives page change"]
  N --> A["own raw copy with sha256, built"]
  N --> S["capability: snapshot URL beside each source"]
```
