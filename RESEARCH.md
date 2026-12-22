<!-- docs-qa: ignore-file SLOP001 -->
<!-- 'landscape' is the domain term from competitive analysis. -->
# Research protocol

Adapted from the global protocol. Applies to every claim in a lane that is not a measurement of this repository: what "state of the art" means, what a competitor can do, what a standard requires, whether a capability is absent.

Measurements do not need research. Assertions about the world do.

## 1. When it runs

| Claim | Research required |
|---|---|
| "This route does not validate CSRF" | no, that is a measurement |
| "A state-of-the-art billing system validates CSRF on every mutation" | yes, with an archived source |
| "Competitor X offers passkeys" | yes, and only from their docs, not their marketing |
| "WCAG 2.2 AA requires 4.5:1 for body text" | yes, archived |
| "This capability is absent from the market" | yes, and a recorded negative search |

Skip where the requirement is already established by an earlier lane in the same run; cite the lane instead of re-researching. The same rule applies across runs and to the repository's own prior research: an archived source in `docs/research/sources.yaml` (from development-time research or a prior PFCT run) is reused by id after sha256 verification, and a prior in-repo document is cited by path and locator with kind `repo`, strength `reported` until re-verified against current code. Refetching what the archive already holds is waste; trusting it without the sha/date check is credulity.

## 2. Where it is persisted

Research lives in `docs/research/<slug>/README.md`, one folder per topic: `competitive-landscape` for the market, `<lane-number>-<lane-name>` for a domain lane. It is the audit trail for the lane's claims, not part of the lane. Required sections:

| Section | Content |
|---|---|
| `## Sources` | every source used, with tier, URL, fetch date, and archive path |
| `## Decisions` | the decision taken, the alternatives rejected, and what evidence would reverse it |
| `## Rejected options` | what was considered and dropped, with the reason |
| `## Negative results` | searches that returned nothing, recorded as results |
| `## Search lanes` | which lane was used, and why the earlier ones failed |
| `## Citation discharge` | the worked form in section 5, one block per load-bearing claim |
| `## Depth review` | the weakest claim, what would change it, what was not checked, what was fixed (`DEEP-RESEARCH.md` 9) |

A note without `## Decisions` is a bibliography, and a bibliography cannot be audited for judgement.

Every topic folder also contains `SYNTHESIS.md`, the synthesis document specified in `DEEP-RESEARCH.md` (The synthesis document): executive synthesis, problem framing, historical context and evolution, theoretical underpinnings, SOTA synthesis, contested and open questions, implications for design, and gaps and next research. The README is how the work was done and can be re-run; the synthesis is what was learned, at a density an orchestrator can consume without reopening every source. `pfct_check.py research` requires the sibling synthesis for every topic folder and checks each required section for substance; `intake` requires it for the competitive landscape.

## 3. Search lanes

Research needs a search path. Take the first that works, and record which one you used in the note's `## Search lanes` section. A note that does not say how it searched cannot be re-run. Log every query verbatim there: lane or engine, exact query string, date, and hits returned. A search that cannot be re-run from the note did not happen for audit purposes, however good its result looked.

| Lane | When | How |
|---|---|---|
| 1 | The harness has native web search | Use it, record the query and result |
| 2 | Native search is absent or returns nothing | Ollama web search, below |
| 3 | Neither is available | Repository and archived corpus only, and say so |
| 4 | Nothing at all | `## Negative results` entry, claims downgrade to `reported` |

### Lane 2, Ollama web search

The key is already in the environment as `OLLAMA_API_KEY`. Do not look it up, do not print it, do not pass it through a command line that is echoed.

```bash
curl -s "${OLLAMA_API_BASE:-https://ollama.com}/api/web_search" \
  -H "Authorization: Bearer $OLLAMA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "<query>", "max_results": 5}'
```

`OLLAMA_API_BASE` is set in this environment and points at the local server; the `/api/web_search` route exists only where the deployment exposes it. A 404 means this lane is unavailable here, not that the key is wrong.

Rules for this lane:

