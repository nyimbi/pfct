# Business model patterns: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Go through how value could be created and captured (open repository, local first with metered escalation, data as a by product, add on packs) and keep a pattern only where a job and a buyer support it. PFCT ships as a repository; I found no revenue model and invent none.

## Process

I read `AGENTS.md` around compiled prompts, the README run section, `run_spike.py` defaults and the lane security contract. I considered the value that moves between kit maintainer, operator, target team and model provider. I listed what each party gives and receives, then tested each pattern for a named buyer and job.

## Analysis

The value here is trust, paid for in compute and operator time. The maintainer spends hours of local inference and labelling; the operator of a target run receives a prompt; the target team receives findings whose severity they act on.

Data as a by product: each run's findings become candidate cases. That value flows back to the maintainer only if targets share them, and there is no channel for that; `mine_cases.py` reads a repository the user points it at.

Local first with escalation: the default endpoint is on 127.0.0.1. A hosted compiler would spend money and send fixtures and any mined findings off the machine. So hosted is an explicit choice, recorded.

Traceability: a target team should be able to ask which model and which prompt form produced a severity. The RUN-LOG already requires `model:` and `prompts:` lines, and the `verify` gate checks that the labels are present. It does not check that `compiled(<family>)` corresponds to any compiled file or adoption. Linking them completes the chain that gives the value.

Selling prompt packs has a supply (compiled text) and no evidence of demand, and the current packs would be a copy of the prose and a losing review prompt.

## Options considered

- Link compile provenance to the run record (kept).
- Hosted frontier compiler by default (rejected).
- Sell prompt packs (rejected).
- Contribution of mined cases back upstream. Not in the pool; needs consent and redaction. The test for each was whether a job and a buyer in the repository support it.

## Considerations

Model names in RUN-LOG are free text, so matching can pick the wrong family. Mined findings can carry sensitive details of a target repository, which any sharing pattern would have to handle first. No buyer interview or usage count exists, so demand claims stop at what the files show.

## Outcomes

| Candidate | Verdict |
|---|---|
| Compile provenance linked to the RUN-LOG model record of each target run | kept |
| Hosted frontier model as default compiler | rejected because local-first is the stated default and spend plus data egress need an explicit operator choice |
| Sell compiled prompt packs per model | rejected because PFCT ships as a repository and no source shows buyers for prompts |

Only the pattern that strengthens trust in an existing run record survived. The hosted default lost on spend and data egress. Prompt packs lost for lack of buyers. The traceability row is kept because it needs only two strings that already exist: the model line and the prompt form.

## Discussion

The lens mainly served as a check against doing more than the component needs. It is weak for an open internal tool. Not in the pool: an opt in way for target teams to donate confirmed, redacted cases, which would address the fixture supply limit that every other lens ran into.

## Diagram

```mermaid
sequenceDiagram
  participant M as Maintainer
  participant S as Spike
  participant R as Target run
  participant T as Target team
  M->>S: compute and labels
  S->>R: prompt text plus provenance, the value
  R->>T: findings with model and prompt record
  R-->>M: mined cases, only if the user points the miner at them
```
