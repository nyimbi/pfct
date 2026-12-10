# Complexity debt

Ten gate functions exceed the project limits (cyclomatic complexity 15, 50 statements).
Each carries a `# noqa` with a ratchet reason, so `ruff check` passes today and fails for any
new function over the limit. Removing a `noqa` is the signal that a function has been split.

| Function | Module | Complexity | Statements |
|---|---|---|---|
| `check_intake` | intake | 54 | 197 |
| `check_capability` | capability | 59 | 175 |
| `check_quality` | quality | 35 | 100 |
| `check_plans` | plans | 26 | 104 |
| `check_research` | research | 28 | 104 |
| `phase0` | phases | 28 | 94 |
| `check_execution` | execution | 30 | 93 |
| `check_lane` | lanes | 20 | 92 |
| `cmd_bootstrap` | bootstrap | 18 | 68 |
| `check_verify` | verify | 16 | under limit |

Plan: each gate becomes a list of named section functions, each taking the report and
returning nothing. The gate function then only calls them in order. Split one gate per
change, keep the baseline gate outputs identical, and remove that gate's noqa.
Start with `check_intake`, since it has the most statements and no cross-gate callers.
