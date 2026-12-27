"""The secrets gate: credential-shaped strings in authored artifacts."""

from __future__ import annotations

import glob
import os
import re

from pfct_gates.core import P, Report


SECRET_PATTERNS = (
	(re.compile(r"postgres(ql)?://[^\s:/@]+:[^\s@<]{6,}@"), "connection URL carrying a password"),
	(re.compile(r"(?i)\bPGPASSWORD=(?!<|redacted|change-me|\$\{)[^\s]{6,}"), "PGPASSWORD literal"),
	(re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key)\s*[:=]\s*['\"]?[A-Za-z0-9+/=_-]{20,}"),
		"credential-shaped assignment"),
)


SECRET_ALLOW = ("<", "change-me", "REDACTED", "redacted", "xxx", "${")


def check_secrets(r: Report) -> None:
	roots = [P(r.root), os.path.join(r.root, "docs", "research"),
		os.path.join(r.root, "docs", "plans")]
	for base in roots:
		for path in glob.glob(os.path.join(base, "**", "*"), recursive=True):
			if not os.path.isfile(path) or path.endswith(".example"):
				continue
			if os.path.basename(path).startswith("db.env"):
				continue
			# Archived raw bytes are fetched evidence, byte-identical by sha256
			# design. A credential-shaped string inside vendor page script is
			# their publication, not a secret this run wrote or can rotate, and
			# altering the bytes would break the evidence chain. Everything the
			# run authored (extracts, conversions, registries, lanes) is scanned.
			if f"{os.sep}sources{os.sep}raw{os.sep}" in path:
				continue
			try:
				body = open(path, encoding="utf-8", errors="replace").read()
			except OSError:
				continue
			for pat, label in SECRET_PATTERNS:
				for m in pat.finditer(body):
					line = body[:m.start()].count("\n") + 1
					if any(a in m.group(0) for a in SECRET_ALLOW):
						continue
					r.ok(False, "secrets",
						f"{os.path.relpath(path, r.root)}:{line} {label}; rotate it and redact the file")
