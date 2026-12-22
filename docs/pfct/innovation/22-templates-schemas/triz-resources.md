# TRIZ resources: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

This lens lists what already exists and goes unused, since a capability built from it is cheap and specific to this kit. For templates and schemas the resources are files, headers, test fixtures, gate functions and tools the repository already carries.

## Process

I listed `schemas/` (44 files at this reading) and `scaffold/`, read the header lines of several examples, the `SchemaSmokeTest` and `TemplateInvariantTest` classes, the pre-commit hook, the F22-1 history in `findings.yaml`, and plan items P-301, P-315, P-320 and P-325. For each resource I asked what it could do that it does not do now.

## Analysis

The richest unused resource is the set of examples. F22-1 found most were never loaded. It is marked fixed by `SchemaSmokeTest`, which globs the directory and parses each file, yet it asks little: any mapping, list or empty YAML passes, any Markdown with two headings passes, and its count floor of 28 sits well under the 44 files present. The files can carry much more checking than that.

Second, comment headers. Every example opens with prose about who writes it, and some name a gate. P-320 notes several still cite an archived `1.md` appendix. A fixed line naming the validating function turns existing text into an index that a test can resolve.

Third, the exemplar and templates hold the exact correct lines. When a gate reports a missing heading it could quote that line, which is better than describing it.

Fourth, the docs-qa checker already exists, so running it over schema and template prose adds coverage without a new rule set. Fifth, a target repository usually holds `docs/research` and decision records already. Intake asks for prior research but nothing seeds a list of it, so an index skeleton puts those files in front of the agent before any search.

Time is also a resource: kit release runs tests anyway, so work done there is free to every later run.

## Options considered

I weighed mining past lane files for common authoring mistakes, dropped because only this kit's own run exists to mine. I weighed using git history of templates as the version record, which works inside the kit and is invisible inside a target that received a copy. The five kept candidates all use files already committed.

## Considerations

The docs-qa binary is user-global, so a continuous integration host may lack it and a fallback scan could pass where the real tool fails. Header lines are comments, so a stale name is silent until the index test runs. The research index is advisory and can go stale.

## Outcomes

| Candidate | Verdict |
|---|---|
| Schema-smoke test loading all 28 schema examples, YAML parsed and Markdown heading-checked | kept |
| Seeded prior-research index skeleton so intake lists existing landscapes and ADRs before any search | kept |
| Each schema header names the gate function that validates it, giving a traceable schema-to-checker index | kept |
| Gate error messages quote the offending template line and the example line to copy | kept |
| Template and schema prose pass kept to the docs-qa gate in the schema-smoke test | kept |

Each row puts an idle file to work: examples become test inputs, headers become an index, exemplar lines become error hints, the existing prose checker covers two more directories and existing research becomes an intake list. Nothing was rejected under this lens.

## Discussion

This was one of the most productive lenses because the lane's inventory is almost all dormant text. It favours cheap checks over valuable ones, so it needs the inversion lens to ask whether each check can fail. Not in the pool: use the nine committed `*.schema.json` files to validate the matching examples, a resource already installed into targets.

## Diagram

```mermaid
mindmap
  root((unused resource))
    Files
      schema examples only parsed
      docs research in targets
    Text
      example headers
      exemplar correct lines
    Tools
      docs-qa gate
      gate functions
    Time
      kit release test run
```
