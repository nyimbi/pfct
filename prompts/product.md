# Product brief

Use this in step 2, after the research and before writing `target.yaml`. Research tells you what is true about users and the market. This step decides what the product should be: which jobs it serves, how well, for whom, in what order, and how anyone will know it worked. Do it as the best product manager and technical product manager in this domain would.

## 0. Frame the product

Before the detail, decide the frame every later choice is tested against:

- **Positioning.** For whom, against what alternative, the one thing we do that it cannot, and why they should believe it.
- **North star.** The one measure that rises only when users get more of the value the product exists for, with the few input metrics that drive it (a metric tree). Every feature's success metric should move one of the inputs.
- **Business model.** Who pays, for what, on what basis, and how that aligns with the value users get (`prompts/landing.md` on mechanism design). Where the product does the work itself, consider pricing on outcomes delivered against the labour or outsourcing it replaces, so the seller earns only when the buyer gets the result; the north star then counts jobs done for customers, not people using the product.
- **Assumptions.** The beliefs this plan rests on that the evidence has not settled, each with how it will be tested and what would change if it is wrong.

## 1. Find every actor, then segment

Jobs belong to more than end users. List every actor: the people who use the product day to day, administrators, auditors and regulators, support staff, external participants (customers, suppliers, the public), integrations and third-party systems that send or receive events, third-party agents acting on a user's behalf (an agent is a segment with the delegating user as principal, never anonymous traffic: its jobs are discovery, delegated action, asking, and being audited: see CAPABILITY.md's agentic clusters), and the product's own scheduled and background processes. Each has jobs: an auditor reconstructs who did what and why; an integration delivers an event exactly once; a nightly job reconciles what the day left inconsistent.

Then group the human users and the circumstances they do it in, not by demographics. A plant supervisor on a night shift and a quality engineer preparing an audit may use the same screen for different jobs under different pressure. For each segment: who they are, how many there are, what they are paid to achieve, what they are blamed for, and who decides to buy.

## 2. Analyse each job in depth

Think in jobs, not screens. "Dashboard page", "claims module" and "settings screen" are not jobs. "An operator reviews the exception queue, finds blocked work, assigns an owner and escalates what has breached its deadline" is. "An administrator publishes a rule change after a dry run, with rollback and an audit record" is.

Check that the jobs cover every kind of work the product must do, beyond its core workflow: administration and governance; external participants; inbound events and integrations; background and scheduled work; notifications; reporting and export; search and navigation; audit, compliance, privacy and security; data migration and repair; configuration, rules and templates; and failure handling (retry, reversal, reopening, cancellation, rollback), each of which is a job in its own right. Include the implied jobs: ones nobody wrote down, but without which the domain cannot work.

For every job:

- **The job, stated as progress.** What the person is trying to achieve, in a sentence free of any product: "know which parts in a batch are safe to ship", not "use the inspection dashboard".
- **Trigger and done.** The event that starts the job, and the observable outcome that proves it finished. These become its end-to-end check: start from the trigger, assert the outcome.
- **The job map.** The steps they go through, from deciding to act to finishing: define what they need, find the inputs, prepare, confirm they are ready, do it, monitor the result, fix what went wrong, conclude. Name where today's tools break, at which step.
- **Desired outcomes.** How they judge whether a step went well, as measurable statements: "minimise the time to find which parts were affected", "minimise the chance of releasing a defective part". These are the requirements; features are only ways of meeting them.
- **Importance and satisfaction.** For each outcome, how much it matters and how well current solutions meet it, from the evidence. Outcomes that matter a lot and are poorly served are the opportunities.
- **Emotional and social dimensions.** How they want to feel doing it, and how they want to be seen: confident in front of an auditor, not blamed for a recall, competent to their manager.
- **Pains in detail.** For each pain: the step it occurs in, how often, how severe, what it costs in time, money, risk or standing, and the workaround they use. Rank pains by cost, not by how loudly they are described.

Use `$KIT/USERS.md` for evidence. Every claim cites the research; an assumption is marked as one.

## 2a. Model the lifecycles

Where the domain has objects that move through states (a case, a batch, an order, an approval), model each one: its states and terminal states, the legal transitions and who may make them, the gates that must pass (evidence, approvals, checklists), the work each state creates and whose queue it lands in, deadlines and what happens when they are missed, the notifications each transition sends, and the audit record each leaves. Mark what exists and what is missing. A missing transition, gate or escalation is usually a missing job, and every legal and illegal transition is a correctness check. Skip this for a product with no such objects.

## 3. Turn outcomes into features

For each underserved outcome, consider several ways to serve it, including changing existing features, removing friction, and new capabilities nobody offers. Choose by how well it serves the outcome, what it costs to build and run, and whether competitors could copy it. Then for each feature:

- **Product view.** The job, outcomes and pains it serves; the segment; the user story at the step where it helps; acceptance criteria a user would recognise; the success metric and its target (adoption, time saved, errors avoided); and what it deliberately does not do.
- **Autopilot or copilot.** Whether the product does the job itself (autopilot) or helps a person do it (copilot), decided step by step from the intelligence and judgement in the job (`prompts/innovation.md`). For an autopilot, the specification includes how its work earns trust unseen: the evidence behind each result, a confidence the user can read, when and how it hands off to a person, and the audit record. For a copilot step, what decision data it records so that the step can become autopilot later.
- **Technical view.** The interfaces and data it needs or changes; the non-functional requirements (speed, scale, availability, security, privacy, accessibility, offline behaviour); its dependencies on other features or services; how it ships safely (feature flag, migration, staged rollout); what is logged and measured so the team can see it working; and the main technical risk.

