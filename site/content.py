"""The page's prose and structure.

The lens ids must match `pfct_gates.lanes.GENERATOR_LENSES` exactly;
`site/build.py` refuses to render when a lens has no card or no group.
Theory lines are attributions, condensed from docs/methodology.md.
"""

from __future__ import annotations

SITE = {
	"title": "PFCT: Platform Completeness and Fitness Test",
	"description": "An autonomous, evidence-gated review that makes a repository measurably better: "
		"nine research stages, every innovation lens, and gates that have been seen to fail.",
}

# The run loop, from prompt.md and the README.
LOOP: list[tuple[str, str, str]] = [
	("Understand", "Research the users and their pain, the domain's requirements, the best products job by job, "
		"what this product does today (measured by running it), its architecture, and what should exist that no "
		"product offers yet.", "research notes, controls, architecture inventory"),
	("Aim", "Set the target: jobs, features, benchmarks, design direction and architecture. A reviewer who did "
		"not do the work judges whether it follows from the evidence.", "target.yaml, judged"),
	("Measure", "Turn the target into checks that execute, and record the baseline with score before changing "
		"any product code.", "probes and a recorded baseline"),
	("Plan", "Plan the whole change in dependency order, with milestones that each leave the product working. "
		"A fresh reviewer judges the plan.", "plan.yaml, judged"),
	("Build", "One plan item at a time: tests first, verify, one commit per change.", "product and evidence"),
	("Judge", "A fresh reviewer does each job in the running product and compares it blind, in both orders, "
		"with the benchmarks. Defects and missing jobs go back into the loop.", "reviews, score exit 0"),
]

# The nine research stages, from docs/methodology.md section 4.
STAGES: list[tuple[int, str, str, str, str]] = [
	(1, "Interpret", "Read a survey, standard or regulator first; record the question, its assumptions, two or "
		"three framings and the chosen one.", "orientation reading, the frame and the rejected ones",
		"researching the wrong question"),
	(2, "Decompose", "Turn the question into a DAG of sub-questions, one per unknown.", "the sub-question DAG",
		"one query standing in for a market"),
	(3, "Plan", "Write the source class and queries per sub-question, the inclusion and exclusion criteria and a "
		"coverage list before searching. Search for implementations of every method under study.", "the search plan",
		"criteria invented after the results"),
	(4, "Execute", "Run the searches, archive every source as raw bytes, a markdown copy, an extract with located "
		"passages and a sha256, and score it.", "findings with provenance",
		"links without excerpts, excerpts without provenance"),
	(5, "Ground", "Establish the standards and regulation that set the domain's table stakes.",
		"the standard against which claims are measured", "capability claims with no external reference"),
	(6, "Quantify", "Put a number with a unit and a date on every quantity, or write unknown and why.",
		"quantified findings", "adjectives where numbers belong"),
	(7, "Synthesize", "Look for patterns, contradictions, gaps, variation and independent verification.",
		"analysis rather than a list", "a list of sources pretending to be analysis"),
	(8, "Report", "Write the audit note, the synthesis and the domain report so a reader can reproduce the "
		"conclusion.", "the three documents", "a conclusion nobody can reproduce"),
	(9, "Interrogate", "Score six axes, name the weakest claim and what would change it, repair, and record a "
		"reader's verdict.", "scores and repairs", "self-graded research"),
]

# Intake, from INTAKE.md and docs/pfct-flow.md.
INTAKE: list[tuple[str, str]] = [
	("Tree and prior state", "Confirm the target is a git working tree, record the dirty baseline without requiring a "
		"clean tree, create pfct/<run-id>, and fingerprint every path outside the write roots. An existing "
		"_complete takes the recheck route instead of a silent re-run."),
	("Stack resolution", "Walk a detection ladder over manifests, lockfiles and entry points. Every derived field "
		"carries a source and a confidence; unknown is preferred to a guess."),
	("Credential discovery", "Try a pinned path, repository conventions, then a password-store lookup, and verify "
		"each with a read-only query. The record says where the credential came from and whether it worked; the "
		"value is never written, printed or echoed. With nothing verified, the run falls back to static evidence "
		"and records the coverage debt."),
	("Constraints", "Read config/CONSTRAINTS.md when present; otherwise infer the constraints from the repository."),
	("Prior research inventory", "Search docs/research, docs/adrs and docs/architecture, and record each topic's "
		"path, kind and intended use, so competitor research is not bought twice."),
	("Competitive landscape", "Run the nine-stage deep research over the market. If no admissible competitor is "
		"found, record the landscape as unproven; the run never invents a market."),
	("Core jobs", "Derive the jobs the product serves from the quickstart, the docs or the OpenAPI operation tags."),
]

