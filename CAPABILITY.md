# Capability discovery

A review that only finds defects produces a platform that works and is still not the best. This file governs the other half: deciding **which capabilities should exist**, at what standard, and proving that the answer came from evidence rather than from the reviewer's memory.

## The problem it solves

Each domain lane owes a SOTA baseline and a capability gap analysis. The baseline is twenty requirements. Ten is roughly one per line of a vendor brochure; twenty forces the enumerations to be read. Without a method the list comes from the model's priors, which are a census of the average product in the training data, not the frontier.

The result is a review that recommends what everyone already shipped two years ago, and calls it state of the art.

## Four enumerations, before the platform is examined

For each domain, enumerate the capability universe from four independent sources. Record all four in `docs/research/<lane>.md` before reading the platform's own code, so the platform cannot anchor the list.

| Source | What it yields | Minimum |
|---|---|---|
| Standards and regulation | mandatory and graded requirements (OWASP ASVS, WCAG, ISO, sector rules) | one T1 document, archived, or a recorded negative result |
| Competitor teardown | capabilities a buyer can actually select today | one capability matrix per selected competitor, from docs not marketing, or a recorded negative result |
| Literature and practice | techniques the market has not shipped yet | two T1 or T2 sources, archived, or a recorded negative result |
| Incident and failure record | capabilities that exist because their absence was costly (CVEs, postmortems, regulator findings) | one source or a recorded negative result |

A source class that yields nothing is a negative result, recorded in the lane's research note (`DEEP-RESEARCH.md`, `RESEARCH.md` section 3). It is not a reason to stop: the enumeration is recorded as `false`, the claims that depended on it are downgraded, and the list is built from the sources that did answer.

The twenty baseline requirements are the raw material, not the output. Several requirements usually collapse into one capability: "validate CSRF", "bind tokens to session" and "rotate on privilege change" are three requirements and one capability, `session.binding`. The model records the capability, not the requirement list.

A capability that appears in none of the four is a preference. It does not enter the model at all: remove it, or evidence it from an enumeration. Optional importance and a deferral reason do not excuse unevidenced capabilities. The gate also warns when a capability is found by fewer than three of the four: two enumerations agreeing is a lead, not a universe.

## The frontier

Each capability records the **best known implementation**, not the average:

<!-- vocab: CAP_CLASSES absent partial parity frontier beyond -->
<!-- vocab: CAP_IMPORTANCE critical table_stakes hygiene management differentiating optional agentic -->
| Field | Meaning |
|---|---|
| `frontier.source` | the archived artifact showing the best implementation or the requirement |
| `frontier.statement` | what the best implementation does, as a measurable property |
| `class` | where the platform sits: `absent`, `partial`, `parity`, `frontier`, `beyond` |
| `importance` | `critical`, `table_stakes`, `hygiene`, `management`, `differentiating`, or `optional` |

`frontier` is a position in the world, so it needs a citation with its conditions discharged (`RESEARCH.md` section 5). "Best practice" is not a frontier.

Hygiene and management are maximized, not merely modelled: a parity-or-better class on a hygiene or management entry needs measured proof attached to the entry (a command with output, a benchmark id, or a census count), because "present" is the weakest claim those clusters can make. An entry that cannot produce the measurement is recorded honestly at its measured class; the finding-first rule for below-parity entries above then applies.

A frontier is only required for `differentiating` capabilities. Table stakes are judged by the market and the regulator, because demanding that hazard ingest be "state of the art" produces ceremony, not warnings.

## Judgement is part of the method

The four enumerations produce candidates. They do not produce the full requirement set, because the capabilities users take for granted are exactly the ones nobody writes a standard for and no competitor advertises.

The agent must therefore add, and the gate expects:

