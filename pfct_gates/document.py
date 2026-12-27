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
from typing import Any

from pfct_gates.core import P, Report, require_yaml, text, load_map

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
NA_FORBIDDEN = ("completeness", "claim_traceability", "honesty")
CONTRADICTION_CLASSES = ("numeric", "factual", "means_end", "assumption")
CLASS_DIMENSIONS = {
	"numeric": ("internal_consistency",),
	"factual": ("internal_consistency",),
	"means_end": ("internal_consistency", "narrative_coherence"),
	"assumption": ("internal_consistency", "narrative_coherence"),
}
ID_RE = re.compile(r"\bDOC-[A-Z]+-\d+\b")


def _census_ids(aim: str) -> list[str] | None:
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


def _census_rows(aim: str) -> dict[str, tuple[str, str]]:
	"""Map census id -> (path, genre) parsed from pipe rows, when present."""
	m = re.search(r"(?im)^##\s+Document census\s*$", aim)
	if not m:
		return {}
	rest = aim[m.end():]
	nxt = re.search(r"(?m)^##\s+", rest)
	section = rest[:nxt.start()] if nxt else rest
	rows: dict[str, tuple[str, str]] = {}
	for line in section.splitlines():
		found = ID_RE.search(line)
		if not found or "|" not in line:
			continue
		parts = [p.strip().strip("- ").strip() for p in line.split("|")]
		path = parts[1] if len(parts) > 1 else ""
		genre = parts[2] if len(parts) > 2 else ""
		rows[found.group(0)] = (path, genre)
	return rows


def _source_ids(r: Report, root: str) -> set[Any]:
	"""Registered source ids; a recorded failure plus an empty set when the
	registry is missing or malformed. A declared document target without a
	registry cannot trace claims, so absence fails rather than skips."""
	path = os.path.join(root, "docs", "research", "sources.yaml")
	if not os.path.isfile(path):
		r.ok(False, "document",
			"docs/research/sources.yaml missing on a declared document target; claims cannot be traced")
		return set()
	yaml = require_yaml()
	try:
		with open(path, encoding="utf-8") as fh:
			data = yaml.safe_load(fh)
	except Exception as exc:
		r.ok(False, "document", f"docs/research/sources.yaml is unparseable ({exc}); cannot read the source registry")
		return set()
	if not isinstance(data, dict):
		r.ok(False, "document", "docs/research/sources.yaml is not a mapping; cannot read the source registry")
		return set()
	return {s.get("id") for s in data.get("sources") or [] if isinstance(s, dict)}



def _check_record(r: Report, did: Any, doc: Any, source_ids: set[Any]) -> None:
	dims = doc.get("dimensions") or {}
	r.ok(bool(str(doc.get("path") or "").strip()), "document", f"{did}: record lacks path")
	r.ok(bool(str(doc.get("genre") or "").strip()), "document", f"{did}: record lacks genre")
	for dim in DIMENSIONS:
		entry = dims.get(dim)
		if not isinstance(entry, dict) or entry.get("verdict") not in VERDICTS:
			r.ok(False, "document",
				f"{did}: dimension {dim} missing or verdict not one of {', '.join(VERDICTS)}")
			continue
		if entry.get("verdict") == "not_applicable" and dim in NA_FORBIDDEN:
			r.ok(False, "document",
				f"{did}: dimension {dim} may not be not_applicable on a document target")
			continue
		field = "reason" if entry.get("verdict") == "not_applicable" else "evidence"
		r.ok(len(str(entry.get(field) or "").strip()) >= 40, "document",
			f"{did}: dimension {dim} verdict {entry.get('verdict')} carries under 40 chars of {field}")
	claims = doc.get("claims")
	r.ok(isinstance(claims, list) and bool(claims), "document",
		f"{did}: claims ledger missing or empty; register every load-bearing claim (prompts/document.md section 3)")
	for claim in claims or []:
		if not isinstance(claim, dict):
			r.ok(False, "document", f"{did}: a claim entry is not a mapping")
			continue
		r.ok(len(str(claim.get("statement") or "").strip()) >= 20, "document",
			f"{did}: a claim statement is under 20 chars; the ledger entry must say what is claimed")
		srcs = claim.get("sources") or []
		r.ok(bool(srcs) or claim.get("assumption") is True, "document",
			f"{did}: claim {str(claim.get('statement', ''))[:60]!r} has neither sources nor assumption: true")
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
		r.ok(defect.get("tier") in TIERS, "document",
			f"{did}: defect tier {defect.get('tier')!r} not one of {', '.join(TIERS)} (tier is required)")
		r.ok("finding" in defect, "document",
			f"{did}: a defect entry lacks the finding key (id or null)")
	has_defect = bool(doc.get("defects")) or any(
		isinstance(dims.get(d), dict) and dims[d].get("verdict") == "defect" for d in DIMENSIONS
	)
	for dim in DIMENSIONS:
		if isinstance(dims.get(dim), dict) and dims[dim].get("verdict") == "defect":
			r.ok(any(isinstance(d, dict) and d.get("dimension") == dim for d in doc.get("defects") or []),
				"document", f"{did}: dimension {dim} is defect but no defects entry names it")
	r.ok(doc.get("verdict") in ("pass", "defect"), "document",
		f"{did}: verdict {doc.get('verdict')!r} not one of pass|defect")
	r.ok((doc.get("verdict") == "defect") == has_defect, "document",
		f"{did}: verdict {doc.get('verdict')!r} disagrees with its defects/dimension verdicts")
	standing = _check_contradictions(r, did, doc.get("contradictions"), dims, doc.get("defects") or [])
	if doc.get("verdict") == "pass":
		r.ok(standing == 0, "document",
			f"{did}: pass verdict with {standing} standing contradiction(s) or no contradiction register; "
			"a passing document does not contradict itself (prompts/document.md 4a)")

