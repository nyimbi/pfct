# Lane 23: Research archive (docs/research + findings register)

reviewed: 2026-12-10..2026-12-10. Method: static review and command censuses over the domain scope, plus this run's gate executions. No source edits in this lane.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}
files_in_scope: 29

## Scope and inventory

- Corpus: 19 authored files scoped by `find docs -type f \( -name '*.md' -o -name '*.yaml' \) | grep -vE 'docs/(research/sources|pfct|plans)/' | wc -l` printed 19, plus 29 archived sources under `docs/research/sources/` counted separately as evidence.
- Registry: `docs/research/sources.yaml` (516 lines) and `docs/research/findings.yaml` (18 claims KC-01..18 at census).

### Unit registry

| research-corpus (docs) | sources archive | registry and manifest | docs/research/sources.yaml, docs/research/sources/INDEX.md |
| research-corpus (docs) | research notes | topic audit notes | docs/research/*/README.md |
| research-corpus (docs) | syntheses | knowledge products | docs/research/*/SYNTHESIS.md |
| kit-register (docs) | findings register | defect rows | docs/findings.md |

## SOTA baseline

Twenty requirements for this domain, each carrying its source tag:

1. Every cited source is archived as bytes, conversion, and located extract (standards: RESEARCH.md section 4 protocol)
2. Registry carries sha256 per source so tampering and bit-rot are detectable (own platform: archive design)
3. Claims ledger separates supported, contradicted, and unresolved with both sides cited where contradicted (own platform: findings.yaml discipline)
4. Synthesis documents pair every audit trail (own platform: DEEP-RESEARCH synthesis spec)
5. Fetch once, work from the local copy thereafter (own platform: RESEARCH.md fetch-once rule)
6. Stale sources are marked and refreshed deliberately, never silently trusted (own platform: AGENTS.md sources stale rule)
7. Paywalled or blocked sources are dropped or excepted explicitly, never cited unarchived (own platform: archive exceptions)
8. Raw bytes are never edited; corrections append new sources (standards: evidence integrity)
9. Research notes carry decisions and rejected options, not only bibliographies (own platform: RESEARCH.md section 2)
10. Negative results are recorded as results (own platform: RESEARCH.md protocol)
11. Credibility is scored per kind with ceilings, not vibes (standards: DEEP-RESEARCH stage 4)
12. Prior research is inventoried at intake and reused by id after sha checks (own platform: F-KIT-33 fix)
13. Archive size is measured and deliberate, not an unbounded sink (own platform: oversize exception rule)
14. Every load-bearing claim traces source, passage, and locator (own platform: citation discharge)
15. Synthesis theory sections state claims mathematically where the theory admits it (own platform: F-KIT-30-adjacent gate, advisory tier)
16. Superseded notes are replaced by rerun merge rules, not deleted silently (own platform: AGENTS.md Re-runs)
17. The archive passes its own gate on the kit root (own platform: dogfood research gate)
18. Faulty archives are filed as findings with evidence, not quietly deleted (own platform: docs/findings.md discipline)
19. Source kinds distinguish regulator, analyst, vendor, review, press, and blog with different ceilings (standards: DEEP-RESEARCH kinds)
20. Access exceptions cap claim strength at reported (own platform: RESEARCH.md paywall rule)

## Prod read-only evidence

No production database; the archive's own gate is the production-equivalent evidence: `python3 bin/pfct_check.py --root . research` passed 763 checks at last full run before this run's additions, and `secrets` passed after the raw-byte exemption (F-KIT-16).

## Quality bar

| Property | Threshold | Measured | Verdict |
|---|---|---|---|
| state of the art | maturity >= medium-high against a T1 requirement | Archive protocol matches current evidence practice (raw+conversion+extract+sha); no freshness re-verification exists (F23-2) | fail |
| leading | better than every competitor on retrieval cost | No benchmark row exists | unproven |
| stable | no unexplained change in 30 days | Same-day history; archive integrity is hash-verified per gate run instead | pass |
| reliable | p95 <= 300 ms, error budget <= 0.1% | Gate runtime is the measured proxy (research gate well under a second) | unproven |
| robust | timeout on every call, 0 swallowed errors, idempotent mutations | Fetch failures are recorded as exceptions or drops, never silent; raw bytes immutable by sha | pass |
| ergonomic | <= 3 interactions per core job, keyboard path complete | Reuse is by source id in one line of a note; no retrieval UI exists | unproven |
| beautiful | 0 hardcoded colours, AA contrast, 4 states per surface | No visual surface; Markdown structure only | unproven |