| Kind | Test | Examples in a warning platform |
|---|---|---|
| Necessary, domain | a credible product in this category has it, and its absence disqualifies the product | multi-hazard ingest, geographic or administrative targeting, dissemination over several channels, alert acknowledgement, language coverage, event time versus issue time |
| Adjacent | one step from the core job, and the job is incomplete without it | bulk polygon import beside a drawn polygon, scheduled test drills beside a live alert |
| Useful | raises the ceiling on the core job | saved watchlists, per-region templates, message pre-approval chains |

The test for a domain table stake is market evidence, not intuition: **every selected competitor offers it, and a buyer would reject the product without it.** Both halves must hold. A feature every competitor has but nobody needs is a commodity to drop; a feature nobody ships yet but the domain requires is `critical`.

A capability that is necessary, adjacent, or useful belongs in the model even when its `class` is `parity` and the frontier is "every competitor has it". Omitting table stakes to keep a list of impressive differentiators is the failure this section exists to prevent.

## Hygiene, management, and agentic access are always in scope

Product and platform hygiene, and the management surfaces that operate it, are not domain optionalities and not deferrable. Every run models them explicitly, at platform level, against a world-class bar. Their absence is a defect in every domain at once.

The bar is not "present". It is match or beat the best selected competitor on the axis, with the comparison archived. A hygiene capability sitting at `partial` is a finding with the same weight as a domain-critical one, never a roadmap item for later.

### Eight hygiene clusters

| Cluster | Question |
|---|---|
| `auth_session` | Can a session be stolen, fixed, or left alive? |
| `input_validation` | Is every boundary validated, or does the parser trust the wire? |
| `error_handling` | Does a failure surface, or does it return an empty success? |
| `observability` | Can you tell what happened, to whom, and when, without a debugger? |
| `performance` | Does the product meet its latency budget at real cardinality? |
| `accessibility_i18n` | Is it usable with a keyboard, a screen reader, and a second language? |
| `backup_restore` | Has a restore been executed, not merely configured? |
| `secrets` | Are credentials rotated, scoped, and absent from the repository? |

### Eight management clusters

| Cluster | Question |
|---|---|
| `user_admin` | Can an administrator add, suspend, and remove a user without a database shell? |
| `roles_permissions` | Are permissions assignable and auditable, or hardcoded? |
| `tenant_config` | Can a tenant be configured without a deploy? |
| `audit_review` | Can an operator reconstruct who did what, and export it? |
| `data_export_deletion` | Can a subject's data be exported and deleted on request, completely? |
| `support_impersonation` | Can support see the user's problem without seeing everything else? |
| `migrations_rollback` | Is a failed migration recoverable without data loss? |
| `entitlements` | Is plan or license enforcement real, or a UI flag? |

Sixteen clusters, one capability each at minimum. A cluster that genuinely does not apply is recorded with `class: parity` and a `not_applicable_reason`, which is a judgement the reviewer defends, not a silence.

Post-quantum enablement is not a seventeenth hygiene cluster; it is evaluated inside the security inspection (prompts/measure.md): a cryptographic inventory, harvest-now-decrypt-later exposure by data lifetime, crypto-agility, and a migration path to the NIST PQC standards for long-lived confidential data and signatures. It surfaces as ordinary `secrets`/`auth_session` findings when the inventory is absent or the migration path is missing, and as plan items when remediation is needed.

### Eight agentic clusters

Third-party agents are becoming users of platforms: they act on a user's account, ask questions, and complete jobs without a human driving the screen. A platform is fit for that world only if an external agent can discover what it may do, authenticate under the user's delegation, do the core jobs, ask when blocked, and be audited doing it. This family evaluates that fitness. It is deliberately not prescriptive about mechanism: MCP servers, public APIs, CLIs, event streams, and skill catalogs all count as agentic interfaces if they satisfy the cluster questions; what is evaluated is the fitness, never the brand of protocol. A cluster that genuinely does not apply (a product with no plausible agent users) is recorded `class: parity` with a `not_applicable_reason` the reviewer defends — silence is not an option, judgment is.

