# Architecture investigation brief

Use this in step 1 (Understand), alongside `$KIT/prompts/research.md`, whenever the repository is more than a single trivial module — which is to say, always. It produces the current-state architecture model the rest of the run reasons from: what exists, how data moves through it, how big and tangled each part is, and what should be removed or consolidated. The target architecture in step 2 is designed against this model, never from memory of the code.

Load only this brief for this step, plus the kernel in `$KIT/prompt.md`. Diagrams are intelligence made visible: draw what the code actually does, verify every box and edge against source, and treat a diagram that disagrees with the running system as a defect to fix, not a draft to keep.

## Objective

By the end of this step, `docs/pfct/` contains:

- a **component and data inventory** (`architecture-inventory.yaml`, shape in `$KIT/schemas/architecture-inventory.example.yaml`): components with owners, entry points, dependencies, data stores, and external systems;
- a **data-flow list**: every flow that carries user, tenant, or financial data — source, sink, data classes, trust boundary crossed, protocol/transport;
- **diagrams as code** (mermaid source + rendered SVG committed together, per `$KIT/DISSECTION.md` "Diagrams as code"): C4 system context, C4 containers, component diagrams where warranted, data-flow diagrams per major flow, flowcharts/sequence diagrams for critical flows, and an ER diagram per datastore;
- a **code dimensioning table** per domain/component: lines of code, file and unit counts, largest files/functions, complexity, coupling, churn hotspots, test adjacency, and dead/unnecessary-component candidates with evidence.

Done when a fresh engineer could navigate the system from these artifacts without opening the whole tree, and every removal/consolidation candidate carries the evidence for it. Diagrams are presented as a standalone artifact dossier (section 6), never as bare images: every diagram carries detailed explanatory text a reader can understand without the repository open.

## 1. Current-state architecture (C4)

Model what exists, at the levels the system warrants:

- **System context (C4 level 1):** the system under review, its human and agent users, and every external system it depends on or feeds — drawn from entry points, integrations, and configuration, not the README's claims.
- **Containers (level 2):** deployable/runtime units — applications, services, workers, queues, datastores, file/object stores — with the protocols between them.
- **Components (level 3):** inside each container that earns it (size, coupling, or change risk), its components and their dependencies. A single-file tool legitimately stops at level 2 with that recorded; depth follows size and risk, never ceremony.

Sequence and flowchart diagrams are added for flows where order is the risk: authentication, payment/money movement, data pipelines, approval chains, failure/retry paths. One diagram per critical flow, drawn from the code path that actually executes it.

## 2. Data flows

List every flow carrying user, tenant, identity, or financial data, and diagram the major ones as data-flow diagrams with trust boundaries drawn explicitly:

- source → (transforms, stores, queues) → sink, naming the data classes on each edge;
- every trust-boundary crossing (internet→app, app→datastore, tenant→tenant paths, app→third party, agent→action surface) marked, because step 3's security inspection starts exactly there;
- retention and export/deletion paths where they exist (and their absence where they do not).

A flow that exists in code but appears on no list and diagram is an undiscovered flow: the list is the deliverable, and completeness is judged against entry-point and integration evidence, not against the diagrams drawn so far.

## 3. ER diagrams

For each datastore, draw the entity-relationship model from the authoritative source — migrations/schema DDL first, ORM models second, raw queries as corroboration. Entities, keys, relationships with cardinality, tenant/ownership columns, and soft-delete/audit columns where present. If the platform has no database, record that with its evidence (no schema, no ORM, storage is files/git/API) instead of inventing entities; if it has several stores, one diagram per store plus the cross-store identifiers that join them.

## 4. Code dimensioning

Measure, per domain and component, with the tool and date recorded beside every number. Use what the machine already has; never install tools for a run — `wc`, `git log`, and language ASTs are always available, `cloc`/`tokei`/`radon`/`lizard` only where already installed, and the absence of a complexity tool is recorded, not remedied by installation.

- **Volume:** lines of code by language and component (state whether comments/blanks are included; physical lines are acceptable if consistent), file counts, largest files.
- **Unit size and complexity:** largest functions/methods and their lengths (AST where the language allows; otherwise file-length and function-span heuristics, labelled as such); cyclomatic-complexity scores only from a tool already present, named with its version. A 300-line function is a finding-shaped fact regardless of tooling.
- **Coupling:** in/out degree per component from imports/references (who depends on it, what it depends on); shared kernels with high in-degree are consolidation candidates, god components with high out-degree are decomposition candidates.
- **Churn hotspots:** files where size × recent churn coincide (`git log` over the available history window, stated). Hotspots are where defects concentrate and where this run's changes are riskiest.
- **Test adjacency:** which components have tests that exercise them (test files referencing the component), and which have none — untested hotspots are the highest-risk rows in the table.
- **Dead and unnecessary candidates:** components, modules, endpoints, flags, and duplicate concepts with no live caller, no entry point, no test, or a superseded replacement — each with its evidence (reference search results, last-touch date, replacement named). "Looks unused" is not evidence; "zero references outside its own file, no route mounts it, no test touches it" is.