def _check_contradictions(r: Report, did: Any, contradictions: Any, dims: Any, defects: Any) -> int:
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
		well_formed = (
			isinstance(pair, list) and len(pair) == 2
			and all(str(x).strip() for x in pair)
			and str(pair[0]).strip() != str(pair[1]).strip()
		)
		r.ok(well_formed, "document",
			f"{did}: a contradiction entry needs a pair of two distinct non-empty statements")
		status = entry.get("status")
		r.ok(status in ("consistent", "defect"), "document",
			f"{did}: contradiction status {status!r} not consistent|defect")
		cls = entry.get("class")
		r.ok(cls in CONTRADICTION_CLASSES, "document",
			f"{did}: contradiction class {cls!r} not one of {', '.join(CONTRADICTION_CLASSES)}")
		if status == "consistent":
			r.ok(len(str(entry.get("resolution") or "").strip()) >= 20, "document",
				f"{did}: a consistent contradiction pair needs a resolution of at least 20 chars")
		if status == "defect":
			standing += 1
			mapped: tuple[str, ...] = CLASS_DIMENSIONS.get(cls, ()) if isinstance(cls, str) else ()
			r.ok(any(isinstance(dims.get(d), dict) and dims[d].get("verdict") == "defect" for d in mapped),
				"document",
				f"{did}: standing {cls} contradiction not reflected as a defect on {', '.join(mapped) or 'its mapped dimension'}")
			fid = entry.get("finding")
			r.ok(bool(fid) and any(isinstance(d, dict) and d.get("finding") == fid for d in defects),
				"document",
				f"{did}: standing contradiction finding {fid!r} has no matching defects entry; "
				"an unrelated defect on the mapped dimension does not discharge it")
	return standing


def check_document(r: Report) -> None:
	aim_path = P(r.root, "aim.md")
	eval_path = P(r.root, "document-evaluations.yaml")
	target_path = P(r.root, "target.yaml")
	aim = text(aim_path) if os.path.isfile(aim_path) else ""
	target: dict[str, Any] = {}
	for candidate in (target_path, os.path.join(r.root, "target.yaml")):
		if os.path.isfile(candidate):
			yaml = require_yaml()
			try:
				with open(candidate, encoding="utf-8") as fh:
					loaded = yaml.safe_load(fh)
			except Exception as exc:
				r.ok(False, "document",
					f"{os.path.relpath(candidate, r.root)} is unparseable ({exc}); cannot read target_type")
				continue
			if isinstance(loaded, dict):
				target = loaded
				break
			r.ok(False, "document", f"{os.path.relpath(candidate, r.root)} is not a mapping; cannot read target_type")
	declared = (
		os.path.isfile(eval_path)
		or str(target.get("target_type") or "").strip().lower() == "document"
		or "document census" in aim.lower()
		or re.search(r"(?i)target_type\s*:\s*document", aim) is not None
	)
	if not declared:
		r.ok(True, "document", "no document target declared; document mode not in scope")
		return

	census = _census_ids(aim)
	r.ok(census is not None, "document",
		"aim.md lacks a '## Document census' section; census every document there (prompts/document.md section 1)")
	census = census or []
	r.ok(bool(census), "document", "Document census in aim.md lists no DOC- ids")

	data = load_map(r, eval_path, "document") if os.path.isfile(eval_path) else None
	docs = data.get("documents") if isinstance(data, dict) else None
	r.ok(isinstance(docs, list) and bool(docs), "document",
		"document-evaluations.yaml missing or empty; record one evaluation per censused document (prompts/document.md)")
	if not isinstance(docs, list) or not docs:
		return

	source_ids = _source_ids(r, r.root)
	records: dict[Any, Any] = {}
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
	for did, (cpath, cgenre) in _census_rows(aim).items():
		rec = records.get(did)
		if rec is None:
			continue
		if cpath:
			r.ok(str(rec.get("path") or "") == cpath, "document",
				f"{did}: record path {rec.get('path')!r} disagrees with census row path {cpath!r}")
		if cgenre:
			r.ok(str(rec.get("genre") or "").strip().lower() == cgenre.strip().lower(), "document",
				f"{did}: record genre {rec.get('genre')!r} disagrees with census row genre {cgenre!r}")
