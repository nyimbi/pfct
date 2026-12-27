"""The research gate: archived sources, findings, and synthesis documents."""

from __future__ import annotations

import glob
import hashlib
import os
import re
from typing import Any

from pfct_gates.report import check_topic_reports
from pfct_gates.core import PAPER_CEILINGS, SOTA_FIELDS, Report, load_map, substance, text
from pfct_gates.phases import lane_files


RESEARCH_SECTIONS = ("## Sources", "## Decisions", "## Rejected options",
	"## Negative results", "## Search lanes", "## Citation discharge", "## Depth review")


# The synthesis document (DEEP-RESEARCH.md): the knowledge product every deep
# research topic must produce beside its audit-trail note.
# Why a source has no raw copy, or no full copy at the usual size. Each type is explicit and
# recorded per source, so a gate cannot be passed by silently leaving a copy out.
#   oversize, licence, paywall, js_only: the document cannot be stored in full.
#   scrape_markdown: only the scraped markdown was kept; raw HTML was not captured.
#   stub_page: the page has no content of its own; exception_note says what was checked.
EXCEPTIONS = ("oversize", "licence", "paywall", "js_only", "scrape_markdown", "stub_page")

SYNTHESIS_HEADINGS = (
	"## Executive synthesis", "## Problem framing",
	"## Historical context and evolution", "## Theoretical underpinnings",
	"## SOTA synthesis", "## Contested and open questions",
	"## Implications for design", "## Gaps and next research",
)


def check_research(r: Report) -> None:
	check_topic_reports(r)
	spath = os.path.join(r.root, "docs", "research", "sources.yaml")
	if not os.path.isfile(spath):
		r.warn(False, "research", "no sources.yaml: nothing cited, nothing archived")
		return
	d = load_map(r, spath, "research")
	srcs = d.get("sources") or []
	index_body = _research_index(r)
	lanes = {n for n, _ in lane_files(r.root)}
	for s in srcs:
		_research_source(r, s, index_body, lanes)
	_research_findings(r, srcs)
	_research_lane_notes(r)
	_research_syntheses(r)


def _research_index(r: Report) -> str:
	adir = os.path.join(r.root, "docs", "research", "sources")
	index_path = os.path.join(adir, "INDEX.md")
	r.ok(os.path.isdir(adir), "research", "missing docs/research/sources/")
	r.ok(os.path.isfile(index_path), "research", "missing docs/research/sources/INDEX.md")
	return text(index_path)


def _research_source(r: Report, s: dict[str, Any], index_body: str, lanes: set[int]) -> None:
	if not isinstance(s, dict):
		r.ok(False, "research", f"source entry is not a mapping: {s!r}")
		return
	sid = str(s.get("id") or "")
	need = {"id", "tier", "url", "fetched", "archive"}
	missing = need - set(s)
	r.ok(not missing, "research", f"source {sid} missing {sorted(missing)}")
	r.ok(s.get("tier") in ("T1", "T2", "T3"), "research",
		f"{sid}: tier {s.get('tier')!r} not T1, T2, or T3")
	arc = str(s.get("archive") or "")
	if not r.ok(arc.startswith("docs/research/sources/"), "research",
			f"{sid}: archive {arc!r} is not under docs/research/sources/"):
		return
	quotes = _source_extract(r, s, sid, arc)
	r.ok(os.path.basename(arc) in index_body, "research",
		f"{sid}: {os.path.basename(arc)} is not listed in INDEX.md")
	exc = s.get("archive_exception")
	_source_raw(r, s, sid, exc, index_body)
	_source_markdown(r, s, sid, exc, quotes, index_body)
	_source_lanes(r, s, sid, lanes)
	if s.get("kind") == "paper":
		_source_paper(r, s, sid)
	elif s.get("kind") == "benchmark":
		_source_benchmark(r, s, sid)


def _source_benchmark(r: Report, s: dict[str, Any], sid: str) -> None:
	sells = s.get("publisher_sells")
	if not r.ok(isinstance(sells, bool), "research",
			f"{sid}: benchmark needs publisher_sells: true when those who run it also compete on it"):
		return
	cred, ceiling = s.get("credibility"), 0.75 if sells else 0.85
	if isinstance(cred, (int, float)):
		r.ok(cred <= ceiling, "research", f"{sid}: credibility {cred} exceeds the benchmark ceiling {ceiling}")


