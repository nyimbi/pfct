# Vendored snapshot: llocal-ci

`src/llocal_ci/`, `pyproject.toml`, `README.md`, and `LICENSE` here are a vendored snapshot of the
llocal-ci project (version 0.1.0, GPL-3.0-or-later), taken 2026-12-13 so that PFCT's
`ci.toml` gates run from this repository alone — no sibling checkout on the machine.

Install from this copy (see `scripts/install.sh`):

```bash
uv tool install --force ./tools/llocal-ci     # preferred when uv is present
python3 -m pip install --user ./tools/llocal-ci
```

Refresh procedure: copy `src/`, `pyproject.toml`, `README.md`, and `LICENSE` from the upstream
llocal-ci checkout over this directory, drop any `__pycache__`, re-run
`llocal-ci` in the repo root, and record the new snapshot date here. Upstream
development (including its docs site and test suite) stays in the llocal-ci
project itself; this snapshot carries only what PFCT's gates execute.