# Phases 0 to 7, from docs/pfct-flow.md.
PHASES: list[dict[str, str]] = [
	{"num": "0", "name": "Inventory and users",
	 "writes": "00-inventory.yaml and .md (size and shape from the dissection), 00-users.yaml (segments, jobs, pains, "
		"each with evidence and a strength)",
	 "why": "No lane may claim an ergonomic or innovation verdict before the users are named.",
	 "gate": "phase0"},
	{"num": "1", "name": "Control matrix",
	 "writes": "01-controls.yaml and .md: a file-level control matrix, plus its two inverse signals, controls that "
		"exist without a caller and callers that reach no control",
	 "why": "Authorization that is declared but never called, or called without a control, is invisible in a code "
		"review and visible here.",
	 "gate": "phase1"},
	{"num": "2", "name": "Production evidence",
	 "writes": "02-prod-evidence.md and one evidence/<session>.yaml per read-only session, with the raw queries",
	 "why": "What production actually contains, proved by read-only SQL. When access fails, the refusal and the "
		"static fallback go to coverage-debt.md, dependents are blocked, and the run continues.",
	 "gate": "phase2"},
	{"num": "3", "name": "Lane plan",
	 "writes": "03-lanes.yaml and .md: the dissection becomes reviewable parts, each domain scored into one of four "
		"bands by sensitivity, user impact and the other dissection factors",
	 "why": "The scoring fixes which domains get a deep lane, before the lanes are written.",
	 "gate": "phase3"},
	{"num": "4", "name": "Cross-cutting lanes 10 to 19",
	 "writes": "1N-<name>.md and a marker for each: core platform census, API contract, silent failures, migrations, "
		"gates, deploy, pipelines, indexes, page audit, visual review",
	 "why": "One technique applied to the whole platform, independent of any domain, so a platform-wide defect cannot "
		"hide inside a single lane.",
	 "gate": "phase4, then the lane checks"},
	{"num": "5", "name": "Domain lanes 20 onward",
	 "writes": "One NN-<domain>.md and marker per domain: measured findings with four-axis severity, architecture "
		"and control flow diagrams, innovation analysis, and a quality bar",
	 "why": "The domain is where users actually meet the product; the lane measures it and joins it to research.",
	 "gate": "phase5, then the lane checks"},
	{"num": "6", "name": "Architecture synthesis",
	 "writes": "90-architecture.md with a rendered dependency graph, 90-services.yaml, 90-dedup.yaml, "
		"91-workstreams.md",
	 "why": "The platform seen whole: services and owners, duplicate capabilities, and the workstreams that fix them. "
		"The graph is drawn from the phase 0 edges, not from memory of the lanes.",
	 "gate": "phase6"},
	{"num": "7", "name": "Roadmap, completion and reviews",
	 "writes": "99-roadmap.md, the run verdict, 99-completion-report.yaml, governance.yaml, sources.yaml, "
		"manual-checks.md, disclosures.md, out-of-scope.md, reviews.yaml, and findings.yaml",
	 "why": "The ledger: every finding carries a verify_cmd, an expected post-fix state, a status, a history and "
		"evidence ids. _complete is written last, after every other gate passes.",
	 "gate": "phase7"},
]

# The plan item's ten sections, from docs/pfct-flow.md and PLAN.md.
PLAN_SECTIONS: list[tuple[str, str]] = [
	("Context and evidence", "Cites at least one of the item's findings or capabilities."),
	("Target state", "Observable facts after the change."),
	("Decisions closed", "A table of decision, chosen, rejected and why, with at least two rows."),
	("Files touched", "Exact paths, each marked new or modified."),
	("Interfaces", "Types, signatures, DDL or wire formats, verbatim."),
	("Algorithm and complexity", "The algorithm, its complexity, the rejected alternatives, and a cited archived source."),
	("Implementation steps", "Ordered, with no branches."),
	("Tests", "Exact cases with expected values."),
	("Migration and rollback", "Forward and back, in order."),
	("Acceptance", "Contains the item's exit_test from plan.yaml."),
]

# Phase 9's six passes.
RATIONALIZATION: list[tuple[str, str]] = [
	("Completeness", "Every finding, capability, quality failure and file disposition traces to an item, or is "
		"exempt by a fixed, disputed or unverifiable status with evidence. Four ledgers, each walk recorded."),
	("Correctness", "Each Files touched path exists or is marked new; each named symbol exists."),
	("Implementability", "Every step can be executed without a decision."),
	("Reliability", "Each item states what happens when its dependency fails, is slow or is unavailable."),
	("Robustness", "Each item states its failure modes and how they surface."),
	("Detail", "Tests pin exact values; the item reuses existing helpers, adds no abstraction with a single caller, "
		"and introduces no dependency the task does not require."),
]

