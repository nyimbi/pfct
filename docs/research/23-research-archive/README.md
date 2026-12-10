# Research: research archive

**Question:** what evidence governs the research archive domain's claims in lane 23?

**Queries and sources:** The archive itself is the primary evidence, verified live by the research gate this session; prior topics reused by id.

## Sources

| Source | Archive | Use in this lane |
|---|---|---|
| src-owasp-llm01 | `sources/src-owasp-llm01.md` | evidence integrity and injection posture for archived content |
| src-mermaid-svg | `sources/src-mermaid-svg.md` | committed-artifact discipline analogue |
| src-sqrbok-maintainability | `sources/src-sqrbok-maintainability.md` | lifecycle-cost framing for retention |

## Decisions

Adopted: freshness marking as the next lifecycle step (F23-2) over bulk re-fetching, because sha verification already proves integrity and only currency is unproven. Rejected: deleting large raw files to save space, which would break the evidence chain for a saving of single-digit megabytes.

## Rejected options

Rejected treating age alone as disqualifying: a dated standard or specification does not stale the way vendor pages do, so any freshness rule must be claim-sensitive, not blanket. Rejected silent periodic re-fetching: refresh decisions belong in research notes where reviewers can see them.

## Negative results

Searched the registry for any stale flag or review-date field: none exists. Searched notes for a recorded corpus size budget: none exists (F23-1).


A further negative check: the registry carries no `reviewed` or `expires` field on any of its 29 entries (`rg -c 'reviewed|expires' docs/research/sources.yaml` prints 0), so freshness cannot be computed from registry data alone today and F23-2 must add the field or derive age from `fetched` at gate time.

## Search lanes

Corpus lane: the archive under audit is itself the corpus; no external search was needed or performed.

## Citation discharge

Requirement: reused evidence must still describe the world it is cited for (own platform: RESEARCH.md reuse rule). Conditions: (1) sha256 matches archived bytes, (2) fetch date is recent enough for the claim's sensitivity class. Discharge: (1) is gate-verified today; (2) has no mechanism, hence F23-2. Stop: freshness thresholds per claim class are proposed in the fix, not derived here.

## Depth review

Weakest claim: that current corpus size is a problem worth a budget line rather than a note. What would change it: measured growth rate across runs. Fixed after review: stated the size finding as a recorded-budget fix, not a deletion mandate.
