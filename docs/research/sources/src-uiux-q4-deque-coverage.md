# The Automated Accessibility Coverage Report

- locator-scope: archived extract for src-uiux-q4-deque-coverage
- url: https://www.deque.com/automated-accessibility-coverage-report/
- fetched: 2026-12-11
- tier: T2 | kind: vendor | credibility: 0.5
- publisher: Deque Systems
- sha256: 0a842cb4ef02c89c8abadfe616cb1941f8c61f1abef13ed3370cdc0604abf223
- raw: docs/research/sources/raw/src-uiux-q4-deque-coverage.html | markdown: docs/research/sources/md/src-uiux-q4-deque-coverage.md

## Passage 1
- locator: "§ Results, 57.38%"

> On average across all the audits included in the sample data, we found that 57.38% of total issues were identified using Deque’s automated tests.

## Passage 2
- locator: "§ Coverage definitions"

> Looking at the percentage of WCAG success criteria is certainly one way to think about the ‘coverage.’ In our analysis we found automated issues for 16 out of the 50 Success Criteria under WCAG 2.1 Level AA. This supports the 20 to 30% automated coverage claims that many experts claim today. However, our analysis indicates that this definition does not accurately reflect the number of issues found in testing real web pages as they exist in the wild. In practice, some types of issues occur much more frequently than others, and these can result in a much higher percentage of total accessibility issues that can be discovered using automated tools.

## Passage 3
- locator: "§ Table 1, row 6"

> | 6 | 2.4.3 | Focus Order | 9,553 | 9,553 | 0 | 100.00% | 0.00% | 3.24% | 81.75% |

## Passage 4
- locator: "§ Table 1, row 8"

> | 8 | 2.4.7 | Focus Visible | 7,312 | 7,312 | 0 | 100.00% | 0.00% | 2.48% | 87.42% |

## Passage 5
- locator: "§ Method, false positives"

> When Deque reports issues using our Axe-core powered tools, we exclude false positives. This means that any issues we cannot state are in fact issues with 100% certainty are not reported as such. False positives can waste time, erode trust and derail progress. Additionally, if a flagged item needs manual verification, or is a best practice, it is not included in the reported issues. This exclusion, while it reduces the total number, is important to ensure that we do not inflate the coverage percentage. This also helps us stay true to the initially stated intent of coverage to provide estimate, planning, and forecasting capabilities.

## Claim

Counting issues (not criteria) across 13,000+ first-time audit pages, axe-core found 57.38% of issues; automation found issues in only 16 of 50 WCAG 2.1 AA criteria, and found 0% of Focus Order and Focus Visible issues.

## Stop

Vendor study of its own tool on its own customers; issue-weighted, deduplicated, HTML only, WCAG 2.0/2.1 A and AA. Says nothing about barriers no auditor found, nor about WCAG 2.2 criteria.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
