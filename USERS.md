# Users: who hurts, doing what

A PFCT run that never identifies its users reviews a system for nobody. Core jobs in intake say what the product does; they do not say who struggles, where, or why it matters. This file defines the user research Phase 0 owes before any domain lane claims a job is ergonomic, a feature is table stakes, or an innovation is worth building.

## Output

`docs/pfct/00-users.yaml` (shape in `schemas/users.example.yaml`), narrated in `00-inventory.md`. Produced in Phase 0, from repository and production evidence only: this kit runs no interviews and invents no personas. Where evidence is thin, the strength field says so and the claim is capped accordingly.

```yaml
segments:
  - id: support-ops
    name: "support operators"
    evidence: "role guard requireRole('support') in apps/web/lib/auth.ts:12; nav group 'Support' in app/(console)/layout.tsx"
    strength: measured
jobs:
  - id: J-1
    segment: support-ops
    job: "refund a duplicate charge without finance help"
    entry: "order page, Refund button"
    evidence: "route apps/web/app/api/billing/refund/route.ts; 611 refunds in 30d (ev-2026-12-10-002)"
    strength: measured
pains:
  - id: P-1
    job: J-1
    statement: "nightly refunds cannot be attributed, so reconciliation is manual"
    evidence: "221 billing.refunds rows with operator_id IS NULL (session query)"
    strength: measured
accommodations:
  - segment: support-ops
    need: "keyboard-only operation of the refund flow"
    evidence: "no focus outline on confirm dialog (lane 20 UI/UX analysis)"
    strength: measured
```

## Where segments come from

Derive segments from evidence, in this precedence, and cite the rung used per segment:

1. **Authorization model**: roles, groups, and permission names in code and schema (`requireRole`, role enums, membership tables). Operators, admins, tenants, and end users are distinct segments only if the model treats them distinctly.
2. **Surfaces**: nav groups, app shells, portals, and API client types (public API consumers are a segment when keys/scopes exist). Third-party agents are a segment when the product exposes — or its benchmarks expose — a machine interface (API, MCP server, CLI, event stream): record the agent segment with the delegating user as principal, its jobs (discover, act, ask, be audited), and the evidence rung that shows the interface exists.
3. **Production distributions**: `source`/`actor_type` columns, user-agent or client breakdowns where lawfully queryable read-only, job identities in audit tables.
4. **Repository artefacts**: docs addressed to a reader, issue templates, support macros, onboarding flows. Weakest rung; a persona written only from README prose is `inferred` at best.

A segment with no evidence at any rung is not written down. Flavour personas ("busy founders who love speed") are the exact failure this file exists to prevent.

## Jobs, pains, and their evidence

Jobs use the jobs-to-be-done form: a progress statement in the user's terms ("refund a duplicate charge without finance help"), tied to an entry point that exists in the product. Intake's core jobs are the starting set; Phase 0 refines them per segment and may add jobs the intake pass missed, recording why.

Pains are where a job currently costs the user: steps, errors, workarounds, missing attribution, inaccessible states. Evidence, strongest first: production distributions showing the pain at scale (null operators, abandoned flows, repeated error states), code artefacts that encode the workaround (manual matching scripts, spreadsheets-in-repo, TODOs naming the gap), support/issue artefacts in the repository, then inference from a missing state (no empty state on a list users must scan). A pain found by none of these is searched-for and recorded as a negative result in the inventory narrative ("searched onboarding docs and error states for J-2; no pain evidence"), never asserted from empathy.

Strength caps what downstream may claim: a `leads` or ergonomic `pass` verdict resting on an `inferred` job is theatre; a capability justified only by an unevidenced pain belongs in the backlog as `optional` with the deferral reason naming the missing evidence.

## Accommodations

Record, per segment, the accommodations the product must support and the evidence each needs work: keyboard operation, screen-reader semantics, reduced motion, zoom and 320px reflow, plain-language errors, and language/locale coverage. These feed the per-domain UI/UX analysis and lane 19; they are requirements with evidence, not a checklist copied from WCAG's introduction.

## Who consumes this

- `DISSECTION.md`: `user_impact` scoring reads core-job entry points from here; UI reconciliation (rung 4) groups surfaces by segment.
- Domain lanes: the UI/UX analysis is organised by segment and job; innovation analysis starts from `pains`, by id.
- `QUALITY.md`: ergonomic measurement counts interactions per job defined here; a job nobody can enter is not ergonomic at any interaction count.
- `CAPABILITY.md`: a differentiating claim needs a pain or a market frontier behind it; "innovative" with neither is a preference.

## Anti-patterns

- Personas invented from the README's marketing copy, with adjectives instead of evidence.
- Jobs restated as features ("use the refund API") instead of progress statements ("refund a duplicate charge without finance help").
- Pains asserted for users the product does not have (end-user frustrations on an internal tool whose only segment is operators).
- Accessibility needs listed generically with no surface, measurement, or segment attached.
