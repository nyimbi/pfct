#!/usr/bin/env python3
"""Mine candidate eval cases from a PFCT run's artifacts for human labelling.

Stage 1 of the P0 case pipeline: scan a target repo's findings.yaml for
severity-bearing findings and its review.yaml for reviewer-added checks, and
emit a labelling queue (JSON) where every candidate is marked
``gold_confirmed: false``. A case enters fixtures.py only after a human
confirms its label — mined model output is never its own training gold.

Usage: .venv/bin/python mine_cases.py <target-repo> [--out candidates.json]
"""

import argparse
import json
import os

import yaml


def load_yaml(path):
    if not os.path.isfile(path):
        return {}
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def severity_candidates(findings):
    out = []
    for f in findings.get("findings") or []:
        axes = f.get("axes") or {}
        needed = ("exploitability", "data_class", "reversibility", "blast_radius")
        if not all(axes.get(k) for k in needed) or not f.get("severity"):
            continue
        out.append({
            "kind": "severity",
            "source_finding": f.get("id"),
            "finding_title": f.get("title", ""),
            "exploitability": axes["exploitability"],
            "data_class": axes["data_class"],
            "reversibility": axes["reversibility"],
            "blast_radius": axes["blast_radius"],
            "evidence_strength": f.get("evidence_strength", ""),
            "recorded_severity": f["severity"],
            "gold_confirmed": False,
            "note": "confirm the recorded severity is the correct label before adding to fixtures",
        })
    return out


def review_candidates(review):
    out = []
    for rnd in review.get("reviews") or []:
        for check in rnd.get("added_checks") or []:
            out.append({
                "kind": "review",
                "source_round": rnd.get("phase"),
                "check_id": check,
                "statement": rnd.get("why", "")[:300],
                "gold_confirmed": False,
                "note": "label the expected verdict + defect keywords from the statement before adding to fixtures",
            })
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target", help="repository containing docs/pfct/")
    ap.add_argument("--out", default="results/mined-candidates.json")
    args = ap.parse_args()

    base = os.path.join(args.target, "docs", "pfct")
    candidates = (
        severity_candidates(load_yaml(os.path.join(base, "findings.yaml")))
        + review_candidates(load_yaml(os.path.join(base, "reviews.yaml")))
    )
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump({"target": args.target, "candidates": candidates}, fh, indent=2)
    print(f"mined {len(candidates)} candidates from {args.target} -> {args.out} (all gold_confirmed=false)")


if __name__ == "__main__":
    main()
