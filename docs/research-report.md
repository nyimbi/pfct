# The research report: spec and plan

## Goal

Deep research ends in a detailed report that its owner can read to understand the domain well enough to discuss it and decide what to do, without opening a source.

## Measured substrate

Read on 2026-12-22.

- A topic produced `README.md` (audit trail) and `SYNTHESIS.md` (a dense digest, described as consumed by an orchestrator with bounded context). Neither teaches the domain.
- `DEEP-RESEARCH.md` said `intake` enforces at least three source classes. `pfct_gates/intake.py` collects the classes and never counts them.
- The protocol text had a duplicated sentence, table row and paragraph, two source kinds with two conflicting scores, a layer list that skipped 7, and stage and report wording that assumed every topic is a market.
- The stop rule for searching lived only in the skill, not in the protocol.
- The 2026-12-12 review of the protocol research found abstract pages archived in place of the papers read (`docs/research/deep-research-sota/REVIEW.md`, D13). No rule forbade it.

## Behaviour

1. A third document, `REPORT.md`, is written at post-doctoral level for review by a near expert, with core ideas stated mathematically where possible and every term of art explained once. The brief is `prompts/report.md`.
2. Where it lives: `docs/research/<topic>/REPORT.md` for a standalone topic. A PFCT run has many topics and one domain, so it writes one `docs/research/REPORT.md`.
3. A reader who has only the report judges it and records `REPORT-REVIEW.md` beside it: what they can now explain, what they still cannot, and a verdict, bound to the report by its sha256. An edit after the review voids it.
4. Gates check facts only: the report and review exist, the sections are there and are not stubs, every web link is an archived source, the review's verdict is `understandable` and its hash matches. Whether the report teaches is the reader's judgement.
5. `score` requires the run report. `research` requires a topic report where there is no PFCT run (`docs/pfct/target.yaml` absent).
6. Topics written before this rule are listed by name in `docs/research/report-exempt.yaml`. The gate prints the list on every run.
7. `intake` counts source classes and fails below three.
8. The protocol text is corrected, and gains an orientation pass, a stop rule and a rule to archive the document actually read.

## Acceptance

- Removing any required section, breaking a citation, or editing the report after review each fails a named test.
- `python3 -m pytest -q tests`, ruff, `pfct_check.py --root . all` and docs-qa all pass.
- The kit's own `deep-research-sota` topic carries a report that a fresh reader passed.

## Non-goals

No reports for the other existing topics. No new web research: the corrections rest on the archived protocol research and on the code. No change to the source credibility numbers.

## Review rounds

Round 1 changed:

- Rewriting `SYNTHESIS.md` as the report was dropped. Later lanes and two gates consume it as a digest, and one document cannot be both short and teaching.
- One report per topic in a PFCT run was dropped for one per run, since the owner reads about a domain, not about five internal questions.
- A date cut-off for old topics was replaced by an explicit exempt list, because a missing date would have exempted silently.

Round 2 changed:

- Added the hash binding, so a passing review cannot outlive the text it read.
- Citations became ordinary links in plain words, each of which must be an archived source. Source ids were dropped because they mean nothing to a reader.
- Added a total length floor of 10,000 non-space characters. It is an editorial choice to catch a summary passed off as a report, not evidence about quality.
- The protocol's source-class promise is enforced instead of deleted: the count is a fact.

## Plan

| Tranche | Files | Tests |
|---|---|---|
| 1. Report gate | `pfct_gates/report.py`, `research.py`, `score.py`, `docs/research/report-exempt.yaml` | `tests/test_report.py`, fixture in `tests/test_score.py` |
| 2. Source classes | `pfct_gates/intake.py` | `tests/test_report.py` |
| 3. Protocol text | `DEEP-RESEARCH.md`, `RESEARCH.md`, `INTAKE.md`, `prompts/report.md`, `prompts/research.md`, `skills/pfct-deep-research/SKILL.md`, `README.md` | vocabulary test, docs-qa |
| 4. Example report | `docs/research/deep-research-sota/REPORT.md`, `REPORT-REVIEW.md` | `research` gate, cold reader |

API: `check_report(r, rel_dir, sources)` validates one folder's report and review; `required_topic_reports(r)` lists the folders that must have one. Plan review 1 moved the topic check ahead of the early return `check_research` takes when `sources.yaml` is absent. Plan review 2 found that `tests/test_score.py` would fail without a report in its fixture.

Rollback: revert the commits. No stored data changes.

## Revision 2026-12-22: audience

The owner replaced the newcomer audience with a near expert reviewing post-doc level work. Changes: the writing rules and the reader's role in `prompts/report.md`, the audience line in `DEEP-RESEARCH.md`, and a rewrite of the example report from the full text of its papers, since abstract pages carry no equations. The gates do not change: level and mathematics are the reader's judgement, and a gate that counted equations would reward decoration.
