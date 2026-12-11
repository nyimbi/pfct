---
name: pfct-deep-research
description: Run deep research under the PFCT protocol (DEEP-RESEARCH.md nine stages + RESEARCH.md archiving): framed sub-questions, credibility-scored and archived sources, claims ledger, audit-trail README and standalone SYNTHESIS per topic. Use whenever asked to do deep research, research a topic, question, market, technology or option set, investigate something thoroughly, or conduct a literature review — in any repository, not only PFCT runs. This protocol governs over generic research workflows (folder layouts, report shapes) when both would apply.
---

# PFCT deep research

The kit documents are the specification. This skill routes any research-as-a-project request through them, in any repository.

## Resolve paths first

- **KIT**: resolve this skill's real location (follow symlinks: `readlink -f` on macOS, or `realpath`), then KIT is two levels above `skills/pfct-deep-research/`. Fallback: `~/src/pjs/tooling/pfct`. Confirm with `test -f "$KIT/DEEP-RESEARCH.md"`. If the kit is nowhere on the machine, say so and fall back to the protocol as summarised below, naming the absence in the report.
- **TARGET**: `git -C "$PWD" rev-parse --show-toplevel`. Research output goes to `$TARGET/docs/research/<topic-slug>/`. If there is no git repo, use `./docs/research/<topic-slug>/` under the working directory (create it). Never `/tmp`, never a `research_notes/` + `reports/` layout — the PFCT folder shape below replaces any generic research-skill layout.

## Read before searching

Read `$KIT/DEEP-RESEARCH.md` and `$KIT/RESEARCH.md` in full before issuing any query. Stage 3 (plan before searching) applies to this research itself: the topic README's Market definition, Sub-questions DAG, and Method (source classes, inclusion/exclusion) are written first, in the topic folder, before any search runs.

A request for one quick fact is not deep research: answer it directly without the protocol. The protocol triggers on research-as-a-project phrasing ("deep research", "research X", "investigate", "literature review", "compare options thoroughly").

## Coordinator discipline (when subagents are available)

You coordinate; researchers research. Decompose into sub-questions, spawn one researcher per sub-question in parallel with a question-only packet (the topic README path, DEEP-RESEARCH.md, RESEARCH.md, its question, its output note path), and keep your own context for framing, synthesis, and judgement. There is no tool-call or turn budget: a researcher stops when its objective is met or new searches stop returning new material, and additional rounds run while named gaps remain that further research can close. Depth is bounded by the evidence, not by a count. Researcher notes flag speculation as speculation (predictions and "could/may" claims are labelled), prefer primary sources over aggregators, record conflicts instead of silently picking a side, and treat "no reliable sources found on X" as a finding, not a failure.

Ask the user a clarifying question only when ambiguity (an acronym, entity, or geography/jurisdiction the answer depends on) would change how the research is conducted — one round, then proceed on the stated assumption recorded in the framing. Otherwise never ask; choose, record, continue.

## Returning topics

If `docs/research/<slug>/` already exists, this is a returning topic: extend it in place (revise README and SYNTHESIS, append claims, record the revision and its date in the Depth review) rather than forking a parallel folder, and never silently overwrite the earlier synthesis — the revision trail is the audit. Where new findings conflict with the earlier synthesis, the new evidence wins in the text and the change is named. Choose a new slug only when the question has materially changed.

## The protocol, operationalised

