# Threats, Microsoft Threat Modeling Tool (STRIDE)

- locator-scope: archived extract for src-innov-stride
- url: https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats
- fetched: 2026-12-22
- tier: T1 | kind: vendor | credibility: 0.65 | publisher_sells: false
- sha256: 45d53db6c8a094ed2184ea66201f16a2721d20700db7a7a0cf57f9a9eee7b24c
- raw: docs/research/sources/raw/src-innov-stride.html | markdown: docs/research/sources/md/src-innov-stride.md

## Passage 1
- locator: sentence matching 'Spoofing Involves illegally accessing'

> Category Description Spoofing Involves illegally accessing and then using another user's authentication information, such as username and password Tampering Involves the malicious modification of data.

## Passage 2
- locator: sentence matching 'Elevation of Privilege An unprivileged user'

> You must protect against certain types of DoS threats simply to improve system availability and reliability Elevation of Privilege An unprivileged user gains privileged access and thereby has sufficient access to compromise or destroy the entire system.

## Claim

STRIDE enumerates six threat classes (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege); each threat against the product that no control covers is a security capability candidate.
