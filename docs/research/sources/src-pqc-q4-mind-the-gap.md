# Mind the Gap: Policy vs Reality

- locator-scope: archived extract for src-pqc-q4-mind-the-gap
- url: https://arxiv.org/html/2607.29005v1
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: 0c743e792b7c5bfc9568e1329d581fb4639252b2910c7d9bea8bd7455ac48c8f
- raw: docs/research/sources/raw/src-pqc-q4-mind-the-gap.html | markdown: docs/research/sources/md/src-pqc-q4-mind-the-gap.md

## Passage 1
- locator: "Median latency delta"

> Right: Empirical CDF of , indicating that over 90% of domains experience a latency difference of at most 14 ms We evaluate the performance impact of PQ key exchange using the differential measurement methodology described in § 4, reporting averages over repeated handshakes to mitigate the network-induced variability. Our primary comparison focuses on the hybrid key exchange group X25519MLKEM768 against its classical counterpart X25519, isolating the incremental cost of the PQ component. Our measurements across 328,290 domains that successfully negotiated both configurations show that PQ-TLS does not result in a meaningful increase in TLS handshake latency. As shown in Figure 4, the median delta is 0 ms, with an interquartile range (IQR) of ms. Nearly half of the domains (45.90%) exhibit a negative delta, while an additional 31.26% fall within 0–5 ms. Only 13.02% of domains exhibit a delta exceeding 10 ms. These negative deltas may not necessarily imply that PQ key exchange is intrinsically faster; rather, they indicate that the overhead of the hybrid construction is effectively masked by normal network latency variation and connection setup noise.

## Passage 2
- locator: "Failure composition"

> Even within this subset, failures are dominated by generic negotiation errors such as *no common cipher suite*, which account for 49,089 cases (80.7% of handshake-phase failures) and typically reflect restrictive classical configurations. Other handshake failures are comparatively rare and include SNI-related rejections (e.g., *unrecognized name*), server internal errors, malformed message handling (e.g., decode errors), and packet-level violations. Collectively, these account for less than 4% of handshake-phase failures. While certain low-frequency errors, such as *decode errors* or *packet length violations*, could theoretically arise from increased handshake message sizes, their extremely limited occurrence (less than 0.16% of handshake-phase failures), combined with the absence of correlated performance degradation, suggests that MTU-related or fragmentation-induced failures are not a significant barrier to PQ key exchange deployment in current Internet practice.

## Claim

Right: Empirical CDF of , indicating that over 90% of domains experience a latency difference of at most 14 ms We evaluate the performance impact of PQ key exchange using the differential measurement methodology described in § 4, reporting averages over repeated handshakes to mitigate the network-induced variability. O

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
