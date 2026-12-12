#!/usr/bin/env python3
"""Compile PFCT prompts with DSPy optimizers and score baseline vs compiled.

Target runtime is OpenCode driving a local LM (default: Unsloth/oMLX serving
Qwen3.6-35B-A3B on 127.0.0.1:8000). DSPy runs offline here only; the compiled
artifacts it emits are plain-text instructions (results/compiled_prompts.json
and .md) that an OpenCode agent consumes. No DSPy at PFCT runtime.

Usage:
  .venv/bin/python run_spike.py --optimizers none        # baseline only
  .venv/bin/python run_spike.py --optimizers miprov2
Env overrides: PFCT_LM_BASE_URL, PFCT_LM_MODEL, PFCT_LM_API_KEY.
"""

import argparse
import json
import os
import statistics
import time
import traceback

import dspy

from pfct_dspy import fixtures, metrics
from pfct_dspy.signatures import (
	BacktrackReviewer,
	ReviewModule,
	SeverityModule,
)

DEFAULT_MODEL = "unsloth--Qwen3.6-35B-A3B-UD-MLX-4bit"
DEFAULT_BASE_URL = "http://127.0.0.1:8000/v1"


def make_lm(model, base_url, api_key, temperature=0.0, max_tokens=4096):
	return dspy.LM(
		f"openai/{model}",
		temperature=temperature,
		max_tokens=max_tokens,
		api_base=base_url,
		api_key=api_key or "local",
	)


def to_examples(cases, input_fields):
	examples = []
	for case in cases:
		ex = dspy.Example(**case)
		examples.append(ex.with_inputs(*input_fields))
	return examples


def evaluate(program, cases, input_fields, metric_float, label):
	scores = []
	records = []
	for i, case in enumerate(cases):
		gold = dspy.Example(**case)
		inputs = {k: case[k] for k in input_fields}
		t0 = time.time()
		try:
			pred = program(**inputs)
			score, fb = metric_float(gold, pred), ""
			# reuse feedback metric text when available via second call is
			# wasteful; float metric already encodes the same rules.
			out = {k: str(getattr(pred, k, "")) for k in ("severity", "reason", "verdict", "weakest_point", "fix_suggestion") if hasattr(pred, k)}
		except Exception as exc:  # keep the run alive; a crash is a score of 0 with a record
			score, out, fb = 0.0, {"error": f"{type(exc).__name__}: {exc}"[:300]}, ""
		scores.append(score)
		records.append({"i": i, "score": score, "seconds": round(time.time() - t0, 1), "pred": out})
		print(f"  [{label}] case {i}: score={score} ({records[-1]['seconds']}s)", flush=True)
	return {
		"mean": round(statistics.fmean(scores), 4) if scores else 0.0,
		"n": len(scores),
		"records": records,
	}


def compiled_instructions(program):
	out = {}
	for name, predictor in program.named_predictors():
		out[name] = predictor.signature.instructions
	return out


def preflight(lm, optimizers):
	"""Probe imports and one bounded LM call; SystemExit on any failure."""
	if "miprov2" in optimizers:
		try:
			import optuna  # noqa: F401
		except Exception as exc:
			raise SystemExit(f"preflight failed: optuna import: {type(exc).__name__}: {exc}")
		print("preflight ok: optuna import", flush=True)
	if "gepa" in optimizers:
		if not metrics.FEEDBACK_AVAILABLE:
			raise SystemExit("preflight failed: gepa ScoreWithFeedback unavailable in this DSPy (metrics.FEEDBACK_AVAILABLE is False)")
		print("preflight ok: gepa feedback", flush=True)
	try:
		result = lm("Respond with ok.")
		text = result[0] if isinstance(result, (list, tuple)) else str(result or "")
	except Exception as exc:
		raise SystemExit(f"preflight failed: lm probe: {type(exc).__name__}: {exc}")
	if not str(text).strip():
		raise SystemExit("preflight failed: lm probe returned empty text")
	print("preflight ok: lm probe", flush=True)


