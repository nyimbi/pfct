# Lead users and workarounds: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the lead user framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Von Hippel's lead users build their own fix before the product offers one, and their fix shows both the need and a working design. The users available for this lane are the maintainer running the kit on itself and agents executing it, whose habits show in the findings register. No outside forum or user was consulted.

## Process

I read `00-users.yaml` (P-2 and its evidence F-KIT-33), `RESEARCH.md` as cited by the pool, the lane's Method paragraph under Deep capability research, the README Quickstart, and F-KIT-29 on CI that never ran. I then listed things a person does by hand to make the kit work.

## Analysis

Workaround: reusing earlier research by id after checking hashes. The lane's own method says prior topics on prompting agents and skill design were reused that way instead of re-derived. That is the lead user doing by hand what an intake inventory would do for every run. Candidate: the reuse inventory with a sha check.

Workaround: rereading the README by hand to see that its commands still work. F-KIT-29 is the sharper case: CI never ran while its badge read as enforcement, so checking moved to local execution. The Quickstart holds runnable commands with a path to fill. Candidate: run them on a schedule and fail when one breaks.

Workaround: adding capitals and repeated warnings to make an agent comply. This is widely seen prompt habit; here I treat it as a reported tendency and have no count. It shows a need (compliance) with a poor design, and the lane's baseline and src-unhobbling favour bounded prohibitions with reasons. Rejected.

The general pattern: the people ahead of the kit are the ones checking what it claims by hand.

## Options considered

Weighed: turning the maintainer's full manual audit into a command (too broad, parts are judgement); shouting (rejected); the inventory and the quickstart check. A fourth workaround, a hand symlink for skill deployment from F-KIT-34, has since been automated by `scripts/install.sh`, and the single-source packaging candidate under other lenses extends it.

## Considerations

The lead user here is mostly one maintainer, so demand may not generalise. Weekly execution needs a scheduler that the kit does not ship. URL normalisation could merge two different pages and skip research actually needed. No count of users showing each workaround is available beyond that.

## Outcomes

| Candidate | Verdict |
|---|---|
| Prior-research inventory brief reused by id with sha check, never re-searched | kept |
| Operator quickstart verified weekly by executing its commands | kept |
| Capitals and repeated warnings to raise compliance | rejected because intensifiers are not policy and src-unhobbling shows bounded prohibitions work better |

Two kept candidates turn a manual habit into a product step. The rejected one is a workaround that signals a need while being the wrong design, which is why the lens records it rather than adopting it. Neither kept item needs outside users to test.

## Discussion

The lens grounds items in behaviour rather than imagination, which suits a kit whose register is a history of its own workarounds. Its sample is tiny. Next, look at operators' own wrapper scripts if any exist in target repositories.

Not in the pool: collect the commands agents most often run outside the documented list during a run, as candidate gates.

## Diagram

```mermaid
flowchart LR
  w1["workaround: reuse research by hand with sha"] --> p1["Prior research inventory"]
  w2["workaround: reread README each release"] --> p2["Weekly quickstart execution"]
  w3["workaround: shout in capitals"] --> x["rejected, bounded prohibitions instead"]
```
