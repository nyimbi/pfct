# Autopilot: sell the work: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the autopilot framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

The autopilot lens splits each step into intelligence (rules applied correctly) and judgement (taste, exceptions), asks who does it today, and moves intelligence steps to the product while keeping judgement with a person and recording it. For the protocol documents the work is maintaining them: keeping numbers, rules and citations consistent, and deciding what the kit should demand.

## Process

I read the lane's findings and migration notes (prompt changes are versioned by git and the README Decisions table), F-KIT-15 and F-KIT-25 as cited, `tests/test_pfct_check.py` `PromptBundleTest`, and the four pool rows naming autopilot. I listed the maintenance steps and classed each one.

## Analysis

Intelligence steps: restating counts, checking that a sentence matches a gate constant, noticing that a rule changed. Today a person does them, supported by a few bundle tests that assert particular strings. F-KIT-15 shows the cost: stage counts, section counts and write-root counts had drifted. These can be fully automated: render counts from the registry and fail when a mapped sentence disagrees. Human work left: choosing the rule.

Judgement steps: whether a rule should exist, whether a brief is too long, whether a lane written by a cheaper model is good. The autopilot version of this is not to decide but to record. A failing map test leaves a person to choose which side is wrong, and the choice lands in the Decisions table.

Current level for document upkeep is assisted: tests catch some drift after the fact. Target is automated checking with human judgement on rule changes. Two assumptions extend further: a shortened brief lets a cheaper model write passing lanes, and someone would pay per verdict for a hosted run. Neither has evidence, so neither is a target level. Both are recorded as experiments.

## Options considered

Weighed: letting an agent rewrite prose automatically when a constant changes (removes the judgement about which side is right); auto-approving prompt edits that pass the bundle tests (the tests cover little); the two kept automations and the two assumptions. The last pair stay outside the kept set because they rest on unmeasured behaviour.

## Considerations

Automated checks cover only mapped facts. A person can edit both constant and sentence wrongly together and pass. Outcome pricing needs a buyer this kit has never seen. A cheaper tier may pass gates while losing substance the gates cannot see.

## Outcomes

| Candidate | Verdict |
|---|---|
| Document claims generated from the registry: counts of briefs, stages, write roots rendered into prose and asserted | kept |
| Gate rule to document map: a test fails when a gate rule changes without a diff in the sentence that cites it | kept |
| A shortened lane brief lets a cheaper model write lanes that pass | assumption: experiment by running one lane on the cheaper tier and probe gate failures |
| Outcome-priced hosted PFCT runs find buyers | assumption: probe five operators on willingness to pay per verdict and test price points |

Two kept candidates automate the intelligence part of document upkeep. The two assumptions reach for autonomy at a higher level and have test plans in the pool. Nothing was rejected; unproven is recorded as assumption. Both kept items report to a person.

## Discussion

The lens cleanly divides upkeep from authorship. It offers little for J-1. The recorded-judgement half is under-developed: the kit has a Decisions table but no record linking a failed consistency check to the choice made.

Not in the pool: when the gate rule map fails, require the commit message to say which side was wrong, building that record.

## Diagram

```mermaid
flowchart LR
  a0["manual: counts typed by hand"] --> a1["today, assisted: bundle string tests"]
  a1 --> a2["target: counts rendered, gate map enforced"]
  a2 --> h["human decides which rule is right"]
  a2 -.-> a3["assumption: cheaper model writes lanes"]
  h --> rec["decision recorded"]
```
