<!-- Example only. A complete domain lane that passes pfct_check.py lanes and quality when saved as NN-billing.md. Fictional measurements, real shape: every number carries the command that produced it. -->
# Lane 20: Billing refunds (apps/billing)

reviewed: 2026-12-10..2026-12-10. Method: static code review, schema audit, and prod read-only DB audit. No prod writes, no config changes, no source changes.

coverage: deep
files_in_scope: 6
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Scope and inventory

- API surface: 14 route files under `apps/billing`, of which 9 export a mutating handler. Command: `rg -l 'def (post|put|patch|delete)_' apps/billing | wc -l` printed 9.
- Money movement: refund creation is the only handler that writes `billing.refunds`; it is called from the admin console and from one nightly reconciliation job.
- Data layer: schema `billing` with 11 tables in production. Command: `SELECT count(*) FROM information_schema.tables WHERE table_schema = 'billing'` printed 11.
- Test surface: 3 test files cover read endpoints only; no test file imports the refund creation handler. Command: `rg -l 'create_refund' tests apps/billing | wc -l` printed 4, all in `apps/billing` itself.

### Unit registry

Every unit this lane is accountable for, enumerated from the Phase 0 dissection. One row per component; subcomponents name the files or functions that implement the part.

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| billing-web (app) | refunds API | refund creation handler | apps/billing/refund.py |
| billing-web (app) | refunds API | ledger and event writer | apps/billing/refund.py |
| nightly-jobs (service) | reconciliation job | attribution writer | apps/billing/nightly_job.py |
| reports-lib (package) | finance reporting | PDF report builder | apps/billing/pdf_report.py |
| billing-web (app) | refund history list | export serializer | apps/billing/export.py |

## SOTA baseline

Twenty domain requirements for a billing and refunds capability, each traced to an enumeration source (standards, competitors, literature, incident record) archived under `docs/research/sources/`:

1. Every refund carries an idempotency key so a retried request cannot double-refund a customer (standards: payment API guidance, archived as src-payments-idempotency).
2. A refund cannot exceed the captured amount of the original charge (standards: card scheme rules, src-card-scheme-refunds).
3. Refunds return to the original payment instrument, never to a destination supplied by the caller (standards: src-card-scheme-refunds).
4. Every manual refund names the operator who approved it, distinct from the operator who created it for amounts above the approval threshold (competitors: vendor documentation teardown, src-competitor-refund-docs).
5. Partial refunds across multiple events sum to no more than the captured amount, enforced by the database, not only by application logic (literature: ledger design practice, src-ledger-partial-refunds).
6. A refund in a non-settled currency state is refused with the state named in the error (competitors: src-competitor-refund-docs).
7. Webhook and API refund confirmations carry the same refund identifier and amount, so downstream reconciliation needs no fuzzy matching (literature: src-webhook-contracts).
8. Duplicate refund notifications are absorbed without double-counting revenue (incident record: double-counted payout postmortem, src-incident-double-payout).
9. Refund reason codes come from a closed enumerated set shared with finance reporting (standards: accounting guidance, src-refund-reason-codes).
10. A refund created by the nightly job is attributable to that job identity in the same field a human operator uses (existing capability inventory, own platform).
11. Refund amounts are stored as integer minor units with the currency code on the same row (standards: src-money-representation).
12. Tax treatment of a refunded charge is recorded at refund time, not recomputed from mutable charge rows (standards: src-vat-refund-records).
13. A refund against a charge that was itself refunded in part states the remaining refundable balance in its response (competitors: src-competitor-refund-docs).
14. Refund creation is refused when the tenant scope of the caller does not own the charge, tested with a cross-tenant probe (incident record: cross-tenant refund in a neighbouring sector, src-incident-cross-tenant).
15. Every refund transition writes an append-only event with before and after amounts (literature: src-event-sourced-billing).
16. Refund search by charge identifier returns a stable order so finance exports reconcile row for row (existing capability inventory, own platform).
17. A refund request that times out at the payment provider is recoverable by querying the provider with the same idempotency key, landing in exactly one of created or failed (literature: src-idempotent-provider-recovery).
18. Refund approval thresholds are configuration owned by finance, not constants in handler code (competitors: src-competitor-refund-docs).
19. Refund denial states the policy ground in a machine-readable reason code, separate from the human message (standards: src-refund-reason-codes).
20. The refund ledger can be replayed from the append-only events to reproduce the balance of any charge (literature: src-event-sourced-billing).

