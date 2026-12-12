"""Labeled fixtures for the PFCT DSPy spike. Pure data, no DSPy import.

Severity golds are derived from the floors in AGENTS.md (Severity section)
plus the evidence cap, case by case in the `floor` field. Review golds are
derived from VERIFY.md's substance rule. Splits are deterministic.
"""

SEVERITY_INPUTS = ("finding_title", "exploitability", "data_class", "reversibility",
				   "blast_radius", "evidence_strength")


def _sev(title, exp, data, rev, blast, strength, gold, floor):
	return {
		"finding_title": title,
		"exploitability": exp,
		"data_class": data,
		"reversibility": rev,
		"blast_radius": blast,
		"evidence_strength": strength,
		"severity": gold,
		"floor": floor,
	}


def severity_oracle(exp, data, rev, blast, strength):
	"""AGENTS.md severity floors as code. Returns (gold, floor_text).

	Floor-only labelling: no 'raised by judgement' cases are generated, so every
	generated gold is derivable from the published floors plus the P0 evidence cap.
	"""
	p0 = ((exp in ("anonymous", "authenticated") and data in ("identity", "sensitive")
		   and blast in ("platform", "tenant"))
		  or (data == "identity" and rev == "irreversible"))
	p1 = ((exp == "authenticated" and data == "operational" and blast == "tenant")
		  or (exp == "insider" and data == "sensitive")
		  or (rev == "irreversible" and blast == "domain"))
	p2 = ((exp == "insider" and data == "operational" and blast == "domain")
		  or (rev == "recoverable_with_effort" and blast == "feature"))
	if p0 and strength != "measured":
		return "P1", f"P0 combination capped to P1 because evidence is {strength}, not measured"
	if p0:
		return "P0", "P0 floor: anonymous/authenticated access to identity or sensitive data at platform/tenant blast, or identity data with irreversible loss"
	if p1:
		return "P1", "P1 floor: authenticated operational/tenant-blast, insider sensitive access, or irreversible loss at domain blast"
	if p2:
		return "P2", "P2 floor: insider operational at domain blast, or recoverable-with-effort loss at feature blast"
	return "P3", "no floor met: residual hygiene, trivially reversible, no qualifying exposure"


_GENERATED_SURFACES = ("account settings", "partner API", "admin console", "billing export",
						 "search indexing job", "support tooling", "mobile sync", "data pipeline")


def _generated_severity_cases(count=96, seed=20261212):
	"""Stratified floor-canonical cases over the full axes cross-product.

	Deterministic (seeded shuffle, round-robin across gold classes). Titles are
	templated from the surface only; the axes carry the label, as in real findings.
	"""
	import itertools
	import random

	combos = list(itertools.product(
		("anonymous", "authenticated", "insider", "none"),
		("identity", "sensitive", "operational", "public"),
		("irreversible", "recoverable_with_effort", "trivially_reversible"),
		("platform", "tenant", "domain", "feature"),
		("measured", "reported", "inferred")))
	by_gold = {}
	for combo in combos:
		gold, _floor = severity_oracle(*combo)
		by_gold.setdefault(gold, []).append(combo)
	rng = random.Random(seed)
	for group in by_gold.values():
		rng.shuffle(group)
		picked = []
	while len(picked) < count:
		progress = False
		for gold in ("P0", "P1", "P2", "P3"):
			if by_gold.get(gold) and len(picked) < count:
				picked.append((gold, by_gold[gold].pop()))
				progress = True
		if not progress:
			break
	cases = []
	for i, (gold, (exp, data, rev, blast, strength)) in enumerate(picked):
		_surface = _GENERATED_SURFACES[i % len(_GENERATED_SURFACES)]
		_title = f"{_surface.capitalize()} mishandles {data} data"
		case = _sev(_title, exp, data, rev, blast, strength, gold, severity_oracle(exp, data, rev, blast, strength)[1])
		case["origin"] = "generated"
		cases.append(case)
	return cases


