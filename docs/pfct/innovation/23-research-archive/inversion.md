# Inversion and pre-mortem: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Ask what would make this archive fail its users worst, trace each failure to a cause and turn each cause into a counter. Then imagine the archive abandoned a year from now and ask why. A counter counts only if the failure it targets could be provoked on purpose.

## Process

I wrote failures from the two findings, F-KIT-38 (the gate checked quotes against the wrong document) and F-KIT-31 (completion depended on agent diligence), then traced causes in the research gate and matched counters to pool rows. I did not inject any fault into the archive myself.

## Analysis

The worst failure is a gate that passes while the evidence is wrong. F-KIT-38 shows it happened: a source with a missing extract was checked against the previous source's quotes. The counter is fixtures that must fail: a flipped byte, a missing quote and a quote taken from another document. The existing tests do not pin those three, according to the plan item. Second failure: a session dies in stage 6 and the next one restarts from nothing, because stages 1 to 3 leave no file. Counter: stage checkpoints. Third: two lanes rest on opposite facts and neither knows. The ledger has 11 contradicted findings, and the plan item found none records what it contradicts. Counter: surface opposed pairs. Fourth: claims quietly outlive their sources. A count of claims resting on stale sources would size the problem, but it reads zero until something ages. In the abandonment story, the archive is too heavy to clone and nobody reads the freshness warnings. A daily cron would not fix the second, since no scheduler exists here.

## Options considered

Weighed: redacting credential-shaped strings in raw vendor pages (edits evidence; F-KIT-16 already exempts raw files from the secrets scan); a mandatory daily freshness job; blocking the gate on any stale source (punishes age rather than unverified reliance). Each would either alter evidence or depend on machinery the kit lacks.

## Considerations

Canaries tied to exact message text can pass for the wrong failure, so each must match its intended reason. A contradiction filter based on word overlap will produce false pairs. An abandonment story is imagined; no user has left. Surfacing also needs a person with time to read the queue.

## Outcomes

| Candidate | Verdict |
|---|---|
| Gate canary fixtures: flipped byte, missing quote and wrong-document quote must each fail the research gate | kept |
| Stage checkpoints for the nine deep-research stages so a dead session resumes at stage n | kept |
| Contradiction surfacing: claims citing opposed sources are flagged for the ledger | kept |
| Stale-claim impact count: how many KC claims rest on sources past their half-life | assumption: measure on the current 24 claims once half-lives exist |
| Redact credential-shaped strings inside raw vendor pages | rejected because raw bytes are immutable and F-KIT-16 already solved it with a raw exemption |
| Mandatory daily freshness cron | rejected because the kit has no scheduler and its CI never ran, so gate-time computation replaces it |

Canaries, checkpoints and contradiction surfacing answer observed or plainly reachable failures. The stale-claim count is an assumption because it has no data yet. Redaction lost to immutability, the cron to F-KIT-29 (CI that never ran). Each counter has a first test that provokes its failure.

## Discussion

Inversion was the lens most tied to real kit history, and that makes it backward-looking. Not in the pool: a canary for the freshness rule itself once it exists, a row dated far enough back that the gate must flag it, so a silently disabled age check is noticed.

## Diagram

```mermaid
flowchart LR
  F1["failure: gate passes wrong evidence"] --> C1["cause: checks never seen to fail"] --> K1["counter: canary fixtures"]
  F2["failure: session dies mid research"] --> C2["cause: early stages leave no file"] --> K2["counter: stage checkpoints"]
  F3["failure: opposite claims coexist"] --> C3["cause: no opposes link"] --> K3["counter: surface contradictions"]
  F4["failure: claims outlive sources"] --> C4["cause: age never computed"] --> K4["counter: impact count, assumption"]
```