1. **Frame and decompose.** Pick a slug for the topic (kebab-case, specific). Create `docs/research/<slug>/README.md` with Market definition (question, hidden assumptions, 2–3 framings, the chosen one and why) and a Sub-questions DAG of **at least eight sub-questions** (one researcher per sub-question where the harness allows subagents; run them in parallel with disjoint output files). Eight is a floor, not a target: if fewer than eight genuine unknowns surface, split by facet, entity, source class, method, perspective, or time period until eight independently answerable, load-bearing questions exist — padding with duplicates or trivially-bound questions is a depth-review defect. More than eight is expected whenever the question warrants it.
2. **Prior corpus first.** If `$TARGET/docs/research/sources.yaml` exists, reuse archived sources by id after sha256 verification (the research gate re-verifies); do not refetch what the archive holds. Record reuse decisions in the README.
3. **Execute with credibility scoring.** Score every source by kind per DEEP-RESEARCH.md §4 (regulator 0.90 down to repo 0.30, corroboration ceiling +0.10). At least one source independent of any vendor per sub-question. Vendor claims are reported, never ranking evidence alone.
4. **Archive every used source** per RESEARCH.md §4 — no exceptions for load-bearing claims:
   - raw bytes at `docs/research/sources/raw/<id>.<ext>`, sha256 recorded in `sources.yaml`;
   - converted markdown (chrome stripped, no summarising) at `docs/research/sources/md/<id>.md`;
   - extract at `docs/research/sources/<id>.md`: at least two verbatim passages (≥300 quoted chars total), each with a locator, plus a one-sentence Claim and a Stop (what the source does not cover). Quotes must appear in the stored markdown, whitespace-collapsed;
   - manifest row in `docs/research/sources/INDEX.md`;
   - registry entry in `docs/research/sources.yaml` (id, title, publisher, url, fetched, tier, kind, publisher_sells, credibility, archive/raw/markdown paths, sha256, bytes, claims). Use `used_in: []` outside PFCT runs.
   - Unfetchable sources (paywall, bot wall, JS shell): record the attempt as a negative result in the question note; use `archive_exception` only where RESEARCH.md allows, which caps the claim at `reported`. Never cite from memory or from search snippets alone.
5. **Claims ledger.** Every load-bearing claim lands in `$TARGET/docs/research/findings.yaml` with a stable id (`F-<TOPIC>-Q<question>-<nn>`), statement, source ids, strength (measured/reported/inferred), and status (supported/contradicted/unresolved). Contradicted claims cite both sides. A claim in prose but not in the ledger is not traceable.
6. **Report twice.** The topic `README.md` is the audit trail: Market definition, Sub-questions, Method, Sources (with PRISMA counts), Decisions table, Rejected options, Negative results, Search lanes (verbatim queries, engines, dates), Citation discharge (requirement → conditions → discharge → derivation → stop, for the load-bearing rules), Depth review. Beside it, `SYNTHESIS.md` is the knowledge product with exactly the eight mandated sections (Executive synthesis, Problem framing, Historical context and evolution, Theoretical underpinnings, SOTA synthesis, Contested and open questions, Implications for design, Gaps and next research). Theory is explicated mathematically where it admits formalisation — invariants, bounds, cost identities, one worked numeric instance — or the reason it does not formalise is stated. Every implication names its claim id. Inline URLs: next to load-bearing claims in the synthesis, link the claim's sources inline as `[source-id](url)` using the registry URL — in addition to, never instead of, the archived extract record (the archive stays authoritative; never inline a URL that is not in sources.yaml).
7. **Interrogate (stage 9).** Score the six depth axes 0–3 with a sentence each; name the weakest claim, what evidence would change it, what was not checked, and what was fixed during review. A score of 1 or less is a work order: repair it in the same run or record it as a named gap with a re-review trigger. Where the harness allows a fresh-context reviewer, commission one (separate session/subagent) to spot-check claims against extracts, and write `REVIEW.md` in the topic folder; where none is available, label the review same-author honestly.
8. **Verify mechanically.** If `$KIT/bin/pfct_check.py` exists, run its `research` and `lengths` gates against the target root and fix failures before reporting. If the gates cannot run (no kit), self-check the gate's list: every source has raw ≥1024 bytes, md ≥1000 bytes with <5 navigation markers, ≥2 extract quotes totalling ≥300 chars each located and present in the md, sha256 matching raw, INDEX listing every file, synthesis present with all eight sections substantial.

## Deliverable

Report to the user: the synthesis path, the verdict in a few sentences (what is established, what is contested, what the answer changes), counts (sources archived, claims by status), and the named gaps with their re-review triggers. Never claim the research is done on the strength of search snippets: done means archived, registered, synthesised, and gate-checked (or self-checked where no gate exists). If the harness can send files, send the SYNTHESIS.md; otherwise report its absolute path. Keep the user summary to a few sentences: where the synthesis is, what is established, what is contested, and what remains open.
