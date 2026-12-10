# 03 Lane plan

## Coverage debt

| Lane | Domains | Coverage | Reason | Owed |
|---|---|---|---|---|
| intake (Phase 2) | all | standard | no production database exists for this tooling repository | static evidence only |

## Scoring

Bands per `DISSECTION.md` Phase 3. Sensitivity sources: gate-engine 30 (credential-pattern handling in `check_secrets`/`check_intake`), protocol-docs 20, templates-schemas 20, research-archive 30 (raw archives carry vendor credential-shaped strings, F-KIT-16), dspy-spike 20. User impact: gate-engine 20 (J-2 entry is the checker CLI), protocol-docs 20 (J-1/J-2 prompt bundle), others 10 supporting. Mutation: gate-engine 10 (2 mutating files), dspy-spike 10 (1), rest 0. Liveness 10 provisional everywhere (no prod DB; degraded by rule, never 0 without proven deadness).

| Lane | Domain | Score | Coverage | Rule hit |
|---|---|---:|---|---|
| 20 | gate-engine | 70 | deep | risk >= 60 |
| 21 | protocol-docs | 50 | standard | remainder |
| 22 | templates-schemas | 40 | standard | remainder |
| 23 | research-archive | 50 | standard | remainder (sensitivity 30 but mutating 0, so no deep escalation) |
| 24 | dspy-spike | 50 | standard | remainder |

No domain qualifies for inventory-only (none has sensitivity 10 with zero mutation), none is batched (five domains fit five lanes), and `deferred` is empty: every inventory domain is assigned.

## Escalation sample

No inventory-only or batched domains exist to sample by the standard rule, so the highest-mutating standard domain was sampled instead: dspy-spike (mutating 1). `run_spike.py` was read at its entry and LM construction (lines 87-89, 99-101): it reads `PFCT_LM_MODEL`/`PFCT_LM_BASE_URL`/`PFCT_LM_API_KEY` from the environment with a local-endpoint default and the literal fallback key `"local"`; it writes only under `dspy_spike/results/`. Scored sensitivity (operational 20) holds: no personal data path, and the API-key handling is by env name only with no value logging. No escalation triggered; recorded here so the remainder's scores are sampled rather than assumed.