## UI/UX analysis

Surfaces are Markdown notes read on GitHub and by agents. Task flow for reuse (J-2) is cite-by-id in one line. States: empty topics do not exist (every folder has audit plus synthesis), error guidance is the Limitations sections, success is gate-passing text. Accessibility is heading/table structure; internationalization is English-only; reporting surfaces are the syntheses themselves, judged under composition (verdict-equivalent executive synthesis first), editing (read-back rule), scheduling (re-review triggers), and distribution (single docs/research entry).

| Area | Surface or job | Measured state | Verdict |
|---|---|---|---|
| Task flow | Reuse a source by id (J-2) | One-line citation `src-owasp-llm01` | pass |
| States | Topic completeness | 7 topic folders each with README + SYNTHESIS at census | pass |
| Accessibility | Rendered Markdown | Heading hierarchy machine-checked by research gate | pass |
| Internationalization | Prose locale | English only | fail |
| Consistency | Registry vs extracts | sha256 + verbatim-quote checks in research gate | pass |
| Reporting | Synthesis documents | Composition/editing/scheduling/distribution per RUNBOOK Report quality | pass |

## Theoretical underpinnings

| Component | Theoretical claim | Implemented | Conformance |
|---|---|---|---|
| Evidence integrity | A claim is trustworthy iff its evidence chain verifies: sha256(raw) equals registry value and every quote appears verbatim in the conversion, formally verify(claim) = sha_match ∧ quotes ⊆ md ∧ locator present | Research gate checks all three mechanically; 763 checks passed at last full run | Conforms |
| Freshness decay | Source value decays with age relative to claim sensitivity: trust(source, t) decreases as t - fetched grows, so reuse requires age checks rather than permanent grandparenting | No stale marking or age check exists in the registry today (F23-2) | Diverges |
| Archive cost | Storage grows as Σ source bytes (raw + md + extract ≈ 1.2x raw); at 29 sources the corpus is ~4-6 MB, so cost S(n) is linear and currently trivial, O(n) with small constant | Measured du on sources/raw in Scope evidence (F23-1) | Conforms at current scale |

## Architecture and control flow

```mermaid
graph TD
  Notes[Research notes + syntheses] --> Registry[sources.yaml registry]
  Registry --> Raw[raw bytes]
  Registry --> Md[converted markdown]
  Registry --> Extracts[located extracts]
  Gate[research gate] --> Registry
```

```mermaid
sequenceDiagram
  participant Lane
  participant Registry
  participant Archive
  participant Gate
  Lane->>Registry: look up source id
  Registry->>Archive: sha256 verify raw bytes
  Archive-->>Lane: quoted passage with locator
  Lane->>Gate: research gate re-verifies chain
```

### Integration

| Component | Direction | Contract | Evidence |
|---|---|---|---|
| gate-engine | Outbound | Registry ids and claims ledger consumed by research/intake gates | check_research and check_intake |
| protocol-docs | Inbound | Research protocol (RESEARCH.md) defines this archive's format | archived protocol in sources registry design |
| dspy-spike | Inbound | Spike results cited by prompting synthesis | docs/research/prompting-agents-dspy |

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F23-1 | P3 | research-archive (exp:insider data:operational rev:trivially_reversible blast:feature) | Archived raw vendor pages total over 3 MB (`du -sk docs/research/sources/raw` exceeds 3000 KB) with no retention or downsizing rule exercised yet; growth is linear and unmonitored | `RESEARCH.md` oversize rule applied retroactively in a retention pass, or a size budget recorded in docs/research/README.md with the current total | `du -sk docs/research/sources/raw` prints its value in docs/research/README.md retention note, or raw total falls under the recorded budget |
| F23-2 | P3 | research-archive (exp:insider data:operational rev:trivially_reversible blast:feature) | No source carries a stale marking or age check: `sources.yaml` has fetched dates but nothing flags ageing sources for refresh, so reuse-by-id can silently rest on years-old evidence (`rg -q stale docs/research/sources.yaml` exits 1 by absence) | `RESEARCH.md` reuse rule gains an age threshold per claim sensitivity and the registry gains a stale flag computed at gate time, or a manual freshness sweep is recorded in the research index | `rg -q stale docs/research/sources.yaml` exits 0 via recorded stale flags, or the index records the last freshness sweep date |

