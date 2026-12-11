# Lane 19: Visual review (rendered review and tokens)

reviewed: 2026-12-10..2026-12-10. Method: token census over shipped text artefacts plus an explicit rendered-review degradation record. No source edits.

coverage: inventory-only
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 19 from TECHNIQUES.md. Its rendered half requires a browser-workload UI; this repository has none (its surfaces are documents read by agents and humans), so the rendered review is recorded inventory-only with evidence, and the token census half runs in full. A census is not labelled as a rendered review anywhere in this lane.

## Scope and inventory (measured)

- Renderable surfaces: 0 web routes. Command `find . -name '*.tsx' -o -name '*.jsx' -not -path '*/.venv/*' | wc -l` printed 0.
- Text artefacts censused: scaffold and skills Markdown/YAML (the shipped, user-facing text).

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| scaffold (scaffold) | lane templates | token-bearing examples | scaffold/docs/pfct/_templates |
| skill-entry (skill) | skill definition | SKILL.md body | skills/pfct/SKILL.md |
| schemas (examples) | exemplar lane | rendered-diagram references | schemas/lane-exemplar.example.md |

## Rendered review (route × viewport)

No routes exist to render at any viewport:

| Viewport | Routes rendered | Verdict |
|---|---|---|
| 1440x900 | 0 | not applicable: no web surface (`find . -name '*.tsx'` printed 0) |
| 390x844 | 0 | not applicable: no web surface |
| 320px | 0 | not applicable: no web surface |

The surfaces a reader actually meets are Markdown files rendered by GitHub and by agent harnesses, neither of which this lane controls or can screenshot-replay in this environment. Recorded verdict: inventory-only degradation per `LANES.md` (browser-verifiable surface absent), with the census below as the substitute evidence and the gap named rather than dressed as coverage. If any web UI is ever added to this repository, this lane re-runs in full at the two standard viewports plus 320px before its verdict can rise above inventory-only.

## Design token census

```bash
rg -no '#[0-9a-fA-F]{6}' scaffold skills --glob '*.md' --glob '*.yaml' | wc -l
rg -no 'text-\[|bg-\[|p-\[|mt-\[' scaffold skills | wc -l
rg -n -- '--[a-z-]+:' scaffold skills | wc -l
```

```text
0
0
1
```

| Token class | Count | Reading |
|---|---:|---|
| Hardcoded hex colours | 0 | No colour values ship in templates or skill text |
| Arbitrary utility values (spacing/text brackets) | 0 | No utility-class surfaces exist to audit |
| Custom property definitions | 1 | A single documented example value in guidance text, not a design system |

The census conclusion is narrow by construction, from `rg -no '#[0-9a-fA-F]{6}' scaffold skills` (0 hits), `find . -name '*.tsx' -not -path '*/.venv/*'` (0 files), and `python3 -c` recounts of the same patterns: the shipped text artefacts carry no visual-token debt because they carry no visual styling at all. The one category that could still be judged is typography of the Markdown itself (heading discipline, table widths), which the `verify` gate checks mechanically for audit-status counts and table column consistency on every run.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F19-1 | P3 | protocol-docs (exp:insider data:operational rev:trivially_reversible blast:feature) | No rendered verification exists for the kit's only human-facing rendered surfaces (GitHub Markdown rendering of root documents and the exemplar's diagram references), so rendering breakage (table overflow, mermaid non-rendering) would be found by readers, not gates | `VERIFY.md` or lane 19 re-run trigger: if a web UI is added, full rendered review; until then the degradation is recorded here and in 02-prod-evidence | `test -d docs/pfct/diagrams` diagrams render (gate-checked SVGs) and this lane's inventory-only verdict is re-argued at the next run |

## Verification gates

```bash
find . -name '*.tsx' -not -path '*/.venv/*' | wc -l
rg -no '#[0-9a-fA-F]{6}' scaffold skills --glob '*.md' --glob '*.yaml' | wc -l
ls docs/pfct/diagrams/
```

## Acceptance criteria

- [ ] Token census re-runs to the same counts after any scaffold or skill text change.
- [ ] Inventory-only verdict is re-argued (not inherited silently) at the next run.

## Deepening pass

The zero-route claim was confirmed by two independent finds (tsx/jsx extensions and a routes-directory scan), and the census counts were deepened by reading the single custom-property hit in context (guidance text, not a shipped token). One randomly drawn claim (0 hex colours) was recounted with a second pattern (3-digit hex) and held.

## Audit status

Rendered half degraded inventory-only by evidence (no web surface exists); census half complete. This lane's coverage value is inventory-only and its marker records that honestly rather than claiming rendered coverage.

## Self-review

- Re-read: the whole lane and the census commands, because the first draft implied a rendered pass from census cleanliness and the technique explicitly forbids that substitution.
- Changed: separated the degraded rendered verdict from the completed census, and narrowed the finding to the trigger that would reopen the rendered half.
- Residual: GitHub's own Markdown rendering (tables, mermaid fences in the exemplar) was assessed by structure counts, not by viewing a rendered page in this environment.
