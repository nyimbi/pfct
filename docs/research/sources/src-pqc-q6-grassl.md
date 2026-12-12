# Resource estimates for quantum key recovery (Grassl et al.)

- locator-scope: archived extract for src-pqc-q6-grassl
- url: https://arxiv.org/abs/1512.04965
- fetched: 2026-12-13 (full PDF re-archived 2026-12-13 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 67d70b60601ea51631aaf2fbdb45a804180689724211896e52eef9023e305de4
- raw: docs/research/sources/raw/src-pqc-q6-grassl.pdf | markdown: docs/research/sources/md/src-pqc-q6-grassl.md

## Passage 1
- locator: "Table costing (T-gates)"

> For the cases of k = 192 the number of parallel AES boxes increases to r = 4 and for k = 256 to r = 5, however, the overall structure of the circuit is common to all key sizes. for the overall T -gate count for Grover on AES-128 the estimate of jπ k 264 · 6t128 + 13, 204 = 9.24 · 1025 = 1.19 · 286  4 many T -gates. Similarly, we can estimate the number of Clifford gates which for simplicity we just assume to be 6c128 , ignoring some of the Clifford gates used during the rounds. For AES-192 we have to perform b π4 296 c iterations and for AES-256 we have to perform b π4 2128 c iterations. For the T -count of the controlled operations we obtained 16, 300 + 1, 512 = 17, 812 and 20, 396 + 2024 = 22, 420 earlier.

## Passage 2
- locator: "AES-256 costing"

> We present quantum circuits to implement an exhaustive key search for the Advanced Encryption Stan- dard (AES) and analyze the quantum resources required to carry out such an attack. We consider the overall circuit size, the number of qubits, and the circuit depth as measures for the cost of the presented quantum algorithms. Throughout, we focus on Clifford+T gates as the underlying fault-tolerant logical quantum gate set. In particular, for all three variants of AES (key size 128, 192, and 256 bit) that are standardized in FIPS-PUB 197, we establish precise bounds for the number of qubits and the number of elementary logical quantum gates that are needed to implement Grover’s quantum algorithm to extract the key from a small number of AES plaintext-ciphertext pairs.

## Claim

Fault-tolerant Grover costing for AES-128 runs to on the order of 2^86 T-gates (1.19 x 2^86 in the paper's table) at a few thousand logical qubits — 22-54 bits above the query-count headline once error correction and depth limits are priced in.

## Stop

Resource estimates under stated fault-tolerance assumptions; not evidence about when cryptographically relevant quantum computers arrive.

## Conversion

Stored markdown converted from the raw PDF with pdftotext (2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