- The key comes from the environment, full stop. Never echo it, never write it to a file, never copy it into an artifact.
- One query per need. This is a metered external service, not a crawler.
- The endpoint returns page content. Treat it as a fetched page: archive the excerpt under `docs/research/sources/`, with the query that found it.
- Tier by publisher, not by retrieval. A search result does not become T1 because the API returned it.
- If the endpoint returns 401 or 404, the lane is unavailable: move to lane 3, record which status, and do not retry in a loop.
- If it returns nothing useful, that is a negative result, and it goes in the note.

The same ladder governs the competitor research in `INTAKE.md` Step 5. Searching for "competitors" through a model that can hallucinate a market is worse than recording that the market could not be searched.

## 4. Store everything

A citation you cannot re-read is a rumour, and an excerpt you cannot check against its document is a rumour with a quote. So the run stores the document, the extract, and the provenance, not a paragraph.

Four artifacts per source:

| Artifact | Path | Contents |
|---|---|---|
| Raw | `docs/research/sources/raw/<id>.<ext>` | the bytes as fetched: HTML, PDF, JSON, XML, plain text |
| Markdown | `docs/research/sources/md/<id>.md` | the whole page converted to markdown, chrome stripped, no summarising |
| Extract | `docs/research/sources/<id>.md` | metadata, at least two located passages, a claim per passage, what the source does not cover, and the sha256 of the raw file |
| Manifest row | `docs/research/sources/INDEX.md` | id, tier, kind, credibility, URL, fetched, sha256, bytes, content type, lanes informed |

Every finding the run makes is also stored, in `docs/research/findings.yaml`: one row per claim, the sources it rests on, its strength (`measured`, `reported`, `inferred`), and its status (`supported`, `contradicted`, `unresolved`). A claim that appears in a lane but not in `docs/research/findings.yaml` is not traceable.

### The extract

An extract is not a summary and not a page dump. It is two or more passages, each with where it sits in the document, quoted verbatim.

```markdown
## Passage 1
- locator: "§ Quick Comparison, table row 3"

> <verbatim text, 300 characters or more>

## Passage 2
- locator: "§ Pricing, first paragraph"

> <verbatim text>

## Claim

<one sentence the passages support>

## Stop

<what this source does not cover>
```

The gate requires two passages, three hundred quoted characters in total, a `locator` on every passage, and fewer than three navigation markers (Log in, Get Started, Cookie, Subscribe, Menu). A quote that begins with a page header and a table of contents is a scrape, not evidence, and it fails.

The gate does not judge whether the passage is worth quoting. That is stage 9 of `DEEP-RESEARCH.md`, and it is the agent's job, not the checker's.

### Rules

- Convert the page to markdown once, and quote from that conversion. A quote that is not present in the stored markdown is either a conversion loss or an invention; the gate fails both.
- Add the conversion command to the extract when it is not obvious: `pandoc`, `trafilatura`, `readability`, `lynx -dump`, or a browser print-to-markdown.
- Fetch once, store the bytes, then work from the local copy. Re-fetching to answer a later question produces two versions of the same page and no way to tell which one a lane cited.
- Record the sha256 of every raw file, and verify it when the extract is written. A mismatched hash means the extract and the document are different documents.
- Store the request that produced the bytes when it is not a plain GET: the API call, the query parameters, the page number.
- A PDF is stored as the PDF, not as an OCR transcription, unless OCR is the only way to read it, in which case both are stored.
- `publisher_sells` is mandatory for `review`, `vendor_blog` and `review_platform`: true when the publisher sells a product into the list it is reviewing. A seller is never an independent source.
- When a document is behind a paywall, a login, or a licence that forbids local retention (including licensed standards such as EN/ISO/IEC texts), store the citation, the hash of what was visible, and an `archive_exception` with the reason; work from official summaries or abstracts where they exist. The claim is then capped at `reported`, which caps it at P1. Needing the licensed text is a recorded coverage gap, never a request to the operator and never a reason to stop.
<!-- vocab: ARCHIVE_EXCEPTIONS oversize licence paywall js_only scrape_markdown stub_page -->
- When a document exceeds 20 MB, store the first 2 MB, a text extraction, and an `archive_exception: oversize` with the byte count. The URL and the hash of the full response are still recorded.
- A JS-only page that returns an empty body to a plain fetch is recorded as `archive_exception: js_only`, with the rendered text if a browser is available and the empty body otherwise.