def _source_paper(r: Report, s: dict[str, Any], sid: str) -> None:
	grade = s.get("tested")
	if not r.ok(grade in PAPER_CEILINGS, "research",
			f"{sid}: paper needs tested, one of {sorted(PAPER_CEILINGS)}; got {grade!r}"):
		return
	assert isinstance(grade, str)
	r.ok(bool(str(s.get("tested_note") or "").strip()), "research",
		f"{sid}: paper needs tested_note saying who tested it and where")
	r.ok(isinstance(s.get("publisher_sells"), bool), "research",
		f"{sid}: paper needs publisher_sells true or false")
	cred = s.get("credibility")
	if isinstance(cred, (int, float)):
		r.ok(cred <= PAPER_CEILINGS[grade], "research",
			f"{sid}: credibility {cred} exceeds the {grade} ceiling {PAPER_CEILINGS[grade]}")


def _source_extract(r: Report, s: dict[str, Any], sid: str, arc: str) -> list[str]:
	"""Check the located extract and return its quoted passages (none when it is missing)."""
	ap = os.path.join(r.root, arc)
	if not r.ok(os.path.isfile(ap), "research", f"{sid}: archive {arc} does not exist"):
		return []
	size = os.path.getsize(ap)
	r.ok(size >= 200, "research", f"{sid}: archive is a stub ({size} bytes)")
	body = text(ap)
	quotes = re.findall(r"^> (.+)$", body, re.M)
	total = sum(len(q.strip()) for q in quotes)
	stub = s.get("archive_exception") == "stub_page"
	r.ok(len(quotes) >= 2 or stub, "research",
		f"{sid}: extract has {len(quotes)} quoted passage(s); 2 required")
	r.ok(total >= 300 or stub, "research",
		f"{sid}: quoted text totals {total} chars; 300 required, or it is a summary, not evidence")
	r.ok(bool(re.search(r"^- locator:", body, re.M)), "research",
		f"{sid}: no locator; every passage needs where it sits in the document")
	nav = sum(body.count(x) for x in ("Log in", "Get Started", "Cookie", "Subscribe", "Menu", "Light mode"))
	r.ok(nav < 3, "research",
		f"{sid}: extract carries {nav} navigation markers; it is a page dump, not a passage")
	return quotes


def _source_raw(r: Report, s: dict[str, Any], sid: str, exc: Any, index_body: str) -> None:
	raw = str(s.get("raw") or "")
	if exc == "stub_page":
		r.ok(len(str(s.get("exception_note") or "").strip()) >= 40, "research",
			f"{sid}: stub_page needs an exception_note of at least 40 characters saying what was checked")
	if raw:
		rp = os.path.join(r.root, raw)
		if r.ok(os.path.isfile(rp), "research", f"{sid}: raw file {raw} does not exist"):
			size = os.path.getsize(rp)
			r.ok(size >= 1024 or exc, "research",
				f"{sid}: raw file is {size} bytes; store the document or record an archive_exception")
			sha = str(s.get("sha256") or "")
			if sha:
				with open(rp, "rb") as fh:
					h = hashlib.sha256(fh.read()).hexdigest()
				r.ok(h == sha, "research",
					f"{sid}: sha256 mismatch for {raw}; extract and document are different documents")
		r.ok(os.path.basename(raw) in index_body, "research",
			f"{sid}: raw {os.path.basename(raw)} is not listed in INDEX.md")
	elif not exc:
		r.ok(False, "research",
			f"{sid}: no raw archive and no archive_exception; store the document")
	if exc:
		r.ok(exc in EXCEPTIONS, "research",
			f"{sid}: archive_exception {exc!r} not in {', '.join(EXCEPTIONS)}")


def _source_markdown(r: Report, s: dict[str, Any], sid: str, exc: Any, quotes: list[str],
		index_body: str) -> None:
	md = str(s.get("markdown") or "")
	if not md:
		md = f"docs/research/sources/md/{sid}.md"
	mp = os.path.join(r.root, md)
	if not r.ok(os.path.isfile(mp), "research",
			f"{sid}: full markdown {md} does not exist; store the page, not only a link",):
		return
	msize = os.path.getsize(mp)
	r.ok(msize >= 1000 or exc == "stub_page", "research",
		f"{sid}: full markdown is {msize} bytes; a page is larger than a snippet",)
	mbody = " ".join(text(mp).split())
	nav = sum(mbody.count(x) for x in ("Log in", "Get Started", "Subscribe", "Light mode"))
	r.ok(nav < 5, "research",
		f"{sid}: full markdown carries {nav} navigation markers; strip the chrome",)
	for q in quotes:
		head = " ".join(q.split())[:80]
		if head:
			r.ok(head in mbody, "research",
				f"{sid}: quoted passage is not in the stored markdown: {head[:50]!r}",)
	r.ok(os.path.basename(md) in index_body, "research",
		f"{sid}: markdown {os.path.basename(md)} is not listed in INDEX.md",)


