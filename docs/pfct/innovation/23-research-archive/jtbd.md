# Outcome-driven jobs to be done: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Take the job maps behind the lane (J-1, a trustworthy verdict; J-2, gated lanes without asking; J-3, execute the plan), split the reuse job into steps, and score how well each step is served now. The scores below are my judgment on a 1 to 5 scale, not measurements.

## Process

I read 00-users.yaml for jobs and pains, the lane's UI/UX table for the reuse flow, and the research gate's failure messages. I walked the path an agent takes from needing a fact to citing it, scoring each step. No agent session was observed for the scores.

## Analysis

The reuse job has six steps. Find whether it is already archived: score 1. The only path is a repository search over 482 extracts and pages, and it decides whether P-2 (re-buying research) happens. Check it is current: 2. Dates exist, every flag says fresh, nothing computes age. Verify bytes: 5. The sha comparison runs on every gate pass. Read the passage: 3. Extracts carry locators, but of 1,073 locator lines the plan item found 634 that do not resolve to anything in the stored page, such as `Main text`. Cite it: 4. One id in a line. Repair a failure: 2. Messages name the source and the fault but rarely the command. A seventh outcome sits above all of these for J-1: knowing whether reuse actually saved anything, which scores 1 because no cost or count is recorded per topic. So effort goes to the first step first: without lookup, the excellent verification score protects evidence that is bought again. The topic table serves J-1 by showing claim count and age per topic at a glance.

## Options considered

Weighed: a search UI (the surface is Markdown read by agents, so a command is the fit); embedding search before plain lookup (kept as an assumption elsewhere); improving citation syntax (already one line, so no room). None of these moves the lowest scoring step as directly as lookup.

## Considerations

The users file marks these jobs as measured strength, but the evidence is the kit's own documents, not observed users. The satisfaction scores are mine. The eval set that would test lookup quality does not exist, so whether keyword lookup is enough is open.

## Outcomes

| Candidate | Verdict |
|---|---|
| Reuse lookup command: topic keyword returns ids, age, sha status and the located passage | kept |
| Gate failures name the source id, the failed check and the exact repair command | kept |
| Research cost ledger per run: tokens, fetches, reused ids | kept |
| Generated research index: per topic claim count, oldest source and status in one table | kept |
| Locator precision: a quote must resolve to a page or heading anchor, vague locators fail | kept |
| Archive eval set of questions with known answers from archived sources | assumption: write 20 questions, run them against the archive, probe how often the right id is found |

Each kept row raises a step scored 3 or lower, or the missing measurement. The eval set is an assumption: it is the instrument for the lookup, and nobody has written its 20 questions yet. Failure messages and locator precision both serve the repair and read steps.

## Discussion

This lens ranks lookup above freshness, which the lane's execution order does not: it puts F23-2 first. Both hold, for different users. A stale source misleads only after it is found. The lens is weak where the job is a reviewer's; how a person judges a verdict in one sitting is not decomposed here. Not in the pool: showing staleness inside lookup results as a warning the agent must acknowledge in the citation, which RESEARCH.md already asks for in words.

## Diagram

```mermaid
journey
  title Reuse job for an implementing agent
  section Find
    Know if it is archived: 1: Agent
    Check it is current: 2: Agent
  section Trust
    Verify bytes by sha: 5: Gate
    Read the located passage: 3: Agent
  section Use
    Cite by id: 4: Agent
    Repair a failed check: 2: Agent
    Know what reuse saved: 1: Operator
```
