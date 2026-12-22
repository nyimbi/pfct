# Wardley mapping: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

A Wardley map starts from a user need, chains the components that serve it, and places each on an evolution axis from genesis through custom and product to commodity. Candidates come from building on new commodities and from investing where a component is still in genesis. All positions here are my judgment.

## Process

I anchored on J-2, a trusted verdict mid-run, then read `pyproject.toml`, `cli.py`, `verify.py` and `ci.toml` to list components that exist, and added the ones the pool proposes. Height is visibility to the agent; the horizontal axis is evolution. I then asked, for each component, whether to build it, buy it or follow an existing standard.

## Analysis

The need rests on a chain: agent, report formats, CLI and registry, gate functions, evidence execution, git and the YAML parser.

**Commodity:** git, PyYAML, subprocess execution. CI report formats (SARIF, JUnit) are also commodity, yet the engine emits only its own text and JSON; `rg` for those names in `pfct_gates` found nothing.

**Product:** packaging and plugin-style registries. `pyproject.toml` already declares `pfct-gates` 0.2.0 with a `pfct-check` script, so this component is partly moved: installable, with no target-side pin that I saw.

**Custom:** the gate functions, the artifact shapes in `schemas.py` and `schemas/`, the read-only command grammar in `verify.py`.

**Genesis:** rules that judge whether an agent's claimed evidence is real, and a runtime budget treated as a check. The first is where this kit differs from a linter.

The map says to stop hand-building the commodity edges (emit standard CI formats, lean on the registry pattern) and spend design effort on the custom to genesis band, where the evidence rules live. A budget gate sits in genesis mostly because nobody has shown it can be measured reliably here.

## Options considered

I considered buying rather than building at three points: a rule engine in place of gate functions, a CI service in place of the runner, and a JSON Schema library in place of `validate_shape`. Each adds a dependency against requirement 15 and the stdlib plus PyYAML surface.

## Considerations

Positions are one reader's estimate and move quickly. Registry, packaging and report formats are cheap to copy, so none of them protects anything. A commodity output format still has to be mapped correctly: a failure with no file location cannot annotate a line.

## Outcomes

| Candidate | Verdict |
|---|---|
| Gate registry: gates self-register with metadata and the CLI command list derives from it | kept |
| SARIF and JUnit output next to JSON so CI systems annotate failures inline | kept |
| Package the engine as an installable `pfct-check` so target repos pin a version | kept |
| Gate runtime budget enforced as a regression check | assumption: measure run-to-run variance of each gate over 20 runs; a budget is viable only if noise is under 20 percent |

Three rows were kept because each moves a component to where its market already is: registry, standard reports, installable package. The budget stays an assumption because a genesis component needs evidence of feasibility first, here the run-to-run variance of each gate.

## Discussion

The map is the only lens that separated what differentiates the kit from what merely has to exist. It is weak on user pain.

**Not in the pool:** publish the read-only command grammar as its own documented module, since it is custom-built work other agent harnesses would need.

## Diagram

```mermaid
quadrantChart
  title Gate engine value chain by evolution
  x-axis "genesis --> commodity"
  y-axis "hidden" --> "visible to agent"
  "CI report formats": [0.85, 0.8]
  "Gate registry": [0.65, 0.6]
  "Installable package": [0.7, 0.45]
  "Gate functions": [0.4, 0.55]
  "Command grammar": [0.3, 0.35]
  "Evidence rules": [0.15, 0.7]
  "Runtime budget": [0.1, 0.3]
  "git and PyYAML": [0.92, 0.12]
```