## 4. Choose the new capabilities per domain

For every domain, component and module, choose at least 5 new capabilities that no product offers yet in a normal run, 20 in a deep one (`$KIT/prompt.md`, Choose the mode), from the research pool. These are floors, never caps. Each must be:

- **high value:** it serves an important, poorly served outcome, with evidence that real users would value it, and moves an input of the north star;
- **new:** no benchmark offers it, checked against the competitors' documentation, not assumed;
- **distinct:** it does not overlap any other chosen capability, in this domain or another. Two capabilities that serve the same outcome at the same step of the same job are one capability. Merge them, and choose another;
- **state of the art:** built with the best method known today, named in `target.yaml` as `sota` with its archived source, not with the first method that works. Where the frontier is an AI technique, use the current best models and methods, and say why they beat the alternatives for this job;
- **buildable in this run:** specified well enough to plan, with a check that would prove a user can do it.

Clever but unwanted features are worse than none, so if a domain cannot reach its floor with evidence behind each, say so in the catalog with what the research found, rather than padding. The foundation reviewer will reject padding.

## 5. Prioritise and scope

Rank features by opportunity (importance of the outcome times how poorly it is served), weighed against effort, risk and strategic value (does it build the edge?). Say what is in this run, what is deferred and why, and what is out of scope for good. Non-goals are decisions too, and the owner should see them.

## 6. Reconcile jobs with screens and affordances

A job is supported only if its actor can do every step of it, through the interface they actually use. For each job, walk its map from trigger to done, as that actor, in the running product, and record for each step the screen (or API, command or message, for actors without a screen) and the affordance that performs it: the button, form, field, link, shortcut or notification action. Then name what the walk found:

- **missing affordances:** a step with no control, so the job can be done only through the database, an admin shell, another role's account or a workaround;
- **broken affordances:** a control that exists but fails, does nothing, or reports success without the effect;
- **hidden affordances:** a control the actor has no way to discover, or one that needs a permission their role lacks;
- **orphan affordances:** screens and controls that serve no job. Each either reveals a job you missed or is clutter to remove.

Do this for today's product during research, and keep it current as the run builds. A missing, broken or hidden affordance is a defect of the job, whatever the backend can do.

## 7. Write the catalog

Write `docs/pfct/catalog.md` for people, not agents. Start from the format in `$KIT/schemas/catalog.example.md`.

It opens with the jobs table, one row per job, written first for the product as it is and rewritten at the end of the run for the product as built: id, domain, actor, the job, trigger, done, status today, the screens and affordances that perform it (from step 6, with any missing, broken or hidden ones named), the check that proves it, and priority. A reader should be able to see in one table what the product lets each kind of user do, and where it falls short.

Then every feature the product has or will have, one entry each, grouped by the job it serves. Each entry says:

- what it lets the user do, in their words;
- its kind: improve (does it today, must do it better), gap (competitors do it, we do not) or new (no product does it), and its domain;
- its status today (works, partial, broken, planned: specified but not built, implied: unwritten but necessary, missing) and what this run will do to it (fix, improve, extend, add, remove, leave);
- the jobs, outcomes and pains it serves, with the evidence;
- its priority, the milestone that delivers it, and its success metric;
- its acceptance criteria and the check that proves them;
- the technical notes a reviewer needs: interfaces, data, non-functional requirements, rollout and risks.

For each new capability, the entry is a full specification: the problem with its evidence, the user and the moment, the experience step by step including edge cases and failure states, acceptance criteria, the metric and target, non-goals, the technical design, and open questions.

Then write `target.yaml`, with its `mode`:

- **Domains.** The product cut into the areas its users experience, usually 3 to 8, each large enough to carry the mode's floor of distinct new capabilities. These are product domains, not code directories: map the code domains from `$KIT/DISSECTION.md` into them, and merge any area too small to sustain 20 capabilities without padding into its neighbour. The foundation reviewer judges the cut.
- **Jobs.** The jobs this run will deliver, as scoped in the catalog, each with its `kind` and `domain`, and the checks that will prove them. Every domain gets at least 5 (deep: 20) brand-new, high-value capabilities that no product offers, that do not overlap one another, and that are built with the state-of-the-art method for each, named with its archived source; `score` counts them per domain, and the foundation reviewer rejects padding. The catalog holds everything users need; the target holds what this run commits to, and the run is not done until every job in it is better than its benchmark. Three kinds, and the target needs all three: jobs the product does today and must do better, jobs competitors do that this product lacks, and new capabilities that no product offers yet. The third kind is where the product becomes better than the state of the art rather than equal to it. Use `$KIT/USERS.md` for evidence about users.
- **Benchmark.** For each job, the best existing product at it, what it does, and an archived source. For a new capability, the benchmark is how people cope today: the spreadsheet, the script, the manual process, with evidence of what it costs them.
- **Edge.** For each job, what ours will do that the benchmark cannot.
- **Pain.** The precise problem the product solves: who has it, the moment it bites, what it costs, and a sentence a user actually said, with an archived source.
- **Architecture.** The target shape: the layers, the owner of each concept, and the rules the code must keep. Start from step 1's `architecture-inventory.yaml`: every component's keep/remove/merge/extract/replace disposition is either carried into the target shape or reversed here with evidence named. A removed component's jobs, if any survive, name their new owner; a kept dead component with no surviving job is a contradiction the foundation reviewer must name.

`target.yaml` lists the domains (from `$KIT/DISSECTION.md`), and every domain has at least 5 jobs of kind `new` (deep: 20); `score` counts them. Keep the catalog current through the run: when a feature ships, record what shipped and what the check showed.
