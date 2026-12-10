# Synthesis: protocol documents

## Executive synthesis

The prompt bundle is consistent with its gates after the F-KIT-25 repairs; its remaining gaps are measurement gaps (token spend, skill activation), not wording gaps, and both are closable inside this domain without touching the checker.

## Problem framing

How an autonomous agent is instructed with contracted verifiability but without token economics or discovery evidence. Rejected framings: one mega-prompt (hides structure) and prose-only distribution (hides from skill registries).

## Historical context and evolution

Prompting moved from single-turn craft to context engineering to compiled artifacts. Skill packaging (2025-2026) added progressive disclosure as the distribution answer. PFCT's bundle now spans all three eras deliberately: prose source, skill entry, compiled variants pending measurement.


The bundle's shape records three eras layered deliberately: hand-written briefs from the manual era, bundle tests added after F-KIT-25 showed prose counts drifting from the CLI, and the skill entry point added when skill-capable harnesses became the distribution surface. Each era's artefact still carries its era's failure mode, which is why the two open findings are era-specific: token accounting belongs to the compiled-prompt era and has no field, and activation evidence belongs to the skill era and has never been observed in a crowded registry.

## Theoretical underpinnings

Instruction precedence is a lattice (contract > brief > referenced doc > evidence content), and token cost obeys C = Σ tokens × price per model tier, which is why per-lane spend recording (F21-1) is a correctness issue for routing decisions, not bookkeeping.


Formal statement: instruction precedence is a lattice order (contract > brief > referenced document > evidence content), and token cost obeys C_run = Σ_lanes (tokens_in + tokens_out) × price_tier(lane), so a 1,000-token saving in a brief reused by 15 lanes is worth 15,000 tokens per run, which is the arithmetic that makes F21-1 (recording per-run spend) a routing-correctness input rather than bookkeeping. Skill discovery adds a second identity: discovery cost per skill is O(1) metadata (name plus description, at most 1,024 characters under the specification) regardless of corpus size, so activation cost is paid only on match, formally Σ_skills metadata = O(#skills) while body loading is O(1) per activation. Both identities are stated here so the plan items can be checked against them arithmetically.

## SOTA synthesis

Frontier: compiled per-model prompts with measured deltas. Common: hand-tuned prose pasted per session. PFCT is between: prose source, bundle-tested today, compilation measured but not yet adopted.


Current skill and harness practice (archived specification and harness analyses) converges on three properties this bundle already has: trigger-rich descriptions stating what and when, progressive disclosure from entry point to detail, and evaluation by gate outcomes on fixtures rather than author confidence. The divergence is measurement maturity, not form: compiled variants exist as a spike with baselines measured (severity held-out 0.9375) and optimizer deltas pending, while prose remains the shipped form. Common practice of one pasted mega-prompt per session is what `PROMPTS.md` brief decomposition was built to replace, and the bundle tests are the enforcement that replacement happened.

## Contested and open questions

Whether compiled variants beat prose on held-out PFCT fixtures (attempt 3), and whether skill descriptions trigger reliably in crowded registries. Settling evidence named in the lane findings.

## Implications for design

Add the tokens line to the run record (F21-1) and a recorded activation check per harness upgrade (F21-2); keep prose as fallback until compiled deltas are measured.

## Gaps and next research

Re-review when optimizer results land and at every harness major upgrade for activation behaviour.


Unsettled empirically: compiled-versus-prose deltas per brief on held-out fixtures (awaiting the in-flight optimizer attempt), skill activation accuracy among dozens of installed skills, and per-lane token spend distribution, which cannot be estimated from this run because no lane recorded it. Next research hook: after F21-1 lands, one full run with tokens lines filled converts all three gaps from argument into data; until then every economics claim in this domain is labelled provisional in the lanes that make it.
