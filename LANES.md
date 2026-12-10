# Lane manifest

The single page that answers "which files exist and what must be inside each one". Fixed by the phase plan and the technique table below. Read it before writing any lane.

Every lane also satisfies the base template: `## Method`, `## Scope and inventory (measured)` (cross-cutting) or `## Scope and inventory` (domain), `## Findings`, `## Verification gates`, `## Acceptance criteria`, `## Audit status`, a `coverage:` line, and a `signoff:` line. The tables below list only what is added on top.

## Cross-cutting lanes (10 to 19)

| Lane | File | Technique | Required sections beyond the base | Evidence | If the precondition fails |
|---|---|---|---|---|---|
| 10 | `10-core-platform.md` | Census and shape | `Largest files and their risk`, `Component audit`, `Claim drift` | static | n/a |
| 11 | `11-api-contract.md` | Contract ladder | `Contract ladder (measured)`, `Silent gaps` | static | n/a |
| 12 | `12-silent-failures.md` | Silent failure hunting | `Silent-failure patterns (measured)`, `Production silent-failure evidence` | static, plus production for the plugin query | `standard` |
| 13 | `13-migrations.md` | Migration ledger reconciliation | `Migration trees and applied ledger`, `Unowned objects` | static, plus `schema_migrations` | `standard` |
| 14 | `14-gates.md` | Gate execution and theatre | `Gates and their results`, `Theatre signals` | project toolchain | `inventory-only` |
| 15 | `15-deploy.md` | Deploy topology, plus dependency posture | `Deploy state machine`, `Activation proof`, `Dependency and platform posture` | static, plus SSH | `inventory-only` |
| 16 | `16-pipelines.md` | Pipeline stage tracing | `Stage counts`, `Drop-off analysis` | production | `inventory-only` |
| 17 | `17-indexes.md` | Index and query verification | `Index inventory`, `Plan review` | production | `standard` |
| 18 | `18-page-audit.md` | Page audit at scale | `State-coverage matrix`, `Worst offenders` | static | n/a |
| 19 | `19-visual-review.md` | Rendered review, plus token census | `Rendered review (route × viewport)`, `Design token census` | browser tooling | `inventory-only` |

The folds are not optional: `Component audit` and `Claim drift` belong to lane 10; `Dependency and platform posture` belongs to lane 15; `Design token census` belongs to lane 19. The table above assigns them there so no separate file is created.

## Domain lanes (20 to 59)

- One file per lane, `NN-<domain>.md`, where `NN` is the lane number from `03-lanes.yaml`. Never renumbered, never reused.
- A batched lane is named for the first member and lists every member in `## Scope and inventory`; its coverage is `standard`.
- An inventory-only lane is enumerated without findings; it is listed in `coverage-debt.md`.
- Use template B.2 with all 25 required headings (including `### Unit registry` under Scope, `## UI/UX analysis`, `## Theoretical underpinnings`, `## Architecture and control flow`, `### Innovation analysis`, `### AI-native analysis`, `## File-by-file analysis`, and `## Deepening pass`), and twenty requirements in `## SOTA baseline`, each carrying a source tag the gate can see.
- Theory and diagrams are part of the lane, not garnish: the conformance table judges each component against its theoretical claim, and the two mermaid diagrams render to committed SVGs at `docs/pfct/diagrams/<NN>-<domain>-architecture.svg` and `-control-flow.svg` (protocol in `DISSECTION.md`, Diagrams). The gate fails a lane whose SVG is missing or a stub. Twenty is the operator floor; ten is what a vendor brochure offers. Include domain table stakes explicitly, even at parity: the capabilities every competitor has and a buyer would reject the product without. The sixteen hygiene and management clusters in `CAPABILITY.md` are platform level, never omitted, and never counted among the twenty: those are domain requirements. The gap triplet (`New capability`, `capability`, `Link`) sits at column 0, one per gap.
- Add `## Quality bar` with the seven properties from `QUALITY.md`, each measured. That section is required by `pfct_check.py quality`, not by the `lanes` check, so the two gates stay separable.
- Assignment itself is mechanical (`DISSECTION.md`, Phase 3): `risk_score` is sensitivity + user_impact + mutation_weight + liveness_weight in the documented bands, coverage follows the documented thresholds, and the gate recomputes the sum and reconciles assigned-plus-deferred against `00-inventory.yaml`. A domain in a lane that the dissection never found, or an inventory domain neither assigned nor deferred, fails Phase 3.
- Before any lane file is written, run the escalation sample (`DISSECTION.md`): one mutating handler from the highest-churn inventory-only domain and one from the highest-mutating batched member, checked against their scored sensitivity. A contradiction reassigns that domain before lane numbers freeze.

## Every lane, in order

1. Read the technique in `TECHNIQUES.md` (cross-cutting) or the domain's assignment in `03-lanes.yaml` (domain). The commands are there, not here.
2. For a domain lane, enumerate the capability universe from the four sources in `CAPABILITY.md`, before reading the domain's code.
3. Run the technique's commands; record each command and its output.
4. Draft the file from the template.
5. Pre-verify each finding's `verify_cmd`. Reject anything unconfirmed into `RUN-LOG.md`.
6. Apply the deepening pass (`VERIFY.md`) to the three highest-severity findings. Read the code at `file:line`.
6b. Re-read the lane you just wrote, section by section, and ask whether each one carries a measurement rather than a heading. Record it in `## Self-review`: what you re-read, what you changed, what remains weak.
7. Write `docs/research/<lane-number>-<lane-name>/README.md` for a domain lane, with the seven sections in `RESEARCH.md` section 2. Archive every source it cites under `docs/research/sources/` and list it in `INDEX.md`.
8. Run `python3 bin/pfct_check.py --root <target> lanes`. Only then write `_phases/<NN>.done`.

Findings reach `findings.yaml` at Phase 7, not Phase 5. Lanes carry the Markdown table; the ledger is assembled once.

## Commands outside the read-only allowlist

These commands are specific grants that extend the read-only allowlist, with one limit: no technique may write outside the three write roots.

| Lane | Command class | Rule |
|---|---|---|
| 14 | `<typecheck>`, `<lint>`, `<test>` | Run only when the runner's output paths are gitignored. After each run, `git status --porcelain \| grep -vE '^.. docs/(pfct|plans/pfct|research)/' \| wc -l` must still print `0`. If it does not, record the precondition failure and degrade to `inventory-only`. Do not attempt to revert. |
| 15 | `node -e`, `du -sh` | Read-only inspection of manifests and disk use. Permitted as reads. |
| all | `psql` | Always inside a `READ ONLY` transaction. Never `EXPLAIN ANALYZE` against production unless the statement is a `SELECT`; `ANALYZE` executes the query. |

## Markers

Write `_phases/<NN>.done` only after the lane check passes, with:

```yaml
phase: 20
completed_at: <Z timestamp>
inputs_hash: "sha256:<hash of the sorted inputs and their contents>"
check_output: "<the lane check's stdout>"
```

## Characters

No U+2014 in any lane, at any position, in any file under `docs/pfct/`. Use a comma, colon, semicolon, or hyphen. If `CONSTRAINTS.md` forbids additional characters, honour those too.
