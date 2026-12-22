# Wardley mapping: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the Wardley mapping framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

A Wardley map starts from a user need, chains the components that serve it, and places each on an axis from genesis to commodity. Candidates come from building on what has just become a commodity and investing where something is still in genesis. Positions are my judgment, informed by the lane's SOTA paragraph and source ids; no market survey was done.

## Process

I read the lane's architecture diagram and Integration table, `skills/pfct/SKILL.md`, the SOTA capability research paragraph, and the README Quickstart. I anchored the map on J-1, then listed operator sentence, skill packaging, prompt bundle, gate checker, evaluation harness, compiled variants and prompt-to-gate score.

## Analysis

The chain: an operator need is met by a skill entry, which loads `prompt.md`, which points to stage prompts and contract documents, which the gate checker judges.

Skill packaging is near commodity: it follows the Agent Skills specification, and `SKILL.md` is 3,122 bytes of name, description and routing. The thing to build on is that standard: emit the same body into each harness's folder layout rather than linking back to one checkout (F-KIT-34 recorded a manual symlink, and `scripts/install.sh` now automates the links).

Evaluation harnesses are now product or commodity; the lane cites src-eval-framework. PFCT owns something they do not: deterministic gates that can score a brief's deliverable. So the harness is commodity, and the prompt-to-gate-pass benchmark is the custom part. The lane's quality table says no benchmark row exists for prompt bundles as a category, which puts the score itself near genesis.

Compiled variants are custom-built, early: the spike exists, adoption is per module and on held-out wins. The prompt bundle sits between custom and product: the prose practice is common, but this corpus is specific. The gate checker is custom and is what keeps the bundle from being a commodity paste.

## Options considered

Weighed and dropped: building an own evaluation framework (the commodity exists); building a skill registry or discovery service (platform owners do that); investing in wording for its own sake, which the map places toward commodity. Single-source packaging rides the standard, and the benchmark invests where nobody publishes a number.

## Considerations

Positions move quickly; skill conventions changed within the window the lane cites, and a harness outside the modelled ones would ignore an emitted skill. A benchmark in genesis has no comparison point, so early scores mean little alone. Gate outcomes measure the mechanical floor only.

## Outcomes

| Candidate | Verdict |
|---|---|
| Prompt-to-gate-pass benchmark: replay a brief on a fixture repo and score by gate outcome | kept |
| Single-source skill packaging emitted for each harness convention | kept |

One candidate comes from using a commodity (packaging on the skills standard) and one from genesis (the benchmark). Nothing was rejected under this lens. The pool's compiled variants item sits in the map too but is credited to other lenses.

## Discussion

The map separates what to copy from what to own: the gates and the fixture score are the defensible parts, the packaging is not. It does not rank effort or value. Next, check each position against two current skill registries.

Not in the pool: publish the prompt-to-gate-pass scores with the fixture, so the genesis component gains an outside comparison.

## Diagram

```mermaid
quadrantChart
  title Value chain by evolution, positions are judgment
  x-axis "genesis --> commodity"
  y-axis "hidden --> visible to operator"
  quadrant-1 build on it
  quadrant-2 invest
  quadrant-3 own quietly
  quadrant-4 buy
  "Operator sentence": [0.7, 0.92]
  "Skill packaging": [0.82, 0.75]
  "Prompt bundle": [0.48, 0.62]
  "Compiled variants": [0.3, 0.4]
  "Gate checker": [0.35, 0.3]
  "Prompt to gate pass score": [0.12, 0.45]
  "Eval harness": [0.78, 0.18]
```
