"""The disclosures gate: append-only disclosure records."""

from __future__ import annotations

import os
import re

from pfct_gates.core import P, Report, text, load_map


def check_disclosures(r: Report) -> None:
	path = P(r.root, "disclosures.md")
	fpath = P(r.root, "findings.yaml")
	if not (os.path.isfile(path) and os.path.isfile(fpath)):
		return
	body = text(path)
	fd = load_map(r, fpath, "disclosures") or {}
	status = {x.get("id"): x.get("status") for x in fd.get("findings") or []}
	for block in re.split(r"^## ", body, flags=re.M)[1:]:
		m = re.match(r"(F\d+-\d+)", block.strip())
		if not m:
			continue
		fid = m.group(1)
		s = status.get(fid)
		if s is None:
			continue
		stated = re.search(r"(?im)^- \*\*Status:\*\*\s*(\w+)", block)
		if stated and stated.group(1).lower() == "open" and s == "fixed":
			r.ok(False, "disclosures",
				f"{fid} reads open in disclosures.md but fixed in findings.yaml; update the disclosure")
		if stated and stated.group(1).lower() in ("fixed", "mitigated") and s == "open":
			r.ok(False, "disclosures",
				f"{fid} reads {stated.group(1)} in disclosures.md but open in findings.yaml")
