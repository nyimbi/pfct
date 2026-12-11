# Synthesis: gate engine

## Executive synthesis

Deterministic kernels with monotonic safety guards are the proven core; execution-from-data boundaries and free-text evidence are the remaining trust gaps, both closable inside the checker without interface change.

## Problem framing

How much verification can be mechanised before the checker itself becomes the risk: a single-file kernel concentrates both assurance and blast radius, so gate-the-gate testing (falsification, bundle tests) is not optional garnish but the load-bearing wall.

## Historical context and evolution

Gate engines evolved from lint scripts to policy kernels: deterministic verdicts, structured results, fail-closed composition. The current frontier adds machine-readable harness interfaces and falsification discipline, both of which this kernel now has; the monolith shape is the remaining era marker.


The monolith is an archaeological record: the F-KIT-01 crash (`check_capability` called but undefined) predates the capability gate's existence as a tested path, and the recheck shell execution predates the F-KIT-27 destructive-pattern refusal. Each layer was added at the point a defect was found, which is why gate functions share helpers (`load_yaml`, `Report`, `P`) but not module boundaries. The Appendix census in lane 10 (24 gate and phase functions, largest `check_intake` at 301 lines by AST walk) measures the accumulated shape rather than any single design decision.

## Theoretical underpinnings

Serial reliability P = Π p_i over stages and monotonic refusal lattices (deny cannot be widened downstream) are the governing formalisms; cost-per-successful-verdict C/p decides escalation between deterministic and model judgement. Both are already the kernel's design centre.


Formal statement applied to this kernel: with k = 19 commands and per-command false-pass probability p_i, composed false-pass probability satisfies P_false <= 1 - Π(1 - p_i) >= 1 - (1 - p_max)^19, so the composed `all` gate plus its strict variants are what the Final audit runs, never a single subcommand. Cost per verified verdict obeys C_verdict = Σ_stage (tokens_stage × price_tier) / verdicts, and lanes 10 through 13 measured the deterministic stages at zero model tokens, which is why routing reserves model judgement for severity and review stages only. The monotonic-refusal lattice is the second invariant: once a stage emits deny, no later stage may widen it to allow, formally deny ⊒ allow in the lattice order, and F20-1 is precisely the place where the current lattice is partial (destructive patterns denied, allowlist shapes undecided).

## SOTA synthesis

Frontier: plugin kernels with staged tool pipelines (archived [src-deepseek-harness-analysis](https://torchtree.com/en/post/deepseek-harness-architecture-analysis)). Common: single-file scripts with text output. PFCT sits between: staged guards and JSON, monolithic file.


Frontier practice pairs the deterministic kernel with plugin registries and machine-readable results; this kernel already ships the machine-readable half (`--json` parity, structured `passed_checks`/`failures`/`advisories`) and refuses the plugin half by recorded decision rather than by drift. The F10-1 split-or-record item exists because the divergence is now the largest single maintainability fact in the repository: two files total 4,600 lines and every other domain's correctness evidence flows through them. Common practice (single-file lint scripts) is what the structure still resembles, and the lane records that honestly instead of describing the kernel as modular.

## Contested and open questions

Whether allowlist-shaped execution can cover legitimate verify_cmd diversity without false refusals, and whether structured exit evidence measurably changes author behaviour. Settling evidence: an allowlist trial over this kit's own fixture commands.

## Implications for design

Close F20-1 (allowlist direction) and F20-2 (structured exit token) inside bin/pfct_check.py; keep the kernel single-file until F10-1's split decision is made with a size census on record.

## Gaps and next research

Re-review on optimizer completion (compiled reviewer prompts change the judgment layer this kernel verifies) and on any new command added to the registry.


Open measurements: gate runtime distribution under concurrent load (a DSPy optimizer run was executing beside this run, so single timings here are indicative), allowlist coverage over every fixture `verify_cmd` in the suite, and recheck behaviour on a ledger inherited from an untrusted source, which must never be tested against a real third-party ledger and can only be settled by the allowlist trial F20-1 proposes. Next research hook: run the allowlist candidate against all fixture commands and publish the refusal set as evidence in the item history.
