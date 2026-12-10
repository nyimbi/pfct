# Rendering Mermaid diagrams to SVG (diagrams-as-code pipeline)

- locator-scope: archived extract for src-mermaid-svg
- url: https://sempervent.github.io/tutorials/diagrams/mermaid-to-svg-workflow-pipeline/
- fetched: 2026-12-10
- tier: T3 | kind: vendor_blog | credibility: 0.35
- sha256: 88d186f0a250f9ead023410a24e18f00bcbe3ef2754b4190f52904ef16b08e39
- raw: docs/research/sources/raw/src-mermaid-svg.html | markdown: docs/research/sources/md/src-mermaid-svg.md

## Passage 1
- locator: "Project Layout¶"

> ``` sempervent.github.io/ ├── docs/ │ └── assets/ │ └── diagrams/ │ └── workflows/ │ ├── data-platform-workflow.mmd ← author this │ └── data-platform-workflow.svg ← generated, then committed └── tools/ └── diagrams/ ├── package.json ├── render_mermaid_svg.mjs └── mermaid-config.json ```

## Passage 2
- locator: "2. Write or Edit the `.mmd`"

> ``` %%{init: {"flowchart": {"curve": "linear"}} }%% flowchart LR subgraph Sources["Sources"] Sensors["IoT Sensors\n(ESP32 / MQTT)"] APIs["External APIs"] end subgraph Storage["Storage"] ObjStore["Object Store\n(S3 / Parquet)"] end Sensors --> ObjStore APIs --> ObjStore ```

## Claim

The mermaid source file is the version-controlled diagram source, and the rendered SVG is a committed artifact regenerated whenever the source changes.

## Stop

A personal practitioner tutorial, not a standard; tooling commands are illustrative.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