def main():
	ap = argparse.ArgumentParser(description=__doc__)
	ap.add_argument("--model", default=os.environ.get("PFCT_LM_MODEL", DEFAULT_MODEL))
	ap.add_argument("--base-url", default=os.environ.get("PFCT_LM_BASE_URL", DEFAULT_BASE_URL))
	ap.add_argument("--api-key", default=os.environ.get("PFCT_LM_API_KEY", "local"))
	ap.add_argument("--optimizers", default="miprov2", help="comma list: miprov2 (supported), gepa (dropped: reflection adapter parse failures with this endpoint, see README), none")
	ap.add_argument("--max-tokens", type=int, default=4096,
					help="task LM completion budget; reasoning models spend it on traces, 1536 truncates into adapter parse failures (measured 2026-12-10)")
	ap.add_argument("--reflect-max-tokens", type=int, default=8192)
	ap.add_argument("--gepa-calls-severity", type=int, default=40)
	ap.add_argument("--gepa-calls-review", type=int, default=24)
	ap.add_argument("--out", default="results/run.json")
	ap.add_argument("--skip-preflight", action="store_true", help="skip setup probes (fixture-only offline runs)")
	args = ap.parse_args()

	sev_cases = fixtures.severity_cases()
	metrics.validate_fixtures(sev_cases)
	sev_train, sev_val = fixtures.split_severity(sev_cases)
	rev_train, rev_val = fixtures.review_cases()

	lm = make_lm(args.model, args.base_url, args.api_key, temperature=0.0, max_tokens=args.max_tokens)
	reflect_lm = make_lm(args.model, args.base_url, args.api_key, temperature=0.7, max_tokens=args.reflect_max_tokens)
	dspy.configure(lm=lm)

	results = {
		"lm_model": args.model,
		"lm_base_url": args.base_url,
		"dspy_version": dspy.__version__,
		"started_at": time.strftime("%Y-%m-%dT%H-%M-%SZ", time.gmtime()),
		"modules": {},
		"compiled_instructions": {},
	}
	print(f"LM {args.model} @ {args.base_url}", flush=True)

	plan = [
		("severity", SeverityModule, sev_train, sev_val, fixtures.SEVERITY_INPUTS,
		 metrics.severity_metric_float, metrics.severity_feedback, args.gepa_calls_severity),
		("review", ReviewModule, rev_train, rev_val, fixtures.REVIEW_INPUTS,
		 metrics.review_metric_float, metrics.review_feedback, args.gepa_calls_review),
	]
	wanted = [x.strip() for x in args.optimizers.split(",") if x.strip() and x.strip() != "none"]
	if args.skip_preflight:
		print("preflight skipped: flag", flush=True)
	else:
		preflight(lm, wanted)

	for name, cls, train, val, inputs, metric_float, metric_fb, gepa_calls in plan:
		print(f"== {name}: baseline (train {len(train)}, val {len(val)}) ==", flush=True)
		entry = {}
		t0 = time.time()
		baseline = cls()
		entry["baseline"] = {
			"train": evaluate(baseline, train, inputs, metric_float, f"{name}/base/train"),
			"val": evaluate(baseline, val, inputs, metric_float, f"{name}/base/val"),
			"seconds": round(time.time() - t0, 1),
		}
		results["compiled_instructions"][f"{name}__baseline"] = compiled_instructions(baseline)

		train_ex = to_examples(train, inputs)
		for opt_name in wanted:
			print(f"== {name}: compiling with {opt_name} ==", flush=True)
			t0 = time.time()
			try:
				if opt_name == "miprov2":
					optimizer = dspy.MIPROv2(
						metric=metric_float, prompt_model=reflect_lm, task_model=lm,
						auto="light", seed=9, max_errors=3, num_threads=1, verbose=True,
					)
				elif opt_name == "gepa":
					optimizer = dspy.GEPA(
						metric=metric_fb, max_metric_calls=gepa_calls,
						reflection_lm=reflect_lm, candidate_selection_strategy="pareto",
					)
				else:
					print(f"unknown optimizer {opt_name!r}, skipping", flush=True)
					continue
				compiled = optimizer.compile(cls(), trainset=train_ex)
				seconds = round(time.time() - t0, 1)
				entry[opt_name] = {
					"compile_seconds": seconds,
					"train": evaluate(compiled, train, inputs, metric_float, f"{name}/{opt_name}/train"),
					"val": evaluate(compiled, val, inputs, metric_float, f"{name}/{opt_name}/val"),
				}
				save_dir = os.path.join(os.path.dirname(args.out) or ".", "programs")
				os.makedirs(save_dir, exist_ok=True)
				compiled.save(os.path.join(save_dir, f"{name}__{opt_name}.json"))
				results["compiled_instructions"][f"{name}__{opt_name}"] = compiled_instructions(compiled)
			except Exception:
				entry[opt_name] = {"error": traceback.format_exc()[-600:]}
				print(f"!! {name}/{opt_name} failed:\n{entry[opt_name]['error']}", flush=True)
		results["modules"][name] = entry

	# Assert-and-backtrack demo (manual loop; DSPy 3.5 has no dspy.Assert).
	print("== backtrack demo ==", flush=True)
	demo = BacktrackReviewer()
	demo_records = []
	for i, case in enumerate(rev_train + rev_val):
		try:
			pred = demo(lane_excerpt=case["lane_excerpt"], gate_output=case["gate_output"])
			demo_records.append({
				"i": i, "retries": demo.last_retries,
				"verdict": str(getattr(pred, "verdict", ""))[:40],
			})
		except Exception as exc:  # a demo failure must never eat the run's results
			demo_records.append({"i": i, "retries": -1, "error": f"{type(exc).__name__}: {exc}"[:200]})
	results["backtrack_demo"] = demo_records
	results["finished_at"] = time.strftime("%Y-%m-%dT%H-%M-%SZ", time.gmtime())

	os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
	with open(args.out, "w", encoding="utf-8") as fh:
		json.dump(results, fh, indent=2, sort_keys=False)
	md_path = os.path.join(os.path.dirname(args.out) or ".", "compiled_prompts.md")
	with open(md_path, "w", encoding="utf-8") as fh:
		fh.write("# Compiled PFCT prompts (plain text for OpenCode agents)\n\n")
		fh.write(f"Model: `{args.model}` at `{args.base_url}`. DSPy {dspy.__version__}. "
				 "Compile offline, consume as text; no DSPy at runtime.\n")
		for key, instructions in sorted(results["compiled_instructions"].items()):
			fh.write(f"\n## {key}\n\n{instructions}\n")

	print("\n== summary ==", flush=True)
	for name, entry in results["modules"].items():
		for opt, data in entry.items():
			if "train" in data:
				print(f"{name:9s} {opt:9s} train={data['train']['mean']:.3f} val={data['val']['mean']:.3f}")
			else:
				print(f"{name:9s} {opt:9s} ERROR")
	print(f"wrote {args.out} and {md_path}", flush=True)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