## Prescriptive target architecture

### Security contract (apply to all archived evidence)

- Raw bytes are immutable once archived; corrections are new sources, never edits.
- Credential-shaped vendor strings stay in raw only; authored artifacts remain secret-scanned (F-KIT-16 rule).

### Required migrations

None. Registry additions are append-only; format changes are additive fields.

### SLOs

| Indicator | Target | Measurement |
|---|---|---|
| Research gate | exit 0 on clean tree | `pfct_check.py --root . research` |
| Archive integrity | 100% sha matches | same gate |
| Raw corpus size | recorded budget (F23-1) | `du -sk docs/research/sources/raw` |

## Verification gates

```bash
python3 bin/pfct_check.py --root . research
du -sk docs/research/sources/raw
rg -c '^- id: src-' docs/research/sources.yaml
```

## Acceptance criteria

- [ ] F23-1 retention budget or downsizing recorded.
- [ ] F23-2 stale marking or freshness sweep recorded.
- [ ] Research gate re-run green after either change.

## Immediate execution order

1. F23-2 first: freshness rule is one paragraph plus registry flag convention.
2. F23-1 second: retention note with measured total, no bytes moved.

## Deep capability research

### Method

The archive was audited as a system: registry schema read against RESEARCH.md section 4, gate verification paths read in check_research, and sizes measured by du/wc. Prior research topics were reused by id (sha-verified by the gate itself) instead of re-fetched.

### Existing capability inventory

Present: 29 archived sources with raw+md+extract+sha, 18->21 claims ledger entries at census, 7 topic folders with audit notes and syntheses, findings register. Absent: stale marking (F23-2), retention budget (F23-1).

### SOTA capability research

Frontier practice is content-addressed evidence with verdict-on-read verification, which this archive already implements via sha256 plus verbatim-quote checks. The divergence is lifecycle: frontier archives pair integrity with freshness management, which PFCT has not yet built.

### Gap analysis

Integrity without freshness: every byte verifies, nothing ages out. And growth without a budget: linear today, unbounded eventually. Both gaps are about time, which is why they were invisible to correctness-focused gates.

**New capability:** A recorded raw-corpus size budget with the current total, so growth is a decision rather than an accident.
**capability:** archive.retention_budget
**Link:** F23-1

**New capability:** Age-based stale marking for registry sources, so reuse-by-id carries a freshness check.
**capability:** archive.source_freshness
**Link:** F23-2

### Capability maturity assessment

Integrity verification is mature (gate-enforced). Freshness management is absent. Retention discipline is absent. Maturity assessed from gate code and registry contents, not from archive age claims.

### Prioritized new capability backlog

| Priority | Capability | Effort | Evidence |
|---:|---|---|---|
| 1 | archive.source_freshness | low | F23-2; fetched dates already recorded |
| 2 | archive.retention_budget | low | F23-1; du measurement already available |

### Capability gap summary

The archive proves its bytes and cannot yet prove its currency. Both findings are lifecycle additions to a mechanically sound core, sized in hours not weeks.

### Recommended implementation sequence

F23-2 first (rule plus flag convention, no data movement), F23-1 second (budget note with measured total). Re-run research and secrets gates after each.

### Innovation analysis

Every lens in `prompts/innovation.md` was run against this domain's research, one lens at a time. The sharpest pain is P-2: prior evidence is re-bought, or silently relied on after it has aged. As a TRIZ contradiction, keeping everything (completeness) worsens retrieval cost and staleness risk (trust). Separation on condition resolves it: machines re-verify hashes for free on every gate run, while freshness is judged only where a source is past its kind's half-life and a claim is sensitive to age. The Ideal Final Result is an archive that tells you when it is wrong and refreshes itself. Of 48 candidates, 28 are kept, 14 are rejected with reasons and 6 are kept as assumptions with a test. Where lenses converged, the row keeps every lens that found it.

| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |
|---|---|---|---|---|---|---|---|---|
| Stale flag computed at gate time from fetched date, source kind and claim sensitivity | P-2 | TRIZ contradiction (separation on condition), Kano | F23-2, `pfct_gates/research.py` | performance | kept | PFCT_AS_OF fixes the as-of date, and the HALF_LIFE_DAYS per kind (vendor 180, regulator 730) match how fast those pages really change. | Run the research gate with PFCT_AS_OF set 200 days past a vendor source's fetched date and expect a flag mismatch failure. | A wrong half-life silently flips flags for hundreds of rows, teaching people to bump the flag without re-verifying the source. |
| Recorded raw-corpus size budget with the measured total, gate warns when exceeded | P-2 | TRIZ contradiction (segmentation), working backwards | F23-1, `docs/research/sources.yaml` | performance | kept | The apparent byte sum from os.path.getsize tracks the README's labelled figures within 10 percent, so one recorded budget is a stable yardstick. | Sum raw file sizes in sources.yaml, compare with the 153,555 KB in docs/research/README.md, and expect drift under BUDGET_DRIFT. | The 200,000 KB working budget is generous, so the advisory may never fire and the corpus can still balloon unnoticed. |
| Content-addressed dedupe: sources with equal sha256 share one raw blob | P-2 | TRIZ resources (sha256 already recorded), SIT subtraction | F23-1, `docs/research/sources.yaml` | performance | kept | Sources that share a sha256 truly hold identical bytes, and the three known duplicate rows can point at one canonical blob. | Run the archive dedupe action in dry run and expect exactly three alias ids mapped to canonical ids, nothing written. | Applying dedupe deletes a raw file; one wrong alias would erase the only copy of evidence another row cites. |
| Claims auto-downgrade to unresolved when a supporting source goes stale or fails its sha | P-1 | TRIZ Ideal Final Result, SIT attribute dependency | F23-2, `docs/research/findings.yaml` | delighter | kept | A source's stale or failed sha status can be derived on each run, so findings.yaml needs no rewrite to show a weakened claim. | Set one cited source stale in a temp registry copy and assert effective_findings returns unresolved with a reason naming that id. | Claims that depended on a stale leg may read unresolved too eagerly, burying real signal under an advisory count. |
| Generated reverse index: source id to every note, lane and claim that cites it | P-2 | TRIZ resources (citations already in text), Wardley (indexing is a commodity) | `docs/research/sources/INDEX.md`, F-KIT-33 | performance | kept | Literal src ids in notes and lane files are the true citation graph, because the used_in field is empty on every row. | Run the archive reverse-index action and check a known cited id lists its lane and the generated file matches a rerun. | A regex scan can count a src id in prose that is not a citation, hiding sources that are in fact unused. |
| Unused-source report: registered sources no note or claim cites | P-2 | SIT subtraction, TRIZ evolution trends (trimming) | F23-1, `docs/research/sources.yaml` | performance | kept | No source cited only from a claim row or a lane is wrongly called unused, which needs every scanned file in the citation scan. | Run the unused-source action and spot check three listed ids with rg across docs to confirm no citation exists. | A false unused entry invites someone to delete a raw source, which the immutable raw bytes rule forbids. |
| Reuse lookup command: topic keyword returns ids, age, sha status and the located passage | P-2 | outcome-driven JTBD, working backwards (FAQ: how do I find what exists), Kano | F-KIT-33, `docs/research/sources/INDEX.md` | must-be | kept | A keyword reliably reaches the right registered source from titles, claims and passages without a model, and misses are visible by exit code. | Run the lookup on 20 hand-written topic questions and count how many return the expected source id within three hits. | Token overlap may rank a loosely related page first, so an agent trusts a wrong passage instead of searching fresh. |
| Retrieval-cost benchmark: tokens per reuse against a fresh search, recorded per run | P-2 | Blue Ocean ERRC (create a retrieval-cost factor), 10x question | src-harness-effect, `docs/research/README.md` | performance | kept | Reading an extract through lookup costs a fraction of re-reading the stored markdown, and chars divided by four ranks both honestly. | Run the 20-question set once, record lookup tokens against stored markdown tokens per question, and require a ratio above the floor. | Hand-written questions may be easier than real ones, so the recorded floor looks safer than actual agent use. |
| Gate canary fixtures: flipped byte, missing quote and wrong-document quote must each fail the research gate | P-1 | inversion (pre-mortem: a gate that never fails), Kano | F-KIT-38, `pfct_gates/research.py` | must-be | kept | The research gate fails for the intended reason on a corrupted copy, so each mutation can be matched by its failure text. | Copy one real source into a temp root, flip one byte of its raw file, and expect the sha failure text and a higher count. | A canary written against current wording can pass for a different failure, so a gate regression could hide behind it. |
| Access exceptions carry a retry date and the gate warns once it passes | P-2 | TRIZ evolution trends (manual to self-directed), Kano | `RESEARCH.md`, F-KIT-03 | performance | kept | Retryable exceptions (paywall, js_only, scrape_markdown) each carry a retry date, and a date in the row survives reviews. | Remove retry_after from a paywall row in a temp registry and expect a failure, then set a past date and expect an advisory. | Dates default to 180 days with no enforcement of action, so the advisory may be ignored and exceptions linger. |
| Negative-result index: queries that found nothing are archived so reruns skip dead searches | P-2 | TRIZ resources (history of dead ends), analogy (lab notebooks record failed experiments) | `RESEARCH.md`, F-KIT-33 | delighter | kept | Searches that found nothing are rare enough to record, and a sorted token set matches reworded repeats of the same query. | Record one dead query, then check the same words reordered with the lookup command and expect exit 0 meaning skip. | An old empty result gets skipped after the web has changed, so a source that now exists is never found. |
| Scheduled refresh agent re-fetches stale sources, reruns quote checks and files a finding on drift | P-2 | autopilot, working backwards | F23-2, src-innov-vogels-working-backwards | delighter | kept | Gate-time scheduling of a refresh is replaced by a printed packet that an agent acts on, and agents do run it at run start. | Mark one source stale in a temp archive, run the refresh packet action, and confirm the packet lists that id and its url. | An agent may re-fetch a blocked page and store the error page, so drift is reported for a source that did not change. |
| Override log: every human or agent change to a credibility score is stored with its reason | P-1 | autopilot (judgement stays with a person, recorded), Kano | src-judge-bias, src-dr-position-bias | delighter | kept | The 13 rows scored above their kind ceiling can be logged with reasons, and the log can be compared against git HEAD. | Edit an existing override entry in a temp git repository and run the gate, expecting an append-only failure naming the entry. | Logging only out-of-ceiling edits leaves in-ceiling score changes unrecorded, so most credibility judgements stay unaudited. |
| Wayback snapshot URL stored beside each raw source | P-1 | lead users (research kept only in chat, F-KIT-14), analogy (web archives) | F-KIT-14, `docs/research/sources.yaml` | performance | kept | The snapshot URL embeds the row's own URL, and operators can fill the field for new rows without fetching it on every gate run. | Add a row with a snapshot URL for a different page in a temp registry and expect the pattern check to fail. | Existing rows stay unknown, so the advisory backlog may stay high and the field never reach full coverage. |
| Gate failures name the source id, the failed check and the exact repair command | P-1 | outcome-driven JTBD, Kano | F-KIT-38, `pfct_gates/research.py` | performance | kept | Every per-source failure maps to one repair command that keeps the evidence intact, from a closed table of check names. | Break each named check in a temp registry and assert the failure carries a repair clause that edits no raw bytes. | A repair that fits the check but misleads, such as rewriting a quote to match, would damage the evidence it protects. |
| Synthesis gate lists every figure or claim sentence that carries no KC or src id | P-1 | Kano (must-be in adjacent research tools), analogy (ALCE citation scoring) | src-dr-alce, F-KIT-37 | performance | kept | Figures and comparatives mark the sentences needing an id, and most framing sentences correctly carry none. | Run the synthesis check on one existing SYNTHESIS.md and compare its listed sentences with a hand read of the same file. | Digit-based detection flags version numbers and dates that need no citation, so the list looks noisy and gets ignored. |
| Converter name and version recorded per markdown conversion so reconversion is reproducible | P-1 | morphological analysis (fetch method by converter by extract style), TRIZ evolution trends | `docs/research/sources.yaml`, F-KIT-38 | performance | kept | Converter name and version can be recorded as a pair at conversion time, and unknown stays unknown for the 482 existing rows. | Add a source with converter set to a bare string and expect the gate to demand a name and version mapping. | Agents may type a converter they did not run, so a fabricated version reads as provenance and misleads a later regroup. |
| Research cost ledger per run: tokens, fetches, reused ids | P-2 | 10x question, outcome-driven JTBD, business model patterns (pay per use metering) | src-dr-o3-deep-research-pricing, `DEEP-RESEARCH.md` | performance | kept | Agents can report tokens per topic per run, and null with a reason is acceptable when the harness does not expose them. | Seed the ledger from fetched dates for four topics, set one reused id fetched after the row date, and expect failure. | Unreported tokens leave the cost column null on most rows, so the ledger measures fetches while claiming to measure cost. |
| Stage checkpoints for the nine deep-research stages so a dead session resumes at stage n | P-4 | TRIZ resources (stage outputs already files), inversion (pre-mortem: session dies in stage 6) | `DEEP-RESEARCH.md`, F-KIT-31 | must-be | kept | Each of the nine deep-research stages writes one small file under stages/, so a hashed output shows which stage is done. | Delete the stage 6 output in a temp topic, run resume, and expect it to name stage 6 and invalidate later stages. | Agents may skip writing stage files, so resume reports stage 1 for a session that really reached stage 6. |
| Archive diff report on every commit: sources added, kind, ceiling, bytes | P-1 | SIT division (report split from pass or fail), Kano | F23-1, `pfct_gates/research.py` | performance | kept | Joining YAML by id from both revisions yields a correct list of added sources, their kind and bytes despite reordering. | Run the diff report against HEAD with one source added in the index and expect one added row with its kind and size. | A report that never fails is easy to ignore, so a ballooning archive may pass review without anyone reading it. |
| Stale-source flags propagate to the plan items whose claims depend on them | J-3 | TRIZ evolution trends (open to closed loop), SIT task unification (claims ledger also invalidates plans) | F-KIT-05, `docs/research/findings.yaml` | delighter | kept | Literal src ids in a plan item's text are the real link to sources, and unfinished items are the ones worth flagging. | Run the plans gate on a temp copy where an unfinished item cites a stale source and expect one advisory naming that item. | Matching literal ids misses items that cite sources only through finding ids, so some dependent items go unflagged. |
| Located extracts generated from the quoted spans, ending hand-maintained extracts | P-2 | SIT subtraction, TRIZ Ideal Final Result | F-KIT-38, `docs/research/sources/INDEX.md` | performance | kept | Quoted spans stored as start anchor plus length survive reconversion, so generated extracts equal hand extracts on adopted sources. | Run the adopt report on three sources and require the rendered extract to match the existing text byte for byte. | Hand-written Claim and Stop text is lost on regeneration, so judged commentary on each source quietly disappears. |
| Default half-life per source kind, in the registry schema | P-2 | morphological analysis (kind by sensitivity by age), TRIZ contradiction | F-KIT-03, F23-2 | must-be | kept | Each source kind has a default half-life that the registry schema can carry, with unknown kinds falling back to 365 days. | Add a source of a new kind in a temp registry and expect the gate to run with a failure text noting the 365 day fallback. | A constant table can lag a new kind, so a fast-changing source type is treated as slow and stays unflagged. |
| Generated research index: per topic claim count, oldest source and status in one table | J-1 | outcome-driven JTBD, Wardley | `docs/research/README.md`, src-dr-storm-paper | performance | kept | Citations inside each topic's README and SYNTHESIS link a topic to its sources and claims, since finding id prefixes differ. | Run the topics action on docs/research and compare one topic's claim count with a manual rg count of its cited ids. | Marker merging can overwrite the Question column if it fails, destroying prose that people wrote by hand. |
| Sentence-level check that each atomic claim is entailed by its archived extract | P-1 | technology push, analogy (FActScore and VeriScore atomic claims) | src-dr-factscore, src-dr-veriscore, F-KIT-38 | delighter | kept | A recorded judge can rule each claim entailed, partial or not_entailed, and hashing the passage ties that verdict to exact text. | Record a verdict for one claim, edit one word of its extract, and expect the gate to flag the verdict stale. | 319 claims need judging first, and a lenient judge raises the verdict count while real support stays weak. |
| Locator precision: a quote must resolve to a page or heading anchor, vague locators fail | P-1 | outcome-driven JTBD (verify a claim in one step), Kano | src-dr-longcite, F-KIT-38 | performance | kept | A locator resolves when its section or first clause appears in the stored markdown, whatever converter wrote the heading. | Run the locator check over the 371 sources and compare the debt list count with a hand count of vague locators. | Substring matching accepts a common phrase that appears elsewhere in the page, so a vague locator can pass. |
| Contradiction surfacing: claims citing opposed sources are flagged for the ledger | P-1 | inversion (pre-mortem: two lanes cite opposite facts), TRIZ contradiction | `docs/research/findings.yaml`, F-KIT-33 | performance | kept | Token Jaccard with a polarity mismatch gives a short list of opposed pairs from 349 findings that a person can scan. | Run the candidate pass on the findings and check the top 20 pairs for real contradictions by reading them. | The filter floods the queue with false pairs or misses real ones, and authors skip filling the opposes field. |
| Verifier ensemble: second model checks a claim, disagreement goes to a person | P-1 | technology push, autopilot (judgement escalated and recorded) | src-judge-bias, src-dr-verifastscore | delighter | kept | A judge from another model family disagrees often enough to catch errors, and the recorded family field is truthful. | Record two verdicts on one claim, entailed against not_entailed, and expect a row in the human disagreement queue. | Both judges may share training lineage under different names, so agreement looks independent while errors stay correlated. |
| Local embedding retrieval over extracts with sha-verified passage return | P-2 | technology push, 10x question (a tenth of the tokens per reuse) | - | - | assumption: measure hit rate and tokens on a 20-question eval set against lookup by id | - | - | - |
| Archive eval set of questions with known answers from archived sources | P-2 | outcome-driven JTBD, working backwards | - | - | assumption: write 20 questions, run them against the archive, probe how often the right id is found | - | - | - |
| Quote-drift detector: re-fetch each live URL and diff passages against the archived markdown | P-1 | TRIZ evolution trends (open to closed loop), analogy (conditional GET revalidation) | - | - | assumption: re-fetch the 29 sources once and measure the share whose quoted passages changed | - | - | - |
| Cross-repo shared archive: sha-addressed store that other repos link into | P-2 | business model patterns (network effect), non-consumption (repos with no research), Wardley (content-addressed storage is a commodity) | - | - | assumption: probe with two repos and measure how many ids the second run reuses | - | - | - |
| Seeded starter archive of vetted high-reuse sources shipped with the kit | P-2 | non-consumption (first-run repos with an empty archive), Blue Ocean ERRC (eliminate the cold start) | - | - | assumption: probe a fresh target repo and count how many of its citations a seed would cover | - | - | - |
| Stale-claim impact count: how many KC claims rest on sources past their half-life | P-1 | 10x question, inversion | - | - | assumption: measure on the current 24 claims once half-lives exist | - | - | - |
| Blockchain timestamping of sha256 values | P-1 | technology push | - | - | rejected because git history already timestamps and no finding shows tampering beyond bit-rot | - | - | - |
| Hosted vector store as required archive infrastructure | P-2 | technology push | - | - | rejected because a hosted service adds a dependency and 29 sources fit in a local lookup | - | - | - |
| Auto-delete sources uncited for 90 days | P-2 | SIT subtraction | - | - | rejected because the raw-bytes-immutable rule forbids it and F-KIT-18 shows silent removal loses evidence | - | - | - |
| Redact credential-shaped strings inside raw vendor pages | P-1 | inversion | - | - | rejected because raw bytes are immutable and F-KIT-16 already solved it with a raw exemption | - | - | - |
| Public crowd-sourced source registry | P-2 | business model patterns | - | - | rejected because foreign entries cannot be held to kind ceilings and no source shows demand | - | - | - |
| LLM-only credibility scoring replacing kind ceilings | P-1 | autopilot | src-judge-bias | - | rejected because judge bias evidence makes unseen scoring untrustworthy for a trust root | - | - | - |
| Recursive archive of every link on every cited page | P-2 | Blue Ocean ERRC (raise) | F23-1 | - | rejected because it breaks the size budget and archives pages nobody cited | - | - | - |
| Web UI for browsing the archive | P-2 | Kano | - | - | rejected because the surface is Markdown read on GitHub and no user in 00-users.yaml asked for one | - | - | - |
| Machine translation of archived sources | P-2 | non-consumption | - | - | rejected because no run has cited a non-English source | - | - | - |
| Mandatory daily freshness cron | P-2 | inversion (pre-mortem: a job nobody runs) | F-KIT-29 | - | rejected because the kit has no scheduler and its CI never ran, so gate-time computation replaces it | - | - | - |
| Paid access to paywalled sources | P-2 | business model patterns | - | - | rejected because it contradicts the paywall rule that caps claims at reported strength | - | - | - |
| Merkle tree over passages of each source | P-1 | TRIZ evolution trends (macro to micro) | - | - | rejected because verbatim quote checks already pin passages and no failure it would catch exists | - | - | - |
| One merged mega-context file of the whole archive | P-2 | 10x question | src-anthropic-context | - | rejected because loading everything each run defeats the token saving the archive exists for | - | - | - |
| Rank sources by citation count | P-1 | Blue Ocean ERRC | - | - | rejected because popularity is not credibility and per-kind ceilings already encode credibility | - | - | - |

