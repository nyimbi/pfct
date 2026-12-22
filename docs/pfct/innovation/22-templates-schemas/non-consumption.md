# Non-consumption: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

Find who needs the job done and uses no product, name the barrier that keeps them out, and ask what version would remove it. For this lane the job is producing a gated lane, or adopting the scaffold at all.

## Process

I read the lane's UI/UX table, `bootstrap.py`, `scaffold/docs/research/README.md` as described in P-315, the F-KIT records on prior research and packaging, and plan items P-315 and P-323. I listed barriers from the code and from the lane, having no data on people who never ran the kit.

## Analysis

Who stays out, or stays out of a part of the job?

A run in a repository with existing research may skip the inventory of prior work. The barrier is effort and visibility: nothing lists what is there. This is P-2 in practice, and a seeded index with a discovery command lowers the barrier to one step.

A project without diagram tooling may skip diagrams or hand-make an SVG. The barrier is a Node dependency. A light-tier lane that has no diagrams should not be failed by a new staleness check, which is why that row is held as an assumption to probe.

Teams working in another language meet English templates, and the lane's UI/UX table marks internationalization as fail. The barrier is real in principle. No job in `00-users.yaml` asks for it, and gates match English headings, so translation would mean translating the gates too.

Teams that never install the kit are blocked before any template is seen. Packaging and an install script already exist, per F-KIT-34, so a curl installer adds a path, not access.

A further barrier is missing tools: bootstrap requires git and Python and only notes the absence of `rg`, `psql` and `jq` as degraded. That already follows the non-consumption rule of lowering the bar instead of refusing.

The honest reading is that the largest group of non-consumers, repositories that never try PFCT, is outside what templates can change.

## Options considered

I considered a single file scaffold for tiny repositories, which would lower effort and fork the layout every gate expects, and a no-YAML mode, which removes a dependency the checker requires. Neither is in the pool. Both were set aside for adding a second layout or a second code path to maintain.

## Considerations

Nobody who declined to use the kit has been asked anything, so barrier strength is unknown. Lowering a barrier by relaxing a gate would trade P-1 for reach. The internationalization fail remains recorded even though the candidate was rejected.

## Outcomes

| Candidate | Verdict |
|---|---|
| Seeded prior-research index skeleton so intake lists existing landscapes and ADRs before any search | kept |
| Rendered-diagram check does not break light-coverage lanes | assumption: probe a light-tier lane with diagrams absent and confirm the gate stays quiet |
| Translated templates in other languages | rejected because no job in 00-users.yaml needs it and gates match English headings |
| One-line curl installer for the scaffold | rejected because F-KIT-34 already shipped packaging and install, so it duplicates a fixed capability |

The research index is kept because it removes a barrier with a measured pain behind it. The diagram question is an assumption about not raising a new barrier. Translation and the installer were rejected for no requesting job and for duplicating shipped packaging.

## Discussion

Its most useful output is a guard: new checks can create non-consumers, which no other lens except morphological raised. Its reach is limited without outside users. Not in the pool: make `bootstrap` print which optional tools would enable which gates, so degraded runs know what they forgo.

## Diagram

```mermaid
flowchart TB
  B1["barrier: prior work not listed"] --> K1["seeded research index, kept"]
  B2["barrier: diagram tooling"] --> K2["light lane diagram probe, assumption"]
  B3["barrier: English only"] --> K3["translated templates, rejected"]
  B4["barrier: installation"] --> K4["curl installer, rejected"]
```