| Cluster | Question |
|---|---|
| `discovery` | Can an agent enumerate what it may do (tools, resources, schemas) from a machine-readable catalog, without scraping docs or screens? |
| `delegated_auth` | Does the agent act under the user's delegated, scoped, revocable credentials with its own identity, never the user's password or a shared god-token? |
| `action_surface` | Are the core user jobs reachable as agent-callable actions with the same semantics as the UI, or must agents screen-scrape? |
| `elicitation` | Can the agent ask structured questions mid-task and receive answers (sync or async), instead of guessing or failing silently? |
| `audit_attribution` | Is every agent action attributed to principal + agent + scope in a reconstructable, exportable record? |
| `guardrails` | Are scope limits, confirmations for irreversible actions, and rate limits enforced server-side, whatever the agent asks? |
| `agent_ergonomics` | Are outputs deterministic and paginated, errors machine-readable, actions idempotent where retries are inevitable, and versions discoverable? |
| `evaluation` | Is there an executed check in which an agent actually completes a core job through this interface (the way probe checks invariants), or is agentic fitness only asserted? |

Agentic entries carry `importance: agentic` and `domain: platform`, like hygiene and management; the gate checks the full set of eight. Below parity they require a plan item or finding join, exactly as hygiene and management do. Per-domain agent capabilities (a domain-specific tool an agent should have) are modelled additionally as ordinary domain capabilities; the platform family is the access substrate every domain's agent surface stands on.

**They are not counted in the twenty.** The domain SOTA baseline is domain capability: what a credible product in this category must do for its users. Hygiene and management are platform capability: what any product must do to be operated. Adding "we have backups" to a warning platform's twenty requirements both wastes a slot and hides the requirement that actually belongs to the domain.

The separation is structural, not editorial:

- platform capabilities carry `domain: platform`; the gate rejects a hygiene or management entry scoped to a business domain;
- they live in `capability-model.yaml`, never as numbered items in a lane's SOTA baseline;
- a lane's `## SOTA baseline` counts domain requirements only, and the gate warns when a numbered item reads like plumbing.

`importance: hygiene`, `importance: management`, and `importance: agentic` carry the cluster in a `cluster` field. The gate checks the full set, because a checklist that is sampled is a checklist that gets skipped.

`importance` records which kind you are dealing with:

| Value | Meaning | Frontier required | Plan item required |
|---|---|---|---|
| `critical` | safety, legality, or data integrity; absence is a defect | no, a standard suffices | yes |
| `table_stakes` | domain normal; every competitor has it and a buyer would reject the product without it | no, market evidence suffices | yes |
| `differentiating` | where the platform can lead the category | yes | yes |
| `hygiene` | platform hygiene cluster (see the sixteen clusters above) | a standard or best-competitor comparison suffices; a frontier is required only where the entry claims one | yes when below parity (`absent` or `partial`); no at parity or better |
| `management` | management cluster (see the sixteen clusters above) | as `hygiene` | as `hygiene` |
| `agentic` | agentic-access cluster (see the eight agentic clusters above) | as `hygiene` | as `hygiene` |
| `optional` | useful, not load-bearing | no | yes, sequenced by priority like any other needed work; a reason may explain the sequence, never replace the item |

## AI-native capabilities

Every domain lane analyses, per component and subcomponent, how intelligence should be embedded into its features, capabilities, and functions. The analysis is engineering, not enthusiasm, and it follows six rules:

