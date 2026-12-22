# Autopilot: sell the work, not the tool: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

The lens asks, for each step, whether it is intelligence (rules applied correctly) or judgement, and who does it today. Intelligence steps move into the product; judgement stays with a person or agent and is recorded. Here the worker is the running agent and the product is the engine.

## Process

I listed the verification steps from the lane's task flow and EXECUTION-related code in `execution.py`, read `check_execution` to see what is taken on the agent's word, and classed each step. I read `run_phases` for what the engine already decides about ordering.

## Analysis

**Intelligence, still done by the agent.** Re-running an item's verification command and comparing the exit code with the claim: `execution.py` contains no subprocess call, so the claim is accepted if it has the right shape. Working out which command to run next after a failure: partly done by the phase frontier, not for the other 16 gates.

**Intelligence, done by the engine.** Structural checks, commit sha resolution, fingerprints, and re-running finding `verify_cmd` lines in `recheck`. So the engine already re-executes claims about findings and does not for done items.

**Judgement, stays outside.** Whether a lane is insightful, whether a finding should close, whether a rejected candidate was rightly rejected. A passing command is evidence for closing, not the decision.

The target level is: the engine does the re-execution and the routing, the agent repairs, and a reviewer (a person or a fresh agent) keeps the judgement calls with their reasons written down. Jumping further, by letting a model decide verdicts or letting a pass close a finding, hands the unverifiable part to the party being checked.

## Options considered

Weighed: full autofix of failures (the `fix` command already repairs shapes, content repair is judgement), a model judge as gate, automatic closure of findings, and a plain `next` command. Only the last and the re-execution gate move work without moving authority.

## Considerations

Re-running a test suite is slow and may be flaky, and it needs a clean tree at the claimed commit. The current command grammar refuses interpreters, so `python3 -m unittest` cannot run through it; the re-execution row needs a second, narrower grammar for test runners.

## Outcomes

| Candidate | Verdict |
|---|---|
| Execution gate re-runs the done item's verification command and compares exit code with the claimed one | kept |
| `next` subcommand prints the one unmet gate and the exact command to run | kept |
| Model-reviewed advisory sidecar that comments on lane quality beside deterministic verdicts | assumption: probe agreement against held-out human verdicts and check judge bias per src-judge-bias before any use |
| LLM judge replacing structural gates | rejected because verdicts must be deterministic (requirement 1) and judges carry bias (src-judge-bias) |
| Auto-closing findings when recheck passes | rejected because closing a finding is a review judgement, not a command exit |

The two kept rows move pure rule-following into the engine. The sidecar waits on evidence. The replacing judge and auto-closing were rejected because each moves a judgement step to automation that cannot show its work deterministically.

## Discussion

This lens found the sharpest asymmetry in the lane: findings are re-checked, done items are believed. The lane's theory table treats evidence fields only as a structure problem.

**Not in the pool:** record every waiver of a re-execution mismatch with its reason, the data that would justify more autonomy later.

## Diagram

```mermaid
stateDiagram-v2
  state "agent claims exit=0" as L1
  state "engine re-runs and compares" as L2
  state "engine names next command" as L3
  state "human or reviewer keeps judgement" as H
  [*] --> L1
  L1 --> L2 : target
  L2 --> L3 : target
  L3 --> H : close finding, waive, rate quality
```
