"""Command-line entry: gate registry, argument parsing, and the --json wrapper."""

from __future__ import annotations

import argparse
import contextlib
import glob
import io
import json
import os
import re
import sys

from pfct_gates.bootstrap import cmd_bootstrap
from pfct_gates.preflight import cmd_preflight
from pfct_gates.capability import check_capability
from pfct_gates.core import P, Report, dirty_fingerprint, load_yaml
from pfct_gates.fix import fix_artifacts
from pfct_gates.handoff import write_handoff
from pfct_gates.schemas import SPECS, spec_for_path, validate_shape
from pfct_gates.disclosures import check_disclosures
from pfct_gates.document import check_document
from pfct_gates.execution import check_execution
from pfct_gates.git import check_commits
from pfct_gates.intake import check_intake
from pfct_gates.lanes import check_lanes
from pfct_gates.lengths import check_lengths
from pfct_gates.phases import check_markers, run_phases
from pfct_gates.plans import check_plans
from pfct_gates.probe import check_probe
from pfct_gates.quality import check_quality
from pfct_gates.research import check_research
from pfct_gates.score import check_score
from pfct_gates.reset import cmd_reset
from pfct_gates.reviews import check_reviews
from pfct_gates.secrets import check_secrets
from pfct_gates.verify import check_recheck, check_verify

# Gates in the order `all` runs them. Adding a gate means adding one row here.
GATES = (
	("intake", check_intake),
	("phases", run_phases),
	("lanes", check_lanes),
	("verify", check_verify),
	("markers", check_markers),
	("recheck", check_recheck),
	("quality", check_quality),
	("plans", check_plans),
	("research", check_research),
	("execution", check_execution),
	("commits", check_commits),
	("capability", check_capability),
	("reviews", check_reviews),
	("lengths", check_lengths),
	("secrets", check_secrets),
	("disclosures", check_disclosures),
	("document", check_document),
)
COMMANDS = tuple(name for name, _ in GATES) + ("bootstrap", "fingerprint", "preflight", "probe", "score", "validate", "fix", "handoff", "reset", "all")

VALIDATE_DEFAULTS = (
	"docs/pfct/findings.yaml", "docs/pfct/invariants.yaml", "docs/pfct/target.yaml",
	"docs/pfct/intake.yaml", "docs/pfct/capability-model.yaml", "docs/pfct/reviews.yaml",
	"docs/pfct/document-evaluations.yaml", "docs/research/sources.yaml", "docs/research/findings.yaml",
)


def _run_intake_prelude(root: str, force: bool) -> int:
	"""intake seeds a missing scaffold first; returns a non-zero exit code on failure."""
	if os.path.isfile(P(root, "intake.yaml")) or not os.path.isdir(os.path.join(root, ".git")):
		return 0
	print("not bootstrapped; running bootstrap")
	code = cmd_bootstrap(root, force)
	if code == 0:
		print("")
	return code


def _force_reset(root: str) -> None:
	if not os.path.isdir(P(root)):
		sys.exit(f"--force: no docs/pfct under {root}")
	removed: list[str] = []
	for path in sorted(glob.glob(P(root, "_phases", "*.done"))):
		os.remove(path)
		removed.append(os.path.basename(path))
	with open(P(root, "_resumable"), "w", encoding="utf-8") as fh:
		fh.write("")
	print(f"forced: removed {len(removed)} phase marker(s), wrote _resumable")


def _print_report(report: Report, strict: bool) -> int:
	if report.passed or report.advisories:
		print(f"{report.passed} check(s) passed")
	if report.advisories:
		print(f"\n{len(report.advisories)} advisory:")
		for item in report.advisories:
			print(f"  ~ {item}")
	if report.pending:
		print(f"\n{len(report.pending)} pending (not yet due):")
		for item in report.pending:
			print(f"  . {item}")
	if report.failures:
		print(f"\n{len(report.failures)} failure(s):")
		for item in report.failures:
			print(f"  x {item}")
		return 1
	if strict and report.advisories:
		return 1
	print("ok")
	return 0



def _run_validate(report: Report, root: str, files: list[str] | None, strict: bool) -> int:
	targets = files or [os.path.join(root, rel) for rel in VALIDATE_DEFAULTS
		if os.path.isfile(os.path.join(root, rel))]
	for path in targets:
		spec = spec_for_path(path)
		if spec is None:
			report.ok(False, "validate",
				f"{path}: no shape spec for this filename; known: {', '.join(sorted(SPECS))}")
			continue
		validate_shape(report, spec, load_yaml(report, os.path.abspath(path), "validate"),
			os.path.relpath(os.path.abspath(path), root))
	return _print_report(report, strict)


