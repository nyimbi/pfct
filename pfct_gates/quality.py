"""The quality gate: benchmarks, positioning, and the bar verdicts."""

from __future__ import annotations

import os
import re
from typing import Any

from pfct_gates.core import P, Report, load_map, text
from pfct_gates.phases import lane_files


SUPERLATIVES = (
	"world-class", "best-in-class", "world class", "industry-leading",
	"industry leading", "cutting-edge", "cutting edge", "revolutionary",
	"seamless", "unrivaled", "unrivalled", "second to none",
)


POSITIONS = {"leads", "parity", "behind", "unproven"}


BAR_ROWS = ("state of the art", "leading", "stable", "reliable", "robust", "ergonomic", "beautiful")


QC_VERDICTS = {"pass", "fail", "unproven"}


# ratchet: complexity debt, to be split into per-section helpers (see pfct_gates/DEBT.md)
def check_quality(r: Report) -> None:  # noqa: C901, PLR0915
	cfg: dict[str, Any] = {}
	if os.path.isfile(P(r.root, "config", "quality.yaml")):
		cfg = load_map(r, P(r.root, "config", "quality.yaml"), "quality") or {}
	competitors: list[Any] = []
	comp_ids: set[Any] = set()
	for c in list(cfg.get("competitors") or []):
		if not isinstance(c, dict) or c.get("id") in comp_ids:
			continue
		comp_ids.add(c.get("id"))
		competitors.append(c)
	if os.path.isfile(P(r.root, "intake.yaml")):
		iv = load_map(r, P(r.root, "intake.yaml"), "quality") or {}
		_block = iv.get("competitors")
		_candidates = (_block if isinstance(_block, dict) else {}).get("candidates") or []
		for c in _candidates:
			if not isinstance(c, dict) or not c.get("selected") or c.get("id") in comp_ids:
				continue
			comp_ids.add(c.get("id"))
			competitors.append(c)

	rows: list[Any] = []
	if os.path.isfile(P(r.root, "benchmarks.yaml")):
		b = load_map(r, P(r.root, "benchmarks.yaml"), "quality") or {}
		rows = b.get("benchmarks") or []
	by_id: dict[Any, Any] = {}
	for row in rows:
		bid = row.get("id")
		need = {"id", "capability", "axis", "unit", "method", "platform", "competitors", "direction"}
		missing = need - set(row)
		r.ok(not missing, "quality", f"benchmark {bid} missing {sorted(missing)}")
		r.ok(bid not in by_id, "quality", f"duplicate benchmark id {bid}")
		by_id[bid] = row
		r.ok(len(row.get("competitors") or []) >= 1, "quality", f"benchmark {bid} names no competitor")
		pv = (row.get("platform") or {}).get("value")
		r.ok(isinstance(pv, (int, float)) and not isinstance(pv, bool), "quality",
			f"benchmark {bid} platform value is not numeric")
		for c in row.get("competitors") or []:
			r.ok(isinstance(c.get("value"), (int, float)), "quality",
				f"benchmark {bid} competitor value is not numeric")
			if comp_ids and c.get("id"):
				r.ok(c["id"] in comp_ids, "quality",
					f"benchmark {bid}: competitor {c['id']!r} is not a configured competitor")

	q: dict[str, Any] = {}
	if os.path.isfile(P(r.root, "quality.yaml")):
		q = load_map(r, P(r.root, "quality.yaml"), "quality") or {}
	caps = q.get("capabilities") or []
	if caps:
		r.ok(bool(q.get("axis")), "quality", "quality.yaml has no axis")
	seen: set[Any] = set()
	for c in caps:
		key = c.get("key")
		r.ok(key not in seen, "quality", f"duplicate capability {key}")
		seen.add(key)
		v = c.get("verdict")
		r.ok(v in POSITIONS, "quality", f"{key}: verdict {v!r} not in {sorted(POSITIONS)}")
		if v == "leads":
			bid = c.get("benchmark")
			found = r.ok(bid in by_id, "quality", f"{key}: leads without a benchmark row")
			r.ok(len(competitors) >= 2, "quality",
				f"{key}: leads with {len(competitors)} configured competitor(s), 2 required")
			if found:
				row = by_id[bid]
				r.ok(len(row.get("competitors") or []) >= 2, "quality",
					f"{bid}: benchmark names {len(row.get('competitors') or [])} competitor(s); "
					"a leads claim requires at least two")
				pv = row["platform"]["value"]
				vals = [x["value"] for x in row["competitors"]]
				noise = row.get("noise") or 0
				direction = row.get("direction")
				if direction == "lower_is_better":
					best = min(vals)
					r.ok(pv < best, "quality", f"{key}: leads but {bid} shows {pv} against best {best}")
					r.ok(best - pv > noise, "quality",
						f"{key}: margin {best - pv} does not exceed noise {noise}")
				elif direction == "higher_is_better":
					best = max(vals)
					r.ok(pv > best, "quality", f"{key}: leads but {bid} shows {pv} against best {best}")
					r.ok(pv - best > noise, "quality",
						f"{key}: margin {pv - best} does not exceed noise {noise}")
				else:
					r.ok(False, "quality",
						f"{bid}: direction {direction!r} not in ('higher_is_better', 'lower_is_better')")
		elif v == "behind":
			r.ok(bool(re.fullmatch(r"F\d+-\d+", str(c.get("finding") or ""))), "quality",
				f"{key}: behind without a finding link")
		elif v == "parity":
			r.ok(bool((c.get("best_competitor") or {}).get("id")), "quality",
				f"{key}: parity without a named competitor")
		elif v == "unproven":
			r.ok(bool(c.get("reason")), "quality", f"{key}: unproven without a reason")

	for n, path in lane_files(r.root):
		if n < 20:
			continue
		name = os.path.basename(path)
		body = text(path)
		r.ok("## Quality bar" in body, "quality", f"{name} has no '## Quality bar' section")
		for label in BAR_ROWS:
			match = re.search(rf"^\| {re.escape(label)} \|(.+)$", body, re.M)
			if match is None:
				r.ok(False, "quality", f"{name}: quality bar missing the {label!r} row")
				continue
			cells = [c.strip() for c in match.group(1).split("|")]
			if len(cells) < 3:
				r.ok(False, "quality", f"{name}: {label!r} row has too few cells")
				continue
			for label_index, what in ((-3, "measurement"), (-2, "verdict")):
				cell = cells[label_index]
				if cell.startswith("<"):
					r.warn(False, "quality", f"{name}: {label!r} {what} placeholder not filled")
				elif what == "verdict":
					r.ok(cell in QC_VERDICTS, "quality",
						f"{name}: {label!r} verdict {cell!r} not in {sorted(QC_VERDICTS)}")
				else:
					r.ok(bool(cell), "quality", f"{name}: {label!r} measurement is empty")

	targets: list[str] = [p for _, p in lane_files(r.root)]
	for name in ("README.md", "90-architecture.md", "99-roadmap.md"):
		path = P(r.root, name)
		if os.path.isfile(path):
			targets.append(path)
	for path in targets:
		for i, line in enumerate(text(path).splitlines(), 1):
			low = line.lower()
			if not any(s in low for s in SUPERLATIVES):
				continue
			if "bm-" in low or "benchmark" in low:
				continue
			r.warn(False, "QUALITY",
				f"{os.path.basename(path)}:{i} superlative without a benchmark: {line.strip()[:70]}")
