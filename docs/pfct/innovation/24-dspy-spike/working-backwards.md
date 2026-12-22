# Working backwards: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Write the announcement as if the spike succeeded in a year, ask the hard questions a user would, and turn weak answers into work. The release below is a thought exercise, not a result. A question stays open when the honest answer today is that nothing in the repository does it.

## Process

I drafted the release for J-2 using only mechanisms the repository has or the pool proposes, then answered questions from the README, `run_spike.py` and the results. Each weak answer was matched to a pool row where one exists. Questions with no row stayed in the discussion.

## Analysis

Release: "When you change the model that runs PFCT, you learn overnight whether a compiled prompt beats the written one. If it does not, you keep the prose and are told so."

Questions and present answers:
Who reviews a new prompt before it steers severity calls? The operator, but no proposal or diff step exists. Weak, giving the nightly diff.
Why did the run fail? Today `run.json` holds the last 600 characters of a traceback per optimiser, and per case error strings. The three past causes were told apart by reading logs. Weak, giving automatic failure classes.
Is it better on my real lanes, not on templates? Unknown: every review case is a few lines of synthetic text, while this lane is 290 lines. Weak, giving the shadow run.
How sure are you? Unknown (see SIT).
Which prompt am I using now? `PROMPTS.md` and `AGENTS.md` give different rules. Weak.
What did it cost? Seconds only.

A release a user would care about depends on the second sentence. Telling them plainly that prose won is a real outcome, and it is the current one: no adoption for either module on this model family.

## Options considered

- Nightly diff, failure taxonomy, shadow run (kept).
- A release promising better accuracy. Dropped: no measurement supports it.
- Per case HTML report. Dropped: one reader, and `run.json` suffices. The test was whether the release could say it truthfully once the work was done.

## Considerations

A shadow diff needs a human to say which reviewer was right. Excerpt limits can cut the defect out of a long lane. Nightly operation assumes an endpoint that stays up. The release has no reader yet. Wording it for a target team instead would raise different questions.

## Outcomes

| Candidate | Verdict |
|---|---|
| Nightly recompilation on kit change, delivered as a diff the operator accepts | kept |
| Failure taxonomy auto-assigned in run.json: dependency, type, truncation | kept |
| Shadow run: compiled reviewer beside prose reviewer on a real lane, findings diffed | kept |

Each row answers one question that the present repository cannot. The same questions produced the autopilot and SIT rows, which the pool records under both. All three are kept. Each has a first test recorded in the pool. The same three reappear as first tests that need no new data.

## Discussion

Writing the honest release forced the admission that the product today is a measurement, not an improvement. The lens depends on picking good questions, and mine lean toward the operator. Not in the pool: a plain one line verdict at the end of a run ("adopt" or "keep prose", with case counts), which answers the release's second sentence without any new system.

## Diagram

```mermaid
flowchart TB
  P["release: overnight answer, compiled or prose"] --> Q1["who reviews the new prompt?"] --> W1["nightly diff"]
  P --> Q2["why did it fail?"] --> W2["failure taxonomy"]
  P --> Q3["is it better on real lanes?"] --> W3["shadow run"]
```
