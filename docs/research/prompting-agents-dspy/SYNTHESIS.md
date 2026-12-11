# Synthesis: prompting, agents, judging, and compilation

## Executive synthesis

Four conclusions carry the design weight. (1) Context is a finite attention budget: curate the smallest high-signal token set, externalize detail to files, retrieve just-in-time. (2) Multi-agent decomposition pays only under context pollution, parallelizable subtasks, or specialization, and costs 3-10x tokens otherwise. (3) LLM judges are biased measurably (self-preference, position, verbosity), so self-review is the weakest verification form and blind re-derivation is required for load-bearing claims. (4) Prompts should be compiled artifacts: declare typed signatures, score with a metric, and let an optimizer (MIPROv2, GEPA) tune instructions and examples per model family, exporting plain text for whatever harness consumes it. Confidence is high on (1) and (4)'s mechanism, medium on (2)'s multiplier, and medium on (3)'s effect sizes outside dialogue evaluation.

## Problem framing

The decision this research informs: how PFCT prompts, delegates, and verifies across harnesses and models without encoding one vendor's habits into a supposedly portable protocol. Rejected framings: "prompt engineering as copywriting" (the unit of work is now the whole context state per inference, not the prompt text) and "multi-agent maximalism" (splitting every task by default). Hidden assumptions surfaced: that bigger context windows remove the need for curation (refuted by context-rot evidence), and that a prompt tuned on one model transfers to another (refuted by optimizer practice: compiled prompts are per-model artifacts). Stakeholders are the executing agent (consumer), the reviewer (judge), and the operator (who pays token costs).

## Historical context and evolution

Prompting began as single-turn instruction craft. The agentic turn (2024-2025) moved the problem to long-horizon loops where accumulated tool output pollutes context, giving rise to context engineering as the successor discipline: curation, retrieval, compaction, and filesystem externalization. In parallel, evaluation moved from human rating to LLM-as-judge at scale, and the bias literature followed (2024: self-preference formalized). Prompt optimization matured from manual iteration to DSPy-style compilation, culminating in GEPA (ICLR 2026) applying reflective evolution to instructions with natural-language feedback. The forcing function throughout is cost: tokens are the meter, and every paradigm shift above is partly a token-economics story.

## Theoretical underpinnings

Three models do the work. Attention as a budgeted resource: transformer attention is quadratic in sequence length positionally and attentionally, models have less training exposure to long-range dependencies, and recall precision degrades smoothly with context size (context rot), hence curation beats capacity. Coordination economics: each additional agent adds duplicated context, handoff summarization, and failure modes, so delegation must buy isolation or parallelism worth more than its overhead. Measurement validity: an LLM judge is a measurement instrument with known biases (self-preference strongest where judge and generator share a model), so verification design follows instrument-calibration logic: blind the judge to provenance, vary position, and prefer a different instrument for load-bearing calls. Prompt compilation rests on the same logic as program compilation: separate intent (signature) from realization (optimized prompt), verify against a metric on held-out data.

Formally: attention computation performs O(n²·d) pairwise interactions for sequence length n and width d, which is why recall precision degrades smoothly as context grows rather than at a hard window limit. Task cost obeys C = Σ_turns (tokens_in + tokens_out) × price(model), and delegation pays only when saved_context > summary_tokens + duplicated_instructions. Judge bias is an estimable quantity, Δ = E[score | own output] − E[score | other output] > 0 under an identical rubric, which is why blind re-derivation (Δ forced to zero by construction) beats exhortation.

## SOTA synthesis

Current best practice converges across vendors despite different vocabularies. Anthropic: minimal high-signal context, structured notes on disk, just-in-time retrieval, few-shot examples chosen from failure modes, subagents returning condensed results. DSPy: signatures plus metric, optimized per model, with assertions upgraded to best-of-N refinement in current versions. OWASP adds the security boundary: no architectural instruction/data separation exists, so least-privilege tool design and procedural distrust of retrieved content are the defense. The open frontier is token economics as a first-class design variable (see `ai-native-platforms` synthesis): harness design, not model choice, increasingly determines cost per task.

## Contested and open questions

Whether context rot is a transient artifact of current architectures or a durable law; how large judge biases are in code-review (vs dialogue) settings specifically; whether GEPA's reported margins over MIPROv2 (KC-05 [[src-gepa-compare](https://particula.tech/blog/dspy-gepa-vs-miprov2-automatic-prompt-optimization), [src-dspy-gepa](https://raw.githubusercontent.com/stanfordnlp/dspy/main/docs/docs/api/optimizers/GEPA/overview.md)], unresolved) survive on PFCT-shaped tasks, which the local spike measures directly; and whether compiled prompts transfer across model generations well enough to amortize optimization cost. Evidence that would settle the local instance: the spike's held-out scores per optimizer on the 35B-A3B target.

## Implications for design

PFCT adopts: worker packets with condensed handoffs and single-writer registries (context protection), effort tiers with blind second passes for P0/leading/ranking claims (judge calibration), an Untrusted content protocol (injection posture), and offline prompt compilation exporting plain text per model family (DSPy spike, no runtime dependency). Anti-patterns named and banned by the protocol: context stuffing, self-graded P0s, vendor-prose prompts transcribed as protocol, and instructions embedded in evidence treated as orders.

## Gaps and next research

OpenAI's reasoning-model prompting guidance remains unread at primary depth. Trajectory-level agent evaluation (scoring the path, not only the outcome) is not yet reflected in PFCT gates. Revisit when the DSPy spike completes (optimizer deltas on held-out PFCT fixtures) and when judge-bias effect sizes in code review are published; both are recorded as re-review triggers in `../findings.md`.
