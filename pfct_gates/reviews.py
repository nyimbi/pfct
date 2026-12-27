"""The reviews gate: review records per phase."""

from __future__ import annotations

import glob
import os
from typing import Any

from pfct_gates.core import P, Report, load_map


def check_reviews(r: Report) -> None:
	path = P(r.root, "reviews.yaml")
	if not r.ok(os.path.isfile(path), "reviews",
			"missing docs/pfct/reviews.yaml; no phase was judged, only checked"):
		return
	d = load_map(r, path, "reviews") or {}
	_raw_entries: list[Any] = d.get("reviews") or []
	r.ok(all(isinstance(e, dict) for e in _raw_entries), "reviews",
		"reviews.yaml entries must all be mappings")
	entries: dict[Any, Any] = {e.get("phase"): e for e in _raw_entries if isinstance(e, dict)}
	markers = sorted(int(os.path.basename(p)[:-5]) for p in glob.glob(P(r.root, "_phases", "*.done"))
		if os.path.basename(p)[:-5].isdigit())
	defects = 0
	for n in markers:
		e = entries.get(n)
		if e is None:
			r.ok(False, "reviews", f"phase {n} has a completion marker but no judgement entry")
			continue
		v = e.get("verdict")
		r.ok(v in ("pass", "pass_with_notes", "fail"), "reviews",
			f"phase {n}: verdict {v!r} not pass, pass_with_notes, or fail")
		r.ok(v != "fail", "reviews",
			f"phase {n}: verdict is fail but the marker exists; the phase is not done")
		r.ok(len(e.get("checked") or []) >= 2, "reviews",
			f"phase {n}: fewer than two things checked")
		r.ok(bool(str(e.get("residual") or "").strip()), "reviews",
			f"phase {n}: no residual risk stated")
		found = e.get("found") or []
		fixed = e.get("fixed") or []
		deferred = e.get("deferred") or []
		r.ok(len(fixed) + len(deferred) >= len(found), "reviews",
			f"phase {n}: {len(found)} defect(s) found, {len(fixed)} fixed, {len(deferred)} deferred; "
			"fix it or file it")
		for d in deferred:
			gone = {"item", "reason", "finding"} - set(d)
			r.ok(not gone, "reviews", f"phase {n}: deferred entry missing {sorted(gone)}")
		if v == "pass":
			r.ok(not deferred, "reviews",
				f"phase {n}: verdict pass with deferred work; use pass_with_notes")
		rev = str(e.get("reviewer") or "")
		r.ok(rev == "self" or rev.startswith("self:") or rev.startswith("second-opinion:"),
			"reviews", f"phase {n}: reviewer {rev!r} not self, self:<model>, or second-opinion:<id>")
		if rev.startswith("second-opinion:"):
			r.ok(bool(str(e.get("second_opinion_basis") or "").strip()), "reviews",
				f"phase {n}: second-opinion reviewer without second_opinion_basis; record what the second "
				"pass re-derived from the evidence (a name alone is not a second opinion)")
		defects += len(e.get("found") or [])
	r.warn(defects > 0, "reviews",
		"no defect was found in any phase; a review that finds nothing is unfinished")
