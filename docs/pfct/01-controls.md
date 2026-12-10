# 01 Controls: file-level matrix (triage, not proof)

file-level caveat: these counts measure idiom presence in files, not handlers on a mutation path. There are no HTTP handlers in this repository; the control surface is the checker CLI itself, so csrf/rls/broad/ddl are measured zeroes with the standard web idioms, and the mutating column counts files containing write operations (`rg -l 'write_text|open\([^)]*["']w|subprocess\.run'`).

| Domain | Mutating | CSRF idiom | Tenant/RLS idiom | Broad-access client | Request-time DDL |
|---|---:|---:|---:|---:|---:|
| gate-engine | 2 | 0 | 0 | 0 | 0 |
| protocol-docs | 0 | 0 | 0 | 0 | 0 |
| templates-schemas | 0 | 0 | 0 | 0 | 0 |
| research-archive | 0 | 0 | 0 | 0 | 0 |
| dspy-spike | 1 | 0 | 0 | 0 | 0 |

Commands (per domain path): `rg -l 'validateCsrfProtection' <path>`, `rg -l 'withRlsClient|setRlsContext' <path>`, `rg -l 'data\.read|data\.write' <path>`, `rg -l 'CREATE TABLE|CREATE SCHEMA|ensureSchema' <path>`, each printed 0 for executable files in every domain (schema *examples* mention these strings as example content in 3 files; examples are not executable control surface and are excluded by the `*.py` scope of the count above).

## Inverse signals

- **Environment reads in library code:** 1 file. `rg -n 'os\.environ' bin/pfct_check.py tests/test_pfct_check.py dspy_spike/run_spike.py` shows the checker itself reads no environment secrets (it reads `PFCT_LM_*` nowhere); `dspy_spike/run_spike.py:87-89` reads `PFCT_LM_MODEL`/`PFCT_LM_BASE_URL`/`PFCT_LM_API_KEY` from the environment with defaults — the spike's intended configuration surface, the only env-reading code in the tree.
- **Units with no adjacent test:** the checker has 24 gate/phase functions (`rg -c '^def (check_|phase)' bin/pfct_check.py` printed 24) against 136 test methods in `tests/test_pfct_check.py`; the gates without a dedicated test class are the bootstrap/fingerprint path (covered only by CLI smoke in `CliSmokeTest`) and `check_lengths` floors beyond the smoke run. Recorded here as triage for lane 14, not as a finding by subtraction.

## Systemic reading

gate-engine is the only domain where a control failure is self-referential: it holds both mutating files that matter (the checker writes intake/ledger state) and the verification machinery for every other domain, so a silent defect there blinds the whole run. The precedent is in this repository's own register: F-KIT-01, where `check_capability` was called but never defined and every consumer command crashed, shipped because no gate ran it. The systemic control for this platform is therefore not CSRF or RLS (measured zeroes, no web surface) but test coverage of the checker by its own suite plus the falsification discipline in `ci.toml`: every gate that can be wrong must have been watched failing.