## Prod read-only evidence

Session ev-2026-12-10 (read-only transaction confirmed with `current_setting('transaction_read_only')` returning on):

| Table | Rows | Latest | Last 30d | Source (top) | Reading |
|---|---:|---|---:|---|---|
| billing.refunds | 48211 | 2026-12-09 | 611 | console 47990, nightly job 221 | 221 nightly rows carry a null operator; the console path always sets one |
| billing.refund_events | 48211 | 2026-12-09 | 611 | console 47990, seed 221 | events mirror refunds one for one; no event lacks a refund row |

The distribution query was `SELECT source, count(*) FROM billing.refunds GROUP BY 1 ORDER BY 2 DESC`.

## Quality bar

| Property | Threshold | Measured | Verdict |
|---|---|---|---|
| state of the art | maturity >= medium-high against a T1 requirement | scheme rules require original-instrument refunds (src-card-scheme-refunds, tier T1); the handler accepts any destination account in 2 of 14 routes | fail |
| leading | platform value better than every competitor on refund completion time, margin over noise | no benchmark row exists for this axis; competitors are configured but unmeasured | unproven |
| stable | no unexplained change in 30 days | newest refund 2026-12-09, oldest in window 2026-11-10, row growth continuous at 611 in 30 days | pass |
| reliable | p95 <= 300 ms, error budget <= 0.1% | p95 not measured in this run; no latency evidence session exists for billing | unproven |
| robust | timeout on every call, 0 swallowed errors, idempotent mutations | 0 of 9 mutating handlers accepts an idempotency key (command in Findings); refund creation has no provider timeout | fail |
| ergonomic | <= 3 interactions per core job, keyboard path complete | refund creation is 2 interactions from the console order view; keyboard path not exercised in this run | unproven |
| beautiful | 0 hardcoded colours, AA contrast, 4 states per surface | token census belongs to lane 19 and was not run against the billing console in this run | unproven |

## UI/UX analysis

The billing console serves two segments from `00-users.yaml`: support operators creating refunds from the order page, and finance operators reconciling the nightly job output. Task flow for the core job (refund a duplicate charge) is two interactions from the order view, measured by walking the rendered console path; keyboard completion was not exercised in this run and the ergonomic quality row stays unproven for exactly that reason. The state matrix across five billing surfaces shows loading and success everywhere, an empty state on the refunds list missing (the surface renders a blank panel with no guidance and no recovery action), and error states present on four of five surfaces. Findings behind the table: tap targets on the refund confirm dialog measure 32px against the 44px floor, and currency amounts render with a hardcoded USD format in seven places, so a EUR-denominated tenant sees USD labels on real money movement.

| Area | Surface or job | Measured state | Verdict |
|---|---|---|---|
| Task flow | Refund from order page (core job entry) | 2 interactions counted; keyboard path not exercised | unproven |
| States | Refunds list empty state | Blank panel, no empty guidance, across the one list surface | fail |
| WCAG 2.2 AA | Confirm dialog targets and focus | Tap targets 32px measured in the rendered dialog; focus outline absent on the confirm button | fail |
| Internationalization | Amount formatting | 7 hardcoded USD format sites; command `rg -n 'USD' apps/billing --glob '*.tsx' | wc -l` printed 7 | fail |
| CSS consistency | Console tokens | 14 hardcoded hex colours in billing components against the token census in lane 19 | fail |
| Reporting | Nightly refund PDF for finance | Fixed template with no filters (composition), cron at 02:00 with no timezone handling (scheduling), emailed to a finance list with no per-recipient access audit (distribution) | fail |

## Theoretical underpinnings

| Component | Theoretical claim | Implemented | Conformance |
|---|---|---|---|
| Refund ledger | Double-entry invariant: every refund event moves value between the charge liability and cash, and the ledger sum is conserved (src-ledger-partial-refunds) | Append-only events mirror refunds one for one; nightly rows carry no operator (F20-1) | Partial: value conservation holds, attribution invariant fails on 221 live rows |
| Idempotency | At-least-once delivery over unreliable networks requires deduplication state with O(1) key lookup to make retries safe (src-payments-idempotency) | No key is accepted on any mutating handler; a retry is indistinguishable from a new refund (F20-2) | Diverges: the dedup state the theory requires is absent |
| Partial refund cap | The sum of partial refunds against one charge is bounded by the captured amount; enforcing the bound inside the writing transaction makes concurrent partials safe (src-ledger-partial-refunds) | The handler checks the remaining balance in application code before inserting, with no lock on the charge row | Diverges under concurrency: two simultaneous partials can both pass the check |
| Money representation | Integer minor units avoid binary floating point drift in sums (src-money-representation) | Amounts are integer minor units with currency on the row | Conforms |

