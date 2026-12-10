<!-- docs-qa: ignore-file DOC004 -->
<!-- docs-qa: ignore-file SLOP001 -->
<!-- 'landscape' is the domain term from competitive analysis, not filler. -->
# Example only. Shape of docs/research/competitive-landscape/README.md.
# Written by Intake Step 5. This is the audit trail behind intake.yaml's
# competitor list: every query, every candidate, every score, every rejection.
# It is not part of a lane; it is why the lanes' `leading` rows are admissible.

# Competitive landscape

## Market definition

- Category: humanitarian early warning and disaster coordination.
- Buyer: national disaster management agency.
- Job: detect a hazard, decide, and warn the affected population before impact.
- Deployment: on-prem or sovereign cloud.
- Source: `README.md` paragraph 1, `docs/deployment.md`.

## Search log

| # | Lane | Query or URL | Date | Outcome |
|---|---|---|---|---|
| 1 | native | `"early warning system" competitors` | 2026-12-09 | 6 candidates, 3 relevant |
| 2 | native | `g2.com early warning software category` | 2026-12-09 | category listing, 14 products |
| 3 | ollama | `github topics early warning deployable` | 2026-12-09 | 2 OSS projects, neither deployable at scale |
| 4 | native | `example.com/compare` | 2026-12-09 | vendor-curated, treated as a candidate source only |

Negative result: no analyst report covers this niche; the review-platform category listing is the only independent ranking available.

## Candidate table

| ID | Candidate | Source class | User | Job | Scale | Available | Score | Selected |
|---|---|---|---|---|---|---|---|---|
| C-01 | Example Platform | review platform + vendor page | 3 | 3 | 3 | 2 | 11 | yes |
| C-02 | Adjacent Tool | OSS topic + docs | 2 | 2 | 2 | 2 | 8 | yes |
| C-03 | Niche Vendor | press | 1 | 1 | 1 | 1 | 4 | no |

Axis scale, 0 to 3, per `INTAKE.md` Step 5.

## Selection

Rule: top 5 by score, ties broken by scale then alphabetically. Two candidates
survived; both selected. Rejection: C-03, single-country deployment that does
not serve the buyer described in this repository's own docs.

Independent control: C-02 is not mentioned on the vendor's comparison page and
was selected on its own merits. Source classes used: review platform, OSS
topic, press, vendor page. Single-source selection is the failure mode this
control exists to catch.

## Sources

| ID | Tier | URL | Fetched | Supports |
|---|---|---|---|---|
| src-c01-pricing | T2 | https://example.com/pricing | 2026-12-09 | alert routing, public status page |
| src-c02-docs | T2 | https://example.org/docs | 2026-12-09 | overlapping ingest, no warning channel |

## Sub-questions

| # | Question | Status |
|---|---|---|
| Q1 | Who serves this buyer today? | answered, see candidate table |
| Q2 | Who serves the job end to end? | answered |
| Q3 | What does each do, feature by feature? | answered, see capability matrix |
| Q4 | What do they charge? | partial, pricing public for one of two |
| Q5 | What does regulation require? | answered, see grounding |

## Method

Classes: review platform, OSS topic, press, vendor docs. Queries and criteria are in the search log. Inclusion: serves this buyer, this job, on-prem or sovereign cloud, still sold. Exclusion: hobby projects, single-country pilots, vendor comparison as sole source.

## PRISMA flow

- identified: 9
- screened: 6
- included: 2
- archived: 2

Excluded: 3 hobby projects with no deployment, 1 defunct vendor, 1 adjacent tool that does not serve the buyer.

## Capability matrix

| Capability | C-01 | C-02 | Source |
|---|---|---|---|
| Multi-hazard ingest | yes | no | src-c01-docs |
| Geographic targeting | yes | yes | src-c01-docs, src-c02-docs |
| Multi-channel dissemination | yes | partial | src-c01-docs |
| Alert acknowledgement | yes | no | src-c01-docs |
| Language coverage | partial | no | src-c01-docs |
| Event time versus issue time | yes | partial | src-c02-docs |
| Role-based approval chain | yes | no | src-c01-docs |
| Offline operation | partial | yes | src-c02-docs |
| Public status page | yes | yes | src-c01-pricing |
| Audit export | yes | partial | src-c01-docs |
| Slack and webhook integrations | yes | yes | src-c02-docs |
| Per-region templates | partial | no | src-c01-docs |

## Grounding

UNDRR four pillars require dissemination and preparedness, not detection alone. The requirement is that a warning reaches the population through more than one channel. The standard says nothing about per-tenant configuration or pricing.

## Quantities

| Quantity | Value | Unit | Source | Date |
|---|---|---|---|---|
| customers | 600000 | users | vendor claim, reported | 2026 |
| pricing | unknown | currency per site per month | no public page | 2026 |

## Contradictions

C-01 claims full language coverage; its own documentation lists two languages, while src-c02-docs describes a third-party translation layer. The claim is recorded as reported, not measured, and the capability matrix marks it partial.

## Gaps

No selected competitor ships offline-first acknowledgement in low-bandwidth areas, and none exposes a per-jurisdiction regulatory template set. Both are buyer requirements and both enter the capability model.

## Limitations

No analyst report covers this niche, so scale rests on vendor claims. Pricing is public for one of two, and neither publishes latency figures, so performance is unranked.

## Depth review

| Axis | Score | Why |
|---|---|---|
| Specificity | 2 | two pricing points, no latency, no adoption beyond a vendor claim |
| Independence | 1 | one review platform, and it sells into the list |
| Corroboration | 2 | both selected competitors have two sources, neither has a third |
| Contradiction | 1 | one language claim contradicted, no systematic search for more |
| Completeness | 2 | matrix covers the job, but offline operation is thin |
| Actionability | 2 | gaps name capabilities, not measurements |

**Weakest claim:** C-01's customer count, which rests on its own marketing page and nothing else.

**What would change the conclusion:** an independent review count, or a regulator filing showing deployments in East Africa.

**Not checked:** pricing for C-02 beyond a blog mention, and any deployment in Kenya or Uganda.

**Fixed after review:** the language coverage claim was downgraded from measured to reported, it moved from yes to partial in the matrix, and a second independent source was added for C-02.