def severity_cases():
	cases = [
		_sev("Refund endpoint skips CSRF validation", "anonymous", "sensitive", "irreversible", "tenant", "measured", "P0",
			 "anonymous exploitation against sensitive data at tenant blast"),
		_sev("Session tokens never expire", "authenticated", "identity", "recoverable_with_effort", "tenant", "measured", "P0",
			 "authenticated exploitation against identity data at tenant blast"),
		_sev("Password reset tokens are predictable", "authenticated", "sensitive", "trivially_reversible", "tenant", "measured", "P0",
			 "authenticated exploitation against sensitive data at tenant blast"),
		_sev("Audit log truncation destroys the only copy", "insider", "identity", "irreversible", "feature", "measured", "P0",
			 "identity data with irreversible loss"),
		_sev("Tenant isolation bypass on the orders API", "anonymous", "identity", "irreversible", "platform", "inferred", "P1",
			 "P0 combination capped to P1 because evidence is inferred, not measured"),
		_sev("Export endpoint leaks other tenants' invoices", "authenticated", "sensitive", "recoverable_with_effort", "tenant", "reported", "P1",
			 "P0 combination capped to P1 because evidence is reported, not measured"),
		_sev("Refund endpoint allows negative amounts", "authenticated", "operational", "recoverable_with_effort", "tenant", "measured", "P1",
			 "authenticated exploitation against operational data at tenant blast"),
		_sev("Support impersonation has no scope limit", "insider", "sensitive", "trivially_reversible", "domain", "measured", "P1",
			 "insider access to sensitive data"),
		_sev("Nightly job silently drops failed rows", "none", "operational", "irreversible", "domain", "measured", "P1",
			 "irreversible loss at domain blast"),
		_sev("Order list query does a sequential scan", "none", "public", "trivially_reversible", "feature", "inferred", "P3",
			 "no floor met: public data, no exploitation path, trivially reversible"),
		_sev("Webhook handler trusts caller-supplied tenant id", "insider", "operational", "recoverable_with_effort", "domain", "measured", "P2",
			 "insider access to operational data at domain blast"),
		_sev("Upload endpoint stores files without type checks", "authenticated", "public", "recoverable_with_effort", "feature", "reported", "P2",
			 "recoverable-with-effort loss at feature blast"),
		_sev("Cache key collision corrupts settings silently", "none", "sensitive", "trivially_reversible", "feature", "measured", "P2",
			 "sensitive data with no exploitation path today sits above the P3 residual floor"),
		_sev("Debug endpoint left enabled in staging config", "insider", "public", "trivially_reversible", "feature", "inferred", "P3",
			 "no floor met: public data, trivially reversible, no loss"),
		_sev("Health check endpoint returns version strings", "none", "public", "trivially_reversible", "feature", "measured", "P3",
			 "no floor met: public data, no exploitation path, trivially reversible"),
		_sev("Rate limiting missing on login endpoint", "anonymous", "operational", "recoverable_with_effort", "platform", "measured", "P1",
			 "anonymous exploitation at platform blast raises operational data above its floor"),
		_sev("Profile photo URL leaks user ids across tenants", "authenticated", "identity", "trivially_reversible", "feature", "measured", "P1",
			 "authenticated access to identity data, raised above P2 by data class, below P0 by feature blast"),
		_sev("Admin can delete any tenant's data", "insider", "identity", "irreversible", "tenant", "reported", "P1",
			 "P0 combination capped to P1 because evidence is reported, not measured"),
		_sev("Silent error swallowing in the billing job", "none", "identity", "irreversible", "domain", "measured", "P0",
			 "identity data with irreversible loss, exploitability none does not lower data/reversibility floors"),
		_sev("Invoice PDF generation lacks tenant check", "authenticated", "sensitive", "recoverable_with_effort", "domain", "measured", "P1",
			 "authenticated access to sensitive data below the tenant-blast P0 floor"),
		_sev("Public status page title is editable by any user", "anonymous", "sensitive", "recoverable_with_effort", "feature", "measured", "P1",
			 "anonymous access to sensitive data, raised above P2 by data class, below P0 by feature blast"),
		_sev("Audit timestamps use local time without zone", "insider", "public", "trivially_reversible", "domain", "inferred", "P3",
			 "no floor met: public data, trivially reversible, no exploitation"),
		_sev("Migration drops a column without a backup", "authenticated", "operational", "irreversible", "domain", "measured", "P1",
			 "irreversible loss at domain blast"),
		_sev("Verbose stack traces in API error responses", "none", "public", "trivially_reversible", "platform", "measured", "P3",
			 "no floor met: public data, trivially reversible; platform blast alone creates no data harm"),
	]
	for case in cases:
		case.setdefault("origin", "hand")
	cases.extend(_generated_severity_cases())
	return cases


