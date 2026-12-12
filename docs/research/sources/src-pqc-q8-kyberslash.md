# Various Kyber software libraries in various environments leak secret information into timing, specifically because

- locator-scope: archived extract for src-pqc-q8-kyberslash
- url: https://kyberslash.cr.yp.to/
- fetched: 2026-12-13
- tier: T2 | kind: review | credibility: 0.75
- sha256: af12e20c9c5c387226763901418fc746573e0ff2939a828e229381de58b4af99
- raw: docs/research/sources/raw/src-pqc-q8-kyberslash.html | markdown: docs/research/sources/md/src-pqc-q8-kyberslash.md

## Passage 1
- locator: "Disclosure summary"

> the number of CPU cycles for division in various environments varies depending on the inputs to the division, and - this variation appears within the range of numerators used in these libraries. The KyberSlash pages - track which Kyber libraries have this issue; - include a FAQ about the issue; - provide demos showing that KyberSlash is sometimes exploitable; and - host a paper on KyberSlash. ### Contributors (alphabetical order) - Daniel J. Bernstein (University of Illinois at Chicago, USA; Academia Sinica, Taiwan) - Karthikeyan Bhargavan (Inria; Cryspen) - Shivam Bhasin (Temasek Labs and National Integrated Center for Evaluation, Nanyang Technological University, Singapore) - Anupam Chattopadhyay (College of Computing and Data Science, Nanyang Technological University, Singapore) - Tee Kiah Chia (Temasek Labs, Nanyang Technological University, Singapore) - Matthias J.

## Passage 2
- locator: "Timing leak"

> Various Kyber software libraries in various environments leak secret information into timing, specifically because - these libraries include a line of code that divides a secret numerator by a public denominator, - the number of CPU cycles for division in various environments varies depending on the inputs to the division, and - this variation appears within the range of numerators used in these libraries. The KyberSlash pages - track which Kyber libraries have this issue; - include a FAQ about the issue; - provide demos showing that KyberSlash is sometimes exploitable; and - host a paper on KyberSlash.

## Claim

the number of CPU cycles for division in various environments varies depending on the inputs to the division, and - this variation appears within the range of numerators used in these libraries. The KyberSlash pages - track which Kyber libraries have this issue; - include a FAQ about the issue; - provide demos showing 

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