# One plan item in phase 10, from docs/pfct-flow.md.
EXEC_STEPS: list[tuple[str, str]] = [
	("Read", "Read the item in full, its Files touched, and the two nearest analogous files. Search first for the "
		"helper, algorithm or pattern the item would otherwise reimplement."),
	("Start", "Set the todo entry to in_progress, increment attempts, and record a baseline_output by running the "
		"touched area's existing tests. A failure that was already there is never read as one the item caused."),
	("Implement", "Follow the steps exactly, with the smallest diff that satisfies the item. If the plan and the "
		"code disagree, amend the item and record the deviation before changing anything else."),
	("Verify", "Run the item's tests, then its exit_test, then the repository's own lint and typecheck commands, and "
		"record the output. Record the fact when the repository defines no such commands."),
	("Audit for slop", "Read the diff line by line against the slop table: hallucinated surface, duplication, "
		"scaffold debris, over-abstraction, boilerplate, test slop and style drift. Fix it before committing."),
	("Commit", "Only when exit_test passes, commit only the item's declared files, message pfct(<id>): <title>, and "
		"append the short sha to git.yaml."),
	("Record", "Set status done, and record the short sha and the exit_output."),
	("Check", "Run pfct_check.py execution. A failure is fixed in the todo entry before the next item starts."),
]

EXEC_RESOLUTIONS: list[tuple[str, str]] = [
	("The plan is wrong", "Record the deviation in the item, amend the plan, and resume the item."),
	("A dependency is blocked", "Dependents are skipped with the blocker named; independent items continue."),
	("A merge conflict appears", "Reapply the item's change once on the current HEAD. Still conflicting, the item is "
		"blocked and the run continues."),
	("A commit hook rejects", "Retried once; a second failure marks the item blocked with blocker: commit-hook. The "
		"run never uses --no-verify."),
	("Most items end blocked", "The run still reaches the report. Its status is blocked only when no item is done."),
]

# The validator's gates, from docs/pfct-flow.md.
GATES: list[tuple[str, str]] = [
	("intake", "intake.yaml exists and its derived fields carry sources"),
	("phases", "Phase 0 to 7 artifacts and their checks, in order; a failed phase is reported, never blocking later ones"),
	("lanes", "Every lane file: sections, measured tables, four-axis findings, theory and conformance tables, gap triplet"),
	("verify", "Six sub-checks: audit status, backlog, duplicate findings, em-dash and style rules, run-log shape, table shape"),
	("markers", "Each _phases/*.done and _complete has the marker fields"),
	("recheck", "Runs every finding's verify_cmd; a fixed finding whose command still exits 0 is a regression"),
	("quality", "Quality bar rows, benchmarks and quality records"),
	("plans", "Plan items, sections, the open-phrase ban, the fingerprint, and the rationalization passes"),
	("research", "Research topics, archived sources, and findings with sources"),
	("execution", "Todo entries, exit evidence, attempts, scope against Files touched, and the slop scan"),
	("commits", "Checkpoint messages and the ledger in git.yaml"),
	("capability", "Taxonomy and model join, enumerations, hygiene and management clusters, evidence thresholds"),
	("reviews", "One judgement per phase and lane, with a non-failing verdict and found defects matched by fixes"),
	("lengths", "Structural rules on the size and shape of each artifact"),
	("secrets", "Credential-shaped strings in the artifacts and the diff"),
	("disclosures", "Every degradation recorded in disclosures.md"),
]

RECORDS: list[tuple[str, str]] = [
	("RUN-LOG.md", "Phase start and end times, failed commands and why, rejected findings, degradations, and the "
		"questions written to REQUESTS.md. Append only; a re-run starts a new section."),
	("REQUESTS.md", "The decisions the run took on its own. A report, not an inbox; nothing waits for an answer."),
	("disclosures.md", "Every degradation, with its reason."),
	("git.yaml", "The checkpoint commits and one entry per item commit."),
]

# Phase 4's ten cross-cutting lanes, from docs/pfct-flow.md.
CROSS_LANES: list[tuple[int, str, str]] = [
	(10, "Core platform", "Census and shape of the platform"),
	(11, "API contract", "Does the API contract match what is served?"),
	(12, "Silent failures", "Where do errors vanish without a signal?"),
	(13, "Migrations", "Do migrations and the applied ledger agree, and who owns each object?"),
	(14, "Gates", "Do the project's own gates run, and do they catch anything?"),
	(15, "Deploy", "Deploy topology, activation proof, dependency posture"),
	(16, "Pipelines", "Pipeline stage tracing and drop-off"),
	(17, "Indexes", "Index inventory and query plans"),
	(18, "Page audit", "State coverage and the worst offenders at scale"),
	(19, "Visual review", "Rendered review by route and viewport, and a design token census"),
]