The conformance column is the point of the section: a component can be conventionally built and theoretically divergent in exactly one row, and the finding should name that row. F20-1 and F20-2 above are rows two and one of this table made actionable.

## Architecture and control flow

```mermaid
graph TD
  Console[Support console] --> RefundAPI[apps/billing/refund.py]
  Nightly[Nightly reconciliation job] --> RefundAPI
  RefundAPI --> Ledger[(billing.refunds)]
  RefundAPI --> Events[(billing.refund_events)]
  RefundAPI --> Provider[Payment provider]
  Events --> Finance[Finance export]
```

```mermaid
sequenceDiagram
  participant Console
  participant RefundAPI
  participant Provider
  participant Ledger
  Console->>RefundAPI: POST refund with charge id and amount
  RefundAPI->>Ledger: read charge and remaining refundable balance
  RefundAPI->>Provider: refund request
  Provider-->>RefundAPI: provider refund id
  RefundAPI->>Ledger: insert refund row and event in one transaction
  RefundAPI-->>Console: refund id and new balance
```

### Integration

| Component | Direction | Contract | Evidence |
|---|---|---|---|
| Payment provider | Outbound | Refund by charge id and amount, provider refund id returned; no idempotency key is sent today (F20-2) | apps/billing/refund.py provider call site |
| Finance export | Outbound | Reads billing.refund_events only; expects one event per refund row | 48211 events against 48211 refunds in the evidence session |
| Nightly job | Inbound | Creates refunds directly against the ledger with no caller identity | 221 null-operator rows (F20-1) |
| Identity | Inbound | Operator identity comes from the session; the job path bypasses it | refund.py:88 insert path |

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F20-1 | P1 | billing refunds (exp:authenticated data:sensitive rev:recoverable_with_effort blast:tenant) | 221 of 48211 refund rows from the nightly job carry a null operator_id while every console row sets one; command `SELECT count(*) FROM billing.refunds WHERE operator_id IS NULL` printed 221, and `apps/billing/refund.py:88` writes the row without the job identity | `apps/billing/refund.py` sets operator_id from the caller identity on every insert path, including the job path | `SELECT count(*) FROM billing.refunds WHERE operator_id IS NULL` prints 0 and the refund test suite passes |
| F20-2 | P1 | billing refunds (exp:authenticated data:sensitive rev:irreversible blast:tenant) | No mutating handler in the domain accepts an idempotency key, so a retried refund creation can double-refund; command `rg -l idempotency apps/billing | wc -l` printed 0 across 9 mutating handlers, and requirement 1 in the baseline is a scheme rule | `apps/billing/refund.py` requires an Idempotency-Key header, stores it unique per tenant, and replays the first response on a repeat | Replaying one refund creation twice with one key returns one refund row; `rg -l idempotency apps/billing | wc -l` prints 1 or more |

## Prescriptive target architecture

The refund path becomes: authenticate, resolve tenant scope from the session (never from the request body), validate the charge belongs to that tenant, require the idempotency key, then create the refund and its event in one transaction. Manual refunds above the finance-owned threshold require a second operator identity in `billing.refunds.approved_by`. The nightly job passes its own service identity through the same operator field, so one column answers attribution for every creator. Amounts stay integer minor units with currency on the row, and the refundable balance is computed from the append-only events inside the same transaction that writes a new refund, so two concurrent partial refunds cannot both pass against the same remaining balance. Provider timeouts are bounded at 10 seconds, and a timeout leaves the refund in `pending_provider` state, recoverable by re-presenting the same idempotency key.

## Verification gates

- `python3 bin/pfct_check.py --root "$REPO" lanes` exits 0 for this lane.
- The null-operator count query returns 0 after the fix lands.
- The idempotency replay test creates one row for two identical requests.
- Requirement 14 is exercised by a cross-tenant probe test with a second tenant fixture.
- The event replay check rebuilds one charge balance from `billing.refund_events` and matches the stored balance.

