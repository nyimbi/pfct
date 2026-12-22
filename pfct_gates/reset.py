"""reset: archive a finished or abandoned run so the next one starts at step 1 (docs/reset.md).

Nothing is deleted. The run moves to docs/pfct-runs/<timestamp>/ in one commit,
which is also what tells `score` to start its review comparison again.
"""

from __future__ import annotations

import datetime
import os
import shutil
import sys

from pfct_gates.core import P, git_run

ARCHIVE = "docs/pfct-runs"


def cmd_reset(root: str, yes: bool) -> int:
	kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
	if os.path.isdir(root) and os.path.samefile(root, kit):
		sys.exit("reset: this is the kit, whose docs/pfct holds templates it uses; point --root at a target repository")
	top = git_run(root, "rev-parse", "--show-toplevel").stdout.strip()
	if not top or not os.path.samefile(top, root):
		sys.exit(f"reset: --root must be the top of a git repository: {root}")
	if not os.path.isdir(P(root)):
		sys.exit(f"reset: nothing to reset, no docs/pfct under {root}")
	stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H-%M-%S.%fZ")
	rel = f"{ARCHIVE}/{stamp}"
	print(f"docs/pfct moves to {rel}; product code and docs/research stay")
	if not yes:
		print("nothing changed; run again with --yes to do it")
		return 1
	tracked = bool(git_run(root, "ls-files", "--", "docs/pfct").stdout.strip())
	dest = os.path.join(root, rel)
	os.makedirs(os.path.dirname(dest), exist_ok=True)
	shutil.move(P(root), dest)
	paths = [rel, *(["docs/pfct"] if tracked else [])]
	added = git_run(root, "add", "-A", "--", *paths)
	if added.returncode == 0 and git_run(root, "diff", "--cached", "--quiet", "--", *paths).returncode == 0:
		print("reset: the run held nothing git tracks, so there is no commit")
		return 0
	done = added if added.returncode else git_run(root, "commit", "-q", "-m", f"pfct: reset, run archived to {rel}", "--", *paths)
	if done.returncode != 0:
		shutil.move(dest, P(root))
		if not os.listdir(os.path.dirname(dest)):
			os.rmdir(os.path.dirname(dest))
		git_run(root, "reset", "-q", "--", *paths)
		sys.exit(f"reset: commit failed, files put back: {(done.stderr or done.stdout).strip()}")
	print("reset: done; start the next run with prompt.md")
	return 0
