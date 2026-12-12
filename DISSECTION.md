# Dissection: from repository to reviewable parts

A PFCT run can only be as correct as its partition of the repository. If the domains are wrong, every lane inherits the error: findings attach to the wrong part, controls are averaged over unlike code, plan items scope to boundaries that do not exist, and "improve by parts" degenerates into improving by guess. This file defines how Phase 0 dissects a repository into domains, components, and subsystems, and how Phase 3 turns that dissection into lanes. It is the missing middle of the kit: previously the scoring formula and batching rules lived only in the archived manual, and the operative docs said no more than "first path segment".

Research basis, briefly: architecture recovery from source is a solved-enough problem to be systematic about (module-view recovery, clustering by dependency and context, iterated with human judgement), and change risk concentrates where size and churn coincide (hotspot files attract a disproportionate share of later bug fixes). Dissection therefore uses three independent signals: structure, data, and history: and treats agreement between them as confidence.

## What dissection produces

Phase 0 writes the dissection into `00-inventory.yaml` (structured) and `00-inventory.md` (narrative: derivation per domain, boundary doubts, shared kernel, deferred questions). Nothing downstream invents its own partition:

- Phase 1 counts controls per domain from this map.
- Phase 3 scores and assigns lanes from this map, and reconciles against it.
- Phase 6 derives shared services from the dependency edges recorded here.
- Phase 10 plan items scope to these components, and re-measurement is per component.

## The derivation ladder

Derive domains by the first rung that yields a defensible partition. Record, per domain, which rung produced it (`derivation`) and how many independent signals agree (`confidence`: `measured` = two or more rungs agree, `inferred` = one rung, `unknown` = unresolved and provisional). First-path-segment is rung 2 raw material, never a final answer on its own.

| Rung | Signal | How |
|---|---|---|
| 1 | Explicit bounded modules | Top-level packages/directories named for a business capability that contain their own routes and models (`apps/<service>`, `src/<domain>/`, `modules/<domain>/`). Evidence: directory listing plus handler count inside it. ADRs or architecture docs naming bounded contexts (intake `prior_research`) count as rung-1 evidence when present. |
| 2 | Route resource grouping | Normalize every route path (strip the API prefix, a version segment such as `v1`, and a locale segment), then group by resource root. Merge aliases (singular/plural, old/new prefix) only with evidence: same handler directory, same table, or a redirect route. Record every merge in the narrative. |
| 3 | Data ownership | Assign each table to the domain that owns its schema, holds its foreign keys, or is its sole writer in code. A table written by two domains is **shared**: name it in both domains' narrative, assign it to neither one's `tables` list silently. |
| 4 | UI reconciliation | Group UI routes by navigation/feature area and reconcile names to API domains and to the segments and jobs in `00-users.yaml` (`USERS.md`). A UI-only area becomes a domain marked `ui_only` in its derivation; do not force it into an API domain by name similarity. |

Reconciliation is part of the rung, not an afterthought: after deriving, every API unit belongs to exactly one domain or to `api.unassigned` with a reason; the same for UI units against `ui.domains`; every table is owned, shared, or unassigned. The `phase-0` gate checks the arithmetic: domain units sum to `api.total` (unassigned dict entries with a `units` count included), mutating units sum to `api.mutating_total` when present, UI domains sum to `ui.total`.

## Unit taxonomy: domains, modules, components, subcomponents

A domain is still too coarse to work against directly. This kit, following the Lindela run's lane practice, fixes four levels and enumerates all of them in Phase 0. A lane is accountable for an explicit list of units at every level below its domain, and nothing outside the list is silently in or out of scope.

| Level | Meaning | Examples (generic) |
|---|---|---|
| Domain | Business capability area produced by the derivation ladder | billing, orders, identity |
| Module | Deployable or package boundary with its own root | an app, a service, a plugin package, a shared library package |
| Component | A coherent surface or subsystem inside a module: a route family, a page group, a pipeline stage, a plugin, a job | refunds API, nightly reconciliation job, report builder |
| Subcomponent | The file-level or function-group part that implements one slice of a component | refund handler, ledger writer, export serializer |

Enumeration is exhaustive by construction, using the stack's own roots from intake:

```bash
# modules: top-level deployables and packages
ls apps services packages libs 2>/dev/null
# components: route families, page groups, plugin directories, job registries
find <api-root> -name 'route.ts' -o -name 'urls.py' -o -name 'router.*' | sed 's#/.*##' | sort -u
find <plugins-root> -mindepth 1 -maxdepth 1 -type d
# subcomponents: the files inside each component (the file-by-file scope)
find <component-path> -type f | sort
```

