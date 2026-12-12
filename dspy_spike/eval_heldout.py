#!/usr/bin/env python3
"""Held-out evaluation of previously compiled spike programs on fresh cases.

Generated severity cases (oracle-labelled from AGENTS.md floors) and mutated
review cases were created AFTER attempt 3 compiled its programs, so neither
program saw them in training or validation. This script is the P0 adoption
test: baseline (hand prose) vs the saved MIPROv2 programs, exact accuracy and
the spike's adjacency metric, on generated cases only.

Usage: .venv/bin/python eval_heldout.py [--workers 4] [--out results/heldout-eval.json]
"""

import argparse
import concurrent.futures
import json
import os
import statistics
import threading
import time

import dspy

from pfct_dspy import fixtures, metrics
from pfct_dspy.signatures import ReviewModule, SeverityModule

_local = threading.local()


def make_lm():
    return dspy.LM(
        f"openai/{os.environ.get('PFCT_LM_MODEL', 'unsloth--Qwen3.6-35B-A3B-UD-MLX-4bit')}",
        temperature=0.0,
        max_tokens=4096,
        api_base=os.environ.get("PFCT_LM_BASE_URL", "http://127.0.0.1:8000/v1"),
        api_key=os.environ.get("PFCT_LM_API_KEY", "local"),
    )


def load_program(cls, path):
    prog = cls()
    try:
        prog.load(path)
        return prog, "saved-program"
    except Exception:
        return prog, "load-failed-baseline-fallback"


def programs_for(kind):
    if not hasattr(_local, kind):
        if kind == "severity":
            base = SeverityModule()
            comp, how = load_program(SeverityModule, "results/programs/severity__miprov2.json")
        else:
            base = ReviewModule()
            comp, how = load_program(ReviewModule, "results/programs/review__miprov2.json")
        setattr(_local, kind, (base, comp, how))
    return getattr(_local, kind)


def run_one(job):
    kind, case = job
    base, comp, how = programs_for(kind)
    out = {"kind": kind, "how": how}
    try:
        if kind == "severity":
            gold = dspy.Example(**case)
            inputs = {k: case[k] for k in fixtures.SEVERITY_INPUTS}
            for label, prog in (("baseline", base), ("compiled", comp)):
                pred = prog(**inputs)
                out[label] = {
                    "score": metrics.severity_metric_float(gold, pred),
                    "exact": str(getattr(pred, "severity", "")).strip() == case["severity"],
                    "pred": str(getattr(pred, "severity", ""))[:20],
                }
            out["gold"] = case["severity"]
        else:
            gold = dspy.Example(**case)
            inputs = {k: case[k] for k in fixtures.REVIEW_INPUTS}
            for label, prog in (("baseline", base), ("compiled", comp)):
                pred = prog(**inputs)
                out[label] = {
                    "score": metrics.review_metric_float(gold, pred),
                    "exact": str(getattr(pred, "verdict", "")).strip().lower() == case["verdict"],
                    "pred": str(getattr(pred, "verdict", ""))[:30],
                }
            out["gold"] = case["verdict"]
    except Exception as exc:  # keep the sweep alive; record the failure
        out["error"] = f"{type(exc).__name__}: {exc}"[:300]
    return out


def summarise(rows, kind):
    mine = [r for r in rows if r["kind"] == kind and "error" not in r]
    summary = {"n": len(mine), "errors": len([r for r in rows if r["kind"] == kind and "error" in r])}
    for label in ("baseline", "compiled"):
        summary[label] = {
            "mean_score": round(statistics.fmean(r[label]["score"] for r in mine), 4) if mine else None,
            "exact_accuracy": round(statistics.fmean(1.0 if r[label]["exact"] else 0.0 for r in mine), 4) if mine else None,
        }
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default="results/heldout-eval.json")
    args = ap.parse_args()

    lm = make_lm()
    dspy.configure(lm=lm)

    sev_train, sev_val = fixtures.split_severity(fixtures.severity_cases())
    sev_fresh = [c for c in sev_val if c.get("origin") == "generated"]
    _rev_train, rev_val = fixtures.review_cases()
    rev_fresh = rev_val[2:]  # hand val cases came first; generated follow

    jobs = [("severity", c) for c in sev_fresh] + [("review", c) for c in rev_fresh]
    print(f"held-out eval: {len(sev_fresh)} severity + {len(rev_fresh)} review generated cases", flush=True)
    started = time.time()
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for i, row in enumerate(ex.map(run_one, jobs)):
            rows.append(row)
            print(f"[{i + 1}/{len(jobs)}] {row['kind']} gold={row.get('gold')} "
                  f"base={row.get('baseline', {}).get('pred')} comp={row.get('compiled', {}).get('pred')} "
                  f"{row.get('error', '')}", flush=True)

    result = {
        "lm_model": os.environ.get("PFCT_LM_MODEL", "unsloth--Qwen3.6-35B-A3B-UD-MLX-4bit"),
        "seconds": round(time.time() - started, 1),
        "severity": summarise(rows, "severity"),
        "review": summarise(rows, "review"),
        "records": rows,
    }
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2)
    print(json.dumps({k: result[k] for k in ("severity", "review")}, indent=2), flush=True)
    print(f"wrote {args.out}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
