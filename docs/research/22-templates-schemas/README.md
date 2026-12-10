# Research: templates and schemas

**Question:** what evidence governs the templates and schemas domain's claims in lane 22?

**Queries and sources:** Prior topics repository-dissection and domain-depth-ux-innovation reused by id; templates themselves are the primary evidence, read directly.

## Sources

| Source | Archive | Use in this lane |
|---|---|---|
| src-mermaid-svg | `sources/src-mermaid-svg.md` | diagrams-as-code artifact discipline |
| src-arch-recovery-wiki | `sources/src-arch-recovery-wiki.md` | taxonomy and module-view framing |
| src-sqrbok-maintainability | `sources/src-sqrbok-maintainability.md` | maintainability properties for the scorecard cross-reference |

## Decisions

Adopted: schema-smoke coverage as the F22-1 fix direction, because unloaded examples are unproven shapes. Rejected: deleting unloaded schemas, because they are the documented contract for target-run artifacts even where no test loads them today.

## Rejected options

Rejected treating parseability as sufficient schema evidence: YAML that parses can still contradict the gate that consumes the shape. Rejected generating schemas from checker constants automatically: the examples are pedagogical, and generation would hide drift instead of testing it.

## Negative results

Searched tests for literal schema path references: zero unique paths. Searched scaffold for provenance lines outside comments: the RUN-LOG template carries them only in its guidance comment (F22-2).


A further negative check: searching the suite for the word `schema` returns only the checker patterns and fixture strings that mention schemas as data, never a loader that opens `schemas/` files by path, which confirms the zero-reference census from a second direction.

## Search lanes

Corpus lane plus direct tree reads; no new fetches required because every claim is about artefacts in this repository.

## Citation discharge

Requirement: a schema example is trustworthy only if the consumer loads it (own platform: gate discipline). Conditions: (1) a test or gate loads the file, (2) loaded shape matches gate expectations. Discharge: (1) fails for most schemas by the zero-reference census, hence F22-1. Stop: this says nothing about example quality beyond verifiability.

## Depth review

Weakest claim: that the remaining schemas are substantively correct merely because they parse and were authored alongside gates. What would change it: loading each against its gate in the smoke test F22-1 proposes. Fixed after review: downgraded the quality state-of-the-art row to partial.