Assignment rules:

- Every enumerated file belongs to exactly one subcomponent (or appears in `api.unassigned` / the inventory narrative with a reason). Two components claiming the same file is a dissection defect, resolved before Phase 3.
- A module imported by more than half the domains is the shared kernel: mark it `shared: true` in the component map, assign it to lane 10's scope, and let Phase 6 model its extraction. Domain lanes consume it; they do not re-analyse it as their own.
- The inventory records the taxonomy per domain as `modules: [{name, kind, path, components: [{name, paths, subcomponents: [{name, paths}]}]}]`; the `phase-0` gate requires the modules list, names, paths, and components to exist. Counts still reconcile at domain level (units, mutating, UI), now attributable to named components.
- Each domain lane copies its units into a `### Unit registry` table under Scope and inventory (the lane's accountability list), and every row of its file-by-file table names the component it belongs to. A file in no registry row is out of the lane by accident, which is precisely what the registry exists to prevent.
- Batching (Phase 3) groups domains, never hides units: a batched lane's registry lists every member domain's modules, so the shallow coverage is visible in the artifact rather than discovered later. Lindela's batched lane 38 is the cautionary example: twenty-one domains at six lines each taught every later review that the batch had missed what mattered.

## The component map

Per domain, `00-inventory.yaml` records enough to review, plan, and later re-measure that part without re-deriving it:

```yaml
orders:
  units: 24            # API units (route handlers)
  mutating: 11
  derivation: "rung 2 route grouping; rung 3 agrees (schema orders)"
  confidence: measured
  tables: [orders.orders, orders.order_lines]
  dependencies:        # cross-domain import/call edges, counts from code search
    out: {billing: 3, identity: 5}
    in: {catalog: 2}
  hotspots:            # churn x size, 90 days of git history
    - {path: apps/orders/api/list.py, commits_90d: 31, lines: 1402}
```

Field rules:

- `dependencies.out`/`in`: count import or call references crossing into another domain's root (relative imports, package imports of sibling domain modules, HTTP calls to another domain's routes where statically visible). Exact counts per edge are less important than the shape: who depends on whom, and who is upstream of everyone (the shared kernel: code imported by more than half the domains belongs to no domain lane; Phase 6 models it as a shared service).
- `hotspots`: per domain, the files where churn and size coincide. Commands:

```bash
git log --since=90.days --name-only --pretty=format: | sort | uniq -c | sort -rn | head -40
find <api-root> <ui-root> -type f -exec wc -l {} + | sort -rn | head -25
```

Intersect the two lists per domain; record at most five files per domain with commits and lines. If history is shallow (under 90 days or under 20 commits), record that limitation in the narrative and set confidence accordingly; never fabricate churn.

- `tables`: owned tables only (rung 3). Shared tables go in the narrative and in both domains' Phase 5 evidence, assigned to neither list.
- AI surface candidates: unstructured inputs, classification points, generation points, and anomaly-prone flows noticed during enumeration. Candidates only; the per-component embed/defer/deterministic judgement belongs to the domain lane's AI-native analysis (`CAPABILITY.md`), grounded in `00-users.yaml` pains.

Domain names are lowercase, stable once Phase 3 fixes lane numbers, and identical everywhere they appear (`sensitivity.yaml` keys, `01-controls.yaml`, `03-lanes.yaml`, lane filenames). Renaming a domain after Phase 3 is a dissection change: record it in `RUN-LOG.md` with the reason.

## Phase 3: from dissection to lanes

Phase 3 scores every domain and assigns coverage. The score is arithmetic, not judgement by another name: `risk_score = sensitivity + user_impact + mutation_weight + liveness_weight`, recorded per lane row in `03-lanes.yaml` with `rationale` naming the source of each band. The gate recomputes the sum.

| Component | Bands |
|---|---|
| `sensitivity` | identity 40, sensitive 30, operational 20, public 10, from the data classes the domain touches (Phase 2 evidence outranks name keywords; `config/sensitivity.yaml` overrides win per domain; record which source won) |
| `user_impact` | 20 if an intake core job enters in this domain, 10 if it supports a core job, 0 if peripheral or internal-only |
| `mutation_weight` | 20 if mutating units >= 10, 10 if 1 to 9, 0 if read-only |
| `liveness_weight` | 20 if production evidence shows activity within 30 days, 10 if within 90 days or unknown/degraded (provisional, never rewarded with 0), 0 only when deadness is proven (no rows in 90 days and not deployed) with the evidence cited |

