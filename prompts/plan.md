# Plan brief

Use this after the target is judged sound and its checks are written, before changing product code. The target says what the product must become; the plan says how to get there in an order that is cheap, safe and never leaves the product worse.

## 1. Understand the whole change first

Read every failing check, every job in `target.yaml`, the target architecture and the design direction together. Every censused form (aim.md) whose invariant fails, every document defect (document-evaluations.yaml, prompts/document.md — grouped by shared evidence gap or section so one sourced fix closes every claim it touches), every page defect (page-evaluations.yaml, prompts/page.md — grouped by shared pattern/component so one item fixes all pages it touches), every hot path or trust boundary (aim.md) whose performance or security invariant fails, and every adopted affordance (aim.md per-page lists, design.md 5b) appears in the plan — affordances grouped by their shared component/pattern so one item builds the affordance system once for all pages, with per-page adoption traced to it — grouped by shared form groundwork (component, token, or pattern fix) when several forms share a defect class — with each item naming the form ids it fixes; a failing form, hot path, or trust boundary with no item is a plan defect the reviewer in section 6 must name. Security items carry their severity and go early in dependency order; performance items name the cardinality and budget they restore. Then read the code each of them touches. Do not plan item by item: the most expensive mistakes come from building the third feature on a foundation the first two bent out of shape.

## 2. Find the shape

Before listing work, find what the requirements share:

- the data models, services, interfaces and design tokens several jobs need, so each is designed once, for all of its users;
- the architecture moves in `target.yaml` that make later work easier, and the code that must move for them — including every remove/merge disposition from the architecture inventory, planned as its own item (prove it unreferenced, delete, suite green) or a recorded keep with the evidence that survives review;
- the existing code that is in the way, and whether to change it, wrap it or replace it.

For each piece of shared groundwork, consider at least two designs and choose the one that serves the most requirements with the least change. Record the alternatives and why they lost.

## 3. Order by dependency, then by value

Draw what depends on what. Within that order, bring the most important user value forward as far as its dependencies allow: a user should feel the product getting better from the first milestone. Put the riskiest unknowns early too, so a surprise changes the plan while it is still cheap to change.

## 4. Cut it into milestones

Each milestone is a set of items that, once done, leaves the product working and better than before: every check that passed still passes, the full test suite passes, and a user can do something they could not do before. A run that stops after any milestone is still a success. If a change cannot be split that way, find the way: build the new path beside the old one, switch, then remove the old.

## 5. Specify each item

For each item, write enough that another engineer could build it without asking you:

- the checks and requirements it satisfies, and the evidence behind them;
- the approach, and the alternatives it beat;
- the code it changes or adds, by path, and the interfaces it creates or alters;
- data and schema changes, with the migration, how existing data is carried over, and how to roll it back;
- the tests that will prove it, written before the code, and for a new capability, how its results will be compared with the published results of its state-of-the-art method;
- what could go wrong (security, data loss, performance, users mid-task when it ships) and what prevents it.

Spend the detail where the risk is. A copy fix needs a line; a migration of production data needs a page. And spend it intelligently: an item that leaves a consequential nuance to the implementer — an edge case nobody reasoned through, an unpriced dependency, a boundary without its abuse case — is unfinished planning, however tidy its formatting. The plan's job is to have thought, not merely to have listed.

## 6. Get it reviewed

Give a fresh agent this brief, `docs/pfct/plan.md`, `target.yaml`, `catalog.md`, `invariants.yaml` and the repository, and nothing else. It judges:

- **Would it work?** If every item is built as written, does the target follow? Which check, or which feature the catalog says this run will deliver, does no item address?
- **Is the shape right?** Is the shared groundwork the right groundwork, designed for all its users? Would a different decomposition make later work cheaper? Does every inventory disposition (keep/remove/merge/extract/replace) trace to an item or a recorded reversal, and does any diagram in `docs/pfct/diagrams/` disagree with the code it depicts?
- **Is it safe?** Does every milestone leave the product working? Can every migration be rolled back? Is anything that moves money, machinery or permissions changed without a test written first?
- **Is the order right?** Does user value arrive early, and do risky unknowns get resolved early?

It records `plan` in `docs/pfct/review.yaml` with `verdict` (`sound` or `not yet`) and `why`, specific enough to act on. Revise until it is `sound`. The moment the plan is sound, leave the implementing agent its prompt: run `pfct-check handoff --root .`, which generates `docs/plans/pfct/IMPLEMENTATION-PROMPT.md` from plan.yaml (items, exit tests, branch, rules) — never hand-write or hand-edit it; regenerate after any plan change. The `plans` gate fails a stale or missing handoff, so a run that stops before execution still leaves the next agent a complete, current assignment.

## 7. Keep it true

The plan is a working document, not a contract. When building shows that part of it is wrong, stop, revise the plan, record in it what you learned and what changed, and get the changed part reviewed if it alters the shape or the risk. Never push on with a plan you know is wrong, and never quietly improvise around it.
