# TRIZ Ideal Final Result: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the Ideal Final Result framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

The Ideal Final Result describes the job done with no added system, cost or harm, then asks which existing resources get closest. For this lane the job is that a run which dies (P-4) continues as if nothing happened. The method is to state the ideal first, list what already on disk can carry it, and name the intermediate state between today and that ideal.

## Process

I read the lane's opening paragraph of the Innovation analysis, `AGENTS.md` (the no-subagents fallback and the provenance paragraph), the Resuming paragraph and state-in-files rule of `prompt.md`, and F-KIT-31 in the lane's pool evidence. I listed the pfct_gates modules to see whether any marker or resume helper exists today.

## Analysis

The ideal statement: "A restart costs nothing, because nothing that matters ever lived in the conversation." A weaker ideal, "the context never fills", is not available to documents.

Today the kit is already most of the way in intent. `prompt.md` says state lives in `$REPO/docs/pfct/` and must be enough for a fresh session, and tells a resumed run to read state files, run `score` and pick up the first missing output. `AGENTS.md` calls the marker and the two-line `RUN-LOG.md` summary the compaction, and the lane file the memory. What is missing is proof. Nothing shown to me tests that a second session, given only the files, chooses the same next step as the first. Facts such as an operator's mid-run preference can still live only in chat.

The intermediate state is therefore a rule that every decision is written to a marker or ledger before it is acted on. The ideal adds that the conversation can be thrown away at any turn and the run is unchanged. The resources are all present: markers, `plan.md`, `review.yaml`, `RUN-LOG.md`, git history. No new system is required, which is why this scores as an ideal direction rather than a feature.

## Options considered

I considered a session transcript archive as the recovery source. It fails the ideal twice: it adds a system and it restores the very burden the ideal removes. I also considered relying on harness persistent goals, which `AGENTS.md` mentions for OpenCode; they keep intent in-session but are not the cross-session record. Markers and ledgers only is the option that uses what already exists.

## Considerations

The ideal depends on agents writing state before acting, and prose can ask for that but not force it. Operator preferences given by voice or chat are the known leak. A forged or stale marker would be trusted by a resumed run, so the final gate has to stay the authority. I have not run a restart experiment.

## Outcomes

| Candidate | Verdict |
|---|---|
| Durable run state in markers and ledgers only, conversation treated as disposable | kept |

One candidate follows: make markers and ledgers the only durable state and treat the conversation as disposable. It scores as must-be in the pool because its absence means restarting from zero. No candidate was rejected under this lens; the transcript-based alternative never entered the pool.

## Discussion

The lens is good at exposing that the kit states the ideal and does not test it. It is weak at detail: it says where to go and not how to detect a leak. The resumable-packet candidate from the trends lens is the operational half of the same idea. Run next: a restart drill that hands a fresh agent only the files and compares its chosen next step.

Not in the pool: a "facts from the operator" file that every chat-supplied preference must be copied into before it is used.

## Diagram

```mermaid
flowchart LR
  today["today: state files plus chat memory"] --> mid["every decision written before use"]
  mid --> ideal["ideal: conversation disposable, restart free"]
  R1["markers"] --> mid
  R2["RUN-LOG and ledgers"] --> mid
  ideal --> K["Durable run state in markers and ledgers"]
```
