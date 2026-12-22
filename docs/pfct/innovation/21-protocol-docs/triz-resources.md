# TRIZ resources: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the resources framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

The resources method lists what already exists and goes unused: data collected and ignored, by-products of normal work, and history of past decisions. Capabilities built from these are cheap and specific to this product. For the protocol documents I sorted resources into records, structure, history and research, then asked which job each unused one could serve.

## Process

I read the lane's file-by-file table, the RUN-LOG template line in `scaffold/docs/pfct/RUN-LOG.md`, the run's `docs/pfct/RUN-LOG.md` tokens line, `AGENTS.md` on context assembly, and F-KIT-33 as cited in `00-users.yaml`. I ran `wc -c` over the root documents. I then matched each unused record to a pain id.

## Analysis

Records. The `RUN-LOG.md` header already carries model, routing and prompts lines. When the lane was written it had no spend line (F21-1). The template now has `tokens: unmeasured`, and this repository's own run log fills it with "unmeasured" because the harness exposes no per-tier meter. The slot is a resource; the number is not yet.

Structure. The lane's file table and each brief's Read first list already name scope. Adding line ranges turns a list of files into a manifest a worker can load by reference. With `AGENTS.md` at 39,466 bytes, reading one section instead of the file is the largest saving on offer.

History. Phase markers carry completion times and the log carries spend, so joining them gives tokens by stage against gates passed: a cost per verdict, from data a run produces anyway.

Research. Archived sources carry sha256 values and `research.py` already compares a hash with the raw file. The same resource, listed once at intake, stops a second run buying the same pages again (P-2, F-KIT-33). Gate failure ids are a further by-product, which the analogy lens turned into a remedy index.

## Options considered

Weighed and dropped: a token dashboard built on the same data (rejected under the 10x lens, there is no visual surface); mining full session transcripts for spend, which is harness specific and pulls raw output into the record; asking workers to self-report tokens, which invites guesses. The four kept items each reuse something already on disk.

## Considerations

All four depend on someone being able to read real counts. Where the harness cannot, the honest value is "unmeasured", and the economics report then has nothing to say. Line ranges rot on every edit. Attribution by marker timestamps breaks if a marker is edited by hand. None of the four is built apart from the template line.

## Outcomes

| Candidate | Verdict |
|---|---|
| Per-run token spend line in the RUN-LOG template, filled by the orchestrator | kept |
| Read-first manifest per lane with file and line ranges, loaded by reference not copy | kept |
| Prior-research inventory brief reused by id with sha check, never re-searched | kept |
| Prompt economics report per run: tokens by stage against gate passes | kept |

Each kept candidate turns an idle record into a use: the header slot into spend, the file table into a manifest, the research archive into a reuse inventory, and markers plus spend into an economics report. No candidate from this lens was rejected, since each adds little beyond data the run already makes.

## Discussion

The lens is the best at finding cheap items and it found the dependency chain: the economics report is useless until the token line holds numbers. That ordering is not visible in the pool's Kano classes and should drive the plan. It cannot say whether an operator wants the report.

Not in the pool: use git diff history of the documents to list which sections change most often, as the candidates for claim generation and for review effort.

## Diagram

```mermaid
mindmap
  root((unused resource))
    records
      RUN-LOG header slot
      token line per run
    structure
      file table and Read first lists
      line range manifest
    history
      marker times
      cost per gate pass
    research
      archived sources with sha
      reuse inventory
```
