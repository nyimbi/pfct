# Lane 12: Silent failures (silent-failure hunting)

reviewed: 2026-12-10..2026-12-10. Method: pattern census over Python sources plus targeted reads of every hit. No source edits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 12 from TECHNIQUES.md: hunt for failure-swallowing patterns in the only executable code this repository has (the checker, its tests, and the DSPy spike), then read every hit in context.

## Scope and inventory (measured)

- Python surface: `bin/pfct_check.py` (2,772 lines), `tests/test_pfct_check.py` (1,828), `dspy_spike/pfct_dspy/*.py` (421 lines across 4 files), `dspy_spike/run_spike.py`.
- No database or job table exists, so the production-query half of the technique degrades to static census; recorded as such, not skipped silently.

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| checker (tool) | gate functions | YAML loading and failure recording | bin/pfct_check.py |
| checker (tool) | gate functions | recheck subprocess handling | bin/pfct_check.py |
| spike (tool) | metrics import fallback | optional-dependency guard | dspy_spike/pfct_dspy/metrics.py |

## Silent-failure patterns (measured)

```bash
rg -n 'except\s*:\s*$' bin tests dspy_spike --glob '*.py' | wc -l
rg -n 'except\s+\w+\s*:\s*pass' bin tests dspy_spike --glob '*.py' | wc -l
rg -n 'except Exception' bin/pfct_check.py dspy_spike/pfct_dspy/*.py dspy_spike/run_spike.py
rg -n 'return None' bin/pfct_check.py | head -20
```

```text
0
0
bin/pfct_check.py: load_yaml except Exception branch appends a recorded failure
dspy_spike/pfct_dspy/metrics.py: try/except ImportError around ScoreWithFeedback import, fallback sets None
dspy_spike/run_spike.py: evaluate() catches Exception per case and records score 0 with the error text
```

Counts: zero bare except clauses, zero except-pass blocks across all Python in scope. Two `except Exception` sites in the checker region proper: `load_yaml` catches broadly but *records* the failure into the report (the opposite of silent), and the spike's optional-import guard falls back to a tuple return when `ScoreWithFeedback` is unavailable, which changes GEPA behaviour without any record in run output, filed as F12-1. The `return None` sites are the load_yaml missing/unparseable paths, every one of which also appends a failure record before returning, verified by reading the function.

## Production silent-failure evidence

No production data exists for this repository (see 02-prod-evidence.md, degraded standard by construction). The production-equivalent evidence available is the run history embedded in `docs/findings.md`, measured by `rg -c 'F-KIT-' docs/findings.md` and the `git log --oneline | wc -l` incident trail:

| Incident | Shape | Detection route |
|---|---|---|
| F-KIT-01 `check_capability` undefined | crashed loudly when invoked, shipped silently because no routine command path exercised it | `python3 bin/pfct_check.py --root . capability` (now gated by regression tests) |
| F-KIT-16 secrets false positive on archived bytes | failed loudly, refined by design (raw-byte exemption) | `python3 bin/pfct_check.py --root . secrets` |

Both are recorded here as the local incident record for this technique: the failure mode of this codebase is untested paths, not swallowed exceptions.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F12-1 | P3 | dspy-spike (exp:insider data:operational rev:trivially_reversible blast:feature) | `dspy_spike/pfct_dspy/metrics.py` falls back silently when `ScoreWithFeedback` cannot be imported (sets it to None and returns plain tuples), which degrades GEPA feedback with no record in run output | `dspy_spike/pfct_dspy/metrics.py` records the fallback in run output or fails loudly when GEPA is requested without the feedback type | `rg -n 'ScoreWithFeedback = None' dspy_spike/pfct_dspy/metrics.py` no longer exits 0 untreated, or the fallback path prints a recorded warning |

## Verification gates

```bash
rg -n 'except\s*:\s*$|except\s+\w+\s*:\s*pass' bin tests dspy_spike --glob '*.py' | wc -l
rg -n 'except Exception' bin/pfct_check.py
python3 -m unittest discover -s tests 2>&1 | tail -3
```

## Acceptance criteria

- [ ] Bare-except and except-pass counts remain zero after any source change.
- [ ] F12-1 resolved by loud fallback or recorded warning.

## Deepening pass

Both `except Exception` sites in scope were read in full. The checker site records into the report (confirmed, not silent). The spike site was deepened: the fallback also affects MIPROv2 float wrapping indirectly through shared helpers, which is why F12-1 asks for a recorded warning at the import site rather than a behaviour change. One randomly drawn claim (zero bare excepts) was recounted with a second pattern (`except:` with trailing spaces) and held at zero.

## Audit status

Static pattern census plus full reads of every hit. No production query exists to run; the static half of the technique is complete and the production half is recorded degraded in 02-prod-evidence.md.

## Self-review

- Re-read: the whole lane and the load_yaml function, because the first draft called its broad except silent and the code shows it appends a failure record before returning in both branches.
- Changed: reclassified load_yaml from silent to recorded failure handling, and narrowed F12-1 to the one genuinely silent fallback in the spike.
- Residual: pattern counts cannot see semantic swallowing (a broad except that logs and continues correctly in one place may still hide a defect class elsewhere); the census is a floor, not a proof.
