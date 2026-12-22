# TRIZ: resources: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

List what the archive already holds and ignores, by kind: data fields, the citation text across docs, the history of dead ends and the outputs of research stages. Each unused resource becomes a candidate that costs little because nothing new has to be collected.

## Process

I inspected the registry keys, counted duplicate hashes, read the Negative results section of the lane's research note and the stage table in DEEP-RESEARCH.md, and matched each unused item to a pool row. Counts came from the registry file and the plan items.

## Analysis

Four resources sit idle. The sha256 field is computed and used only for tamper detection, yet it identifies duplicates: 482 sources hold 479 distinct hashes. Two groups collide, one of three copies of a Material design page and one of two copies of a PDF. The saving is small (the dedupe plan item puts it at 696 KB, half a percent), so the value is the mechanism, not the bytes. Second, literal `src-` ids already appear in notes, lanes and plan items. They are the citation graph that the empty `used_in` field was meant to hold, and a scan recovers it. Third, dead searches are written as prose under Negative results, where no later run can query them; the plan item counts 15 notes with the section and 2 bullet lines between them. Fourth, DEEP-RESEARCH.md names an output for each of nine stages, but the outputs of stages 1 to 3 live only in the writer's context. Writing them to files turns a finished stage into a checkpoint.

## Options considered

Weighed: hard links or symlinks for duplicate blobs (the registry path alias is simpler across platforms); filling `used_in` by hand (it has stayed empty on every row, so no); mining run logs for past queries (the queries are not recorded in a parseable form).

## Considerations

Dedupe deletes a file, so one wrong alias destroys the only copy of cited evidence, and raw bytes are meant to be immutable. The reverse index must separate a real citation from an id mentioned in prose. Checkpoints only work if agents write them; a missing file looks the same as an unstarted stage.

## Outcomes

| Candidate | Verdict |
|---|---|
| Content-addressed dedupe: sources with equal sha256 share one raw blob | kept |
| Generated reverse index: source id to every note, lane and claim that cites it | kept |
| Negative-result index: queries that found nothing are archived so reruns skip dead searches | kept |
| Stage checkpoints for the nine deep-research stages so a dead session resumes at stage n | kept |

All four survived because each converts something the kit already pays to produce. Checkpoints also answer P-4, loss of work when a session dies, which is why inversion shares that row. Each has a first test that runs on the current registry or a temporary copy of it.

## Discussion

The lens is precise about what exists and silent about who wants it: nothing here shows a user asking for dedupe. It also found a measurement trap. The unused-source plan item reports no uncited source over 305 files, while my narrower scan of Markdown and findings.yaml, excluding the sources folder, found 49 ids with no match. The report's scan scope has to be stated with its number. Not in the pool: using `bytes` (present on 403 rows) to report size by kind.

## Diagram

```mermaid
mindmap
  root((unused resource))
    data fields
      sha256 finds duplicate blobs
      bytes on 403 rows
    text already written
      src ids form the citation graph
      negative result prose
    process outputs
      nine research stages as checkpoints
```
