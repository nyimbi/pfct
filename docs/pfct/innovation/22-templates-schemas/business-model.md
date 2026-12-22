# Business model patterns: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

This lens changes how value is created and captured, using recurring patterns such as marketplace, subscription, freemium or licence. A pattern counts only where a job and a buyer support it. The product here is an internal kit's blank forms.

## Process

I read `00-users.yaml`, the lane's scope and integration table, and the two rejected pool rows. I walked the common patterns against the three jobs. I did no market research, and the kit has no price, buyer or usage data that I saw.

## Analysis

Value moves between three parties named in `00-users.yaml`: the kit operator who wants a verdict (J-1), the implementing agent that fills shapes (J-2) and the target team that executes the plan (J-3). Templates are how the kit hands its contract to the agent. Nothing is paid between them that the repository records.

Marketplace. Community lane templates would let others contribute domain forms. The value of a template here lies in its agreement with a gate. A third-party template either matches the gates, and then differs little from the kit's, or does not, and then forks the contract. No job asks for it.

Licence or per-template tier. This would gate access to forms. It serves none of the three jobs and works against J-1, which wants nothing to set up.

Freemium, subscription and pay per use have the same problem: no buyer is identified.

Data as a by-product. Runs could yield which sections fail most, which would improve templates. That is a feedback resource rather than a revenue model, and needs consent and collection that do not exist.

Performance-based pricing suits an autopilot that sells a verdict. That is a question for the kit as a whole, not for its blank forms.

The conclusion is that templates are a part of the product that supports value delivered elsewhere. Charging for them or opening a market in them would separate them from the gates that give them worth.

## Options considered

Beyond the two recorded rows I considered an open core split with paid exemplars for regulated domains. It has no requesting job and would leave free users with weaker examples, which works against passing gates on evidence, so I did not add it.

## Considerations

The absence of a buyer is an observation about the evidence in this repository, not proof that none exists. If the kit were offered to outside teams, contribution of templates could become a real need and should be asked again.

## Outcomes

| Candidate | Verdict |
|---|---|
| Template marketplace of community lane templates | rejected because the kit's gates are the contract and third-party templates fork it with no demand shown |
| Per-template paid tier or licence key | rejected because PFCT is an internal kit and no user job asks for it |

Both candidates were rejected, the marketplace for forking the contract without demand and the paid tier for having no job behind it. This lens therefore contributed to the pool only what was turned away. Neither rejection closes the question of outside contributors for good.

## Discussion

Recording rejections here is still useful, because it states why the templates should stay a single set inside the kit. The lens is weak for an internal component. Not in the pool: collect opt-in, content-free counts of which headings fail gates, to guide template changes by evidence.

## Diagram

```mermaid
flowchart LR
  O["operator J-1"] -->|"asks for verdict, value"| K["kit templates and gates"]
  K -->|"shape contract, value"| A["agent J-2"]
  A -->|"plan items, value"| T["target team J-3"]
  M["template marketplace, rejected"] -.-> K
  L["paid template tier, rejected"] -.-> K
```