Coverage assignment:

| Coverage | Rule |
|---|---|
| `deep` | `risk_score` >= 60, or sensitivity >= 30 with mutating > 0, or user_impact 20 with mutating > 0 |
| `inventory-only` | `risk_score` <= 20 **and** sensitivity == 10 **and** mutating == 0 |
| `standard` | everything else |

Batching, when domains outnumber the 40 lane slots (20 to 59): sort non-deep domains by (risk_score ascending, name), pack into batched lanes of at most five domains, named for the first member, coverage `standard`, every member listed in the lane's `domains` and in `coverage-debt.md`. Never batch a deep-eligible domain. Never batch a sensitivity >= 30 domain together with public-only domains; averaging unlike risks is how a billing domain ends up reviewed as a brochure page.

Deferred: domains still unassigned after batching go in `03-lanes.yaml` under `deferred:` with a reason, and into `coverage-debt.md`. The `phase-3` gate enforces the whole contract: every inventory domain is assigned or deferred, no lane names a domain the dissection never found, risk scores equal their components, coverage is in the closed set.

## Escalation sampling: dissection is iterative

A one-shot partition that is never checked against reality will be wrong somewhere, and inventory-only or batched domains are where it will be wrongest. Before Phase 5 lane files are written, sample the least-reviewed parts:

1. Take the highest-churn `inventory-only` domain and the highest-mutating member of any batched lane.
2. Read one mutating handler and its tests in each. Check the scored sensitivity against the data actually touched, and look for a defect of P1 or above.
3. If either sample contradicts its score (sensitivity under-classified, or a P1+ defect present), escalate that domain: give it its own lane at its scored coverage and renumber Phase 3 assignments **before** any lane file exists. Lane numbers are only immutable from the first lane file onward.
4. Record the sample, its outcome, and any escalation in `03-lanes.md` and `RUN-LOG.md`. A sample that confirms the score is also recorded; it is what makes the deferred remainder defensible.

## Diagrams as code

Every domain lane documents its shape twice: as mermaid source in the lane, and as a rendered SVG artifact committed beside it. A diagram that lives only as an image rots silently; a diagram that lives only as source is unreadable to half its audience. Both are committed, and they change together.

- `docs/pfct/diagrams/<NN>-<domain>-architecture.mmd` renders to `<NN>-<domain>-architecture.svg`: components, data stores, and cross-domain edges with direction.
- `docs/pfct/diagrams/<NN>-<domain>-control-flow.mmd` renders to `<NN>-<domain>-control-flow.svg`: the request/data control flow, as a flowchart or sequence diagram per lane.
- The platform graph is `docs/pfct/diagrams/90-platform.mmd` rendered to `90-platform.svg`, embedded from the same source in `90-architecture.md`.
- Current-state architecture set (step 1, `$KIT/prompts/architecture.md`): `00-context` (C4 level 1: system, users/agents, external systems), `00-containers` (C4 level 2: deployables, datastores, queues), `<domain>-components` (C4 level 3 where size or coupling warrants), `dataflow-<flow>` per major data flow with trust boundaries drawn, `flow-<name>` sequence/flowchart per critical flow (auth, payment, pipeline, approval), and `er-<store>` entity-relationship diagrams from schema/migrations/ORM. A level/store that genuinely does not exist is recorded in `architecture-inventory.yaml` with its evidence instead of diagrammed.

### Code dimensioning

Dissection's numbers are the dimensioning baseline; the architecture investigation (prompts/architecture.md section 4) extends them per component: SLOC by language/component (counting convention stated), file and function counts, largest files/functions, complexity from a tool already present on the machine (named with version; never install one for a run), in/out coupling from reference searches, churn hotspots (size x recent commits, window stated), test adjacency, and dead-component candidates with reference evidence. The v1 maintainability scorecard below remains the reporting shape; in the current loop it lives in `architecture-inventory.yaml`'s `dimensioning` rows and its worst rows become plan items (removals, extractions, hotspot shrink), not prose observations.

Render with whatever is available, in this order, and record the tool in the lane's Audit status:

```bash
npx -y @mermaid-js/mermaid-cli -i docs/pfct/diagrams/20-billing-architecture.mmd -o docs/pfct/diagrams/20-billing-architecture.svg
curl -s -X POST -H 'Content-Type: text/plain' --data-binary @docs/pfct/diagrams/20-billing-architecture.mmd https://kroki.io/mermaid/svg > docs/pfct/diagrams/20-billing-architecture.svg
```

