# Synthesis: jobs to be done from the inside out

## Executive synthesis

PFCT found jobs by looking outward, at users, competitors and the state of the art. The owner's JTBD prompt finds them by looking inward, at what the repository's docs, code, interface and tests already promise. The two lenses fail differently: outward research misses jobs the platform half-built, and inward reading misses jobs no one has thought of yet. PFCT now runs both and reconciles them in the catalog, where every job has a trigger, an observable done outcome, and the screens and affordances that perform it.

## Problem framing

The question was narrow: what does one well-made prompt for building a platform JTBD catalogue teach PFCT's deep work process? This is a single-source adoption note, not a survey of the JTBD literature. The prior survey sits in `docs/research/domain-depth-ux-innovation/`. The prompt's authority is the owner's practice, so its lessons are judged by whether they make PFCT's jobs more complete and more checkable, not by citation count.

## Historical context and evolution

Jobs to be done began as a marketing and innovation idea (Christensen's milkshake, Ulwick's outcome-driven innovation) about why customers hire products. Software teams adapted it into job stories ("when, I want, so I can") and job maps. The owner's prompt moves it further, from customer research to repository audit: the platform's own artefacts are evidence of the jobs it intends, and the gaps between them are defects. PFCT inherits that last step.

## Theoretical underpinnings

Treat the job set as a union of two estimates: J = J_out ∪ J_in, where J_out comes from users and the market and J_in from the repository. Each estimate has its own miss rate; with independent misses, the joint miss probability is Pr[miss_out] × Pr[miss_in], below either alone. A job is complete only when its affordance set A(j) is non-empty and every a in A(j) works end to end, so coverage is checked per job, not per screen. Lifecycle jobs add an invariant: every state has a transition out or is terminal, and every transition has an authorised actor.

## SOTA synthesis

The strongest current practice combines outcome-oriented job statements, explicit lifecycle modelling for stateful objects, and traceability from job to screen to test. The owner's prompt contributes the inside-out reconciliation (model without workflow, interface without backend, backend without interface, stubs, duplicates), every actor including background processes, failure handling as jobs in their own right, and `planned` and `implied` statuses so nothing is marked working until verified.

## Contested and open questions

Whether a fixed catalogue template helps or hurts is open; PFCT rejected the prompt's fixed tables because required templates become form checking. Whether every product should be modelled as a workflow engine is contested; PFCT applies the lifecycle lens only where the domain has stateful objects. How to weigh implied jobs, which no user asked for, against evidenced ones is a judgement left to the foundation reviewer.

## Implications for design

`prompts/research.md` question 4 reconciles docs, code, interface and tests. `prompts/product.md` covers every actor, failure jobs, lifecycles, statuses, and the jobs table reconciled with screens and affordances. `target.yaml` requires `trigger` and `done`, enforced by `score`. `prompt.md` step 3 requires end-to-end coverage through the actor's real interface on normal, blocked, unauthorised and reversal paths.

## Gaps and next research

Untested on a real repository: a staged PFCT trial would show whether inside-out reconciliation finds jobs that outward research missed, and at what cost. Not checked: whether the miss estimates are independent in practice, which the union argument assumes. Worth a later look: published JTBD tooling that links jobs to analytics events, so done outcomes can be measured in production.
