# Sizing Up Post-Quantum Signatures

- locator-scope: archived extract for src-pqc-q8-cloudflare-sizing
- url: https://blog.cloudflare.com/sizing-up-post-quantum-signatures/
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 2579da7e1356afa9b76ed7ef06a820dc2a72aeb5df08d32c4ff7f4dcd97347a2
- raw: docs/research/sources/raw/src-pqc-q8-cloudflare-sizing.html | markdown: docs/research/sources/md/src-pqc-q8-cloudflare-sizing.md

## Passage 1
- locator: "Congestion bumps"

> Because we pick the number of certificates randomly, the graph is noisy. To get a clearer picture, we started storing the number of certificates added in the corresponding control request, which gives us the graph on the right. The bumps at 10kB and 30kB suggest that there are clients or middleboxes that cannot handle these handshake sizes. ### Handshake times with larger signatures What is the effect on the handshake time? The graph on the left shows the weighted median and 75th percentile TLS handshake times for different amounts of dummy data added. We use the weight so that every truncated IP contributes equally. On the right we show the slowdowns for each size, relative to the handshake time of the control connection.

## Passage 2
- locator: "Congestion window"

> OpenSSL, for instance, rejects one of 102kB. The most stingy we found is Go’s TLS client, which rejects a handshake larger than 64kB. Because of this, we tested with between 1 and 59 dummy certificates. ### Intermezzo: TCP’s congestion window So, what did we find? The graphs are in the next section, have a peek! Before diving right in, we would like to explain a crucial concept, the TCP **congestion window**, that helps us read the results. Data sent over the Internet is broken down in packets of around 1.4kB that traverse many routers to reach their destination. Sometimes a router has more incoming packets than it can handle and it has to drop them — this is called **congestion**.

## Claim

Because we pick the number of certificates randomly, the graph is noisy. To get a clearer picture, we started storing the number of certificates added in the corresponding control request, which gives us the graph on the right. The bumps at 10kB and 30kB suggest that there are clients or middleboxes that cannot handle 

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