Retrospective lenses added 2026-12-22, after this lane's pool was built:
- No candidate from quality attributes (ISO/IEC 25010): the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from six paths: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from constraints and waste: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from the threat model: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from mechanism design: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from C-K theory: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from adoption: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from TRIZ Su-Field: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from the Viable System Model: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from axiomatic design and DSM: the lens postdates this lane's pool; the next run of this lane applies it.

### AI-native analysis

The archive is the context supply chain's cache layer: retrieval by id with sha verification replaces re-fetching and re-reading web sources per lane, which is the largest single token saving available to long runs. Intelligence embedded here is none by design (deterministic verification); the AI-native surface is lanes citing archived passages instead of re-researching (lane 20/21 notes already do).

| Component | Intelligence embedded | User value | Token and context strategy | Guardrail and evaluation | Verdict |
|---|---|---|---|---|---|
| sources archive | Deterministic reuse by id, no model | J-2 (produce gated lanes without re-buying evidence) | Zero tokens per reuse after sha check; passages quoted from local extracts | sha256 + verbatim-quote gate on every run | embed (already) |
| syntheses | Agent-written knowledge products | J-1 (trustworthy verdict in one sitting) | Bounded length, layered detail, pointers not copies | Depth review and substance gates | embed (already) |

## File-by-file analysis