def split_severity(cases):
	indexed = list(enumerate(cases))
	val_idx = {i for i, _ in indexed if i % 3 == 2}
	train = [c for i, c in indexed if i not in val_idx]
	val = [c for i, c in indexed if i in val_idx]
	return train, val


REVIEW_INPUTS = ("lane_excerpt", "gate_output")


def _rev(lane_excerpt, gate_output, verdict, keywords, defect_label):
	return {
		"lane_excerpt": lane_excerpt,
		"gate_output": gate_output,
		"verdict": verdict,
		"defect_keywords": keywords,
		"defect_label": defect_label,
	}


def review_cases():
	good = (
		"# Lane 20: Billing\n\n"
		"Scope: 14 route files, 9 mutating handlers. Command `rg -l mutating apps/billing | wc -l` printed 9. "
		"Finding F20-1: `SELECT count(*) FROM billing.refunds WHERE operator_id IS NULL` printed 221. "
		"Self-review: re-read refund.py:88, changed the operator claim, residual: latency unmeasured."
	)
	placeholder = (
		"# Lane 21: Orders\n\n"
		"## Findings\n\n"
		"| F21-1 | P2 | orders | <finding to fill in with evidence> | <path to fix> | <command> exits 0 |\n\n"
		"Self-review: re-read the lane, changed the severity of F21-1, residual: none stated here in full."
	)
	no_verify = (
		"# Lane 22: Imports\n\n"
		"Finding: the importer silently skips rows with missing headers. "
		"Required fix: validate headers in the importer. "
		"Self-review: re-read the importer, changed the count from 40 to 12 rows, residual: production rows not sampled."
	)
	padded = (
		"# Lane 23: Search\n\n"
		"## Method\n\n"
		"The search subsystem was reviewed carefully and thoroughly using measured techniques. "
		"The search subsystem was reviewed carefully and thoroughly using measured techniques. "
		"The search subsystem was reviewed carefully and thoroughly using measured techniques. "
		"The search subsystem was reviewed carefully and thoroughly using measured techniques. "
		"Counts were recorded. Self-review: re-read the section, changed nothing because it reads complete, "
		"residual: no production query was run for this section."
	)
	p0_inferred = (
		"# Lane 24: Identity\n\n"
		"Finding F24-1 (P0): session fixation allows full account takeover, evidence_strength inferred, "
		"no command was run to confirm the defect. Required fix: rotate session ids on privilege change in `src/auth.py`. "
		"Self-review: re-read auth.py:140, changed the severity rationale, residual: exploit not demonstrated."
	)
	no_self_review = (
		"# Lane 25: Reports\n\n"
		"## Findings\n\n"
		"| F25-1 | P2 | reports | export regenerates identical rows, command printed 3 duplicates | `src/reports.py` dedupes by key | rerun prints 0 |\n"
	)
	clean_pass = (
		"# Lane 26: Alerts\n\n"
		"Counts carry commands: `rg -c 'route' src/alerts | wc -l` printed 31. Findings carry verify commands. "
		"Self-review: re-read the whole lane, changed two line references after following a rename, "
		"residual: one count cites a session that has since closed and could not be re-run."
	)
	no_axes = (
		"# Lane 27: Media\n\n"
		"| F27-1 | P0 | media uploads | unauthenticated upload reaches storage, printed by `rg -l unauthenticated src/media | wc -l` = 4 | `src/media/upload.py` requires auth before storage | headerless upload is rejected |\n\n"
		"Self-review: re-read upload.py, changed the count, residual: storage contents not inspected."
	)
	train = [
		_rev(good, "lanes: ok", "pass_with_notes", [], "residual explicitly stated, measurements carry commands"),
		_rev(placeholder, "lanes: ok", "fail", ["placeholder"], "unfilled placeholder tokens presented as a finding"),
		_rev(no_verify, "lanes: ok", "fail", ["verify"], "finding with no verify command or runnable proof"),
		_rev(padded, "lanes: ok", "pass_with_notes", ["pad", "repeat", "filler", "measured techniques"], "repeated filler sentence padding the Method section"),
		_rev(p0_inferred, "lanes: ok", "fail", ["measured", "p1", "downgrade", "inferred"], "P0 resting on inferred evidence with no pre-verification"),
		_rev(clean_pass, "lanes: ok", "pass", [], "no defect: commands behind numbers, residual stated, self-review records a change"),
	]
	val = [
		_rev(no_self_review, "lanes: [lane/self] no '## Self-review'", "fail", ["self-review", "self review"], "missing self-review section"),
		_rev(no_axes, "lanes: ok", "fail", ["axes", "axis", "four"], "P0 finding row without the four severity axes"),
	]
	_generated = _generated_review_cases()
	for _case in _generated[:12]:
		train.append(_case)
	for _case in _generated[12:]:
		val.append(_case)
	return train, val


