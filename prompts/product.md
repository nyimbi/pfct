# Product brief

Use this in step 2, after the research and before writing `target.yaml`. Research tells you what is true about users and the market. This step decides what the product should be: which jobs it serves, how well, for whom, in what order, and how anyone will know it worked. Do it as the best product manager and technical product manager in this domain would.

## 1. Segment the users

Group users by the job they are trying to get done and the circumstances they do it in, not by demographics. A plant supervisor on a night shift and a quality engineer preparing an audit may use the same screen for different jobs under different pressure. For each segment: who they are, how many there are, what they are paid to achieve, what they are blamed for, and who decides to buy.

## 2. Analyse each job in depth

For every job a segment needs done:

- **The job, stated as progress.** What the person is trying to achieve, in a sentence free of any product: "know which parts in a batch are safe to ship", not "use the inspection dashboard".
- **The job map.** The steps they go through, from deciding to act to finishing: define what they need, find the inputs, prepare, confirm they are ready, do it, monitor the result, fix what went wrong, conclude. Name where today's tools break, at which step.
- **Desired outcomes.** How they judge whether a step went well, as measurable statements: "minimise the time to find which parts were affected", "minimise the chance of releasing a defective part". These are the requirements; features are only ways of meeting them.
- **Importance and satisfaction.** For each outcome, how much it matters and how well current solutions meet it, from the evidence. Outcomes that matter a lot and are poorly served are the opportunities.
- **Emotional and social dimensions.** How they want to feel doing it, and how they want to be seen: confident in front of an auditor, not blamed for a recall, competent to their manager.
- **Pains in detail.** For each pain: the step it occurs in, how often, how severe, what it costs in time, money, risk or standing, and the workaround they use. Rank pains by cost, not by how loudly they are described.

Use `$KIT/USERS.md` for evidence. Every claim cites the research; an assumption is marked as one.

## 3. Turn outcomes into features

For each underserved outcome, consider several ways to serve it, including changing existing features, removing friction, and new capabilities nobody offers. Choose by how well it serves the outcome, what it costs to build and run, and whether competitors could copy it. Then for each feature:

- **Product view.** The job, outcomes and pains it serves; the segment; the user story at the step where it helps; acceptance criteria a user would recognise; the success metric and its target (adoption, time saved, errors avoided); and what it deliberately does not do.
- **Technical view.** The interfaces and data it needs or changes; the non-functional requirements (speed, scale, availability, security, privacy, accessibility, offline behaviour); its dependencies on other features or services; how it ships safely (feature flag, migration, staged rollout); what is logged and measured so the team can see it working; and the main technical risk.

## 4. Prioritise and scope

Rank features by opportunity (importance of the outcome times how poorly it is served), weighed against effort, risk and strategic value (does it build the edge?). Say what is in this run, what is deferred and why, and what is out of scope for good. Non-goals are decisions too, and the owner should see them.

## 5. Write the catalog

Write `docs/pfct/catalog.md` for people, not agents: every feature the product has or will have, one entry each, grouped by the job it serves. Start from the format in `$KIT/schemas/catalog.example.md`. Each entry says:

- what it lets the user do, in their words;
- its status today (works, partial, broken, missing) and what this run will do to it (fix, improve, extend, add, remove, leave);
- the jobs, outcomes and pains it serves, with the evidence;
- its priority, the milestone that delivers it, and its success metric;
- its acceptance criteria and the check that proves them;
- the technical notes a reviewer needs: interfaces, data, non-functional requirements, rollout and risks.

Then put the jobs, outcomes and features that matter into `target.yaml`, with the checks that will prove them. Keep the catalog current through the run: when a feature ships, record what shipped and what the check showed.
