# oauth                                                 A. Schwenkschuster

- locator-scope: archived extract for src-agentic-q2-identity-chaining
- url: https://www.ietf.org/archive/id/draft-ietf-oauth-identity-chaining-06.txt
- fetched: 2026-12-13
- tier: T2 | kind: regulator | credibility: 0.8
- sha256: 5675915098763fa14d960e231b1338c27f061037b8accb14ded62f71754614d6
- raw: docs/research/sources/raw/src-agentic-q2-identity-chaining.txt | markdown: docs/research/sources/md/src-agentic-q2-identity-chaining.md

## Passage 1
- locator: "Main text"

> +--------+ +--------------+ +--------------+ +---------+ |Client | |Authorization | |Authorization | |Protected| |Trust | |Server | |Server | |Resource | |Domain A| |Trust Domain A| |Trust Domain B| |Trust | | | |(acting as | | | |Domain | | | |client) | | | | | +--------+ +--------------+ +--------------+ +---------+ | | | | | (A) request | | | | token for | | | | protected resource | | | | in trust domain B. | | | | -------------------->| | | | | | | | |----+ | | | | | (B) determine | | | |<---+ authorization | | | | server trust | | | | domain B | | | | | | | |----+ | | | | | (C) generates | | | |<---+ authorization | | | | grant | | | | | | | | (D) present | | | | authorization grant | | | | [RFC 7523] | | | | --------------------->| | | | | | | | (E) <access token> | | | | <- - - - - - - - - - -| | | | | | | (F) <access token> | | | | <- - - - - - - - - - | | | | | | | | | (G) acces

## Passage 2
- locator: "Detail passage"

> 1. Introduction . . . . . . . . . . . . . . . . . . . . . . . . 3 1.1. Requirements Language . . . . . . . . . . . . . . . . . . 3 2. Identity and Authorization Chaining Across Domains . . . . . 3 2.1. Overview . . . . . . . . . . . . . . . . . . . . . . . . 4 2.2. Authorization Server Discovery . . . . . . . . . . . . . 6 2.3. Token Exchange . . . . . . . . . . . . . . . . . . . . . 6 2.3.1. Token Exchange Request . . . . . . . . . . . . . . . 7 2.3.2. Processing rules . . . . . . . . . . . . . . . . . . 7 2.3.3. Token Exchange Response . . . . . . . . . . . . . . . 7 2.3.4. Example . . . . . . . . . . . . . . . . . . . . . . . 8 2.4. JWT Authorization Grant . . . . . . . . . . . . . . . . . 9 2.4.1. Access Token Request . . . . . . . . . . . . . . . . 9 2.4.2. Processing rules . . . . . . . . . . . . . . . . . . 9 2.4.3. Access Token Response . . . . . . . . . . . . . . . . 10 2.4.4. E

## Claim

+--------+ +--------------+ +--------------+ +---------+ |Client | |Authorization | |Authorization | |Protected| |Trust | |Server | |Server | |Resource | |Domain A| |Trust Domain A| |Trust Domain B| |Trust | | | |(acting as | | | |Domain | | | |client) | | | | | +--------+ +--------------+ +--------------+ +---------+ 

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