1. **Deterministic first.** Rules, queries, and transactions solve their class of problems exactly. A model is embedded only where inputs are unstructured, judgement under ambiguity is the work, or generation is the product. A component whose honest verdict is `deterministic instead` records that with its reason.
2. **Pain-anchored.** Every embedded intelligence cites a job or pain id from `00-users.yaml`. Intelligence without a named pain is not embedded: it is removed from consideration or evidenced by a pain first, however impressive the demo.
3. **Token economics by design.** The harness, not the model, sets the spend: what context is assembled (retrieval and schema-linking over context stuffing), which model tier answers first with escalation to a frontier model only on low confidence, what is cached or batched offline, and the token budget per interaction. A design that cannot state its budget does not ship.
4. **Realm expansion over automation.** Prefer capabilities impossible without intelligence (operating on unstructured input, natural-language operation, anomaly surfacing, drafting from aggregates) over automating clicks the deterministic UI already reaches.
5. **Guardrails are part of the design.** Every embedding names its evaluation set (scored before rollout, re-scored on model or prompt change), its human approval point and confidence threshold, its fallback when the model is wrong or unavailable, and its audit record (model, prompt version, output). Untrusted-content rules apply to everything the model reads.
6. **Data boundary first.** Personal and sensitive data stays behind the local model where one suffices; sending data to a hosted model is a stated decision with a reason, never a default.

AI-native capabilities enter the model like any other: taxed by importance, with a frontier that is an archived best-known AI implementation (the kit's own compiled-prompt spike is in `docs/research/ai-native-platforms.md`). Compiled prompts are per model family; the portable artifact is the compiled text plus its scores, consumed by whatever harness drives the model at runtime.

## The join

Three artifacts, one chain. Nothing may skip a link.

```
capability-taxonomy.yaml   the registry of keys
capability-model.yaml      the researched state of each key
plan.yaml                  the work items that close the gap
```

- A capability model entry's `id` is a taxonomy key. A key with no model entry is untracked; a model entry with no key is rejected.
- The taxonomy is built from the lanes, so every key needs an owning lane. Platform capabilities are introduced by lane 10, `10-core-platform.md`, which is the natural owner for hygiene and management. A platform key with no lane is rejected at Phase 7.
- Every `critical`, `table_stakes`, and `differentiating` capability must appear in a plan item's `capabilities`, or in a finding's `required_fix`. Discovery that stops at Phase 5 is not discovery, it is a wish list.
- An `optional` capability below `frontier`/`beyond` is planned and sequenced like any other needed work. `deferral_reason` may record sequencing rationale; it never substitutes for the item. Deferral is not a disposition, at any importance or severity.

A `table_stakes` capability must carry `competitors_offering`, naming at least two of the selected competitors, or a `standard` source. The gate rejects an unevidenced one, because "obviously every product has this" is exactly the claim that turns out to be false.

## The parity rule

Parity is a failure only where the platform claims to lead. For table stakes, parity is the correct target and exceeding it is waste.

| Importance | Target | If the platform is below target |
|---|---|---|
| `critical` | meets the standard | finding, and a plan item |
| `table_stakes` | parity with the market | finding, and a plan item |
| `differentiating` | `frontier` or `beyond`, proven by a winning benchmark row (`QUALITY.md` ranking rule) | gap, and a plan item that names the axis it will win on |
| `optional` | any | planned and sequenced, or dropped from the model with a reason if not actually needed |

`parity` on a `differentiating` capability requires a written justification in `parity_justification`, because it is the expensive way to stay still. `parity` on a `table_stakes` capability requires none, because it is the point.

The gate does not judge whether a capability is worth having. It judges whether the chain from evidence to plan to work item is unbroken.

## Where it runs

| Phase | Action |
|---|---|
| 5 | Four enumerations per domain, before reading the domain's code |
| 8 | `capability-model.yaml` finalized; every core capability mapped to an item |
| 9 | Each frontier citation discharged; each archive verified |
| 10 | The item implements against `frontier.statement`, and its exit test measures that property |

## What this does not do

It does not invent capabilities. If the four enumerations produce nothing beyond what the platform already has, the model says so and the plan contains no capability items. That is a legitimate outcome: a mature platform in a mature market is allowed to be at the frontier, and claiming novelty it does not have is worse than claiming none.

It also does not verify the market's best implementation is good. A frontier is a position, not a judgement. Where the literature and the market disagree, the literature wins and the disagreement is recorded.
