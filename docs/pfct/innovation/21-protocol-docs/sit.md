# Systematic Inventive Thinking: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the SIT templates framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

SIT stays inside the product's existing parts and applies five patterns: subtraction, division, multiplication, task unification and attribute dependency. Its parts here are sentences, briefs, documents, gates and their citations. Each pattern was applied to each part, and a result was kept only where it names something a gate or test could check.

## Process

I read sections of `PROMPTS.md` (brief 6 in full, the list of 18 section titles), `AGENTS.md`, `prompt.md`, the bundle test class `PromptBundleTest` in `tests/test_pfct_check.py`, and the pool rows crediting SIT. I then ran the five patterns in turn over sentences, briefs and gate rules.

## Analysis

Subtraction: remove a sentence and see if outcomes change (ablation). Remove most of `AGENTS.md` to one page: tables that gates read go too, so it reopens F-KIT-25. Remove the bundle for one mega-prompt: a unification that destroys progressive disclosure.

Division: split scope out of the brief into a manifest of file and line ranges loaded by reference. Splitting the single skill into one per phase is the same pattern taken too far, giving thirteen competing descriptions while activation is still unmeasured (F21-2).

Multiplication: keep a second copy of an edited brief and run both on a fixture, reporting the gate delta in the commit.

Task unification: the Standard paragraph of a brief gains a second job by naming the gate command, so the quality statement and the check are one place. `PROMPTS.md` currently has none.

Attribute dependency: tie a document sentence to the gate constant it quotes, so changing the rule without the prose fails a test. Today `PromptBundleTest` asserts selected strings only.

The fifth-of-tokens assumption is what ablation would test.

## Options considered

Three rejected options came from this lens: one page `AGENTS.md`, one mega-prompt, and a skill per phase. Each is a pattern applied without the closed-world check that the removed or split part still does its work. Five kept items each leave the existing structure and add one check.

## Considerations

Ablation and shadow runs both need a fixture and repeated runs; with one fixture only one brief is measured. A gate rule map covers only rules listed in it. Attribute dependency between code constants and prose needs a marker that writers can forget.

## Outcomes

| Candidate | Verdict |
|---|---|
| Brief ablation: delete each sentence, keep it only if the gate outcome changes | kept |
| Read-first manifest per lane with file and line ranges, loaded by reference not copy | kept |
| Done-when line in every brief names its gate command, asserted by the bundle test | kept |
| Prompt change shadow run: a prompt edit reruns the fixture and reports the gate delta in the commit | kept |
| Gate rule to document map: a test fails when a gate rule changes without a diff in the sentence that cites it | kept |
| Shrink AGENTS.md to one page | rejected because its tables are cited by gates and cutting them reopens the F-KIT-25 drift |
| One mega-prompt replacing the bundle | rejected because it defeats progressive disclosure and inflates every worker's context |
| One skill per phase | rejected because thirteen competing descriptions worsen activation accuracy that F21-2 shows is unmeasured |
| Brief ablation removes at least a fifth of brief tokens with no gate change | assumption: measure token count and gate outcome on three briefs before adopting |

SIT gave the largest set from this lane because the lane's material is all inside one closed world. Kept items each pair a part with a check; rejected ones removed or multiplied parts until disclosure or gate citations broke.

## Discussion

SIT was the most productive lens and also the one most likely to suggest destructive edits, which is why the rejections are worth keeping. It does not look outside the kit, so it missed the preflight and dry-run items found by non-consumption.

Not in the pool: apply subtraction to the Standard paragraphs that repeat a gate, keeping only what the gate cannot check.

## Diagram

```mermaid
flowchart LR
  parts["sentences, briefs, gates"]
  parts --> s["subtraction"] --> k1["Brief ablation"]
  parts --> d["division"] --> k2["Read first manifest"]
  parts --> m["multiplication"] --> k3["Shadow run of a prompt edit"]
  parts --> u["task unification"] --> k4["Done when names gate"]
  parts --> a["attribute dependency"] --> k5["Gate rule to document map"]
  s -.-> x1["one page AGENTS, rejected"]
  u -.-> x2["one mega prompt, rejected"]
  d -.-> x3["one skill per phase, rejected"]
```
