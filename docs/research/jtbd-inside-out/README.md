# Jobs to be done from the inside out

Source: `sources/jtbd-prompt.md`, a copy of `~/src/pjs/ml_pjs/prompts/jtbd-prompt.md` (the owner's prompt for building a platform JTBD catalogue from a repository), archived 2026-12-11.

## What it adds to PFCT

PFCT's research looked outward: users, competitors, the state of the art. This prompt looks inward, at the repository, to find every job the platform must support. The two meet in the catalog.

| Lesson | Adopted in |
|---|---|
| Reconcile docs, code, interface and tests per domain; name the half-built kinds (model without workflow, interface without backend, backend without interface, planned but unbuilt, stubs, duplicates) | `prompts/research.md`, question 4 |
| Every actor has jobs, including administrators, auditors, support, external participants, integrations and background processes | `prompts/product.md`, step 1 |
| Think in jobs, not screens; cover every category of work, with failure handling (retry, reversal, reopen, cancel, rollback) as jobs in their own right; include implied jobs | `prompts/product.md`, step 2 |
| Each job has a trigger and an observable done outcome | `prompts/product.md`; `target.yaml` fields `trigger` and `done`, required by `score` |
| Model lifecycles: states, transitions, gates, task projection, deadlines and escalation, notifications, audit | `prompts/product.md`, step 2a; lifecycle invariants in `prompt.md` step 3 |
| A concrete definition of done per job: server-side authority, a full audit record, an interface showing state, owner, next action, blockers, deadline and history; tests for normal, blocked, unauthorised and reversal paths | `prompt.md` step 3 (`coverage`); `prompts/review.md` |
| Statuses `planned` and `implied`; mark a job as working only when verified | `prompts/product.md`, step 7; `prompts/research.md`, question 4 |

## Added after review with the owner

A jobs table for human readers opens `catalog.md`, and each job is reconciled with the screens and affordances that perform it (`prompts/product.md`, step 6): missing, broken, hidden and orphan affordances are findings. End-to-end checks drive the interface the actor actually uses, so a passing check proves the affordances work, and the reviewer does each job through that interface and checks the table against it.

## Rejected

- **Its fixed output tables and section list.** As a required template they become form checking, which PFCT avoids: they are things to consider, not boxes to fill.
- **Its workflow-platform framing.** It assumes every product is a workflow engine. PFCT applies the lifecycle lens only where the domain has stateful objects.
