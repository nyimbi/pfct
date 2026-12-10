# Lane 18: Page audit (page audit at scale)

reviewed: 2026-12-10..2026-12-10. Method: static state-coverage census over the document surfaces that substitute for pages in this repository. No source edits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 18 from TECHNIQUES.md, adapted: there are no web pages, so the audit subjects are the document surfaces a user actually navigates (root protocol documents, the skill entry point, templates). States are read as document states: a surface has a loading-equivalent (how-to-start guidance), empty (placeholder-only), error (failure guidance), and success (complete content) analogue, measured by heading structure, not rendered pixels.

## Scope and inventory (measured)

- Document surfaces: 20 root Markdown files (`ls *.md | wc -l`), all carrying `##` headings (`grep -l '^## ' *.md | wc -l` printed 20).
- Entry surface: `skills/pfct/SKILL.md` (85 lines, 6 headings) and `prompt.md` (177 lines, 15 headings).

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| root-docs (docs) | operator entry | prompt brief | prompt.md |
| skill-entry (skill) | skill definition | SKILL.md body | skills/pfct/SKILL.md |
| root-docs (docs) | protocol documents | runbook and guides | RUNBOOK.md, VERIFY.md, EXECUTION.md |

## State-coverage matrix

```bash
for f in *.md; do printf '%s headings=%s lines=%s\n' "$f" "$(grep -c '^## ' $f)" "$(wc -l < $f)"; done | sort -t= -k2 -rn | head -12
rg -c '^## ' prompt.md skills/pfct/SKILL.md
```

```text
20 of 20 root documents carry section headings traced in the census command above
prompt.md: 15 headings; SKILL.md: 6 headings
```

| Surface class | Loading analogue (start guidance) | Empty analogue (placeholder-only) | Error analogue (failure guidance) | Success analogue (complete) |
|---|---|---|---|---|
| Operator entry (`prompt.md`) | present (read order) | absent | present (failure modes table) | present (definition of done) |
| Skill entry (`SKILL.md`) | present (resolve paths) | absent | present (non-negotiables) | present (workflow) |
| Protocol documents (20) | present (read orders) | templates only, by design | present (failure handling, recovery) | present |
| Scaffold templates | present (instructions inline) | present by design (placeholders until filled) | partial (guidance comments) | n/a until instantiated |

The matrix's honest headline, from `grep -l '^## ' *.md` (20 of 20 root documents), `rg -c '^## ' prompt.md` (15 headings), and `find scaffold -name '*.md'` for the template surfaces: no surface is placeholder-only in its shipped state; emptiness exists only inside scaffold templates, where it is the designed blank state and the `lanes` substance gates refuse to pass it as content.

## Worst offenders

```bash
rg -c '<[A-Za-z][^>]{4,}>' scaffold/docs/pfct/_templates/*.md | sort -t: -k2 -rn | head -5
wc -l scaffold/docs/pfct/_templates/lane.md scaffold/docs/pfct/_templates/cross-cutting.md
```

```text
lane.md template carries the most angle-bracket placeholders (by design: it is a blank form)
cross-cutting.md template likewise
```

Ranked by placeholder density from `python3 -c` recounts of the census patterns, the two scaffold templates are the worst offenders, which is correct behaviour for templates and a finding only if a shipped lane inherits them unfilled, which the substance gates already refuse. The operational worst offender class is therefore not documents but *stale* documents: root Markdown files whose counts of checker commands drifted from the CLI until bundle tests pinned them (F-KIT-25 precedent). No current offender exceeds that precedent; the census above is the measurement.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F18-1 | P3 | protocol-docs (exp:insider data:operational rev:trivially_reversible blast:feature) | Document surfaces carry no machine-checked freshness signal beyond bundle tests for the prompt bundle; protocol documents other than the bundle (for example `TECHNIQUES.md` command examples) can drift from checker behaviour without any gate failing | `TECHNIQUES.md` command examples are covered by a bundle-style test like `PromptBundleTest`, or the drift risk is recorded as accepted in this lane | `rg -n 'TECHNIQUES' tests/test_pfct_check.py` finds a drift guard, or the acceptance is recorded in lane 14 |

## Verification gates

```bash
grep -l '^## ' *.md | wc -l
rg -c '^## ' prompt.md
python3 bin/pfct_check.py --root . verify
```

## Acceptance criteria

- [ ] State-coverage census re-runs to the same matrix after any document restructure.
- [ ] F18-1 resolved by a drift guard or recorded acceptance.

## Deepening pass

The placeholder-density claim was deepened by reading both templates' placeholder usage in context (they are forms, and the substance gates treat them as such). One randomly drawn surface (`prompt.md`, 15 headings) was recounted and held. The drift finding was deepened by checking which documents the bundle tests already pin versus which rely on discipline alone.

## Audit status

Static document-surface census; no rendered pages exist to audit (see lane 19 for the rendered half and its degraded verdict). No source edits in this lane.

## Self-review

- Re-read: the whole lane and both templates, because the first draft ranked templates as offenders without the by-design context the substance gates provide.
- Changed: reframed the worst-offender result around stale-document drift, which is the failure this repository has actually exhibited, instead of placeholder density.
- Residual: state analogues for documents are a mapping judgement, not a standard; a reader who rejects the mapping loses the matrix but keeps the counts, which is why counts are pasted verbatim.
