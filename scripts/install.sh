#!/bin/sh
# PFCT installer: make this checkout self-sufficient on a new machine.
#
#   ./scripts/install.sh [--dry-run] [--force] [--no-pip] [--apply-agents]
#
# What it does (idempotent; safe to re-run):
#   1. Checks prerequisites (python3 >= 3.10, git) and warns on optional tools.
#   2. Symlinks skills/pfct and skills/pfct-deep-research into
#      ~/.config/opencode/skill/ (the paths OpenCode loads).
#   3. Installs the vendored llocal-ci (tools/llocal-ci) so ci.toml gates run
#      without any sibling checkout, and the gates package (pfct-check entry
#      point) via pip, unless --no-pip.
#   4. With --apply-agents, appends the PFCT deep-research block from
#      integrations/opencode/AGENTS.snippet.md to ~/.config/opencode/AGENTS.md
#      between markers (created if absent; never duplicates on re-run).
#
# Refusals: an existing non-symlink file/dir at a symlink target is left
# untouched and reported; --force replaces symlinks pointing elsewhere.
set -eu

DRY_RUN=0; FORCE=0; NO_PIP=0; APPLY_AGENTS=0
for arg in "$@"; do
	case "$arg" in
		--dry-run) DRY_RUN=1 ;;
		--force) FORCE=1 ;;
		--no-pip) NO_PIP=1 ;;
		--apply-agents) APPLY_AGENTS=1 ;;
		-h|--help) sed -n '2,20p' "$0"; exit 0 ;;
		*) echo "install.sh: unknown flag $arg (try --help)" >&2; exit 2 ;;
	esac
done

REPO=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)
say() { printf '%s\n' "$*"; }
run() {
	if [ "$DRY_RUN" = 1 ]; then say "  [dry-run] $*"; else "$@"; fi
}

say "PFCT install from: $REPO"

# --- prerequisites -----------------------------------------------------------
PY=$(command -v python3 || true)
if [ -z "$PY" ]; then echo "install.sh: python3 not found; PFCT gates need Python >= 3.10" >&2; exit 1; fi
"$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' \
	|| { echo "install.sh: python3 is older than 3.10 ($("$PY" --version 2>&1))" >&2; exit 1; }
say "  python3: $("$PY" --version 2>&1)"
command -v git >/dev/null 2>&1 || { echo "install.sh: git not found; PFCT runs need git" >&2; exit 1; }
for tool in uv pandoc trafilatura pdftotext firecrawl-local ruff rg jq; do
	command -v "$tool" >/dev/null 2>&1 || \
		say "  optional, missing: $tool (research conversion/JS fetch/lint degrade or skip without it)"
done

# --- skill symlinks ----------------------------------------------------------
SKILL_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skill"
mkdir -p "$SKILL_DIR" 2>/dev/null || true
for name in pfct pfct-deep-research; do
	target="$REPO/skills/$name"
	link="$SKILL_DIR/$name"
	if [ -L "$link" ]; then
		current=$(readlink "$link")
		if [ "$current" = "$target" ]; then
			say "  skill $name: already linked"
		elif [ "$FORCE" = 1 ]; then
			run ln -sfn "$target" "$link"; say "  skill $name: relinked ($current -> $target)"
		else
			say "  skill $name: symlink points at $current, leaving it (re-run with --force to relink)"
		fi
	elif [ -e "$link" ]; then
		say "  skill $name: $link exists and is not a symlink; leaving it untouched"
	else
		run ln -s "$target" "$link"; say "  skill $name: linked -> $target"
	fi
done

# --- vendored llocal-ci ------------------------------------------------------
if command -v llocal-ci >/dev/null 2>&1 && [ "$FORCE" != 1 ]; then
	say "  llocal-ci: already on PATH ($(command -v llocal-ci))"
elif command -v uv >/dev/null 2>&1; then
	run uv tool install --force "$REPO/tools/llocal-ci"
	say "  llocal-ci: installed from tools/llocal-ci via uv tool"
elif [ "$NO_PIP" != 1 ]; then
	run "$PY" -m pip install --user "$REPO/tools/llocal-ci"
	say "  llocal-ci: installed from tools/llocal-ci via pip --user"
else
	say "  llocal-ci: skipped (--no-pip and no uv); ci.toml gates will not run until it is installed"
fi

# --- gates package (pfct-check entry point) ----------------------------------
# pip --user is refused inside a virtualenv; install into the active env there.
PIP_USER_FLAG="--user"
"$PY" -c 'import sys; sys.exit(0 if sys.prefix != sys.base_prefix else 1)' && PIP_USER_FLAG=""
if [ "$NO_PIP" != 1 ]; then
	if command -v pfct-check >/dev/null 2>&1 && [ "$FORCE" != 1 ]; then
		say "  pfct-check: already on PATH ($(command -v pfct-check))"
	else
		run "$PY" -m pip install $PIP_USER_FLAG -e "$REPO"
		say "  pfct-check: installed (editable) from $REPO"
	fi
else
	say "  pfct-check: skipped (--no-pip); use python3 $REPO/bin/pfct_check.py instead"
fi

# --- global AGENTS block (opt-in) -------------------------------------------
if [ "$APPLY_AGENTS" = 1 ]; then
	AGENTS="$HOME/.config/opencode/AGENTS.md"
	mkdir -p "$(dirname "$AGENTS")"
	snippet="$REPO/integrations/opencode/AGENTS.snippet.md"
	if [ -f "$AGENTS" ] && grep -q "pfct-deep-research:start" "$AGENTS"; then
		say "  agents block: already present in $AGENTS"
	else
		if [ "$DRY_RUN" = 1 ]; then
			say "  [dry-run] append $snippet to $AGENTS"
		else
			[ -f "$AGENTS" ] || touch "$AGENTS"
			cat "$snippet" >> "$AGENTS"
			say "  agents block: appended to $AGENTS"
		fi
	fi
fi

say "done. Verify: pfct-check --root $REPO all   (or: python3 $REPO/bin/pfct_check.py --root $REPO all)"
say "Set PFCT_KIT=$REPO in the environment that loads the deep-research skill."