def _run_fix_handoff(root: str, command: str, fix_flag: bool) -> int | None:
	"""The fix/handoff prelude: returns an exit code to stop with, else None."""
	if command == "handoff":
		path, count = write_handoff(root)
		if path is None:
			print("handoff: no plan to hand over (docs/pfct/plan.md)")
			return 1
		items = "" if count is None else f" ({count} item(s))"
		print(f"handoff: wrote {os.path.relpath(path, root)}{items}")
		return 0
	if command == "fix" or fix_flag:
		# Shape damage is repaired, never a stopping condition: fix what is
		# mechanically fixable (backed up + logged), then carry on. Content
		# failures the repair cannot judge remain for the gates/run to handle.
		fix_artifacts(root)
		if command == "fix":
			return 0
	return None

def _run_standalone(command: str, root: str, args: argparse.Namespace) -> int | None:
	"""Commands that run no gates: their exit code, else None."""
	if command == "reset":
		return cmd_reset(root, args.yes)
	if args.force:
		_force_reset(root)
	if command == "bootstrap":
		return cmd_bootstrap(root, args.force)
	if command == "preflight":
		return cmd_preflight(root)
	if command == "fingerprint":
		if not os.path.isdir(os.path.join(root, ".git")):
			sys.exit("fingerprint: not a git working tree")
		value, paths = dirty_fingerprint(root)
		print(value)
		for p in paths:
			print(p, file=sys.stderr)
		return 0
	return None


def _main(argv: list[str] | None = None) -> int:
	parser = argparse.ArgumentParser(description="Validate a PFCT artifact tree against the kit",
		epilog=("intake and all seed a missing scaffold into --root before checking "
			"(bootstrap): scaffold copy, intake.yaml baseline, git.yaml ledger run."))
	parser.add_argument("command", choices=COMMANDS)
	parser.add_argument("--file", action="append", dest="files", metavar="PATH",
		help="artifact file for the validate command; repeatable (default: the standard artifact set under --root)")
	parser.add_argument("--root", default=os.getcwd(), help="target repository root")
	parser.add_argument("--strict", action="store_true", help="treat advisories as failures")
	parser.add_argument("--json", action="store_true", dest="json_output",
		help="emit machine-readable gate results as JSON (harness interface; see main wrapper)")
	parser.add_argument("--force", action="store_true",
		help="remove _phases/*.done and write _resumable before checking (3.6)")
	parser.add_argument("--yes", action="store_true",
		help="reset: do it; without this, reset only says what it would do")
	parser.add_argument("--fix", action="store_true",
		help="repair malformed artifact shapes in place (backed up, logged) before checking; pfct-check fix does this standalone")
	parser.add_argument("--frontier-only", action="store_true",
		help="phases gate: stop after the first failing phase instead of checking later phases (mid-run checkpoints; never for milestone/final gates)")
	args = parser.parse_args(argv)

	root = os.path.abspath(args.root)
	code = _run_standalone(args.command, root, args)
	if code is not None:
		return code
	prelude = _run_fix_handoff(root, args.command, args.fix)
	if prelude is not None:
		return prelude
	report = Report(root, strict=bool(args.strict))
	if args.command == "validate":
		return _run_validate(report, root, args.files, args.strict)
	if args.command in ("probe", "score"):
		# Not in `all`: both execute the target repository's own commands.
		(check_probe if args.command == "probe" else check_score)(report)
		return _print_report(report, args.strict)
	for name, gate in GATES:
		if args.command not in (name, "all"):
			continue
		if name == "intake":
			code = _run_intake_prelude(root, args.force)
			if code != 0:
				return code
		gate(report)
	return _print_report(report, args.strict)


def main(argv: list[str] | None = None) -> int:
	"""Entry point. `--json` wraps the text CLI: same checks, same exit codes,
	but stdout becomes one JSON object (command, passed_checks, failures,
	advisories, exit_code, log) so an agent harness can consume gate results
	structurally instead of scraping prose. Failure strings keep their
	[ref] prefixes from the text report."""
	argv = list(sys.argv[1:] if argv is None else argv)
	if "--json" not in argv:
		return _main(argv)
	argv.remove("--json")
	buf = io.StringIO()
	with contextlib.redirect_stdout(buf):
		code = _main(argv)
	captured = buf.getvalue()
	failures = [line.strip()[2:] for line in captured.splitlines() if line.startswith("  x ")]
	advisories = [line.strip()[2:] for line in captured.splitlines() if line.startswith("  ~ ")]
	m = re.search(r"(\d+) check\(s\) passed", captured)
	payload = {
		"command": next((a for a in argv if a in COMMANDS), None),
		"passed_checks": int(m.group(1)) if m else 0,
		"failures": failures,
		"advisories": advisories,
		"exit_code": code,
		"log": captured[-4000:],
	}
	print(json.dumps(payload))
	return code