# The four severity axes every finding row carries, from pfct_gates/core.py.
AXES: list[tuple[str, str, str]] = [
	("exploitability", "anonymous, authenticated, insider, none",
		"The least privileged actor who can trigger the defect, from an anonymous visitor to someone with "
		"existing access who would have to misuse it."),
	("data class", "identity, sensitive, operational, public",
		"The most sensitive data the defect exposes, and therefore who has to be told."),
	("reversibility", "irreversible, recoverable_with_effort, trivially_reversible",
		"What undoing the damage costs: nothing, an incident, or it cannot be undone."),
	("blast radius", "platform, tenant, domain, feature",
		"How far the failure reaches: every tenant, one tenant, one domain, or one feature."),
]

# Finding statuses and what each means, from findings.yaml and the recheck gate.
STATUSES: list[tuple[str, str]] = [
	("open", "Found, not yet fixed. Its verify_cmd exits 0 while the defect is present."),
	("fixed", "The change is in, and recheck confirms the command now exits nonzero."),
	("regressed", "It was fixed and the command exits 0 again. A regression is a finding, not a test failure."),
	("unverifiable", "No command can decide it; the reason is recorded in the entry."),
	("disputed", "The finding is contested, and the argument for disputing it is recorded."),
	("manual", "The decision needs a person; it is recorded in manual-checks.md with verify_cmd: manual."),
]

# Normal and deep, from docs/modes.md.
MODES: list[tuple[str, str, str]] = [
	("New capabilities per domain (floor, never a cap)", "5", "20"),
	("Candidates in the pool (floor)", "15", "40"),
	("Candidates kept (floor)", "5", "20"),
	("Lenses that must produce or record why", "six named lenses", "all 29"),
	("Narratives", "README", "README and one per lens"),
	("Lens researchers", "two per domain", "one per lens"),
]

# What the run guarantees without asking, from AGENTS.md and INTAKE.md.
AUTONOMY: list[tuple[str, str]] = [
	("No stops", "A decision the run cannot take from the repository comes from a documented default, recorded "
		"with its source; dependent artifacts are marked provisional and the run continues."),
	("Read-only production", "Only SELECT, EXPLAIN, SHOW, \\d, information_schema and pg_catalog, plus the "
		"read-only fleet and SSH commands listed in AGENTS.md. No write statement reaches a deployed instance."),
	("Credentials read, never kept", "A credential is verified with a read-only query. The record says where it "
		"came from and whether it worked; the value is never written, printed or echoed. A failure becomes "
		"coverage debt, not a guess."),
	("Scope by gate", "A done item's commit may touch only the files the item listed, and a source change outside "
		"the docs roots since intake fails the plans gate."),
	("Hooks are never bypassed", "A rejected commit hook is retried once; a second failure blocks the item as "
		"commit-hook. The run never uses --no-verify."),
	("The only human acts", "Invocation, environment preconditions the run cannot fix itself, and post-run work: "
		"secret rotation, manual checks, branch deletion."),
]

# Failure modes worth recognising, from docs/methodology.md section 15.
FAILURE_MODES: list[tuple[str, str, str]] = [
	("A pool full of candidates, thin evidence column", "The lenses ran before the research, or the evidence check "
		"was skipped", "Send the lenses back with the synthesis; require a source or finding id per kept row."),
	("One or two lenses in most rows", "The lens separation was not kept; researchers saw each other's ideas",
		"Re-run the empty lenses in fresh contexts."),
	("Every candidate is a delighter", "Must-bes were never listed; the product will demo well and fail in use",
		"Run Kano and quality attributes again on the product's own behaviour."),
	("A state-of-the-art claim with no conditions or licence", "It was written from a vendor page or an abstract",
		"Fetch the benchmark data or full text; fill the fields or downgrade the claim."),
	("Sources all agree", "Every source sells into the list",
		"Add an independent and a dissenting source, or record the gap."),
	("Narratives read like the prompt", "The lens was not applied to this domain's facts",
		"Rewrite from the pool rows and the sources, or mark it reconstructed and say what is unknown."),
	("A kept candidate with no plan item", "The plan gate was bypassed",
		"Add the item or reject the candidate, in writing."),
]

# Vocabulary, from the methodology appendix and the artifacts.
GLOSSARY: list[tuple[str, str]] = [
	("Lens", "A generative framework applied to one domain's research. Every lens either produces a candidate or "
		"records what it searched."),
	("Pool", "Every candidate a domain generated, kept and rejected, in one table with its evidence."),
	("Kept", "A candidate that passed the evidence check and carries a Kano class. It must appear on a plan item."),
	("Assumption", "A named belief kept with a test, because the evidence is incomplete."),
	("Must-be-true", "What has to hold in the world for the candidate to work."),
	("First test", "The cheapest experiment that would show the candidate is wrong."),
	("Floor", "The minimum number of candidates or capabilities. Never a cap."),
	("Lane", "One measured piece of the review: a cross-cutting technique applied to the platform, or one domain."),
	("Marker", "docs/pfct/_phases/<n>.done, holding the phase number, an input hash and the gate output. It is what "
		"makes a run resumable."),
	("Finding", "A defect with an id, a verify_cmd that exits 0 while it is present, an expected post-fix state, a "
		"status, a history and evidence ids."),
	("Exit test", "The command that decides a plan item is done, run before the item's commit."),
	("Capability", "A capability the product has or should have, joined to the evidence for and against it."),
]

