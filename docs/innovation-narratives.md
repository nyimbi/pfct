# Innovation narratives: spec and plan

## Spec

### Goal

A reader can understand how each innovation step was carried out and what it produced, without reading the agent session that did it.

### Substrate (measured 2026-12-22)

- Five kit domain lanes (20 to 24) hold a candidate pool each; `pfct_gates/lanes.py` checks the pool's facts.
- 29 lenses (`GENERATOR_LENSES`).
- No record of any lens's method, options or discarded ideas exists beyond the pool row. The kit's original lens runs cannot be recovered.

### Behaviour

For every domain lane `docs/pfct/NN-slug.md` with an Innovation analysis, the directory `docs/pfct/innovation/NN-slug/` holds:

- `<lens-id>.md`, one per lens (29);
- `README.md`, the overview of the steps across lenses: merge, evidence check, refill to the floors, selection.

Each file has:

1. A `**Provenance:**` line: `recorded` (written while the analysis ran) or `reconstructed YYYY-MM-DD` (written afterwards, saying what is not known).
2. Sections `## Method`, `## Process`, `## Analysis`, `## Options considered`, `## Considerations`, `## Outcomes`, `## Discussion`, `## Diagram`.
3. In `## Diagram`, one mermaid block whose type and vocabulary belong to the framework (table below).
4. In a lens file, `## Outcomes` holds a table `| Candidate | Verdict |` listing exactly the pool candidates attributed to that lens. A lens with none says `No candidate` and why.
5. In the README, `## Outcomes` holds `**Pool:** N candidates, K kept, R rejected, A assumptions`, and the file links all 29 lens files.

| Lens | Diagram | Mermaid type | Must show |
|---|---|---|---|
| triz-contradiction | improving parameter, worsening parameter, principle | flowchart | improve, worsen |
| triz-ifr | today, intermediate, ideal | flowchart | today, ideal |
| triz-trends | stages of each trend, current and next | flowchart, timeline | next |
| triz-resources | unused resources by kind | mindmap, flowchart | resource |
| jtbd | job steps with satisfaction scores | journey, flowchart | job |
| errc | ERRC grid | flowchart, quadrantChart | eliminate, reduce, raise, create |
| wardley | value chain by evolution | quadrantChart | genesis, commodity |
| sit | five templates applied | flowchart | subtraction |
| analogy | source domain to this domain | flowchart | source |
| technology-push | new capability to jobs it unlocks | flowchart | capability |
| autopilot | levels of autonomy, current and target | flowchart, stateDiagram | human |
| inversion | failure to cause to counter | flowchart | failure |
| lead-users | workaround to product capability | flowchart | workaround |
| non-consumption | barriers that keep people out | flowchart | barrier |
| morphological | dimensions and chosen options | flowchart, mindmap | dimension |
| business-model | value flow between parties | flowchart, sequenceDiagram | value |
| 10x | target, constraint, route | flowchart | 10x |
| kano | candidates by class | quadrantChart, flowchart, mindmap | must-be, performance, delighter |
| working-backwards | press release to questions to work | flowchart, sequenceDiagram | release |
| quality-attributes | characteristics and sub-characteristics against the product | flowchart, mindmap | characteristic |
| six-paths | boundaries crossed to factors created | flowchart | alternative |
| constraints-waste | bottleneck and wastes to removed steps | flowchart | bottleneck |
| threat-model | threats to controls to candidates | flowchart, mindmap | threat |
| mechanism-design | parties and interests to designed rule | sequenceDiagram, flowchart | incentive |
| ck-theory | concept expansion and knowledge to learn | flowchart | concept, knowledge |
| adoption | attributes and behaviour terms to features | stateDiagram, flowchart | trial |
| triz-sufield | Su-Field model to standard solution | flowchart | substance, field |
| vsm | five subsystems and the missing channel | flowchart, mindmap | subsystem |
| axiomatic-dsm | requirements, couplings, modules | quadrantChart, flowchart | coupling |
| README | lenses to pool to verdicts | flowchart, sankey | kept, rejected |

### Acceptance criteria