## 5. Optimisation dispositions

Every component ends this step with a disposition in the inventory, decided by evidence and carried into step 2's target architecture and step 4's plan:

| Disposition | Meaning | Evidence required |
|---|---|---|
| keep | serves a live job; leave structurally alone | the job(s) it serves |
| remove | nothing live depends on it | reference/entry-point/test search showing no caller, or a named replacement now serving its job |
| merge | duplicates a concept another component owns | the two implementations side by side, and which semantics win |
| extract | shared kernel trapped inside one component, now needed by others | the consumers and the boundary proposed |
| replace | superseded by a named platform/dependency mechanism | the replacement and the migration cost |

Removal is a first-class improvement, not a failure to build: deleting a dead component, a duplicate concept, or an unmaintained dependency is planned, tested, and committed like any feature — and a component recorded `keep` with weak evidence is a defect the foundation and plan reviewers must name. Nothing is removed on suspicion alone: the evidence column is what separates optimisation from vandalism.

## 6. Artifact presentation: the architecture dossier

Assemble the investigation into one self-contained HTML artifact at `docs/pfct/architecture.html`, in the style of Claude artifacts: a single file that renders anywhere (browser, preview pane, print) with no network dependencies — inline CSS, inline SVG, system fonts only, no external scripts, stylesheets, or images. It must work offline and print legibly. Responsive behaviour follows the design tokens (light and dark via `prefers-color-scheme`), with a table of contents, anchor-linked sections, and readable typography at 320px and desktop widths.

Every diagram in the dossier is accompanied by detailed explanatory text — never a bare image with a caption. For each diagram, write, in the dossier and mirrored in `architecture-inventory.yaml`'s `diagrams:` entries:

- **Purpose** — the question this diagram answers and the decision it informs;
- **How to read it** — what boxes, edges, colours, and boundaries mean, and what was deliberately left out;
- **What it shows** — the findings, named specifically (the god component, the boundary crossing carrying identity data, the hotspot cluster), each tied to inventory ids;
- **Evidence and unknowns** — source paths and measurements behind the drawing, and what could not be verified;
- **So what** — the disposition, budget, boundary, or plan consequence the reader should take from it.

The mermaid source and rendered SVG remain the machine-checkable artifacts under `docs/pfct/diagrams/`; the dossier embeds the SVGs and is regenerated whenever any diagram changes, in the same commit. A diagram without its explanation, or an explanation that the code contradicts, is a defect — the reviewer spot-checks both directions.

## 7. Wider visibility: operations, decisions, and change

Architecture visibility is not only structure. Where the evidence supports it, add these views to the dossier (each with the same explanatory treatment; absence recorded with its reason, never invented):

- **Deployment and operations map:** environments, deploy pipelines, containers per environment, scaling and failure behaviour, and the observability surface (logs, metrics, traces, alerts, dashboards) with what each one can and cannot answer during an incident.
- **Data catalog:** per store/entity — owner, classification, retention, export/deletion path, and the flows that read and write it (the ER diagram plus its stewardship, not structure alone).
- **Dependency and supply-chain graph:** external systems, packages with known risk, and single points of failure, drawn from lockfiles and configuration.
- **Decision records:** one short ADR per consequential architecture decision the investigation surfaces (adopted pattern, alternative rejected, evidence, reversal trigger), linked from the component it governs.
- **Dimensioning charts:** the section-4 numbers as tables and simple charts (volume by component, churn-vs-size hotspot scatter or ranking, coupling in/out) — the dossier's quantitative layer, each chart explained like the diagrams.
- **Before/after deltas:** once step 2 sets the target architecture, updated dossier views showing disposition deltas (removed/merged systems greyed with their replacement named) so an owner can see the change, not just the end state.

## Outputs and done criteria

- `docs/pfct/architecture-inventory.yaml` in the schema's shape: components, flows, stores, dimensioning summary, dispositions.
- Diagrams (`.mmd` + `.svg` pairs) under `docs/pfct/diagrams/`: context, containers, components where warranted, data flows, critical-flow sequence/flowcharts, ER per datastore — each verified against the code it depicts, each naming the run date and source paths it was drawn from.
- `docs/pfct/architecture.html`: the standalone dossier embedding every diagram with its detailed explanation (purpose, how to read, findings, evidence/unknowns, consequence), plus dimensioning charts and whichever section-7 views the evidence supports — self-contained, offline-capable, printable.
- Done when: every entry point and datastore appears on a diagram; every data-carrying flow is listed; every component carries a dimensioning row and a disposition with evidence; every diagram carries its explanation in the dossier and the inventory; and anything you could not inspect is recorded as a gap with the access or tooling it needs. Move on — steps 2-4 consume this model; do not load their briefs yet.