WORKED = {
	"question": "For a mid-market merchant on card rails in the EU, which refund capability would remove the "
		"finance team's attribution pain, and what does the market charge for it?",
	"first_wording": "What refund features do competitors have",
	"changed": "Two analyst overviews and the scheme rulebook moved the question from features to attribution.",
	"finding": "F20-4  Four of six refund tools make the operator leave the tool to find the\n"
		"       original reason; four vendor documentation pages, 0.60 each,\n"
		"       corroborated to 0.70; status supported.\n"
		"       Archive: docs/research/sources/src-refund-reason-codes.md",
	"candidate": ("Refund retried from stored state after a provider timeout", "P-1",
		"quality attributes (recoverability)", "F20-2, src-idempotent-provider-recovery", "must-be", "kept",
		"A pending refund can be resumed from what is stored", "Kill the provider mid-call and resume",
		"A retry duplicates the payout without the idempotency key"),
	"item": "- id: P-114\n  title: Resume a refund from stored state after a provider timeout\n  workstream: W-03\n"
		"  effort: m\n  owner: unassigned\n  candidates:\n  - Refund retried from stored state after a provider "
		"timeout\n  findings: [F20-2]\n  depends_on: [P-102]\n  exit_test: pytest -q "
		"tests/test_refund_resume.py::test_timeout_resumes_without_duplicate",
}

# The two model layers that run alongside phases 0 to 9, from docs/pfct-flow.md.
MODELS: list[tuple[str, str, str, str]] = [
	("Capability model",
		"capability-taxonomy.yaml lists the capability keys, each introduced by a lane. capability-model.yaml lists "
		"each capability with its importance, class and statement, and four enumerations (standards, competitors, "
		"literature, incidents), each recorded true or false even when false.",
		"capability",
		"A lane that claims a capability must have enumerated it, and a capability that matters must carry the "
		"evidence for why: the standard, the competitor, the literature or the incident."),
	("Research archive",
		"Every topic has a folder with a README.md, every source has an archived copy and an entry in sources.yaml, "
		"and findings.yaml records the research findings with their support status.",
		"research",
		"A claim may not rest on a link nobody kept, and a later run re-checks a finding instead of buying the "
		"research twice."),
]

# Six groups, matching Part II of docs/methodology.md. Each lens id appears once.
GROUPS: list[tuple[str, str, str, list[str]]] = [
	("demand", "Demand: what people are trying to get done",
		"Lenses that start from jobs, users and the market's offer. Most of them produce a target rather than a "
		"mechanism.", ["jtbd", "kano", "lead-users", "non-consumption", "errc", "six-paths", "wardley",
		"business-model", "10x", "working-backwards", "autopilot"]),
	("inventing", "Inventing: resolving the problem as stated",
		"Lenses that generate capability by refusing a trade-off, inverting the problem or working inside the "
		"parts the product already has.", ["triz-contradiction", "triz-ifr", "triz-trends", "triz-resources",
		"triz-sufield", "sit", "analogy", "technology-push", "inversion"]),
	("systems", "Systems: completeness of the product itself",
		"What no user asks for by name, and a product is still judged on: quality, security, flow, viability, "
		"architecture.", ["quality-attributes", "threat-model", "constraints-waste", "vsm", "morphological",
		"axiomatic-dsm"]),
	("transactions", "Transactions: designing the rules",
		"The rules of the interaction, not the interface: who pays whom, when, for what, and why telling the "
		"truth pays.", ["mechanism-design"]),
	("behaviour", "Behaviour and adoption",
		"Whether a capability is taken up, which no amount of building settles.",
		["adoption"]),
	("reasoning", "Design reasoning: what must become known",
		"Lenses that turn a candidate into a question, so the unknowns become work.",
		["ck-theory"]),
]

