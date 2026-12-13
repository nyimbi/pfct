"""The document gate: document-mode census and evaluation records.

Active only when the target declares document mode (a Document census in
aim.md, a document-evaluations.yaml, or target_type: document in
target.yaml); every other target passes trivially. When active it enforces
the structural half of prompts/document.md: every censused document has a
complete evaluation record, every dimension carries a verdict with
evidence (or a reason), registered claims trace to archived sources or an
explicit assumption flag, and the record verdict agrees with its defects.
Judgement of the documents themselves stays with review.md.
"""

from __future__ import annotations

import os
import re

from pfct_gates.core import P, load_yaml, require_yaml, text

DIMENSIONS = (
	"completeness",
	"claim_traceability",
	"accuracy",
	"internal_consistency",
	"currency",
	"audience_fit",
	"honesty",
	"clarity",
	"narrative_coherence",
	"style_tone",
	"structure_navigation",
)
VERDICTS = ("pass", "defect", "not_applicable")
TIERS = ("critical", "high", "enhancement")
ID_RE = re.compile(r"\bDOC-[A-Z]+-\d+\b")


def _census_ids(aim):
	"""Document ids listed under the aim.md Document census heading, in order."""
	m = re.search(r"(?im)^##\s+Document census\s*$", aim)
	if not m:
		return None
	rest = aim[m.end():]
	nxt = re.search(r"(?m)^##\s+", rest)
	section = rest[:nxt.start()] if nxt else rest
	ids = []
	for found in ID_RE.findall(section):
		if found not in ids:
			ids.append(found)
	return ids


def _source_ids(root):
	path = os.path.join(root, "docs", "research", "sources.yaml")
	if not os.path.isfile(path):
		return None
	yaml = require_yaml()
	with open(path, encoding="utf-8") as fh:
		data = yaml.safe_load(fh) or {}
	return {s.get("id") for s in data.get("sources") or []}



def _check_record(r, did, doc, source_ids):
	dims = doc.get("dimensions") or {}
	for dim in DIMENSIONS:
		entry = dims.get(dim)
		if not isinstance(entry, dict) or entry.get("verdict") not in VERDICTS:
			r.ok(False, "document",
				f"{did}: dimension {dim} missing or verdict not one of {', '.join(VERDICTS)}")
			continue
		evidence = entry.get("evidence") or entry.get("reason") or ""
		r.ok(len(str(evidence).strip()) >= 40, "document",
			f"{did}: dimension {dim} verdict {entry.get('verdict')} carries under 40 chars of evidence/reason")
	for claim in doc.get("claims") or []:
		if not isinstance(claim, dict):
			r.ok(False, "document", f"{did}: a claim entry is not a mapping")
			continue
		srcs = claim.get("sources") or []
		r.ok(bool(srcs) or claim.get("assumption") is True, "document",
			f"{did}: claim {str(claim.get('statement', ''))[:60]!r} has neither sources nor assumption: true")
		if source_ids is not None:
			for sid in srcs:
				r.ok(sid in source_ids, "document",
					f"{did}: claim source {sid} is not in docs/research/sources.yaml")
	for defect in doc.get("defects") or []:
		if not isinstance(defect, dict):
			r.ok(False, "document", f"{did}: a defect entry is not a mapping")
			continue
		r.ok(defect.get("dimension") in DIMENSIONS, "document",
			f"{did}: defect dimension {defect.get('dimension')!r} not in the document dimensions")
		r.ok(len(str(defect.get("statement") or "").strip()) >= 20, "document",
			f"{did}: a defect statement is under 20 chars")
		if "tier" in defect:
			r.ok(defect.get("tier") in TIERS, "document",
				f"{did}: defect tier {defect.get('tier')!r} not one of {', '.join(TIERS)}")
	has_defect = bool(doc.get("defects")) or any(
		isinstance(dims.get(d), dict) and dims[d].get("verdict") == "defect" for d in DIMENSIONS
	)
	r.ok((doc.get("verdict") == "defect") == has_defect, "document",
		f"{did}: verdict {doc.get('verdict')!r} disagrees with its defects/dimension verdicts")
	standing = _check_contradictions(r, did, doc.get("contradictions"))
	if doc.get("verdict") == "pass":
		r.ok(standing == 0, "document",
			f"{did}: pass verdict with {standing} standing contradiction(s) or no contradiction register; "
			"a passing document does not contradict itself (prompts/document.md 4a)")

def _check_contradictions(r, did, contradictions):
	"""Validate the contradiction register; return the standing-defect count.

	None (register absent) counts as standing: a pass verdict needs evidence
	contradictions were hunted, not merely none recorded.
	"""
	if not isinstance(contradictions, list) or not contradictions:
		return 1
	standing = 0
	for entry in contradictions:
		if not isinstance(entry, dict):
			r.ok(False, "document", f"{did}: a contradiction entry is not a mapping")
			standing += 1
			continue
		pair = entry.get("pair")
		r.ok(isinstance(pair, list) and len(pair) == 2 and all(str(x).strip() for x in pair),
			"document", f"{did}: a contradiction entry needs a pair of two non-empty statements")
		status = entry.get("status")
		r.ok(status in ("consistent", "defect"), "document",
			f"{did}: contradiction status {status!r} not consistent|defect")
		if status == "defect":
			standing += 1
	return standing


def check_document(r):
	aim_path = P(r.root, "aim.md")
	eval_path = P(r.root, "document-evaluations.yaml")
	target_path = P(r.root, "target.yaml")
	aim = text(aim_path) if os.path.isfile(aim_path) else ""
	target = {}
	if os.path.isfile(target_path):
		yaml = require_yaml()
		with open(target_path, encoding="utf-8") as fh:
			target = yaml.safe_load(fh) or {}
	declared = (
		os.path.isfile(eval_path)
		or target.get("target_type") == "document"
		or "document census" in aim.lower()
	)
	if not declared:
		r.ok(True, "document", "no document target declared; document mode not in scope")
		return

	census = _census_ids(aim)
	r.ok(census is not None, "document",
		"aim.md lacks a '## Document census' section; census every document there (prompts/document.md section 1)")
	census = census or []
	r.ok(bool(census), "document", "Document census in aim.md lists no DOC- ids")

	data = load_yaml(r, eval_path, "document") if os.path.isfile(eval_path) else None
	r.ok(data is not None, "document",
		"document-evaluations.yaml missing; record one evaluation per censused document (prompts/document.md)")
	if not data:
		return
	docs = data.get("documents")
	r.ok(isinstance(docs, list) and bool(docs), "document",
		"document-evaluations.yaml has no documents list")
	if not isinstance(docs, list):
		return

	source_ids = _source_ids(r.root)
	records = {}
	for doc in docs:
		did = doc.get("id") if isinstance(doc, dict) else None
		if not did:
			r.ok(False, "document", "a document record has no id")
			continue
		r.ok(did not in records, "document", f"{did}: duplicate evaluation record")
		records[did] = doc
		_check_record(r, did, doc, source_ids)

	missing = [d for d in census if d not in records]
	r.ok(not missing, "document",
		f"censused documents without an evaluation record: {', '.join(missing)}")
	orphans = [d for d in records if d not in census]
	r.ok(not orphans, "document",
		f"evaluation records for documents not in the census: {', '.join(orphans)}")
