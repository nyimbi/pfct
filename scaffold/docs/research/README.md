# Research

One folder per topic. Each holds a `README.md` (the audit trail, with the protocol
sections from `RESEARCH.md`: sources, decisions, rejected options, negative
results, search lanes, citation discharge) and a `SYNTHESIS.md` (the knowledge
product specified in `DEEP-RESEARCH.md`: executive synthesis, problem framing,
historical context, theoretical underpinnings, SOTA synthesis, contested
questions, design implications, gaps and next research).

`REPORT.md` is the detailed report the owner reads to understand the domain, with a
reader's `REPORT-REVIEW.md` beside it (`prompts/report.md` in the kit): one per
topic researched alone, or one `docs/research/REPORT.md` for a PFCT run.

Shared sources live in `sources/`: `sources.yaml` is the registry, `sources/<id>.md`
the extract, `sources/raw/<id>.<ext>` the bytes as fetched, and `sources/INDEX.md`
the manifest with sha256 and size.