LENSES: dict[str, dict[str, str]] = {
	"jtbd": {
		"name": "Outcome-driven jobs to be done",
		"theory": "Clayton Christensen's jobs framing and Tony Ulwick's outcome-driven method.",
		"asks": "From the job maps, which outcomes matter most and are served worst? People hire products to "
			"make progress, so the job, not the feature, is the unit of analysis.",
		"yields": "The highest-value targets for every other lens, carrying the pain and job ids the pool cites.",
	},
	"kano": {
		"name": "Kano",
		"theory": "Noriaki Kano (1984): satisfaction is not linear in functionality.",
		"asks": "List the must-bes of the domain and of adjacent products, and their delighters. Classify each "
			"candidate by how users react: must-be, performance or delighter.",
		"yields": "A candidate for every must-be this product lacks and every delighter an adjacent product "
			"already offers, since delighters decay into must-bes. Also the Kano class every kept candidate "
			"carries, and the missing must-bes that disqualify a release.",
	},
	"lead-users": {
		"name": "Lead users and workarounds",
		"theory": "Eric von Hippel: users at the leading edge innovate for themselves.",
		"asks": "Who has already built their own fix: a spreadsheet kept beside the product, scripts and cron "
			"jobs, an extension, a Zapier or n8n chain, a plugin, a fork, a forum recipe? Record the "
			"workaround, where it was found and how many users show it.",
		"yields": "Candidates that arrive with evidence, because a workaround shows both the need and a design "
			"that works. Public forums over-represent vocal users, so the count is evidence, not proof.",
	},
	"non-consumption": {
		"name": "Non-consumption",
		"theory": "Clayton Christensen: new markets come from people blocked, not from customers of incumbents.",
		"asks": "Who needs the job done and uses no product at all? Name the barrier (time, access, skill, "
			"money) and who it blocks.",
		"yields": "Candidates that remove the barrier: no setup, no expert, a price per outcome, an offline "
			"mode, an agent that does the job. Incumbents ignore these users, which is why the competition is "
			"thin at first.",
	},
	"errc": {
		"name": "Blue Ocean: eliminate, reduce, raise, create",
		"theory": "Kim and Mauborgne (2005): value innovation comes from changing the factors of competition.",
		"asks": "Draw the strategy canvas of the factors the domain's products compete on and how each "
			"benchmark scores. Decide what to eliminate, reduce, raise and create.",
		"yields": "Created factors that open a dimension competitors cannot match by improving an existing "
			"score, and a decision about where to compete.",
	},
	"six-paths": {
		"name": "Blue Ocean: six paths",
		"theory": "The generative half of the same framework.",
		"asks": "Look across six boundaries and name a factor for each: alternative industries, strategic "
			"groups, the chain of buyers, complementary offerings, functional versus emotional appeal, and time.",
		"yields": "Factors to feed into eliminate, reduce, raise and create. It widens the search and proves "
			"nothing about demand on its own.",
	},
	"wardley": {
		"name": "Wardley mapping",
		"theory": "Simon Wardley: components evolve from genesis to commodity, and strategy follows.",
		"asks": "Start from a user need, map the chain of components that serve it, and place each on its "
			"evolution from genesis through custom-built and product to commodity.",
		"yields": "Two kinds of candidate: a product built on what has just become a commodity, and an "
			"investment where a component still in genesis could become the moat.",
	},
	"business-model": {
		"name": "Business model patterns",
		"theory": "The St. Gallen catalogue (Gassmann, Frankenberger and Csik) of recurring value patterns.",
		"asks": "Which pattern fits a job and its evidence better than the benchmarks' models: subscription, "
			"freemium, pay per use, razor and blade, performance contracting, crowdsourcing, data as a "
			"by-product, aikido?",
		"yields": "A change in how value is created and captured rather than in the product. A pattern counts "
			"only where a job and a buyer support it.",
	},
	"10x": {
		"name": "The 10x forcing question",
		"theory": "Astro Teller's account of Google X: a tenfold target cannot be met by refinement.",
		"asks": "What would the product have to be if the job had to run ten times faster, ten times cheaper, or "
			"with no training? Write what would have to be true for each answer.",
		"yields": "Conditions that become candidates, and a push toward the ideal final result from the cost and "
			"speed side. The question opens the search; it does not justify a candidate.",
	},
	"working-backwards": {
		"name": "Working backwards",
		"theory": "Amazon's practice (Werner Vogels): the press release and the hardest FAQ before the build.",
		"asks": "Write the launch press release for the domain as it should be in a year, then the ten hardest "
			"questions a user or buyer would ask, with honest answers.",
		"yields": "The capability that would answer each question without a good answer, and rework guidance "
			"for a release no user would care about.",
	},
	"autopilot": {
		"name": "Autopilot: sell the work, not the tool",
		"theory": "The services thesis: software increasingly delivers the outcome rather than helping a person.",
		"asks": "For every step of every job, decide whether it is intelligence (complex rules applied "
			"correctly) or judgement (taste, exceptions, what good looks like), and who does it today: the user, "
			"an in-house team or an outsourced firm.",
		"yields": "Autopilot candidates where the intelligence steps become the product's work, while judgement "
			"stays with a person and every decision and override is recorded. Starting where the work is already "
			"outsourced makes the benchmark the labour cost, not a licence.",
	},
	"triz-contradiction": {
		"name": "TRIZ: contradictions",
		"theory": "Genrich Altshuller, from 1946: most inventive problems are contradictions, resolved by "
			"separation and the 40 inventive principles.",
		"asks": "State the domain's biggest pains as technical or physical contradictions and refuse the "
			"trade-off: separate the requirements in time, in space, on condition, or between the whole and its "
			"parts, then apply the principles the contradiction matrix selects.",
		"yields": "A capability that resolves a trade-off competitors have settled for, which is often where the "
			"breakthrough in a domain sits.",
	},
	"triz-ifr": {
		"name": "TRIZ: Ideal Final Result",
		"theory": "State the outcome done with no added system, cost, effort or harm.",
		"asks": "Describe the ideal: defective parts identify themselves, the audit trail writes itself, the "
			"schedule rebuilds itself. Then ask what gets closest using resources already present.",
		"yields": "A direction past today's best product, which is how a capability goes beyond the state of the "
			"art rather than matching it.",
	},
	"triz-trends": {
		"name": "TRIZ: trends of evolution",
		"theory": "Altshuller's lines of engineering system evolution.",
		"asks": "Place each function on the trends: rigid, jointed, flexible, field-driven; manual, assisted, "
			"automated, self-directed; one, few, many, then folded back into one; macro to micro; open to "
			"closed loop; trimming.",
		"yields": "A candidate at the next stage of each trend. A function the whole market is behind on is a "
			"candidate nobody else is building.",
	},
	"triz-resources": {
		"name": "TRIZ: resources",
		"theory": "Systems contain unused substances, fields, time, space and information.",
		"asks": "List what is already there and unused: data the product collects and ignores, idle time on "
			"machines and people, existing sensors, the by-products of what users do, the history of every past "
			"decision.",
		"yields": "Capabilities that are cheap and hard to copy, because only this product holds these resources.",
	},
	"triz-sufield": {
		"name": "TRIZ: substance-field analysis",
		"theory": "Altshuller's Su-Field model and the 76 standard solutions.",
		"asks": "Model the problem as two substances and a field, classify the model as incomplete, not working "
			"or harmful, and choose the standard-solution class that matches it rather than the whole list. "
			"Trimming sits beside it: remove a component and redistribute its function.",
		"yields": "Structural fixes that develop the model, move a function to the micro level, measure it, or "
			"make the system do more with less.",
	},
	"sit": {
		"name": "Systematic Inventive Thinking",
		"theory": "A TRIZ-derived method (Ginat and Horowitz) that works inside a closed world.",
		"asks": "Work with the parts the product already has, through five templates: subtraction, division, "
			"multiplication, task unification and attribute dependency.",
		"yields": "Candidates that reuse existing components: no setup step, an inspection camera that also "
			"measures throughput, inspection depth that follows the recent defect rate.",
	},
	"analogy": {
		"name": "Analogy across fields",
		"theory": "Analogical transfer: a solution maps onto another domain once the problem is stated abstractly.",
		"asks": "State the problem without its domain (many signals, few of which matter, and missing one is "
			"costly), then find the field that solved it best: aviation alarm hierarchies, clinical triage, "
			"financial audit trails, logistics traceability, air traffic flow control.",
		"yields": "A borrowed solution with the evidence it worked elsewhere, mapped onto this product's design.",
	},
	"technology-push": {
		"name": "Technology push",
		"theory": "The linear model of innovation, used critically: capability creates possibility, only a pain "
			"makes a product.",
		"asks": "Cross the frontier capabilities of the moment (multimodal models, agents that act, on-device "
			"inference, causal inference, simulation, privacy-preserving computation) with every step of every "
			"job map.",
		"yields": "Candidates that could not have existed until recently, where the new capability removes a real "
			"pain. A crossing with no pain behind it is a demo, not a candidate.",
	},
	"inversion": {
		"name": "Inversion and pre-mortem",
		"theory": "Jacobi's invert, always invert, and Gary Klein's pre-mortem.",
		"asks": "Ask how the domain fails its users worst and what would guarantee that failure, then invert "
			"each answer. Imagine the product failed in a year and write why.",
		"yields": "Capabilities that prevent the worst failures, plus the risks and must-bes the optimistic "
			"lenses miss.",
	},
	"quality-attributes": {
		"name": "Quality attributes (ISO/IEC 25010)",
		"theory": "The SQuaRE product quality model and its sub-characteristics.",
		"asks": "For each characteristic (functional suitability, performance, compatibility, usability, "
			"reliability, security, maintainability, portability) and sub-characteristic (recoverability, "
			"operability, learnability, testability and the rest), ask what the product does today and what a "
			"user would notice if it failed.",
		"yields": "Capabilities no user asks for by name: an import that cannot be retried, an export in a format "
			"nobody can read, a degraded network the product assumes away. Evidence is the product's own "
			"behaviour and support threads.",
	},
	"threat-model": {
		"name": "Threat model (STRIDE and OWASP ASVS)",
		"theory": "STRIDE's six threat classes and the ASVS catalogue of verifiable security requirements.",
		"asks": "Enumerate spoofing, tampering, repudiation, information disclosure, denial of service and "
			"elevation of privilege against the product. Each threat with no control, and each ASVS requirement "
			"the product fails, is a candidate. Evidence is the surface: an endpoint, a role, a record, a log.",
		"yields": "Security and privacy capability that no job map names. Rank by exposure of real data, not by "
			"the number of threats.",
	},
	"constraints-waste": {
		"name": "Constraints and waste",
		"theory": "Goldratt's theory of constraints and the Toyota Production System's account of waste (Ohno).",
		"asks": "Find the bottleneck in the user's own workflow, the step where work waits, since throughput is "
			"set there. Then walk the eight wastes over the same flow: transport, inventory, motion, waiting, "
			"overproduction, overprocessing, defects, unused talent.",
		"yields": "Capabilities that raise the bottleneck, which beat any improvement elsewhere, and steps to "
			"remove. A one-off task has no bottleneck, and the lens yields nothing.",
	},
	"vsm": {
		"name": "Viable System Model",
		"theory": "Stafford Beer's model of organisational viability, with the algedonic alert.",
		"asks": "Diagnose the product, or the organisation around it, against five subsystems: operations, "
			"coordination, control, intelligence and policy, including the alarm that carries a local failure "
			"straight to policy.",
		"yields": "Each missing or starved subsystem as a candidate: an operations view nobody has, coordination "
			"in one person's head, no intelligence on competitor changes. Viability is not desirability, so the "
			"candidate still needs demand evidence.",
	},
	"morphological": {
		"name": "Morphological analysis",
		"theory": "Fritz Zwicky's method with Ritchey's cross-consistency assessment.",
		"asks": "Break the solution into parameters (what triggers it, what input it takes, who acts, what it "
			"outputs, where it runs, how it is paid for), list each parameter's values, and prune pairs that "
			"cannot coexist.",
		"yields": "Combinations no product uses, from a field of thousands. The enumeration is cheap for an "
			"agent, so it is done in full; pruning removes impossible combinations, not bad ones.",
	},
	"axiomatic-dsm": {
		"name": "Axiomatic design and the design structure matrix",
		"theory": "Nam Suh's independence and information axioms, and Steward's DSM.",
		"asks": "List functional requirements and the design parameters that satisfy them. Where parameters "
			"couple, decouple them or accept a designed sequence. Draw the dependency matrix: clusters are "
			"candidate modules, cycles are work that cannot run in parallel.",
		"yields": "Architecture candidates for the architecture lane: a boundary to move, an interface to "
			"narrow, a service to split. The evidence is the cost of change already being paid.",
	},
	"mechanism-design": {
		"name": "Mechanism design",
		"theory": "Hurwicz, Maskin and Myerson, and Roth's market design practice.",
		"asks": "Design the rules of the transaction: who pays whom, when and for what, and what each party "
			"gains by telling the truth. Find where interests conflict (seller volume against buyer fit, "
			"reviewer speed against reader accuracy) and ask which rule makes the useful behaviour the "
			"profitable one.",
		"yields": "Rules such as auctions, matching markets, reputation bonds, payment on outcome or a published "
			"commitment, evidenced by an observed misalignment and tested on real behaviour.",
	},
	"adoption": {
		"name": "Adoption (Rogers and the behaviour model)",
		"theory": "Everett Rogers' five attributes and B.J. Fogg's behaviour model.",
		"asks": "Rogers: for relative advantage, compatibility, complexity, trialability and observability, what "
			"must the product show for a user to perceive it? Fogg: for motivation, ability and prompt, which "
			"feature moves each? Evidence is a drop-off step in an observed funnel.",
		"yields": "Activation and retention capability that Kano can classify but cannot invent. Neither model "
			"predicts that a feature will work.",
	},
	"ck-theory": {
		"name": "C-K theory",
		"theory": "Hatchuel and Weil (2003): design is the joint expansion of concepts and knowledge.",
		"asks": "Separate concept (a proposition with no logical status yet) from knowledge (what is established). "
			"Take a kept candidate, add a property that is currently impossible, and ask what must become known "
			"for it to be decided.",
		"yields": "Each unknown is a capability candidate and each known is a constraint. The unknowns are the "
			"must-be-true column, made explicit.",
	},
}
