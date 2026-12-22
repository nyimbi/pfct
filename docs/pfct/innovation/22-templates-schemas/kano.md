# Kano: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

As a generator, list the must-bes of this domain and adjacent tools and see what is missing. As a classification, sort kept candidates by reaction: absence unacceptable, more is better, or unexpected and welcome. Both uses are applied to the lane's forms and examples.

## Process

I read the lane's SOTA baseline, its Innovation analysis including the Kano column of every row, `SchemaSmokeTest`, `TemplateInvariantTest` and plan items P-301, P-307 and P-316. I counted the classes over the kept rows and checked each must-be against what exists.

## Analysis

In adjacent tools, test fixtures are loaded by tests, forms refuse to submit empty, and trackers ship example records for their states. Those are the must-bes this lens generates from.

Loading examples exists in a basic form. `SchemaSmokeTest` satisfies the letter of F22-1 and misses the presence of named files and required headings, so the must-be is only partly met. A deleted example passes while the count stays at 28 or more.

Refusing blank templates exists in the gates through substance floors, but no test proves it for each template. The canary turns a property believed to hold into one shown to hold.

A findings example covering every status is classed performance in the pool: three findings show two statuses, against six in `STATUSES`, so each added row lowers the chance of a wrong shape.

Across the pool the 29 kept rows divide into must-be, performance and delighter as the pool records them. Most of the lane is must-be and performance, which fits a layer whose best outcome is that nobody notices it. The delighters are the upgrade report, prefix ordering and the hash manifest: things a user would not ask for.

The lane's prose also calls generated example variants a delighter, while the variants row in the pool classes them as performance. I follow the table.

## Options considered

I considered classing the upgrade report as must-be, since package tools show drift routinely, and left the pool's delighter class: no current user expects it from a scaffold. I considered syntax highlighting and editor snippets as adjacent delighters and did not add them, as no job asks.

## Considerations

Kano classes should come from user reactions and here come from judgment. Delighters decay: once the upgrade report exists, its absence in another template set would be noticed. The count of 28 in the smoke test should not be read as coverage of 44 files.

## Outcomes

| Candidate | Verdict |
|---|---|
| Schema-smoke test loading all 28 schema examples, YAML parsed and Markdown heading-checked | kept |
| Blank-state canary: run every scaffold template through its gate and require the expected failure, never a pass | kept |
| Findings example set with one row per status and disposition so agents copy the right shape | kept |

The three rows credited to this lens are all checks an adjacent tool would treat as ordinary: examples under test, blank forms refused and one example per state. None of the three was rejected; each is a small, ordinary check.

## Discussion

The lens is a good filter for order of work: partial must-bes come first, and the smoke test is one. It generates nothing novel in this lane. Not in the pool: replace the count floor with an exact file list at once, which P-301 plans, as a small must-be fix that need not wait for the rest.

## Diagram

```mermaid
flowchart TB
  M["must-be: examples under test, blank refused, leakage refused"]
  P["performance: findings rows per status, tiers, error hints, size ceiling"]
  D["delighter: upgrade report, prefix ordering, hash manifest"]
  M --> P --> D
```