- The lanes gate fails when a file for a lens that produced a candidate, section, provenance line or diagram is missing, when the diagram's type or vocabulary is wrong, when a lens's Outcomes differ from the pool, or when the README counts differ from the pool. Each failure is seen in a test.
- The five kit lanes pass with 100 narratives whose diagrams render with `mmdc`.
- `ruff`, the test suite, `pfct-check all` and `docs-qa` pass.

### Non-goals

- The gate does not judge whether a narrative is insightful; the reviewer does.
- Cross-cutting lanes 10 to 19 have no innovation step and need none.

### Review log

- Round 1: added the README overview, since merge, evidence check and refill are innovation steps that no single lens file covers. Added the provenance line: without it a backfilled narrative reads as a log of work that never happened.
- Round 2: the diagram requirement gained required vocabulary (type alone would let one generic flowchart serve every lens). Wardley uses `quadrantChart` because Mermaid's Wardley syntax is beta. Added the verdict check in Outcomes tables, so a narrative cannot drift from the pool.

## Plan

1. **Tests first** (`tests/test_pfct_check.py`): a helper writes valid narratives for the exemplar; the exemplar then passes; one test per failure in the acceptance criteria.
2. **Gate** `pfct_gates/narratives.py`: `LENS_DIAGRAMS: dict[str, tuple[tuple[str, ...], tuple[str, ...]]]`, `check_narratives(r, lane_path, attributed, rows)`; `lanes._lane_innovation` calls it. The new module imports nothing from `lanes`, so no cycle.
3. **Protocol**: `prompts/innovation.md` gains "The narrative"; `prompts/research.md` question 5 points at it; template `docs/pfct/_templates/innovation-narrative.md` with a byte-identical scaffold copy.
4. **Backfill**: one writer per lane, 20 files each, marked reconstructed; verify with the gate and `mmdc`; commit per lane.
5. **Record**: finding F-KIT-42, `HANDOFF.md`.

Rollback: revert the gate commit; the narratives are inert documents.

### Plan review log

- Round 1: the writers run the framework against the lane now instead of inventing a history, and report ideas the pool lacks in Discussion.
- Round 2: diagram rendering is verified outside the gate (`mmdc` is not a kit dependency); the gate stays standard-library.

## Addendum: `score` requires the narratives

### Review round 3

A lens that produced no candidate now records its reason in `pool.md` and gets no narrative file: eight sections and a diagram describing an empty run are boilerplate, and 29 lenses would add ten such files per historical lane. The file requirement still applies to every lens with a candidate, which is every lens that did work.

### Added requirement

The requirement above was enforced only by the `lanes` gate. The current build loop ends at `score` and need not write lanes, so a run could skip the narratives and finish.

- For every domain in `target.yaml`, `docs/pfct/innovation/<domain-id>/` holds `pool.md` (the candidate pool table, with any `No candidate from` lines), 29 lens narratives and a `README.md`.
- `score` fails when the pool is missing, or when the pool or a narrative fails the checks the `lanes` gate applies, floors included (40 candidates, 20 kept).
- A domain id must be a plain directory name. One that is not fails, and nothing is read for it.

Non-goals: tying each `new` job to a pool row; judging insight; migrating lane pools, which keep their lane-named directories.

Review log:

- Round 1: a narrative check without the pool checks would pass a one-row pool, so `score` applies both.
- Round 2: skipping the pool must fail, not skip the check; added the domain id rule, since the id becomes a path.

### Steps

1. Failing tests in `tests/test_score.py`; the fixture writer moves to `tests/narrative_fixtures.py`, shared with `tests/test_pfct_check.py` and `tests/simulate_run.sh`.
2. `lanes.check_pool(r, name, sec, base)` takes the body of `_lane_innovation`; `check_narratives(r, base, attributed, pool)` takes the directory instead of a lane path.
3. `score` calls `check_pool` once per domain.
4. Update `prompts/innovation.md`, `prompts/research.md`, `prompt.md` and `README.md`.

Plan review log:

- Round 1: one checker for both gates, so their rules cannot drift.
- Round 2: the simulated run must write real pools at the real floors, or it stops proving that a run can finish.

Rollback: revert the commit.