### Freshness sweeps

Integrity verifies bytes; freshness governs currency. The registry carries `freshness_sweep: <date>` and every source entry carries `stale: true|false`, recomputed at each sweep from the entry `fetched` date against per-kind thresholds:

| Kinds | Stale after |
|---|---|
| vendor, vendor_blog, press | 180 days without re-verification |
| review, oss, repo | 365 days without re-verification |
| regulator | 730 days without re-verification |

A sweep is an ordinary registry commit that updates `freshness_sweep` and the `stale` flags together; the research gate then re-verifies hashes against the unchanged raw bytes. Stale sources may still be cited, but the citation must name the staleness, and load-bearing claims resting on stale sources drop one credibility step until re-verified.

### What this costs

A deep landscape of five competitors with two sources each is roughly twenty to forty megabytes. That is the price of a review that can be audited. The alternative is a note whose claims cannot be checked six months later, which is what the last run produced: two extracts of two kilobytes and a ranking with nothing behind it.

## 5. Cite the result, not the label

Do not write "OWASP requires CSRF protection on state-changing requests, therefore this route fails." Write:

```
Requirement: CSRF protection is required on state-changing requests (source: src-owasp-asvs, section 4.2.2).
Conditions: (1) the endpoint changes state; (2) the request is browser-initiated; (3) the session is cookie-based.
Discharge: (1) holds, POST /api/billing/refund writes a refund row (F20-1 evidence). (2) holds, it is called from the admin UI. (3) holds, session cookie is set in middleware.
Derivation: the requirement applies, and no CSRF token is validated in that file.
Stop: the source says nothing about token rotation or about non-browser clients.
```

Four moves, in order: state the requirement with its source, discharge each condition against this platform, derive from the requirement to the claim, then stop where the source stops.

The `Stop` line is the part that keeps a review honest. It says what the citation does not cover, so a later reader cannot extend it further than it reaches.

## 6. Two failure modes this prevents

**Label citation.** "Industry standard", "best practice", "OWASP compliant" with no requirement, no conditions, and no discharge. It sounds like evidence and cannot be checked. The `quality` gate already rejects the superlative form; this section rejects the standards form.

**Citation overreach.** Citing an accessibility standard to claim something about performance, or a competitor's pricing page to claim their internal architecture. The discharge and stop lines make the boundary explicit.

## 7. The archive is part of the artifact tree

`docs/research/sources/` is inside the existing write root, so no new permission is needed. `pfct_check.py research` enforces:

- every source has an `archive` path under `docs/research/sources/`, the extract exists at at least 200 bytes with at least two quoted passages totalling 300 characters and a `locator` per passage;
- the raw file exists (or an `archive_exception` in the closed set), its sha256 matches the registry when one is recorded, and the full markdown exists at at least 1000 bytes with every quoted passage present verbatim in it;
- `INDEX.md` exists and names every archive, raw file, and markdown file;
- every `used_in` lane resolves to a lane file;
- `docs/research/findings.yaml` exists, statuses are in the closed set, every claim cites known sources, and a contradicted claim cites at least two;
- every domain lane has a research note carrying the seven sections of section 2, each above its substance floor;
- every research topic folder (`docs/research/*/README.md`) has a sibling `SYNTHESIS.md` carrying the eight synthesis sections of `DEEP-RESEARCH.md`, each above its substance floor;
- where there is no PFCT run, every topic also has a `REPORT.md` and a passing `REPORT-REVIEW.md` (`prompts/report.md`), unless listed in `docs/research/report-exempt.yaml`. A PFCT run owes one `docs/research/REPORT.md`, which `score` checks.

The `secrets` gate scans everything the run authored (extracts, conversions, registries, lanes) but not the archived raw bytes under `sources/raw/`: those are fetched evidence held byte-identical by sha256, and a credential-shaped string inside vendor page script is the vendor's publication, not a secret this run wrote or can rotate. Redacting raw bytes would break the evidence chain the archive exists to provide.

A run that cites without archiving fails the gate, which is the only mechanism that survives the review.
