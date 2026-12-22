# Business model patterns: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the business model pattern framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

This lens keeps the product and changes how value is created and captured, using patterns such as marketplaces, subscription and performance-based contracting. A pattern counts only where a job and a buyer support it. The kit is a method in a git repository with no revenue, and no buyer evidence exists in the files I read.

## Process

I read `00-users.yaml` (three segments, all internal to running and receiving a review), the lane's SOTA paragraph, `skills/pfct/SKILL.md` and README Quickstart. I walked the patterns that could apply to a prompt bundle and asked who pays, for what outcome, and what record would prove the outcome.

## Analysis

Value today flows from the kit to the operator as a method, then from the agent's run to the target team as a plan. No money moves and no pattern is in use.

Marketplace of prompt packs: the value is text. Buyers would pay for something they can copy after one purchase, the kit's worth is in gates and evidence rather than wording, and no buyer was observed. Rejected.

Performance-based contracting: a hosted run priced per accepted verdict. It fits the autopilot logic, because the buyer pays for an outcome and the gates give an objective acceptance test. It needs a seller who carries compute cost, so the missing token numbers (F21-1) block pricing: nobody can price per verdict without knowing cost per verdict. Kept as an assumption with a test: ask five operators about willingness to pay and price points.

Open method with paid services, subscription for updates: no evidence for either, and git already delivers updates free, so I did not pool them.

## Options considered

Weighed: paid prompt marketplace (rejected), outcome-priced hosting (assumption), support contracts and subscription (no evidence, not pooled), data as a by-product from run logs, which raises privacy and ownership questions about target repositories and has no user behind it. A pattern was pooled only when a segment in the users file could plausibly pay, and none of the three is described as a buyer.

## Considerations

Any hosted run would handle a customer's source code, which changes the security burden entirely. Gate pass is a floor, not proof of value, so pricing on it risks paying for green checks. No demand signal exists. The probe itself needs the owner's approval, since it means contacting people outside the project.

## Outcomes

| Candidate | Verdict |
|---|---|
| Paid prompt pack marketplace | rejected because no buyer evidence and the kit is a method, not a catalogue |
| Outcome-priced hosted PFCT runs find buyers | assumption: probe five operators on willingness to pay per verdict and test price points |

Neither candidate is kept. The marketplace was rejected and outcome pricing remains an assumption, which is the honest status for a model with no buyer evidence. That is a finding: the lane's value is in use by the owner, not in sale.

## Discussion

The lens added one useful dependency: cost measurement comes before any pricing. Otherwise it is weak here. Next, the five-operator probe, run only if the owner wants a commercial path.

Not in the pool: sponsorship or adoption as the value returned, measured by external repositories that complete a run.

## Diagram

```mermaid
flowchart LR
  kit["Kit"] -->|"method value"| op["Operator"]
  op -->|"run value"| team["Target team"]
  op -.->|"assumption: pay per verdict"| host["Hosted run"]
  kit -.->|"rejected: sell packs"| buyer["Pack buyer"]
```
