# Morphological analysis: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the morphological analysis framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Zwicky's method lists the parameters of a solution and their values, removes pairs that cannot coexist, and reads the surviving combinations for unused ones. The solution here is how protocol text is delivered and resumed. Five dimensions with three or four values each give a few hundred combinations, so I pruned by incompatible pairs rather than listing them all.

## Process

I read `skills/pfct/SKILL.md`, the README Quickstart, the lane's requirement 16 (versioning by git and decision records), `prompt.md` on compiled modules and resuming, and F-KIT-34. I chose the dimensions, listed values present or plausible in this kit, then marked incompatible pairs.

## Analysis

Dimensions and values. Trigger: operator sentence, restart, scheduled check. Actor: coordinator, worker, reviewer. State source: chat, files with gate verdicts. Packaging: one source emitted per harness, hand-linked copy, forked copy per model. Version identity: git history, numbers inside documents.

Incompatible pairs: restart with chat as state (nothing survives); forked copies with a single bundle test suite that must pin one text; hand-linked copy with a portable setup (F-KIT-34 recorded it breaking); in-document version numbers with versioning already by git, which would give two identities that can disagree.

Unused combinations that survive: restart, worker, gate verdict as state. That is a brief that begins by checking its own gate and skips if it passes, so only failed work is redone. And: one source, many harness outputs, which the current skill does not yet do; today `scripts/install.sh` and the README instructions symlink one checkout into each harness folder.

The pruned values are the two rejected rows. Forked copies solve a real need (per-model wording) with a form that diverges silently; compilation from one source is the safe variant and sits in the trends lens.

## Options considered

Weighed: scheduled trigger with reviewer actor (a periodic review of the bundle, not pooled because no evidence of need); forked copies per model (rejected); version numbers in documents (rejected); the two kept combinations. Each rejection is a pair that cannot coexist with a constraint already chosen.

## Considerations

The dimensions were chosen by me, and a different set would surface other gaps. Pruning removes impossible combinations, not bad ones, so survivors still need evidence. A resume based on gate verdicts inherits every blind spot of the gate. No cross-consistency matrix was recorded beyond the four pairs named here.

## Outcomes

| Candidate | Verdict |
|---|---|
| Resumable lane packets: every worker brief starts with skip-if-gate-passes, so a restart redoes only what failed | kept |
| Single-source skill packaging emitted for each harness convention | kept |
| Version numbers inside documents | rejected because versioning is by git and the README Decisions table, and numbers drift |
| Per-model forked copies of every document | rejected because forks diverge silently, so compilation from one source is the safe form |

Two kept combinations fill empty cells and two rejected values are cells that break a standing rule of the kit. The method mostly confirmed the pool rather than surprising it, which suggests the design space here is narrow. Both kept cells are testable.

## Discussion

The method made incompatibilities explicit, especially versioning. It is heavy for a small design space. Next, add a cost dimension (who pays for the tokens) and re-prune.

Not in the pool: a scheduled consistency run of the bundle tests in the same place the quickstart check runs.

## Diagram

```mermaid
mindmap
  root((dimension))
    dimension trigger
      operator sentence
      restart
    dimension actor
      coordinator
      worker
    dimension state
      chat, pruned
      gate verdict files
    dimension packaging
      one source per harness
      forked per model, pruned
    dimension version
      git history
      numbers in text, pruned
```