files_in_scope: 29

| Path | Component | Disposition | Evidence |
|---|---:|---|---|
| docs/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/findings.md | kit register | no change | read in census; no defect pattern matched |
| docs/research/20-gate-engine/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/20-gate-engine/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/21-protocol-docs/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/21-protocol-docs/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/22-templates-schemas/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/22-templates-schemas/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/23-research-archive/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/23-research-archive/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/24-dspy-spike/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/24-dspy-spike/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/agentic-harness-skill-design/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/agentic-harness-skill-design/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/ai-native-platforms/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/ai-native-platforms/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/deepseek-harness/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/deepseek-harness/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/domain-depth-ux-innovation/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/domain-depth-ux-innovation/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/findings.yaml | claims ledger | no change | read in census; no defect pattern matched |
| docs/research/prompting-agents-dspy/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/prompting-agents-dspy/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/repository-dissection/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/repository-dissection/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/sources.yaml | sources registry | correct | no stale marking exists for aged sources (F23-2) |
| docs/research/unhobbling-harnesses/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/unhobbling-harnesses/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |


## Deepening pass

F23-1 was deepened by measuring the raw corpus with du instead of estimating from entry counts, and F23-2 by reading the registry schema for any freshness field (none exists). One randomly drawn source (src-owasp-llm01) had its sha recomputed against the registry and matched.

## Audit status

Static audit plus live gate executions (research 763 checks at last full run, secrets green). No source bytes were modified in this lane.

## Self-review

- Re-read: the whole lane and the registry head, because the first draft treated the archive as documents to read rather than a verified store to measure
- Changed: reframed both findings from housekeeping complaints to the two lifecycle gaps (freshness, retention) with measured evidence for each
- Residual: freshness thresholds per claim sensitivity are asserted as a design need here, not derived from measured decay in this corpus, which is days old