def _source_lanes(r: Report, s: dict[str, Any], sid: str, lanes: set[int]) -> None:
	for lane in s.get("used_in") or []:
		try:
			n = int(lane)
		except (TypeError, ValueError):
			r.ok(False, "research", f"{sid}: used_in {lane!r} is not a lane number")
			continue
		r.ok(n in lanes, "research", f"{sid}: used_in lane {n} has no lane file")


def _research_findings(r: Report, srcs: list[Any]) -> None:
	rpath = os.path.join(r.root, "docs", "research", "findings.yaml")
	if not os.path.isfile(rpath):
		r.ok(False, "research",
			"no docs/research/findings.yaml; every claim the lanes make is untraceable to a stored finding")
		return
	rd = load_map(r, rpath, "research")
	known = {s.get("id") for s in srcs if isinstance(s, dict)}
	seen = set()
	for f in rd.get("findings") or []:
		if not isinstance(f, dict):
			r.ok(False, "research", f"research finding entry is not a mapping: {f!r}")
			continue
		fid = f.get("id")
		r.ok(fid not in seen, "research", f"duplicate research finding {fid}")
		seen.add(fid)
		r.ok(f.get("status") in ("supported", "contradicted", "unresolved"), "research",
			f"{fid}: status {f.get('status')!r} invalid")
		cites = f.get("sources") or []
		r.ok(bool(cites), "research", f"{fid}: cites no source")
		unknown = [x for x in cites if x not in known]
		r.ok(not unknown, "research", f"{fid}: cites unknown sources {unknown}")
		if "sota" in f:
			sota = f["sota"]
			if r.ok(isinstance(sota, dict), "research", f"{fid}: sota must be a mapping"):
				empty = [k for k in SOTA_FIELDS if not str(sota.get(k) or "").strip()]
				r.ok(not empty, "research", f"{fid}: sota claim is missing {empty}")
		if f.get("status") == "contradicted":
			r.ok(len(cites) >= 2, "research",
				f"{fid}: contradicted needs at least two sources, both sides")


def _research_lane_notes(r: Report) -> None:
	for n, path in lane_files(r.root):
		if n < 20:
			continue
		note = os.path.join(r.root, "docs", "research", os.path.basename(path)[:-3], "README.md")
		if not r.ok(os.path.isfile(note), "research", f"lane {n}: missing research note"):
			continue
		body = text(note)
		for heading in RESEARCH_SECTIONS:
			substance(r, body, os.path.relpath(note, r.root), heading, 100, "research")


def _research_syntheses(r: Report) -> None:
	scope_path = os.path.join(r.root, "docs", "pfct", "research-scope.yaml")
	scope = None
	if os.path.isfile(scope_path):
		scope = load_map(r, scope_path, "research")
	run_topics = set((scope or {}).get("topics") or [])
	legacy = {str(x.get("topic")) for x in (scope or {}).get("legacy") or [] if isinstance(x, dict)}
	notes = sorted(glob.glob(os.path.join(r.root, "docs", "research", "*", "README.md")))
	on_disk = {os.path.basename(os.path.dirname(n)) for n in notes}
	skipped = sorted(on_disk & legacy)
	r.warn(not skipped, "research",
		f"{len(skipped)} legacy research topic(s) not checked (docs/pfct/research-scope.yaml): {', '.join(skipped)}")
	for note in notes:
		topic = os.path.basename(os.path.dirname(note))
		if scope is not None:
			if topic in legacy:
				continue
			if not r.ok(topic in run_topics, "research",
					f"{topic}: research topic not declared in docs/pfct/research-scope.yaml (topics or legacy)"):
				continue
		_research_synthesis(r, note)


def _research_synthesis(r: Report, note: str) -> None:
	synth = os.path.join(os.path.dirname(note), "SYNTHESIS.md")
	rel = os.path.relpath(synth, r.root)
	if not r.ok(os.path.isfile(synth), "research",
			f"missing synthesis document {rel}; deep research always produces a synthesis (DEEP-RESEARCH.md)"):
		return
	sbody = text(synth)
	for heading in SYNTHESIS_HEADINGS:
		substance(r, sbody, rel, heading, 100, "research")
	stheory = sbody.split("## Theoretical underpinnings", 1)[-1].split("\n## ", 1)[0] if "## Theoretical underpinnings" in sbody else ""
	r.warn(bool(re.search(r"O\(|\$\$|>=|<=|≥|≤|∑|∏|Pr\[|no formal", stheory, re.I)), "research",
		f"{rel}: Theoretical underpinnings carries no mathematical elucidation; state the theory formally "
		"(invariant, bound, complexity, probability, cost identity) or say why it does not formalise")
