# Technology push: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Technology push crosses current capabilities with each job step and keeps the crossings that remove a real pain. The capabilities relevant to a small offline checker are full parsers for the formats it reads, content-addressed revision access, compiled languages and model judges.

## Process

I read SOTA requirements 1 and 15, `verify.py` (which checks markdown with line and regex logic), `core.py` (`strip_fences`, `section_of`), F-KIT-30 in `docs/findings.md`, and the pool's technology rows. I crossed each capability with the steps: read artifacts, judge, report, install. A crossing counted only where I could name the pain it removes in this engine.

## Analysis

**Markdown parsing capability.** `section_of` finds a heading by substring and cuts at the next heading of equal or higher level; `check_verify` counts pipe characters to find ragged tables. A heading inside a fenced block can satisfy or truncate a section. A parsed tree answers heading, table and fence questions exactly. F-KIT-30 records three lexical rules that already overreached.

**Revision access capability.** Git can serve any file at any commit. Pointing readers at that lets a verdict be taken on a commit without checkout, which protects against judging a dirty tree and calling it the commit.

**Model judging capability.** A model can comment on whether a lane's reasoning is any good, which no regex can. As a replacement for gates it breaks requirement 1; as an advisory beside them it might not, if its agreement with people can be measured.

**Compiled language capability.** A Rust or Go rewrite would start faster. My one timing of the `research` gate was about a second of wall time, and the dependency surface of stdlib plus PyYAML is what lets any target run it, so there is no pain to remove.

## Options considered

Options included a third-party markdown library (correct, new dependency), a small stdlib block parser covering headings, fences and pipe tables (no dependency, partial), and keeping regexes with more fixtures. The stdlib parser fits requirement 15 best. Portability was the deciding criterion between them.

## Considerations

The pool's must-be-true assumes a real markdown parser, but the project lists only PyYAML, so the row must either add a dependency or write one. Swapping parsers can flip verdicts on lanes already accepted, which needs a before and after diff of failure sets.

## Outcomes

| Candidate | Verdict |
|---|---|
| Gates read a Tree object so any git revision is verifiable without checkout | kept |
| Replace overreaching regex checks with parsed markdown structure (headings, tables, fences) | kept |
| Model-reviewed advisory sidecar that comments on lane quality beside deterministic verdicts | assumption: probe agreement against held-out human verdicts and check judge bias per src-judge-bias before any use |
| Rewrite the engine in Rust or Go | rejected because gates run in 0.17s and stdlib plus PyYAML is the portability feature (SOTA requirement 15) |
| LLM judge replacing structural gates | rejected because verdicts must be deterministic (requirement 1) and judges carry bias (src-judge-bias) |

Revision reading and parsed markdown were kept because each removes a known way to be wrong. The sidecar is an assumption pending an agreement probe. The rewrite and the replacing judge were rejected for costing portability and determinism respectively.

## Discussion

Push lenses generate attractive ideas fast; three of five rows did not survive as kept. That is the filter working.

**Not in the pool:** use Python's `ast` to inspect the engine's own gates for unsorted iteration, a capability already in the standard library that serves the determinism candidate.

## Diagram

```mermaid
flowchart LR
  c1["capability: markdown block parser"] --> j1["read artifacts correctly"]
  c2["capability: git revision access"] --> j2["judge a commit, not a dirty tree"]
  c3["capability: model judge"] --> j3["advise on reasoning quality"]
  c4["capability: compiled rewrite"] -.-> j4["no pain removed"]
```
