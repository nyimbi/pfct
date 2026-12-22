# Wardley mapping: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

A Wardley map starts from a user need, chains the components that serve it, and places each on an axis from genesis through custom and product to commodity. The need here is a lane that passes its gates on evidence. Positions are my judgment.

## Process

I read the lane's architecture diagrams and integration table, `bootstrap.py`, `schemas.py`, the lane gate's diagram check in `lanes.py`, the sources entry ids for the mermaid and context sources, and plan items P-304 and P-323. I listed the chain and placed each part.

## Analysis

From the need downwards the chain is: gated lane, gate functions, shape constants, templates and examples, seeding, rendering.

File copying is a commodity and the kit treats it so: `copy_missing` is a short walk with `shutil.copy2`. Template engines are also commodity, and that is a reason to decline one rather than adopt it, since the kit has nothing to substitute into files that agents fill by hand.

JSON Schema is a commodity standard, and the kit already uses it for nine machine-read artifact shapes generated from `SPECS`. Extending it to every example would add a second description of shapes the gates define in Python.

Mermaid rendering is a product: the command line tool is mature. The custom part is knowing whether a committed SVG still matches its source, which the current check (file exists, has an svg element, at least 400 bytes) does not tell.

Shape constants are custom-built and hand-synced, although generating text from constants is commodity practice. That gap between where the component sits and where it could sit is the clearest move on the map.

The genesis end is the substance floor: a template whose blank value cannot pass. The lane's theory table states it as a type that a blank value must not inhabit. I know of no competitor evidence either way, so calling it distinctive is a hypothesis.

## Options considered

I weighed adopting cookiecutter or Jinja to ride commodity evolution, rejected because a plain copy already meets the need. I weighed generating JSON Schema beside every example, rejected for a second source of truth. I weighed hosting templates as a service, not recorded in the pool because nothing in the jobs asks for it.

## Considerations

Commodity is not a reason to adopt. Each dependency has to be present on a target machine, and `mmdc` needs Node, so the diagram check must degrade to advisory when sources are absent. The rejection of JSON Schema is about examples: the nine generated files stay and are installed into targets.

## Outcomes

| Candidate | Verdict |
|---|---|
| Gate heading and column constants exported once and rendered into templates and exemplar headers at release | kept |
| Mermaid sources shipped with rendered SVG beside them, checked by the scaffold gate | kept |
| JSON Schema files generated alongside every example | rejected because a second parallel schema source drifts; generated headers from gate constants cover it |
| Jinja or cookiecutter engine for scaffold rendering | rejected because copy-missing plain files need no dependency and a rendering engine adds failure modes |

The map produced two moves towards commodity (generate the shape text, render diagrams with the standard tool) and two refusals of commodity machinery that would add a part without serving the need. The template engine and JSON Schema rows were turned away on need, not on maturity.

## Discussion

The lens separated two things the pool can blur: using a commodity and adding a dependency. It adds little on authoring pains. Not in the pool: if the substance floor is the distinctive component, invest there by measuring how often a minimal dishonest fill passes, which no candidate tests.

## Diagram

```mermaid
quadrantChart
  title Value chain for a gated lane, visibility against evolution
  x-axis "genesis --> commodity"
  y-axis "hidden --> visible to user"
  "Gated lane": [0.35, 0.92]
  "Substance floors": [0.18, 0.72]
  "Shape constants": [0.32, 0.55]
  "Lane templates": [0.45, 0.68]
  "SVG staleness check": [0.28, 0.4]
  "Mermaid rendering": [0.72, 0.35]
  "JSON Schema": [0.85, 0.28]
  "Template engine rejected": [0.8, 0.45]
  "File copy seeding": [0.92, 0.18]
```
