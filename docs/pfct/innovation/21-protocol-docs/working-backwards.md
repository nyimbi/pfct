# Working backwards: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the working backwards framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Amazon's working backwards writes the press release for the finished product, then answers the hardest questions a user would ask. Every question without a good answer becomes a candidate. The release below is imagined for this exercise and describes no shipped feature.

## Process

I read `00-users.yaml`, the README Quickstart, `prompt.md`'s router and resume paragraphs, `skills/pfct/SKILL.md`, and F-KIT-29 and F-KIT-31. I wrote a short release, then ten questions, and checked which had an answer in the current documents. Each weak answer was then matched to a pool row.

## Analysis

Release, imagined: "Say 'do a PFCT on this repo' and get a verdict you can trust, with its cost known before it starts, that survives any crash."

Questions and current answers. Will my sentence trigger it? The description carries trigger phrases and a test asserts two of them, but nothing tries other phrasings. Weak, so activation fixtures. How long and how much? No answer; the token line reads unmeasured. So a preflight estimate. What if it dies halfway? Partly answered: the router says resume from state files; unproven that nothing lives only in chat. So durable state. Do the commands in your README work? They were not executed by any check I saw, and F-KIT-29 showed a check that looked active while never running. So a verified quickstart. Can I trust the verdict? The answer depends on advisory gates, covered by other lenses. Does it work in my harness? Covered by the dry run.

Four weak answers inside the release's own three promises (start, cost, survive) plus the Quickstart it leads with give the four kept candidates. The release itself fails today on cost.

## Options considered

Weighed: releasing around compiled prompts (a user does not care how wording is produced); releasing around a dashboard (rejected elsewhere); the three promises above. The questions about verdict trust and harness fit were already owned by inversion and non-consumption, so I did not count them again here.

## Considerations

A release written by the author can only ask questions the author thinks of. Scheduled quickstart checks need a scheduler. An estimate is soft until real runs are measured. A trigger test does not prove a live harness picks the skill.

## Outcomes

| Candidate | Verdict |
|---|---|
| Skill activation fixtures: operator phrasings run against the skill description, asserted in the bundle test | kept |
| Preflight estimate: expected stages, time and token cost shown before the run starts | kept |
| Durable run state in markers and ledgers only, conversation treated as disposable | kept |
| Operator quickstart verified weekly by executing its commands | kept |

The four kept candidates are the answers to the four weakest questions. No candidate was rejected here; the release shaped which questions were worth asking, and the internals that a user would not care about stayed out. Each maps to a single promise.

## Discussion

This lens tied candidates to operator promises and showed that cost is the promise furthest from true. It missed correctness of the documents, which operators do not see directly. Next, have someone outside the project write the questions.

Not in the pool: a FAQ answer on what the run changes in the repository (branch, commits, write roots) before starting.

## Diagram

```mermaid
sequenceDiagram
  participant R as Press release
  participant Q as Operator questions
  participant W as Work
  R->>Q: verdict, known cost, crash safe
  Q->>W: will it trigger, so activation fixtures
  Q->>W: how much, so preflight estimate
  Q->>W: crash midway, so durable state
  Q->>W: do commands work, so quickstart check
```
