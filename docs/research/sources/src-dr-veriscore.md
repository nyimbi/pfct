# V ERI S CORE: Evaluating the factuality of

- locator-scope: archived extract for src-dr-veriscore
- url: https://arxiv.org/abs/2406.19276
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: e8824334ff6978a306c9cb54c3425691c51693c5abc4a8fa5deb03f3052d0eb6
- raw: docs/research/sources/raw/src-dr-veriscore.pdf | markdown: docs/research/sources/md/src-dr-veriscore.md

## Passage 1
- locator: "Support distribution"

> one annotator have overlooked the connection between the claim and the search result. E.3 Verifying/falsifying inconclusive claims is hard In Section 3.3, we presented the distribution of verification labels in Table 2. As many as 42.2% of the annotated items are labeled as inconclusive by our annotators. In order to understand whether the inconclusive cases can be verified/falsified by checking the full web page of the returned search results, we randomly picked 15 inconclusive cases and manually verified them. Results show that two claims are not specified enough to be verified, for example, (11). (11) A group of archaeologists unearthed a cache of Roman weaponry near the ancient ruins of the Colosseum on a sweltering summer afternoon.

## Passage 2
- locator: "Supported share"

> We analyzed the distribution of the claim level labels of all annotated items. For the triple-annotated data, we use the majority vote, if there is one, as the final label. Otherwise, the label is inconclusive. Results in Table 2 show that only 55% of the claims are supported. As discussed later in Section 4.3, the low supported rate showcases that open-domain claim verification is beyond identifying exact or related terms but requires extensive reasoning to verify the connection between parts of a claim. Label Count % Claim supported Claim contradicted Inconclusive (a) Inconclusive (b) 176 9 128 7 55% 2.8% 40% 2.2% Table 2: The distribution of the four labels (Table 5) that can happen in the claim verification step.

## Claim

VeriScore: only 55% of sampled verifiable claims supported and 42.2% inconclusive given top search results; claim extraction/verification is bounded by retrievability.

## Stop

Long-form factuality evaluation setting; inconclusive reflects search bounds, not necessarily falsehood.

## Conversion

Stored markdown converted from the raw bytes with pdftotext (plain text converted to markdown) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
