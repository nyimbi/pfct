# Agent Skills specification

- locator-scope: archived extract for src-agentskills-spec
- url: https://agentskills.io/specification
- fetched: 2026-12-10
- tier: T2 | kind: regulator | credibility: 0.9
- sha256: a34df85606ecf3a7b6f58c36b0cb1c21876e6450f93f8a647b0e7cc34cbb32f6
- raw: docs/research/sources/raw/src-agentskills-spec.html | markdown: docs/research/sources/md/src-agentskills-spec.md

## Passage 1
- locator: "Body content"

> The Markdown body after the frontmatter contains the skill instructions. There are no format restrictions. Write whatever helps agents perform the task effectively. Recommended sections:- Step-by-step instructions - Examples of inputs and outputs - Common edge cases

## Passage 2
- locator: "Directory structure"

> field: - A map from string keys to string values - Clients can use this to store additional properties not defined by the Agent Skills spec - We recommend making your key names reasonably unique to avoid accidental conflicts

## Claim

A skill is a folder whose required SKILL.md carries YAML frontmatter (name and description at minimum) plus instructions, loaded through three-stage progressive disclosure: discovery, activation, execution.

## Stop

The specification defines format and constraints, not authoring quality; a conforming skill can still be badly written.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