## Acceptance criteria

This lane is accepted when F20-1 and F20-2 each carry a verify command that was run before the finding was written, the two capability gaps below trace to those findings, and the quality bar rows for state of the art and robust move only when new measurements exist. A row that reads pass without a measurement in its cell is a defect in this file, to be fixed in the self-review pass rather than noted and left.

## Immediate execution order

1. F20-1 first: it is the smaller change and it makes the nightly job attributable, which the reconciliation work in lane 17 depends on.
2. F20-2 second: it needs the idempotency storage decision from the plan item, and its test needs a second tenant fixture that F20-1 does not.
3. The quality bar re-measurement for robust follows F20-2, since both fail rows trace to the same handler.

## Deep capability research

### Method

The capability universe was enumerated from the four sources before the billing code was read: card scheme refund rules and payment API guidance for standards, two competitor refund documentation sets for the teardown, ledger and idempotency literature for techniques the market has not shipped, and two incident records (a double-counted payout and a cross-tenant refund) for capabilities that exist because absence was costly. Each source is archived under `docs/research/sources/` and listed in the domain research note with its tier and hash.

### Existing capability inventory

Present, with a consumer: refund creation from the console with operator attribution (console order view), partial refunds against a settled charge (nightly reconciliation), a refund event per refund row (finance export), and refund listing by charge identifier (support search). Absent: idempotency handling on every mutating handler, a database-enforced cap on partial refund sums, an approval identity distinct from the creator, and a recoverable pending state for provider timeouts. Each present capability was confirmed by code, by live rows, and by naming the consumer that reads it.

### SOTA capability research

The scheme rules set the floor: original-instrument refunds and a cap at the captured amount. Competitor documentation goes one step further on approval thresholds held as finance-owned configuration and on stating the remaining refundable balance in the response. The literature contributes the two techniques no selected competitor documents: replaying the refund ledger from append-only events, and recovering a timed-out provider call by re-presenting the same idempotency key. Requirement 8 comes from the incident record rather than any standard, which is why it is stated as a capability the platform must absorb duplicate notifications without double-counting.

### Gap analysis

Two gaps survive the existence test. The first is attribution: the nightly job writes refund rows with a null operator, so 221 live rows cannot be attributed to a creator, and requirement 10 plus requirement 4 both fail on live data rather than on opinion. The second is retry safety: no handler accepts an idempotency key, so the double-refund incident pattern is one retried request away, and requirement 1 fails across all 9 mutating handlers by direct count.

**New capability:** Operator attribution on every refund row, including rows written by scheduled jobs, using the same identity field the console path already populates.
**capability:** billing.operator_attribution
**Link:** F20-1

**New capability:** Idempotency-Key handling on refund creation, stored unique per tenant, replaying the first response for a repeat request.
**capability:** billing.idempotency
**Link:** F20-2

### Capability maturity assessment

Attribution reads medium for the console path and absent for the job path, so the capability as a whole is partial: the mechanism exists and one producer bypasses it. Retry safety is absent: the concept does not appear in the domain at all. The remaining baseline requirements (original instrument, captured-amount cap, minor-unit storage) are present and were confirmed against live rows, which is why they generate no gap and no finding. Maturity was assessed per requirement against the archived source text, not against the handler names.

### Prioritized new capability backlog

| Priority | Capability | Effort | Evidence |
|---:|---|---|---|
| 1 | billing.operator_attribution | low | F20-1, 221 unattributed live rows |
| 2 | billing.idempotency | medium | F20-2, 0 of 9 handlers, scheme requirement 1 |

### Capability gap summary

Two findings, two capabilities, one mechanism each. Attribution is partial because production data proves the bypass; idempotency is absent because a count across the whole domain proves the concept is missing. No other baseline requirement failed its existence test, and the two quality bar failures (state of the art, robust) trace to these same two gaps rather than to additional findings.

### Recommended implementation sequence

Ship attribution first because it is a one-writer change at `apps/billing/refund.py:88` and the nightly reconciliation in lane 17 consumes attributed rows. Ship idempotency second because it needs the storage decision and a replay test with a second tenant. Re-measure the robust quality row only after idempotency lands; measuring it earlier would record the same absence twice.

### Innovation analysis

