# Please see NIST's response [PDF]

- locator-scope: archived extract for src-pqc-q6-nist-faq
- url: https://csrc.nist.gov/projects/post-quantum-cryptography/faqs
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 772f8f24c648fddc928c973b420ba518d61257808c4a880bb2a05e1feb9c4d34
- raw: docs/research/sources/raw/src-pqc-q6-nist-faq.html | markdown: docs/research/sources/md/src-pqc-q6-nist-faq.md

## Passage 1
- locator: "AES-GCM discussion"

> The key generation and decapsulation functions of the KEM will be the same as the key generation and decryption functions of the original public key encryption scheme. To convert a KEM to a public key encryption scheme, NIST will construct the encryption function, by appending to the KEM ciphertext, an AES-GCM ciphertext of the plaintext message, with a randomly generated IV. The AES key will be the symmetric key output by the encapsulate function. (The key generation function will be identical to that for the original KEM, and the decryption function will be constructed by decapsulation followed by AES decryption.) NIST understands that real-world cryptographic algorithm implementations will necessarily contain platform-specific optimizations.

## Passage 2
- locator: "128-bit block text"

> Furthermore, effectively protecting against online attacks requiring more than 2 to the 64 queries using NIST standards would require additional protections which are outside the scope of the present post-quantum standardization effort, most notably the development of a block cipher with a block size larger than 128 bits. This may be something NIST pursues in the future, but we do not feel it is necessary for addressing the imminent threat of quantum computers. That said, as noted in the proposed call for algorithms, NIST is open to considering attacks involving more queries, and would certainly prefer algorithms that did not fail catastrophically if the attacker exceeds 2 to the 64 queries. NIST did not provide an explicit limit on the rate of decryption/decapsulation failure.

## Claim

The key generation and decapsulation functions of the KEM will be the same as the key generation and decryption functions of the original public key encryption scheme. To convert a KEM to a public key encryption scheme, NIST will construct the encryption function, by appending to the KEM ciphertext, an AES-GCM cipherte

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
