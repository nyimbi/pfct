# Business model patterns: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Ask how the archive creates and captures value, walk recurring patterns (metering, network effect, crowdsourcing, paid access) and keep one only where a job and a buyer support it. Value here is measured in saved fetches and tokens, not money.

## Process

I identified the parties (operator, agent, maintainers, publishers, other repositories), traced what passes between them, and tested each pattern against the lane's jobs and RESEARCH.md's paywall and archive rules. No pricing research was done for this file. Parties and flows are my reading.

## Analysis

The kit sells nothing, so capture means value kept by the user: fewer tokens and fewer repeated fetches. Metering fits: a ledger of tokens, fetches and reused ids per run makes the saving visible, and the lane text calls reuse the largest token saving in long runs without a number behind it. The registry shows four bursts of fetching (29, 119, 105 and 219 sources on 10 to 13 December) with no record of what each cost. Network effect fits weakly: a shared sha-addressed store gains value with each contributing repository, but there is currently one. Crowdsourcing fails because foreign entries could not be held to the kind ceilings the registry relies on, and 13 existing rows already exceed them without any check in the research gate. Paid access fails against the rule that paywalled material is excepted and caps the claim at `reported`; buying access would put content in the repository that licences may forbid keeping.

## Options considered

Weighed: subscription and freemium (nothing to subscribe to); data as a by-product (the override log could become training data for judgement, which belongs to the autopilot lens). Neither has a party on the other side of the exchange who would pay or benefit.

## Considerations

Token counts may not be exposed by the harness, so the ledger needs a stated reason for a null. A cost column that is mostly empty would measure fetches while claiming to measure cost. No buyer was interviewed. A ledger nobody reads captures no value.

## Outcomes

| Candidate | Verdict |
|---|---|
| Research cost ledger per run: tokens, fetches, reused ids | kept |
| Cross-repo shared archive: sha-addressed store that other repos link into | assumption: probe with two repos and measure how many ids the second run reuses |
| Public crowd-sourced source registry | rejected because foreign entries cannot be held to kind ceilings and no source shows demand |
| Paid access to paywalled sources | rejected because it contradicts the paywall rule that caps claims at reported strength |

Metering became the ledger. The network effect stays an assumption until two repositories are tried. The other two lost on trust control and on the paywall rule. Only the ledger can be built and tested inside one repository today, which is why it alone is kept from this lens.

## Discussion

This lens says the archive's economics are internal, so the important artefact is a number the operator can read. It offers little beyond that. Not in the pool: reporting avoided fetches next to tokens, which needs no token data at all and would work on a harness that exposes none.

## Diagram

```mermaid
sequenceDiagram
  participant Agent
  participant Archive
  participant Web
  participant Operator
  Agent->>Archive: look up source by id
  Archive-->>Agent: passage, value is a fetch avoided
  Agent->>Web: fetch only what is missing
  Agent->>Archive: record reused ids and tokens
  Archive-->>Operator: value per run from the cost ledger
```
