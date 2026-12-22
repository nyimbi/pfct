# Autopilot: sell the work, not the tool: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Split each archive task into intelligence (rules applied correctly) and judgement (when to make an exception, how much to trust). Automate the first to completion, keep the second with a person or named reviewer, and record every such decision. The benchmark is the agent or person doing the sweep by hand today.

## Process

I listed the archive's recurring tasks from RESEARCH.md and the gate, marked each intelligence or judgement, noted who does it now, and read the sweep wording and the override-related plan items. No refresh or sweep was run for this file.

## Analysis

Intelligence: hashing, checking quotes, recomputing staleness from dates and re-fetching pages. Today the gate does the first two; staleness is a person's typed flag and refresh is a person re-fetching each page. The first sources go stale on 2027-06-08 by the plan item's reckoning (17 vendor, vendor_blog and press sources fetched 2026-12-10), and there is no scheduler, so the workable autopilot is a printed packet an agent executes at run start. Judgement: credibility and whether two sources disagree. These need a record. Thirteen rows score above their kind's ceiling, for instance a vendor blog at 0.55 against a ceiling of 0.35, and the research gate never reads credibility, so no reason for any of them is on file. A log entry per change turns each exception into data. A verifier ensemble follows the same split: two models do the intelligence, a disagreement is judgement and goes to a person. Replacing kind ceilings with unseen model scoring would remove exactly the human-readable rule that makes the trust root auditable.

## Options considered

Weighed: a daily cron (rejected from the inversion side); auto-applying refreshed bytes (changes evidence under a cited claim, so the agent files a finding instead); letting agents override scores silently. All three remove the record that makes autonomy safe. Caution wins.

## Considerations

A refreshing agent may store a block page and report drift that is not real, so it must compare passages and record the fetch outcome. Levels of autonomy depend on trust in the records; with no eval data yet, the target stops short of acting without review.

## Outcomes

| Candidate | Verdict |
|---|---|
| Scheduled refresh agent re-fetches stale sources, reruns quote checks and files a finding on drift | kept |
| Override log: every human or agent change to a credibility score is stored with its reason | kept |
| Verifier ensemble: second model checks a claim, disagreement goes to a person | kept |
| LLM-only credibility scoring replacing kind ceilings | rejected because judge bias evidence makes unseen scoring untrustworthy for a trust root |

The split gives the shape of each kept row: agent does the fetch, gate does the check, person rules on disagreement and override. LLM-only scoring lost on the archive's own judge-bias evidence. Nothing here lets an agent change evidence or a score without leaving a trace.

## Discussion

The lens clarified that the refresh candidate is safe only because it files a finding and changes no evidence. It is weak on who reviews in an autonomous run, where the "person" may be the operator who was promised no mid-run questions (AGENTS.md, J-2), so the disagreement queue must be non-blocking. Not in the pool: a rule that an agent may refresh but never raise credibility.

## Diagram

```mermaid
stateDiagram-v2
  [*] --> Manual
  Manual: human types stale flags and re-fetches pages
  Gated: gate computes age and logs overrides
  Packet: agent refreshes from a packet and files drift
  Judged: human rules on disagreements and overrides
  Manual --> Gated: current to target
  Gated --> Packet
  Packet --> Judged
  Judged --> Gated: decision recorded
```