If neither is available, hand-author the SVG drawing exactly the graph the mermaid source describes and label it a hand-rendered fallback in the lane. A stale SVG is a wrong diagram, which is worse than none: regenerating is part of changing the mermaid, in the same commit. The `lanes` and `phases` gates check that both SVGs exist, parse as SVG, and are not stubs.

**Presentation.** Diagrams ship inside a standalone architecture dossier (`docs/pfct/architecture.html`, Claude-artifact style: one self-contained HTML file, inline CSS/SVG, no network dependencies, offline and print capable, light/dark via `prefers-color-scheme`). Every diagram carries detailed explanatory text beside it — purpose, how to read it, what it shows, evidence and unknowns, and the consequence for a disposition, budget, or boundary — mirrored in `architecture-inventory.yaml`'s `diagrams:` entries. A bare diagram with no explanation is non-conformant however accurate its edges are, because the reader cannot tell what to conclude from it. The dossier also carries the wider visibility views the evidence supports (prompts/architecture.md section 7): deployment/operations and observability maps, the data catalog, dependency/supply-chain graph, decision records, dimensioning charts, and before/after disposition deltas. Regenerate the dossier in the same commit as any diagram change.

## Platform composition: reuse before duplication

Dissection exists at platform level too. Phase 6 (`90-architecture.md`, `90-dedup.yaml`, `90-services.yaml`) answers, with evidence from every lane:

**Duplication audit, three passes.** (1) Capability duplicates: normalized backlog names and taxonomy keys proposed by two or more lanes (the `verify` gate already flags unannotated cross-lane name duplicates). (2) Algorithm duplicates: the same algorithm reimplemented in two domains, found by searching for the technique's signature idioms (same rate limiter copied, same pagination walker, same retry loop) rather than the name. (3) Dependency hubs: Phase 0 edges with high in-degree are shared-kernel candidates whether or not any lane named them.

Each duplication set gets one composition rule (recorded as `rule` in `90-dedup.yaml`): touches every table or same semantics across lanes becomes a platform service with one owner lane; materially different semantics become a shared mechanism with per-domain configuration; genuinely domain-unique stays owned; not actually duplicated is not built. The gate requires every set to name its capability and at least two lanes.

**Reuse, generality, extensibility.** Extract a shared service when three or more domains duplicate a capability or the shared kernel's in-degree shows every domain depending on it anyway. Prefer one parametrized mechanism over per-domain copies; a copy must argue why the shared mechanism's configuration cannot express it. New capabilities join the taxonomy once, with variants as configuration, not as near-identical keys per domain.

**Maintainability scorecard.** Per domain, from dissection and lane evidence, in the spirit of the SIG maintainability model (volume, duplication, unit size, unit complexity, coupling and cohesion, benchmarked against comparable systems): volume and largest units, duplication sets touching the domain, hotspot concentration (share of churn in its top five files), dependency in/out degree, test adjacency from Phase 1, and dead or unmaintained components. The scorecard lives in `90-architecture.md` under the dependency graph, and its worst rows become programme backlog items with owners. Maintainability is optimized by shrinking hotspots and extracting shared kernels, not by exhortation. Dimension names follow `QUALITY.md` (Code quality dimensions): this scorecard covers complexity, duplication, coupling, and deadness at domain level, while the per-item gates in `EXECUTION.md` cover the same dimensions at diff level.

## Improving by parts

Dissection exists so work can be scoped, sequenced, and re-measured per part:

- Plan items cite files inside named domains; a plan item spanning domains must say which boundaries it crosses and why (usually a shared-kernel change, Phase 6).
- After Phase 10, re-measure per component, not only per finding: the execution report records, for each touched domain, its unit/mutating counts and gate results before and after. A fix that improves the ledger while growing the hotspot is visible only at this resolution.
- On a re-run, domain names and derivations persist; a derivation change (rung, merge, or split) is recorded with its evidence, because lane history hangs off these names.

## Anti-patterns

- Domains copied from the nearest directory listing without rung 2 normalization (a `v1` and `v2` prefix becoming two "domains", or `/api/health` becoming a domain).
- One domain per file (the inverse failure: 300 lanes of trivia, every cross-cutting concern orphaned).
- Forcing shared tables and shared libraries into a single owning domain so the arithmetic looks clean.
- Scoring sensitivity from the domain's name ("press" sounds public) against Phase 2 evidence that it stores personal data.
- Treating the Phase 3 partition as settled: no sampling of inventory-only domains, so the least-reviewed parts stay least-reviewed forever.
