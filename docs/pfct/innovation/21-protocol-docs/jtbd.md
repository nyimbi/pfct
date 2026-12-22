# Outcome-driven jobs to be done: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the jobs-to-be-done framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Outcome-driven innovation breaks a job into steps, scores how well each step is served, and targets the steps that matter and are served badly. The jobs here are J-1 (a trustworthy verdict from one sentence) and J-2 (gated lanes and a plan without asking for input) from `docs/pfct/00-users.yaml`. The scores below are my judgment on a 1 to 5 scale, not survey data.

## Process

I read `00-users.yaml`, the lane's UI/UX table (J-1 is one sentence, J-2 one command per gate), `AGENTS.md` provenance rules and section 6 of `PROMPTS.md`. I counted "Done when" lines in `PROMPTS.md` and found none. I then walked J-1 and J-2 step by step and scored each.

## Analysis

J-1 steps: invoke, know what it will cost, watch it run, read the verdict, decide whether to trust it. Invoke scores 5: one sentence. Cost scores 1: nothing states it before or after with a number, and the run's own `tokens:` line reads unmeasured. Trust scores 2: P-1 is measured, with F-KIT-01 (a gate that crashed unnoticed) and F-KIT-31 (exit 0 with `_complete` missing) as past cases.

J-2 steps: load the brief, do the work, know when it is done, pass the gate, hand off. Load scores 3. Done scores 2: each brief ends with a Standard paragraph and a Do not line, but none of the 18 briefs has a line naming the command that decides completion, so the worker has to infer it from `AGENTS.md`. Pass the gate scores 4, since gates print references.

The worst served and important steps are cost, completion and trust. Each maps to one kept candidate: the spend line, the Done when line, and a verdict that says which advisory gates did not finish. The verdict item matters because an exit 0 with advisories reads as success to a person skimming, which is the exact J-1 failure.

## Options considered

Considered and dropped: a richer progress display during the run (no surface exists and the job does not ask for it); asking the operator to confirm scope before starting (violates J-1's "nothing to fill in"); a confidence percentage on the verdict, which would be an invented number. The three kept candidates each repair one low-scoring step without adding an interaction.

## Considerations

The scores are one reader's judgment and no operator was asked. The "Done when" line proves only that a command is named; a gate that does not read the deliverable would satisfy it. A long "ok, but" sentence can be skimmed. Cost visibility depends on harness metering.

## Outcomes

| Candidate | Verdict |
|---|---|
| Per-run token spend line in the RUN-LOG template, filled by the orchestrator | kept |
| Done-when line in every brief names its gate command, asserted by the bundle test | kept |
| Verdict sentence lists the advisory gates that did not run to completion | kept |

The three kept candidates are the fixes for the three weakest steps. Two serve J-2 or J-1 trust directly and one serves cost. Nothing from this lens was rejected; the dropped ideas broke the one-sentence entry and were never pooled.

## Discussion

The lens made the asymmetry clear: the kit serves invocation very well and completion criteria poorly, though the gates to define completion already exist. It is weak on jobs nobody wrote down, such as J-3, the target team executing the plan, which barely touches this lane's documents. Run next: score again after a real operator has used a run.

Not in the pool: a J-2 step score for "find the rule that applies", measured by how many files a worker opens before its first edit.

## Diagram

```mermaid
journey
  title J-1 and J-2 job steps, score is my judgment
  section J-1 verdict job
    invoke in one sentence: 5: Operator
    know the cost: 1: Operator
    trust the verdict: 2: Operator
  section J-2 lane job
    load the brief: 3: Agent
    know when done: 2: Agent
    pass the gate: 4: Agent
```
