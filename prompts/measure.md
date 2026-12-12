# Measure brief

Use this in step 3, after the target is judged sound and before changing any product code. It turns the target into executed facts: every job, risky path, hot path, trust boundary, censused form, and screened surface either has a check that runs, or an explicitly recorded budget/probe that cannot yet run and the harness or access it needs. Quality (look, feel, architectural elegance) is not measured here; it is judged in step 6.

## Objective

By the end of this step, `docs/pfct/invariants.yaml` contains one executed `correctness` or `coverage` invariant per job, risky path, hot path, trust boundary, censused form, and screened surface that this step inspects — or `aim.md` records that item as an unexecuted budget or unprobed surface with the harness/access it needs and a plan item to obtain it. Run the baseline `score` before changing product code.

Load only this brief for this step. The router (`$KIT/prompt.md`) governs paths, autonomy, delegation, and global prohibitions; `$KIT/prompts/design.md` section 11 lists the interface-floor check categories this brief executes.

## The invariant contract

Facts get executed checks in `invariants.yaml`, each a command that exits 0 when its statement holds. Tests go in the repository's own test suite, so they keep protecting the product after the run.

| Dimension | Write |
|---|---|
| `coverage` | End-to-end tests per job, from its trigger to its done outcome, with real data, driven through the interface its actor actually uses (a real browser for a screen, the public API for an integration), so a passing test proves the affordances exist and work: the normal path, a blocked path (missing input or a failed gate), an actor without the authority to do it, and, where the job allows, a reversal or reopening. A job is done when authority is enforced on the server, the audit record names the actor, reason, before and after, evidence and time, and the interface shows the state, owner, next action, blockers, deadline and history |
| `correctness` (lifecycles) | For each modelled lifecycle: illegal transitions are refused, terminal states stay terminal, and every gate is enforced on the server |
| `correctness` | Invariants on the risky paths: authorization, failure handling (a failed action never reports success), data integrity, and anything that moves money or machinery |

## Performance: inspect, budget, execute

Before writing any performance check, inspect: name every core job's hot paths (the list, search, report, export, and background job each job actually calls), the cardinality each runs at in production (rows, files, concurrent users — from data or the owner's records, never from the code's optimistic constants), and the algorithmic shape of each hot path (seek or scan, N+1 or batch, paginate or load-all, index or filter-in-memory). Then set a budget per hot path in `aim.md` — p95 latency at stated cardinality, throughput, and resource ceiling — and write one `correctness` invariant per hot path that executes the budget: a seeded dataset at production cardinality (generated fixtures at that scale, never a handful of rows), the timed operation, and a pass/fail budget enforced by the command's exit code. Where a budget cannot yet be executed (no harness, no seed data), record it in `aim.md` as an unexecuted budget with the harness it needs, and plan the harness (step 4) — never silently drop the path. A missed budget is remediation backlog for step 4, recorded and planned, never a reason to stop. Web-surface budgets are the interface floor below (lab LCP, CLS, CWV per route).

Severity adjudication: classify each defect with the AGENTS.md floors. Where the run header records an adopted compiled severity module for this model family (`prompts: severity=compiled(<family>)`, artifact `$KIT/dspy_spike/results/compiled_prompts.md`), adjudicate with that compiled text; the floors remain normative on any conflict, and a conflict is evidence for the next fixture batch, not a silent override. With no adopted module, the prose floors are the procedure.

Think in orders of magnitude, not demo data: a check at 12 rows proves nothing about the 50,000-row queue. If production cardinality is unknown, say what you found, seed at the largest defensible scale you can generate, and record the assumption beside the budget.

## Security: inspect the threat surface, then probe it

