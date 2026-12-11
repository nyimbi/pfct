# Synthesis: DSPy spike

## Executive synthesis

The spike has proven its measurement apparatus (baselines on held-out fixtures, failures classified by cause) and not yet its thesis (compiled prompts beating prose here). Its remaining work is operational maturity: lock the toolchain, test the measurer, then read the optimizer delta honestly.

## Problem framing

Whether offline prompt compilation against this kit's own gates produces prompts an OpenCode-driven local model follows measurably better than the hand-written prose, at a token cost worth paying. Rejected framing: compilation as a one-time optimization (it is per-model and decays with model turnover).

## Historical context and evolution

Prompt tuning moved from manual iteration to search over prompt space (MIPROv2 Bayesian proposals, GEPA reflective evolution), with adoption decisions gated on held-out metrics. The spike's three attempts recapitulate the era's failure curriculum in miniature: truncation, dependency, and type errors before any genuine optimization signal.


The spike's three attempts recapitulate the compilation era's failure curriculum in order: truncation first (reasoning traces exceeding a cap sized for non-reasoning models), then environment (an optional dependency absent from the venv), then typing (a metric returning tuples where GEPA requires feedback objects). Each attempt's log was retained and classified rather than averaged away, which is why the failure taxonomy in lane 16 separates adapter, setup, and type causes instead of reporting optimizer failure as one event. Baselines were measured before any optimizer ran and on held-out fixtures, so the comparison base survives every setup failure intact.

## Theoretical underpinnings

Adoption is an inequality: ship compiled iff E_heldout(compiled) - E_heldout(prose) > baseline variance, with cost per completed task C_task = Σ tokens × price / completed as the budget constraint. Reasoning-model truncation obeys cap >= thinking + output, violated at 1,536 tokens and restored at 4,096 in probe cases (4/4).


Formal statement: an optimizer searches prompt space P to maximise E[metric] subject to a rollout budget, and adoption requires E_heldout(compiled) - E_heldout(prose) > σ_baseline, with cost per completed compilation C = Σ tokens_rollouts × price / completed_runs. For reasoning models the output budget obeys cap >= thinking_tokens + visible_output, violated at the attempt-1 cap of 1,536 tokens (adapter parse failures across proposal and evaluation boundaries) and restored at 4,096 in probe cases (4 of 4 parsed). Serial reliability bounds the whole pipeline: P_success = Π p_i over stages (baseline, proposal, optimization, evaluation), so attempt 2's missing optional dependency set p_proposal = 0 and zeroed the product regardless of model quality, which is the formal content of lane 16's preflight finding.

## SOTA synthesis

Frontier: reflective evolution with feedback-rich metrics (GEPA). Common: hand-tuned prompts. This spike uses both optimizers correctly around a checker-wired metric; its immaturity is operational (F24-1/F24-2), not methodological.


Frontier practice is compile-per-model with held-out adoption decisions and feedback-rich metrics (GEPA's reflective evolution over MIPROv2's Bayesian proposals, per the archived comparisons, with published deltas explicitly not transferred to this task). This spike implements that loop faithfully at small scale: checker-wired metrics so fixtures cannot drift from gates, held-out fixtures derived from protocol text rather than model opinion, and prose retained as fallback. Its divergence from frontier practice is operational maturity (no lockfile, no tests, no preflight), which is recorded as three P3 findings rather than described as a methodology gap, because the method itself is already the frontier shape.

## Contested and open questions

Whether either optimizer beats prose on severity and review fixtures for the 35B-A3B target, and whether gains survive a model-family switch. Settling evidence is attempt 3's held-out scores, not argument.

## Implications for design

Land measurement tests and the lockfile (F24-2/F24-1) before spending more rollout tokens; then read attempt 3 and adopt compiled prompts per-module only where the inequality holds.

## Gaps and next research

Re-review immediately on attempt 3 completion; the lane verdicts in lane 20 are explicitly pending it.


Unsettled until the in-flight attempt completes: whether either optimizer beats prose on the severity and review fixtures for the 35B-A3B target, by what margin relative to baseline variance, and at what token cost per completed compilation. Also untested: whether compiled gains survive a model-family switch, which the per-model compilation rule predicts they will not, making recompilation a recurring cost the token accounting finding (F21-1) must eventually price. Next research hook: read attempt 3's held-out scores into lanes 20 and 21 pilot verdicts the day they land, and record the delta arithmetic in `docs/findings.md` against KC-05 [[src-gepa-compare](https://particula.tech/blog/dspy-gepa-vs-miprov2-automatic-prompt-optimization), [src-dspy-gepa](https://raw.githubusercontent.com/stanfordnlp/dspy/main/docs/docs/api/optimizers/GEPA/overview.md)].
