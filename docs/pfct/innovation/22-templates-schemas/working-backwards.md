# Working backwards: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

Write the release announcement as it should read in a year, then answer the hardest questions a user would ask. Every weak answer is a candidate. The release below is a device for this analysis, not an announcement of anything built.

## Process

I read `00-users.yaml`, `bootstrap.py`, the lane template's ending, the pool parser, and plan items P-306, P-312, P-313, P-317 and P-326. I wrote a short release for the two parties, an agent and an operator, then asked questions against the current code.

## Analysis

Release: an agent seeding PFCT into a repository gets forms that match the gates exactly, sees what will be touched before it happens, learns later what the kit changed, and knows which commands prove its lane is done.

Questions, with today's answer.

What will bootstrap touch in my repository? Read the source. Weak, so a dry run manifest.

Why did my pool fail? The table has one placeholder row and the gate wants 40 with all lenses. Weak, so a skeleton row per lens.

My templates are months old; what changed? Nothing tells you, because existing files are skipped. Weak, so an upgrade report.

What does a finished plan item look like? The example predates current rules, per P-317. Weak, so bring it to the gate's floor and test it.

How do I know I am done? The template ends at a signoff line. Weak, so a footer listing the gates.

Can the upgrade overwrite my edits? No, and the release must say so plainly.

How do I record a disputed or regressed finding? The example shows neither, so the findings example set covers it under other lenses.

Is the example I copy guaranteed to pass? Only the lane exemplar is run through its gates today.

Does this run offline? Seeding needs git and Python, which the precondition list names.

Will my old run still verify after an upgrade? Not necessarily; version checks and stricter provenance reading could change the outcome.

The weakest honest answer is the last, and the pool only partly addresses it.

## Options considered

I considered a release centred on zero-effort authoring, which would promise tailoring the lane has no evidence for, and one centred on tamper evidence, which answers a question no job asks. The release on knowing what will happen and what counts as done produced the answerable questions.

## Considerations

The ten questions were written from the code, not from users. Several answers depend on plan items that are all unbuilt. A footer listing gates does not prove they ran, a limit the answer must state. No operator or agent reviewed them.

## Outcomes

| Candidate | Verdict |
|---|---|
| Innovation pool table skeleton (exact header, one row per lens) in `scaffold/docs/pfct/_templates/lane.md` so the pool is born in gate shape | kept |
| Bootstrap dry-run manifest listing files that would be seeded and files that would be left alone | kept |
| Template upgrade report: show where a target's seeded templates diverge from the kit's, never overwrite | kept |
| Plan-item exemplar with exact algorithm, acceptance command and context citation filled to the PLAN gate floor | kept |
| Lane template ships a self-check footer listing the gate commands that must pass before signoff | kept |

Five candidates answer the five plainly weak questions: preview, pool skeleton, upgrade report, plan item exemplar and self-check footer. All serve a user who needs to know a state before acting. No candidate from this lens was turned away by the check.

## Discussion

The lens found the compatibility question that the others treated as a detail: several planned checks can fail a previously passing run. To run next: write the upgrade note for those. Not in the pool: a single compatibility statement per kit release listing new failures an existing target should expect.

## Diagram

```mermaid
sequenceDiagram
  participant R as Press release
  participant F as Hard questions
  participant W as Work
  R->>F: what will bootstrap touch
  F->>W: dry run manifest
  R->>F: why did my pool fail
  F->>W: pool skeleton
  R->>F: what changed since seeding
  F->>W: upgrade report
  R->>F: what is a finished item
  F->>W: plan item exemplar
  R->>F: when am I done
  F->>W: self check footer
```
