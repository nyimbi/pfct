#!/usr/bin/env python3
"""PFCT artifact validator entry point. The gates live in the pfct_gates package.

Usage:
	python3 bin/pfct_check.py --root DIR <command> [--strict] [--json] [--force]

The names below are re-exported so existing callers (tests, the DSPy spike, the
skill docs) keep working. New code should import from pfct_gates directly.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pfct_gates.bootstrap import (
	cmd_bootstrap, copy_missing, ensure_git_identity,
)
from pfct_gates.capability import (
	AGENTIC_CLUSTERS, CAP_CLASSES, CAP_ENUMERATIONS, CAP_IMPORTANCE, CAP_KEY, CAP_PLAN_REQUIRED, HYGIENE_CLUSTERS,
	MANAGEMENT_CLUSTERS, _cap_frontier, check_capability,
)
from pfct_gates.cli import (
	_main, main,
)
from pfct_gates.core import (
	DB_OBJECT, EFFORTS, EM_DASH, FINDINGS_HEADER, FINDING_AXES, FIX_PATH,
	P, Report, SOURCE_CEILINGS, STATUSES, TECHNIQUE_SECTIONS,
	WEAK, declared_files, dirty_fingerprint, expect_ok, git_run, has_cycle,
	is_int, load_yaml, section_of, strip_fences, substance, text,
)
from pfct_gates.disclosures import (
	check_disclosures,
)
from pfct_gates.document import (
	check_document,
)
from pfct_gates.execution import (
	EXEC_STATUS, EXIT_TOKEN, _exit_token_ok, check_execution,
)
from pfct_gates.git import (
	GIT_ITEM, GIT_POINTS, GIT_REQUIRED, check_commits,
)
from pfct_gates.intake import (
	check_intake,
	matrix_section,
)
from pfct_gates.lanes import (
	AXES, check_lane, check_lanes,
)
from pfct_gates.lengths import (
	ARTIFACTS, check_lengths,
)
from pfct_gates.phases import (
	CC_LANES, check_markers, lane_files, phase0, phase1, phase2,
	phase3, phase4, phase5, phase6, phase7, run_phases,
)
from pfct_gates.plans import (
	ITEM_SECTIONS, OPEN_QUESTIONS, check_plans,
)
from pfct_gates.quality import (
	BAR_ROWS, POSITIONS, QC_VERDICTS, SUPERLATIVES, check_quality,
)
from pfct_gates.research import (
	RESEARCH_SECTIONS, SYNTHESIS_HEADINGS, check_research,
)
from pfct_gates.reviews import (
	check_reviews,
)
from pfct_gates.secrets import (
	SECRET_ALLOW, SECRET_PATTERNS, check_secrets,
)
from pfct_gates.fix import fix_artifacts
from pfct_gates.handoff import HANDOFF_REL, handoff_text, write_handoff
from pfct_gates.schemas import (
	SPECS as ARTIFACT_SPECS, spec_for_path, validate_shape,
)
from pfct_gates.verify import (
	DESTRUCTIVE_CMD, FIND_SAFE_FLAGS, RG_DENY_LONG, RG_DENY_SHORT, SORT_DENY_LONG, SORT_DENY_SHORT,
	VERIFY_READ_ONLY_PROGRAMS, VERIFY_REFUSED_TOKENS, _argv_is_read_only, _changed_paths, _parse_verify_cmd, _run_verify_cmd,
	_short_cluster_has, _tree_stamp, check_recheck, check_verify,
)


__all__ = [
	"AGENTIC_CLUSTERS",
	"AXES",
	"BAR_ROWS",
	"CAP_CLASSES",
	"CAP_ENUMERATIONS",
	"CAP_IMPORTANCE",
	"CAP_KEY",
	"CAP_PLAN_REQUIRED",
	"CC_LANES",
	"DB_OBJECT",
	"DESTRUCTIVE_CMD",
	"EFFORTS",
	"EM_DASH",
	"EXEC_STATUS",
	"EXIT_TOKEN",
	"FINDINGS_HEADER",
	"FINDING_AXES",
	"FIND_SAFE_FLAGS",
	"FIX_PATH",
	"GIT_ITEM",
	"GIT_POINTS",
	"GIT_REQUIRED",
	"HYGIENE_CLUSTERS",
	"ITEM_SECTIONS",
	"MANAGEMENT_CLUSTERS",
	"ARTIFACTS",
	"OPEN_QUESTIONS",
	"P",
	"POSITIONS",
	"QC_VERDICTS",
	"RESEARCH_SECTIONS",
	"RG_DENY_LONG",
	"RG_DENY_SHORT",
	"Report",
	"SECRET_ALLOW",
	"SECRET_PATTERNS",
	"SORT_DENY_LONG",
	"SORT_DENY_SHORT",
	"SOURCE_CEILINGS",
	"STATUSES",
	"SUPERLATIVES",
	"SYNTHESIS_HEADINGS",
	"TECHNIQUE_SECTIONS",
	"VERIFY_READ_ONLY_PROGRAMS",
	"VERIFY_REFUSED_TOKENS",
	"WEAK",
	"_argv_is_read_only",
	"_cap_frontier",
	"_changed_paths",
	"_exit_token_ok",
	"_main",
	"_parse_verify_cmd",
	"_run_verify_cmd",
	"_short_cluster_has",
	"_tree_stamp",
	"check_capability",
	"check_commits",
	"check_disclosures",
	"check_document",
	"check_execution",
	"check_intake",
	"matrix_section",
	"check_lane",
	"check_lanes",
	"check_lengths",
	"check_markers",
	"check_plans",
	"check_quality",
	"check_recheck",
	"check_research",
	"check_reviews",
	"check_secrets",
	"check_verify",
	"ARTIFACT_SPECS",
	"spec_for_path",
	"validate_shape",
	"fix_artifacts",
	"HANDOFF_REL",
	"handoff_text",
	"write_handoff",
	"cmd_bootstrap",
	"copy_missing",
	"declared_files",
	"dirty_fingerprint",
	"ensure_git_identity",
	"expect_ok",
	"git_run",
	"has_cycle",
	"is_int",
	"lane_files",
	"load_yaml",
	"main",
	"phase0",
	"phase1",
	"phase2",
	"phase3",
	"phase4",
	"phase5",
	"phase6",
	"phase7",
	"run_phases",
	"section_of",
	"strip_fences",
	"substance",
	"text",
]


if __name__ == "__main__":
	sys.exit(main())