Every lens in `prompts/innovation.md` was run against this domain's research, one researcher per lens. The sharpest pain is P-1: finance cannot attribute nightly refunds, so closing the books means matching 221 unattributed rows by hand. As a TRIZ contradiction, more approval friction improves control and worsens reconciliation time. Prior action plus separation on condition resolves it: capture attribution at creation for every producer, and require approval only above a finance-owned amount. The Ideal Final Result is a refund ledger that explains itself. The pool below holds 40 candidates: 22 kept, 14 rejected with reasons, 4 kept as assumptions with a test. Where lenses converged, the row keeps every lens that found it.

| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |
|---|---|---|---|---|---|---|---|---|
| Attribution captured at creation by every refund producer | P-1 | TRIZ contradiction (prior action), inversion | F20-1, src-refund-reason-codes | must-be | kept | Every producer can supply a creator and reason at creation time | Run the nine producers against a schema that rejects a refund with no creator | A producer that cannot know its reason (batch jobs) forces a placeholder value |
| Approval required only above a finance-owned amount | P-1 | TRIZ contradiction (separation on condition) | src-card-scheme-refunds | performance | kept | Finance supplies one threshold per tenant and scheme rules allow conditional dual control | Replay last month's refunds against a sample threshold and count how many need approval | A threshold set too low recreates the approval bottleneck |
| Self-explaining ledger: creator, approver and reason on every row | P-1 | TRIZ Ideal Final Result | F20-1 | must-be | kept | Creator, approver and reason are known when the row is written | Join a month of ledger rows to the three fields and count blanks | Backfilled rows carry guessed values that look authoritative |
| Idempotency keys on all nine refund handlers | J-2 | inversion, analogy (payment APIs) | F20-2, src-payments-idempotency | must-be | kept | Each handler can derive a stable key from the order and refund request | Send each handler the same request twice and compare ledger rows | A key built from mutable fields lets a retry slip through as a new refund |
| Ledger replay from refund events | P-1 | TRIZ evolution trends (open to closed loop), Wardley | src-event-sourced-billing | delighter | kept | Refund events are complete and ordered per refund | Rebuild one tenant's ledger from events and diff it against the table | A missing historic event makes the replay disagree with the books |
| Nightly reconciliation that matches refunds to settlements without finance | P-1 | autopilot, lead users (finance's matching spreadsheet), Blue Ocean ERRC (eliminate) | F20-1, src-ledger-partial-refunds | performance | kept | Settlement files expose a refund reference that matches ours | Match one night's settlements by reference and count unmatched lines | Matching on amount and date alone pairs the wrong refunds |
| Remaining refundable balance on every partial refund response | J-1 | outcome-driven JTBD | src-competitor-refund-docs, src-ledger-partial-refunds | must-be | kept | The processor reports captured and refunded totals at response time | Compare the returned balance with a manual sum on ten partial refunds | A stale total lets a client plan a refund that is later refused |
| Refund reason codes mapped to scheme dispute codes | J-1 | analogy (card disputes), Kano (must-be in adjacent products) | src-refund-reason-codes, src-card-scheme-refunds | must-be | kept | Scheme dispute codes map one-to-one onto the reason codes | Map the reason list to the scheme table and count codes with no match | Codes without a clean match get forced into a wrong category |
| Signed webhook per refund state change | J-2 | Wardley (webhooks now a commodity), Kano | src-webhook-contracts | performance | kept | Receivers verify a signature and tolerate duplicate delivery | Deliver one event twice to a test receiver and check a single effect | A leaked signing secret lets anyone forge a refund event |
| VAT credit note issued with each refund | J-2 | working backwards (FAQ: does it issue the credit note?) | src-vat-refund-records | must-be | kept | The tenant's tax regime requires a credit note per refund | Issue a credit note for ten sample refunds and have finance check them | A wrong tax rate on a credit note creates a filing error |
| Integer minor-unit money with currency on every amount | J-1 | inversion (pre-mortem: EUR tenant sees USD) | src-money-representation | must-be | kept | Every amount has a known currency and its minor-unit exponent | Scan the schema for amounts stored as floats or without currency | A currency with three decimals is rounded as if it had two |
| Tenant fence on every refund query | J-1 | inversion (pre-mortem: cross-tenant refund) | src-incident-cross-tenant | must-be | kept | Every refund query already passes through one data-access layer | Run a query as tenant A and assert no tenant B row returns | One raw query that bypasses the layer leaves a leak |
| Guard: refunds never exceed captured minus refunded | P-1 | inversion, TRIZ resources (captured amount already stored) | src-incident-double-payout | must-be | kept | Captured and refunded totals are read inside one transaction | Fire two concurrent refunds at the last remaining amount and expect one refusal | A read outside the transaction lets concurrent refunds both pass |
| Safe resume of a half-finished provider refund | J-2 | analogy (idempotent provider recovery) | src-idempotent-provider-recovery | performance | kept | The provider lets us look up a refund by our idempotency key | Kill a refund mid-call and confirm the resume finishes it once | The provider's lookup lags and we repeat a refund it already made |
| One-step audit export for finance | P-1 | Blue Ocean ERRC (raise audit readiness), working backwards | F20-1 | performance | kept | Finance wants one file, not several reports | Export a month and ask finance to close the books from it alone | A large export times out and finance falls back to the spreadsheet |
| Confirm dialog that previews fees, balance and customer notice | J-1 | SIT task unification | src-competitor-refund-docs | performance | kept | Fees, balance and notice text can be computed before the call | Show the preview to five operators and time them against the old flow | A preview that disagrees with the final amount destroys trust |
| Refund from the order page in one keyboard interaction | J-1 | 10x question (a tenth of the time), outcome-driven JTBD | src-competitor-refund-docs | performance | kept | Operators already know the order they are on | Time ten refunds from the order page with only the keyboard | Shortcuts collide with browser keys and cause accidental refunds |
| Model-drafted refund reason from the ticket, operator confirms | J-1 | technology push, autopilot (judgement stays with the operator) | src-refund-reason-codes | delighter | kept | The ticket text holds the real reason and the model reads it correctly | Draft reasons for 50 closed tickets and compare with the operator's choice | An operator accepts a wrong draft without reading it |
| Alert when an operator's refund rate departs from baseline | P-1 | TRIZ resources (attribution data), SIT attribute dependency | F20-1 | delighter | kept | A refund rate baseline per operator is stable enough to alert on | Replay three months and count alerts against known abuse cases | Alerts on busy days train operators to ignore them |
| Shadow run of a refund-policy change against last month | P-1 | SIT multiplication | src-event-sourced-billing | delighter | kept | Last month's refunds can be replayed under a new policy offline | Replay one month under a changed threshold and compare totals | The replay ignores timing effects, so the predicted impact misleads |
| Incident bulk refund with one approval and per-row audit | J-1 | morphological analysis (trigger incident, actor system, approval once) | src-incident-double-payout, F20-2 | performance | kept | One incident refund list is reviewed by a single approver | Run a 200-row bulk refund on a test tenant and audit each row | One approval over many rows hides a single wrong row |
| Refund as store credit where the merchant allows it | J-1 | business model patterns (customer loyalty), morphological analysis | src-competitor-refund-docs | performance | kept | The merchant's accounting can carry store credit as a liability | Ask three merchants whether they would offer it | Credit that never expires becomes an unrecorded liability |
| Refund retried from stored state after a provider timeout | P-1 | quality attributes (recoverability) | F20-2, src-idempotent-provider-recovery | must-be | kept | A pending refund can be resumed from what is stored | Kill the provider mid-call and resume | A retry duplicates the payout without the idempotency key |
| Approval record that cannot be edited after the fact | P-1 | threat model (repudiation) | F20-1 | must-be | kept | Approver identity and time are captured immutably | Try to edit an approval row as an administrator | Immutability conflicts with an erasure request |
| Alert sent straight to on-call when refund failure rate breaches a threshold | P-1 | Viable System Model (algedonic channel) | src-incident-double-payout | performance | kept | Failure rate is measurable per minute | Inject provider errors and time the alert | Alert fatigue drowns the signal |
| Remove the copy step between ticket and refund | J-1 | constraints and waste (waiting) | F20-1 | performance | kept | The ticket text can prefill the reason | Time five refunds with and without the step | The model misreads the ticket and the operator corrects it |
| Fee calculation split from ledger posting | J-2 | axiomatic design and DSM (coupling) | src-money-representation | performance | kept | Fee rates change independently of the ledger schema | Change a fee rate and count the files touched | The extra service adds latency to every refund |
| Refunds reconciled against chargebacks weekly | P-1 | Blue Ocean six paths (complementary offerings) | src-card-scheme-refunds | delighter | kept | Chargeback data is available per scheme | Compare open chargebacks to refunds for a month | Scheme data lags by days |
| Dispute risk attached to each refund before it is sent | J-1 | C-K theory | src-refund-reason-codes | delighter | assumption: the property is undecidable until dispute history exists; test on six months of chargebacks | - | - | Chargeback labels are sparse and arrive late |
| The ledger itself as the settlement signal | P-1 | TRIZ Su-Field (the field is already present) | src-event-sourced-billing | performance | kept | Ledger entries are ordered and complete | Reconcile a day from ledger alone | Settlement timing differs from ledger timing |
| Trial a refund policy change on last month before enabling it | P-1 | adoption (trialability) | src-event-sourced-billing | delighter | kept | Last month's refunds replay under a new policy | Replay and diff against actual decisions | Replay drifts from the real environment |
- No candidate from mechanism design: refund fees are set by contract, and no party to a refund can profit by misreporting it.

| Customer self-service refund portal | J-1 | non-consumption (customers who cannot reach support) | - | - | rejected because operators in 00-users.yaml need control and no source shows demand | - | - | - |
| Refunds in stablecoin | J-1 | technology push | - | - | rejected because no tenant settles in crypto and no source shows demand | - | - | - |
| Per-refund pricing for the billing module | J-2 | business model patterns (pay per use) | - | - | rejected because buyers pay per seat and no source shows pull | - | - | - |
| Blockchain ledger for refund immutability | P-1 | technology push, analogy | - | - | rejected because an append-only event table gives the same guarantee at no new cost | - | - | - |
| Operator refund leaderboard | J-1 | Blue Ocean ERRC (create) | - | - | rejected because rewarding refund volume invites abuse | - | - | - |
| Remove the approval step | P-1 | SIT subtraction | - | - | rejected because scheme rules require dual control above a threshold (src-card-scheme-refunds) | - | - | - |
| Voice-driven refunds | J-1 | technology push, morphological analysis | - | - | rejected because operators work in a typed ticket flow and nothing shows the need | - | - | - |
| Refund insurance for merchants | J-2 | business model patterns, non-consumption | - | - | rejected because it is a regulated financial product outside this domain | - | - | - |
| In-house card processing | J-2 | Wardley | - | - | rejected because processing is a commodity and building it adds risk without advantage | - | - | - |
| Real-time refund wall dashboard | P-1 | TRIZ evolution trends | - | - | rejected because finance reconciles once a day and no pain asks for real time | - | - | - |
| Predict refunds and pre-reserve funds | P-1 | 10x question, technology push | - | - | rejected because reserves are the merchant's decision and per-tenant data is too sparse | - | - | - |
| Merchant-to-merchant refund marketplace | J-2 | business model patterns | - | - | rejected because no job in 00-users.yaml involves another merchant | - | - | - |
| Duplicate-refund flag copied from finance's macro | P-1 | lead users (the macro) | F20-2 | - | rejected because idempotency keys remove the duplicates the macro flags | - | - | - |
| Report showing who changed the refund policy | P-1 | TRIZ Ideal Final Result | - | - | rejected because policy changes are already in the config audit log | - | - | - |
| Automatic refunds under a small amount for merchants without a support team | J-1 | non-consumption, autopilot | - | - | assumption: test against refund logs whether small refunds are ever disputed | - | - | - |
| Press release promise that refunds land within 24 hours | J-1 | working backwards | - | - | assumption: measure processor settlement times before promising | - | - | - |
| Offline refund queue for processor outages | J-2 | inversion, morphological analysis | - | - | assumption: probe processor outage history for frequency | - | - | - |
| Customer refund explanation in the customer's language | J-1 | Kano (delighter in adjacent products) | - | - | assumption: test in support tickets whether customers ask why an amount differs | - | - | - |

### AI-native analysis

Intelligence is embedded only where a named job or pain pays for it, deterministic mechanisms stay deterministic, and every row carries its token economics. The governing rule for this domain: tokens are spent by the harness design (what context is assembled, what the model is asked to decide), so the design question per component is what context is worth its tokens, which model tier answers first, and what happens when confidence is low.

| Component | Intelligence embedded | User value | Token and context strategy | Guardrail and evaluation | Verdict |
|---|---|---|---|---|---|
| apps/billing/nightly_job.py | Anomaly surfacing over nightly aggregates: unattributed rows, duplicate patterns, and balance breaks summarised for finance before close | P-1 (J-2: close the month with every refund attributed) | Batch over aggregated counts only, never row-level personal data; one bounded call per night on a local model, prompts cached across nights; token spend is per close, not per refund | Suggestions only, finance confirms before acting; regression set of 50 past nights re-scored on every model or prompt change; numbers-only fallback report when the model is unavailable | pilot |
| apps/billing/pdf_report.py | Draft the finance summary narrative from computed ledger aggregates | J-2 (close the month with every refund attributed) | Numbers computed deterministically in code; the model verbalises aggregates only, under 2,000 tokens per report, compiled prompt per model family | Faithfulness check before distribution: every number in the narrative must match an aggregate or the report is blocked and the numbers-only version ships; human approval before sending | pilot |
| apps/billing/export.py | Natural-language exploration over refund events for support investigations | J-1 (refund a duplicate charge without finance help) | Schema-linked retrieval instead of context stuffing; small local model first, escalation to a frontier model only on low confidence; read-only SQL with row caps | Human approval before any export leaves the boundary; every generated query and result is audit-logged; golden investigation set must pass before rollout | defer: pain evidence is indirect today, revisit when J-1 exploration volume is measured |

Two deliberate non-embeddings: idempotency stays a deterministic mechanism (F20-2 needs a storage decision, not a model), and reason-code assignment stays a closed enumerated set: a small local classifier is the pilot candidate only for free text that today lands in an unmapped bucket, with the deterministic mapping consulted first. The realms genuinely expanded are operating on unstructured nightly output and on natural-language investigation, neither of which the deterministic platform can do at all.

## Audit status

Static review and production read-only evidence only. No production writes were made, no configuration was changed, and no source was edited during this lane. Findings were pre-verified by running each verify command before the finding was written to the lane table.

## File-by-file analysis

files_in_scope: 6

| Path | Component | Disposition | Evidence |
|---|---|---|---|
| apps/billing/refund.py | refunds API / refund creation handler | correct | Line 88 writes the row without the caller identity on the job path; F20-1 and F20-2 both land here |
| apps/billing/nightly_job.py | reconciliation job / attribution writer | correct | Passes no service identity to refund creation; 221 null-operator rows trace to this caller (F20-1) |
| apps/billing/pdf_report.py | finance reporting / PDF report builder | enhance | Fixed template, no filters, cron without timezone handling; reporting row in UI/UX analysis (billing.reporting) |
| apps/billing/list_route.py | refunds API / history list | no change | Read end to end; tenant scope enforced at line 41, stable ordering by charge id at line 57 |
| apps/billing/export.py | refund history list / export serializer | optimize | Regenerates identical rows three times per export in the staging run; memoize by charge id set (billing.export_efficiency) |
| apps/billing/test_refund.py | refunds API / refund creation handler | enhance | Covers read endpoints only; no test imports the creation handler, which is why F20-2 had no failing test |

## Deepening pass

The three highest-severity findings were re-read at line level with one hop into each callee. F20-1 confirmed: refund.py:88 writes the row with the operator taken from the session context, and the nightly caller passes no identity at all, so the null-operator rows are a producer bypass, not a display bug. F20-2 confirmed and deepened: searching all nine mutating handlers found no identifier parameter in any signature, and the provider call at refund.py:121 sends no idempotency key either, so a retry after a provider timeout is indistinguishable from a new refund on both sides. One finding drawn at random (the history list ordering) was also re-read and held up: stable ordering by charge id at list_route.py:57 is real. No finding was corrected away; F20-2 deepened from a missing header to a missing dedup state on both ends.

## Self-review

- Re-read: the whole lane after drafting, then `apps/billing/refund.py` around line 88 and the null-operator query output, because the first draft claimed the job path set the operator from a service account and the code shows it sets nothing.
- Changed: corrected the attribution finding to name the null rows and the exact insert line, downgraded the leading quality row from pass to unproven because no benchmark row exists for this axis, and removed a third gap that duplicated the operator-attribution gap under a reconciliation name.
- Residual: the p95 latency and keyboard-path quality rows stay unproven because this run collected no latency session and exercised no keyboard path; both need tooling this lane did not run, and neither was upgraded on prose.
