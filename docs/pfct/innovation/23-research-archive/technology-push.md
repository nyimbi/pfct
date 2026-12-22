# Technology push: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Cross capabilities that are now practical (model judging of entailment, a second model, local embeddings, timestamping, hosted vector stores) with each step of the reuse job, and keep only crossings that remove a real pain. A crossing without a pain behind it is recorded as rejected.

## Process

I listed the reuse steps (find, check age, verify bytes, read, support the claim, cite), crossed each capability with each step, and checked each survivor against the lane's rule that intelligence in the archive is none by design. No model was run for this file.

## Analysis

The capability that changes what is possible is judging whether a passage entails a claim. The gate proves a quote is present and a finding cites a source; support is unchecked. A crude word-overlap screen in the plan item puts 92 of 319 supported findings below half coverage, which is a reason to look, not proof they are wrong. A second capability, a verifier of a different model family, covers the known single-judge failures the archive itself records in src-judge-bias (self-preference, position, verbosity), with disagreements going to a person. Local embeddings could return a passage for a paraphrased question and confirm it by sha; whether that beats keyword lookup over 482 sources is unmeasured. Hosted vector stores add a dependency for a corpus a local index can hold. Blockchain timestamps answer a tamper threat no finding shows, while git history already dates each hash. The lane states the archive is deterministic today, so any model use must write a recorded verdict that the deterministic gate then checks.

## Options considered

Weighed: a model that writes extracts (turns evidence into summary); model-assigned credibility (rejected under autopilot); a retrieval server (same objection as the hosted store). Each puts unrecorded model output into the trust chain. The gate could not check any of them afterwards.

## Considerations

Judging 319 claims costs tokens once and again whenever a passage changes; hashing the passage tells which verdicts are out of date. Two judges from one vendor lineage can agree and share an error. The synthesis mentions 29 sources, the registry has 482, so the "fits in a local lookup" argument was made at a smaller size and is worth re-checking.

## Outcomes

| Candidate | Verdict |
|---|---|
| Sentence-level check that each atomic claim is entailed by its archived extract | kept |
| Verifier ensemble: second model checks a claim, disagreement goes to a person | kept |
| Local embedding retrieval over extracts with sha-verified passage return | assumption: measure hit rate and tokens on a 20-question eval set against lookup by id |
| Blockchain timestamping of sha256 values | rejected because git history already timestamps and no finding shows tampering beyond bit-rot |
| Hosted vector store as required archive infrastructure | rejected because a hosted service adds a dependency and 29 sources fit in a local lookup |

The kept two store verdicts as data the gate can verify. Embeddings wait for the eval set. The hosted store lost on dependency and the blockchain on having no problem to solve. Entailment comes first, since the second verifier needs verdicts to compare.

## Discussion

This is the only lens that reaches support quality by mechanism rather than analogy. Its weakness is that it starts from the capability and can invent demand: the rejections show that. Not in the pool: a model pass that proposes better locators for the vague ones found by the locator check, with the gate accepting a proposal only if it resolves verbatim.

## Diagram

```mermaid
flowchart LR
  C1["capability: entailment judging"] --> J1["support the claim"]
  C2["capability: second model family"] --> J1
  C3["capability: local embeddings"] --> J2["find the passage, assumption"]
  C4["capability: hosted vector store"] --> X1["rejected, dependency"]
  C5["capability: blockchain timestamps"] --> X2["rejected, no tamper pain"]
```
