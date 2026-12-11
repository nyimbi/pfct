Carefully work out an exhaustive Jobs To Be Done (JTBD) catalogue for this platform, whether each job is implemented, partially implemented, planned, implied, strategic, or missing.

  Write the result to a new Markdown file under docs/, for example:

  docs/platform-jtbd-catalogue.md

  The goal is not to list screens or features. The goal is to identify the underlying jobs users, administrators, external actors, integrations, and system processes need to accomplish, then map each job to workflow-system implications so the workflow platform can later support them end to end.

  Investigation process:

  1. Inspect the repository surface
     - Read README, product docs, PRDs, architecture docs, workflow docs, roadmap docs, gap plans, design docs, acceptance matrices, implementation plans, and TODO/tech debt docs.
     - Inspect backend modules, routers, services, models, migrations, workers, schedulers, integrations, notifications, audit, admin, and authorization code.
     - Inspect frontend navigation, routes, pages, components, API clients, fixtures, tests, and feature flags.
     - Inspect existing workflow/state-machine definitions, task queues, approval systems, checklist/gate systems, notification systems, and background jobs.

  2. Build a platform capability map
     - Identify all major domains.
     - Identify all actors: internal users, external users, administrators, auditors, support operators, automated jobs, third-party systems, and integrations.
     - Identify all canonical objects/entities.
     - Identify all lifecycle/state concepts already present in code or docs.
     - Identify all important actions that mutate business state.
     - Identify all approval, evidence, SLA, notification, and audit requirements.

  3. Compare documentation against implementation
     For each domain, explicitly note:
     - What docs say the platform should support.
     - What code appears to support.
     - What frontend exposes.
     - What tests imply.
     - What is stubbed, placeholder, partial, or disconnected.
     - What exists as data model only but lacks workflow support.
     - What exists as UI only but lacks backend support.
     - What exists as backend only but lacks usable UI.

  4. Use a status legend
     Include this legend in the output:
     - `Live`: clear implementation exists.
     - `Partial`: some support exists, but end-to-end workflow/task/gate/escalation coverage is incomplete.
     - `Planned`: specified in docs or tests, but not visibly implemented.
     - `Implied`: not explicitly specified, but necessary for the platform/domain to function coherently.
     - `Strategic`: future ecosystem or long-term capability.
     - `Missing`: should exist based on adjacent capabilities or risk, but no clear implementation or plan was found.

  5. Write the JTBD catalogue
     Use a table with these columns:

     | ID | Domain | Primary actor | Job to be done | Trigger | Desired outcome | Current support | Evidence | Workflow-system implication | Priority
  | Notes / gaps |
     |---|---|---|---|---|---|---|---|---|---|---|

     Requirements:
     - Use stable IDs like `JTBD-001`.
     - Keep each job action-oriented.
     - Do not write vague feature names.
     - Include the trigger that starts the job.
     - Include the outcome that proves the job is done.
     - Include evidence pointers such as relevant docs, routes, modules, pages, tests, or workflow names.
     - Assign priority using `P0`, `P1`, `P2`, or `Strategic`.
     - Be conservative with implementation status unless verified from code.

  6. Think in jobs, not screens
     Bad:
     - “Dashboard page”
     - “Claims module”
     - “Settings screen”

     Good:
     - “An operator reviews exception queues, identifies blocked work, assigns ownership, and escalates breached items.”
     - “An administrator publishes a rule change after dry-run validation, with rollback and audit evidence.”
     - “An external participant submits missing evidence, and the platform links it to the correct case, checklist item, and workflow state.”

  7. Cover the whole platform
     Include jobs for:
     - Core user workflows.
     - Admin and governance.
     - External users / portal participants.
     - Integrations and inbound events.
     - Background and scheduled jobs.
     - Notifications and communications.
     - Reporting and exports.
     - Search and navigation.
     - Audit, compliance, privacy, security.
     - Data migration and remediation.
     - Configuration, feature flags, rules, templates.
     - Failure handling, retries, reversals, reopening, cancellation, rollback.
     - Strategic roadmap capabilities.

  8. Add a workflow readiness assessment
     After the JTBD table, add a section:

     ## Workflow Readiness Assessment

     For each major domain, summarize:
     - Existing lifecycle states.
     - Missing lifecycle states.
     - Existing transitions.
     - Missing transitions.
     - Existing gates.
     - Missing gates.
     - Existing tasks/assignments.
     - Missing task projections.
     - Existing SLA/escalation support.
     - Missing SLA/escalation support.
     - Existing notifications.
     - Missing notifications.
     - Existing audit evidence.
     - Missing audit evidence.

  9. Add first-class workflow candidates
     Add a section:

     ## First-Class Workflow Candidates

     Include a table:

     | Candidate workflow | Source JTBD IDs | Subject | Why first-class | Initial states | Terminal states | Key gates | Priority |
     |---|---|---|---|---|---|---|---|

  10. Add task/checklist/rule candidates
     Add sections for:
     - `Operational Task Candidates`
     - `Checklist / Evidence Gate Candidates`
     - `Admin Rule / Configuration Candidates`
     - `Notification / Escalation Candidates`
     - `Background Job Candidates`
     - `External Portal Workflow Candidates`

  11. Add gap and duplication analysis
     Add a section:

     ## Gaps, Overlaps, And Duplications

     Identify:
     - Jobs mentioned in docs but absent from code.
     - Code capabilities absent from docs.
     - Duplicate concepts implemented in multiple places.
     - UI actions without backend support.
     - Backend routes without UI support.
     - Workflows without task projection.
     - Tasks without lifecycle state.
     - Notifications without action targets.
     - Audit events missing reason/evidence.
     - Domain statuses that should be normalized into workflow states.

  12. Add prioritization
     Add a section:

     ## Recommended Workflow Expansion Roadmap

     Group work into:
     - `P0: Control and correctness`
     - `P1: Operational completeness`
     - `P2: Efficiency and ergonomics`
     - `Strategic: Ecosystem expansion`

     For each item, list:
     - Related JTBD IDs.
     - Why it matters.
     - Implementation shape.
     - Dependencies.
     - Acceptance criteria.

  13. Add acceptance criteria for future implementation
     Add a section:

     ## Definition Of Done For A Workflow-Backed JTBD

     Include:
     - Canonical subject exists.
     - States and terminal states are explicit.
     - Legal transitions are explicit.
     - Permissions/authority are enforced server-side.
     - Required data/documents/evidence are modeled.
     - Waivers and reason codes are modeled.
     - SLA, pause, breach, and escalation behavior exists.
     - Tasks project into the user’s work queue.
     - Notifications are actionable.
     - Audit trail records actor, reason, before/after, evidence, and timestamp.
     - UI shows current state, owner, next action, blockers, deadline, and history.
     - Tests cover happy path, blocked path, authority failure, SLA breach, and reversal/reopen if applicable.
     - UI Exists to perform the task and implied tasks

  14. Verify
     - Confirm the Markdown file exists.
     - Confirm it has the expected sections.
     - Confirm the JTBD table has stable IDs.
     - If the repo has markdown linting, run it.
     - If you used code search, mention the main sources inspected.
     - Do not claim live behavior was validated unless you actually ran the app or tests.

  Final response:
     - State the file created.
     - Summarize number of JTBD identified.
     - Summarize the highest-priority workflow candidates.
     - Mention any caveats, especially where status is based on static repo inspection rather than runtime validation.
