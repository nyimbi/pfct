# Run modes: normal and deep

## Spec

### Goal

A run costs what its owner asked for. Deep is the loop as it was: at least 20 new capabilities per domain from all 29 lenses. Normal, the default, looks for fewer new ideas and holds the same standard of proof.

### Measured before

`score.py` fixes `MIN_NEW = 20`; `lanes.check_pool` fixes a pool of 40 with 20 kept, all 29 lenses, and one narrative per lens. A five-domain product means 95 lens narratives and at least 100 new capabilities. A document target gets the same floors and a per-job "better to use" verdict. The `document` gate accepts a record whose verdict is `defect`.

### Behaviour

`target.yaml` carries `mode: normal` or `mode: deep`. Absent means normal. Any other value fails `score`.

| Per domain | Normal | Deep |
|---|---|---|
| New capabilities (floor, never a cap; `min_new` may raise it) | 5 | 20 |
| Candidates in the pool | 15 | 40 |
| Candidates kept | 5 | 20 |
| Lenses that must produce a candidate or a reason | jtbd, lead-users, triz-contradiction, autopilot, inversion, kano | all 29 |
| Narratives | `README.md` | `README.md` and one per lens |
| Lens researchers | 2 | one per lens |

The owner chooses. A request for a deep PFCT or a deep run sets `mode: deep`; anything else, including a request for deep research, is normal. `score` prints the mode. Once a committed `target.yaml` says deep, a later one that does not fails `score`, until `reset` archives the run.

A document target (`target_type: document`), in either mode:

- has no new-capability floor and needs no candidate pool;
- needs no `use` or `look` verdict per job;
- needs every record in `document-evaluations.yaml` to read `pass`;
- needs the latest review round to carry `documents: {DOC-id: {verdict: sound, why}}` for every censused document.

A target cannot become a document target after it was committed as something else.

Unchanged in both modes: every job has a coverage check, a passing check must have been seen to fail, the target and plan are judged sound by a separate reviewer, rounds are append-only, the architecture is judged, and a product target needs `use: ours` on every job. The older lane gate keeps the deep floors.

### Acceptance

1. A target with no mode and 5 new jobs, a 15 row pool with 5 kept from the six lenses, and a README alone, passes. The same target marked deep fails.
2. `mode: thorough` fails.
3. Committing deep and then writing normal fails; after `reset`, normal passes.
4. A document target with no pool and no job verdicts passes when records say `pass` and the reviewer says `sound`; it fails on a `defect` record or a missing document verdict.
5. Changing a committed product target to a document target fails.

### Non-goals

`score` cannot know what the owner asked for in chat, so it cannot catch a run that records normal from the start when deep was asked. The printed mode is how the owner sees it. Edits that were never committed leave no history to compare.

### Review rounds

1. Dropping the `use` verdict for documents left nothing judging quality, because the document gate accepts `defect`. Added the `pass` and `sound` requirements. Declaring a target a document would have escaped the floors, so that change is now refused.
2. A downgrade guard that compared only the previous commit could be passed in two steps, so it reads the whole history since the last reset. Stated that absent means normal, which lowers the floor for a run already under way without a mode, and that the lane gate is unchanged.

## Plan

1. Tests first, in `tests/test_score.py`: one per acceptance item. Existing tests set `mode: deep`.
2. `lanes.py`: add `NORMAL_MIN_POOL`, `NORMAL_MIN_KEPT`, `NORMAL_LENSES`; `check_pool(r, name, sec, base, mode="deep")`. In normal mode pass `check_narratives` an empty attribution, which leaves only the `README.md` checks, so `narratives.py` is unchanged.
3. `score.py`: add `NORMAL_MIN_NEW`; factor the history walk out of `_rounds_only_appended` into `_committed(root, rel)` and use it for the mode and document-target guards; branch on document targets for the floor, the pool and the verdicts.
4. Briefs, schemas, `prompt.md`, `README.md`, the skill and `HANDOFF.md`.

Rollback: revert the commit. No run state changes shape, apart from the optional `mode` and `documents` keys.

### Review rounds

1. Checked names against the code: `_census_ids` and `load_map` exist for reading the census and records; `check_document` already runs in `score`; `check_pool` has two callers, and the lane caller keeps the default.
2. The history walk restarts when a commit removes the file and adds its archived copy, so it must match the archived file by name (`target.yaml` or `review.yaml`), not the review file only. Test fixtures must lower the normal floors as they lower the deep ones, or tests that replace the target fail for the wrong reason.
