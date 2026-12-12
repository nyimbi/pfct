# Internet Engineering Task Force (IETF)                    T. Lodderstedt

- locator-scope: archived extract for src-agentic-q2-rfc9700
- url: https://www.rfc-editor.org/rfc/rfc9700.txt
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 9919d061d40a97886ca866b51c69389b6c81c65cd4b979056c14fdbebfcf622a
- raw: docs/research/sources/raw/src-agentic-q2-rfc9700.txt | markdown: docs/research/sources/md/src-agentic-q2-rfc9700.md

## Passage 1
- locator: "Main text"

> 1. Introduction 1.1. Structure 1.2. Conventions and Terminology 2. Best Practices 2.1. Protecting Redirect-Based Flows 2.1.1. Authorization Code Grant 2.1.2. Implicit Grant 2.2. Token Replay Prevention 2.2.1. Access Tokens 2.2.2. Refresh Tokens 2.3. Access Token Privilege Restriction 2.4. Resource Owner Password Credentials Grant 2.5. Client Authentication 2.6. Other Recommendations 3. The Updated OAuth 2.0 Attacker Model 4. Attacks and Mitigations 4.1. Insufficient Redirection URI Validation 4.1.1. Redirect URI Validation Attacks on Authorization Code Grant 4.1.2. Redirect URI Validation Attacks on Implicit Grant 4.1.3. Countermeasures 4.2. Credential Leakage via Referer Headers 4.2.1. Leakage from the OAuth Client 4.2.2. Leakage from the Authorization Server 4.2.3. Consequences 4.2.4. Countermeasures 4.3. Credential Leakage via Browser History 4.3.1. Authorization Code in Browser Histo

## Passage 2
- locator: "Detail passage"

> * Mix-Up with Interception: This variant works only if the attacker can intercept and manipulate the first request/response pair from a user's browser to the client (in which the user selects a certain authorization server and is then redirected by the client to that authorization server), as in Attacker (A2) (see Section 3). This capability can, for example, be the result of an attacker-in-the-middle attack on the user's connection to the client. In the attack, the user starts the flow with H-AS. The attacker intercepts this request and changes the user's selection to A-AS. The rest of the attack proceeds as in Step 2 and following above. * Implicit Grant: In the implicit grant, the attacker receives an access token instead of the code in Step 4. The attacker's authorization server receives the access token when the client makes either a request to the A-AS userinfo endpoint (defined in

## Claim

1. Introduction 1.1. Structure 1.2. Conventions and Terminology 2. Best Practices 2.1. Protecting Redirect-Based Flows 2.1.1. Authorization Code Grant 2.1.2. Implicit Grant 2.2. Token Replay Prevention 2.2.1. Access Tokens 2.2.2. Refresh Tokens 2.3. Access Token Privilege Restriction 2.4. Resource Owner Password Creden

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