Before writing any security check, inspect and record, in `aim.md`: the trust boundaries (every entry point where untrusted input, another tenant's data, or a lower-privileged actor meets privileged capability); the authentication and session model (how identity is established, how sessions expire and rotate, where credentials live); the authorization model (every role/permission, and which server-side check enforces it on each route and job); the data classification (what is identity/sensitive, where it is stored, exported, logged, or sent to third parties); every external boundary (webhooks, file upload/parse, redirects, URL fetch, deserialization, template rendering, SQL/query construction, shell execution); the cryptographic inventory (every algorithm and protocol in use — TLS key exchange and signatures, certificate chains, token signing algorithms, encryption at rest and in transit, password KDFs, code and document signatures, KMS/HSM dependencies — with key lengths and the library/provider for each); the confidentiality lifetime of the data that cryptography protects (harvest-now-decrypt-later exposure: ciphertext recorded today that a future cryptographically relevant quantum computer could decrypt, weighted by how long the data must stay secret); and crypto-agility (whether algorithms can be swapped by configuration behind an abstraction, and the dependency path to the NIST post-quantum standards — ML-KEM for key establishment, ML-DSA and SLH-DSA for signatures — including hybrid key exchange during transition); the dependency and secret surface (lockfiles, known-vulnerable packages, committed secrets); and the agent surfaces ($KIT prompts/design.md 5a: what a delegated agent can reach, scope by scope). Think like the attacker who wants this product's data or actions, not like its author: for each boundary, record the concrete abuse (broken access control, injection, SSRF, stored XSS, session fixation, privilege escalation, excess agency) and the evidence that would prove or refute it. Then write one `correctness` invariant per surface: an executed probe (a real request through the real interface as each actor, including the wrong actor, the unauthenticated actor, and the same-tenant different-owner actor) that exits 0 only when the boundary holds. A failing security invariant is remediation backlog for step 4 with its severity stated — planned and prioritized, never a reason to stop, and never weakened to pass. Where a surface cannot be probed in this environment (no credentials, no staging), record it in `aim.md` as an unprobed surface with the access it needs, and plan that access. A cryptographic inventory with no recorded migration path for long-lived confidential data is a named gap with a plan item (hybrid key exchange first, then signature migration by data lifetime), never a silent pass — post-quantum enablement is evaluated like any other security surface: inspected, inventoried, and remediated in the open. Reference horizons from $KIT/docs/research/pqc-enablement/: discovery and inventory on the 2026-2028-class milestones (EU first steps 2026-12-31; NCSC discovery by 2028); data with confidentiality lifetime of 10+ years (the EU high-risk class, F-PQC-Q3-03) has PQC transition complete on the 2030-class horizon — hybrid key establishment first per F-PQC-Q4-03 (F-PQC-Q2-03/04); quantum-vulnerable key establishment and signatures are deprecated after 2030 and disallowed after 2035 (IR 8547 final, F-PQC-Q2-01) — record the target's adopted dates against these references and its Mosca X+Y vs Z-band statement per long-lived data class (F-PQC-Q3-01/02). Symmetric cryptography at >=128-bit classical security needs no quantum transition (F-PQC-Q6-01); SHA-1/224-bit hash usage is a current classical finding, not a quantum one (F-PQC-Q6-04). Certificate plans show chain-size arithmetic against the ~10 kB congestion cliff and name the composite-vs-parallel-chain choice with its security property (F-PQC-Q5-03, F-PQC-Q8-01).

Reading the code and listing controls is not inspection. The inspection is the abuse case per boundary, written down before the probe exists; a boundary with no recorded abuse case has not been inspected, whatever checks surround it.

## Interface floor

For a product with a screen, add the interface floor as `correctness` checks, run in a real browser on every route and declared state, in light and dark (`$KIT/prompts/design.md` section 11): no serious or critical axe-core violations; contrast 4.5:1 for text and 3:1 for large text and controls; a keyboard walk that reaches every control with visible focus and no trap; targets at least 24 by 24 CSS px; no horizontal overflow at 320 px; no non-essential motion under reduced motion; lab LCP at most 2.5 s and CLS at most 0.1; no hard-coded design values outside tokens; every data-bound view rendering its empty, loading, error, partial and offline states.

## Forms census

If the product has forms, census every form and orphan control in the repository into `aim.md` (design.md 5a) and write at least one correctness invariant per censused form — label association, error linkage and announcement, validation timing, disabled inputs. A malformed form's failing invariant is remediation backlog for step 4, recorded and planned, never a reason to stop.

## What quality is not measured here

Quality is not measured here. How the product looks, how it feels to use, and how well it is built are judged in step 6, by intelligence, with reasons. Add an executed check for a quality only when it guards a fact you never want to lose, such as a dependency rule the architecture relies on.

## Baseline and proof

Run `python3 "$KIT/bin/pfct_check.py" --root "$REPO" score` before changing any product code. The first run records the baseline, and most checks should fail. A check that has never failed proves nothing, so `score` refuses to count it: for a check that passes from the start, break the code once (remove the guard, inject the fault), run `score` to watch it fail, then restore (`$KIT/docs/probe.md`).

## Attention standard for this step

Measure is where manic attention pays or is exposed as absent — and attention here means intelligence applied to the whole surface, not ticking boxes. Inspect whole routes, forms, boundaries, and hot paths; reason about the abuse case, the budget, and the edge case (empty, oversized, wrong actor, slow network, partial failure) before writing the check, because a check written without its negative case proves the happy path only. The executed invariant is the floor that keeps the fact honest; the inspection judgement is what decides which facts matter. Record every gap your judgement finds as a failing invariant or an unexecuted/unprobed entry; a surface you did not inspect is a gap to name, never a silent pass.

## Outputs and done criteria

- `docs/pfct/invariants.yaml`: one invariant per job path, lifecycle rule, risky path, hot path, trust boundary, censused form, and screened surface — or a recorded unexecuted/unprobed entry in `aim.md` naming the harness or access needed.
- `docs/pfct/aim.md` additions: hot-path budgets at stated cardinality, the trust-surface inventory with an abuse case per boundary, and the forms census.
- Baseline recorded by the first `score` run, before product code changes.
- Done when every item above either executes or is recorded as unexecuted/unprobed with its blocker and the plan item that obtains it. Move to step 4 (Plan); do not load step 4's brief until this step's outputs exist.
