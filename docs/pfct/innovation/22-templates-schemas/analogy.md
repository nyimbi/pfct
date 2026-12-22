# Analogy across fields: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

State the problem abstractly, find a field that solved it, and borrow the solution. The abstract form here is: a written specification of a shape, its examples and its checker are three texts that can silently disagree, and copies installed elsewhere can be silently changed.

## Process

I read the lane's theory table and SOTA baseline, `SchemaSmokeTest`, `copy_missing` and the rest of `cmd_bootstrap`, the generator in `schemas.py`, and plan items P-302, P-308, P-311, P-312 and P-323. I named source fields from general software practice and matched each to a candidate.

## Analysis

Compiler and tool testing is the first source. Golden-file tests feed a known input to the real tool and compare. Mapped here, each example is fed to its owning gate.

Software testing supplies mutation testing: break the program on purpose and require a test to notice. Here the program is the gate, the input is the exemplar, and each mutant deletes one required part. A surviving mutant is a rule that cannot fire.

Database migrations number a schema and refuse to guess across versions. The same number on each artifact lets a gate say which side is old.

Diagrams as code commits the source and the render together, and the baseline cites it. The borrowed part that is still missing is a digest, so a stale render is detectable.

Package managers keep lockfiles with content hashes. A manifest of hashes at seeding time gives evidence that kept files were left alone, and later separates an operator edit from a kit change.

Two further sources were weighed and rejected. Project generators render templates through an engine, which solves variable substitution that this kit does not have. Blockchain ledgers solve tamper evidence among parties who do not trust each other; here one repository's git history already records who changed the manifest.

In each kept case the borrowed evidence is that the source field uses it routinely, not any measurement in this kit.

## Options considered

I also considered contract testing between services, which overlaps golden files and added nothing distinct, and form validation from web interfaces, which checks fields as they are typed and has no counterpart for an agent writing a whole file. Five analogies are kept and two rejected.

## Considerations

Analogies import assumptions. Lockfiles assume the tool is the only writer of locked content, but operators are expected to edit seeded config. Mutation testing assumes each required part is independently load-bearing, and overlapping gate rules would hide a dead one. Version numbers assume someone remembers to raise them.

## Outcomes

| Candidate | Verdict |
|---|---|
| Each schemas/*.example.yaml fed to the gate that owns it, so an example is proven to pass its own checker | kept |
| Exemplar mutation test: delete each required section or column in turn and assert the gate fails for that reason | kept |
| schema_version field on every example and scaffold registry, gates report a version mismatch by name | kept |
| Mermaid sources shipped with rendered SVG beside them, checked by the scaffold gate | kept |
| Scaffold hash manifest so bootstrap proves copy-missing left every existing file byte-identical | kept |
| Jinja or cookiecutter engine for scaffold rendering | rejected because copy-missing plain files need no dependency and a rendering engine adds failure modes |
| Signed ledger of template hashes on a blockchain | rejected because a committed hash manifest in git gives the same proof for free |

The five kept rows each borrow a detection method, which fits a lane whose findings are both drift. The two rejections borrow machinery for problems this kit does not have: substitution and distrust between parties. Mermaid with a digest, hashes and versions each need one writer to stay truthful.

## Discussion

Reading `cmd_bootstrap` for the lockfile analogy showed something the pool row's wording skips: bootstrap rewrites `intake.yaml` with `yaml.safe_dump` even when it already exists, and can rewrite `git.yaml`. Comments in an existing intake file would not survive. The byte-identity claim holds for copied scaffold files only. Not in the pool: preserve comments or skip the write when nothing changes.

## Diagram

```mermaid
flowchart LR
  S1["source: golden file tests"] --> T1["example fed to its gate"]
  S2["source: mutation testing"] --> T2["exemplar mutation test"]
  S3["source: database migrations"] --> T3["schema_version"]
  S4["source: diagrams as code"] --> T4["mermaid with checked SVG"]
  S5["source: lockfiles"] --> T5["scaffold hash manifest"]
  S6["source: project generators, rejected"] --> T6["template engine"]
  S7["source: blockchain, rejected"] --> T7["signed hash ledger"]
```