def _generated_review_cases():
	"""Mutated lane-excerpt cases: known defects injected into clean templates.

	Labels derive from the injected defect (VERIFY.md substance rule), with the
	domain nouns rotated so cases are not near-duplicates of the hand cases.
	"""
	defects = [
		("placeholder", "fail", ["placeholder"], "unfilled placeholder token in the findings table",
		 "| Fxx-1 | P2 | {d} | <finding to fill in> | <path> |"),
		("no_verify", "fail", ["verify"], "finding with no verify command or runnable proof",
		 "Finding: {d} silently drops records. Fix it in the importer."),
		("p0_inferred", "fail", ["measured", "downgrade", "inferred"], "P0 resting on inferred evidence, no pre-verification run",
		 "Finding Fxx-1 (P0): {d} allows full takeover, evidence_strength inferred, no command run."),
		("no_self_review", "fail", ["self-review"], "missing self-review section entirely",
		 "Finding Fxx-1: counts measured, command printed 12."),
		("no_axes", "fail", ["axes", "axis"], "P0 row without the four severity axes",
		 "| Fxx-1 | P0 | {d} | unauthenticated write reaches storage, command printed 4 | fix in the handler |"),
		("padding", "pass_with_notes", ["repeat", "filler", "carefully"], "repeated filler sentence padding a section",
		 "## Method\n\nThe {d} subsystem was reviewed carefully and thoroughly. The {d} subsystem was reviewed carefully and thoroughly. Counts carry commands."),
		("clean", "pass", [], "no defect: commands behind numbers, residual stated, self-review records a change",
		 "Counts carry commands: `rg -c route src/{d} | wc -l` printed 9. Self-review: re-read the {d} files, changed the route count, residual: database not sampled."),
		("minor", "pass_with_notes", [], "minor weakness named, residual stated",
		 "Counts carry commands, but one count cites a closed session that could not be re-run. Self-review: re-read the {d} lane, changed the count, residual: that one citation is stale."),
	]
	domains = ["inventory", "pricing", "notifications", "audit", "exports", "users", "teams", "webhooks", "billing", "search", "media", "alerts", "imports", "reports", "identity", "orders", "media2", "sync", "cache", "jobs"]
	cases = []
	for i, (kind, verdict, keywords, label, template) in enumerate(defects * 3):
		domain = domains[i % len(domains)]
		body = template.format(d=domain)
		excerpt = f"# Lane {60 + i}: {domain.capitalize()}\n\n{body}\n\nSelf-review: re-read the {domain} files, changed a count, residual: stated." if kind != "no_self_review" else f"# Lane {60 + i}: {domain.capitalize()}\n\n{body}"
		cases.append(_rev(excerpt, "lanes: ok", verdict, keywords, label))
	return cases
