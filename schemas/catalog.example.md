# Feature catalog

Every feature of the product, what it lets people do, and what this run will do to it. Grouped by the job it serves. Kept current through the run.

| Status today | Meaning |
|---|---|
| works | a user can do it end to end, and a check shows it |
| partial | some steps work, or it works for some users only |
| broken | it exists but fails |
| missing | users need it and the product does not have it |

## Know which parts in a batch are safe to ship

For quality managers on high-mix lines. Today they review images by hand and scrap whole lots when a customer rejects a shipment, because they cannot prove which parts were fine.

### Batch disposition

**What it does.** Shows every part in a batch with its pass or fail decision and the reason, and lets the quality manager release, hold or scrap the batch in one action.

**Status.** Partial. Decisions show, but the reason does not, and a batch with no rejections shows an empty screen. **This run:** improve (milestone M1).

**Serves.** Outcomes "minimise the time to decide on a batch" (important, poorly served) and "minimise the chance of releasing a defective part". Evidence: forum thread on batch recalls; two support tickets.

**Success.** Time from batch completion to disposition falls from a median of 40 minutes to under 5. Check C-J01.

**Acceptance.** The manager sees every part's decision and reason, filters to rejects, and records a disposition that the audit log shows with their name and the calibration in force.

**Technical.** Reads inspection results through the existing results API; adds a `disposition` record with migration 0042 (additive, reversible). Must render a 10,000-part batch in under a second. Ships behind the `batch_disposition_v2` flag. Risk: older batches lack a calibration reference; they show "unknown" rather than a guess.

### Defect root cause

**What it does.** Names the machine, material or setting change most likely behind a rise in defects, within the hour.

**Status.** Missing. No product offers it; managers join change logs to defect counts in a weekly spreadsheet. **This run:** add (milestone M3).

**Serves.** Outcome "minimise the time to find the cause of a defect rise" (important, unserved). Evidence: two forum threads, one interview.

**Success.** The cause of a staged change is named within an hour in the test environment. Check C-J02.

**Acceptance.** After a setting change raises defects, the manager sees that change named first, with the evidence and a confidence figure.

**Technical.** Needs change events from the line systems (new connector) and the defect-event model from M1. Runs as a background job every ten minutes. Risk: false causes erode trust, so it shows confidence and never acts on its own.

## Out of scope for this run

- **Supplier scorecards.** Requested once; deferred until the defect-event model is in place, because it depends on it.
- **Mobile app.** Supervisors use fixed terminals; no evidence that a phone app would change the job.
