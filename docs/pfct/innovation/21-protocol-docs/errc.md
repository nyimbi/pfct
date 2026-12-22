# Blue Ocean eliminate, reduce, raise, create: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the eliminate, reduce, raise, create grid framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

ERRC draws the factors that products compete on and decides which to eliminate, reduce, raise or create. The competitors for a protocol bundle are pasted mega-prompts, skill packs and compiled prompt tools, which the lane's SOTA paragraph names. Scores on the canvas are my judgment from that paragraph; no competitor was run.

## Process

I read the lane's SOTA capability research and SOTA baseline, the pool rows credited to ERRC, F-KIT-28 as cited for brief ablation, and `AGENTS.md`. I listed five factors the alternatives compete on: instruction volume, wording intensity, onboarding help, gate enforcement and knowledge of cost.

## Analysis

Instruction volume. Skill packs and mega-prompts compete on how much they cover. PFCT also has it: 21 root Markdown files. The move is reduce: the brief ablation candidate deletes a sentence and keeps the deletion only if the gate outcome does not change. The assumption row puts the saving at a fifth of brief tokens, untested.

Wording intensity. Capitals and repeated warnings are a common competing factor. The move is eliminate; the lane's baseline requires policy-backed prohibitions, and the pool rejects shouting under lead users.

Gate enforcement. PFCT already leads here with checker references in 17 of 21 files (lane census). Raise it by making edits to prose measurable rather than confident.

Cost knowledge. No alternative named in the lane reports what a run's instructions cost per result. The move is create: a report of tokens by stage against gate passes. That is a factor a competitor cannot match by writing better prose.

Onboarding help. A chat wizard would raise a factor users of this kit do not need, since J-1 is already one sentence. It is the one create move that fails the test of user value.

## Options considered

Weighed: eliminate the self-review section of briefs (no evidence it is dead weight, ablation is how to find out); raise the number of worked examples (adds tokens, opposite of reduce); create a cost report; create a wizard. The report and the ablation survived, the wizard was rejected for adding an interactive step, and the one-fifth figure stays an assumption to be measured.

## Considerations

Ablation needs a repeatable fixture, and only small repeat counts are affordable, so noise can mark a necessary guard as droppable. The report needs the token line filled. Competitor positions on this canvas are inferred, so "create" means absent from what the lane named, not absent from the market.

## Outcomes

| Candidate | Verdict |
|---|---|
| Brief ablation: delete each sentence, keep it only if the gate outcome changes | kept |
| Prompt economics report per run: tokens by stage against gate passes | kept |
| Onboarding chat wizard for operators | rejected because J-1 is already one sentence and a wizard adds an interactive step |
| Brief ablation removes at least a fifth of brief tokens with no gate change | assumption: measure token count and gate outcome on three briefs before adopting |

Two kept candidates sit in reduce and create. The wizard is the rejected create move. The fifth-of-tokens claim is recorded as an assumption because nothing has measured it; adopting it as a target first would push deletions before the evidence.

## Discussion

ERRC is useful for making "less prose" a deliberate value move rather than tidying. It has little to say about correctness. Its weakest part here is the canvas itself, built without running alternatives. A next step is to score two real skill packs on these five factors.

Not in the pool: eliminate duplicated kernel text across `prompt.md` and `AGENTS.md`, pending a check of which copy the gates read.

## Diagram

```mermaid
flowchart TB
  subgraph E["eliminate"]
    e1["shouted warnings"]
  end
  subgraph R["reduce"]
    r1["brief tokens by ablation"]
  end
  subgraph U["raise"]
    u1["evidence behind each prose edit"]
  end
  subgraph C["create"]
    c1["cost per gate pass report"]
    c2["setup wizard, rejected"]
  end
```
