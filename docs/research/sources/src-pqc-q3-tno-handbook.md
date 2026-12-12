# The PQC Migration

- locator-scope: archived extract for src-pqc-q3-tno-handbook
- url: https://publications.tno.nl/publication/34643386/fXcPVHsX/TNO-2024-pqc-en.pdf
- fetched: 2026-12-13
- tier: T2 | kind: review | credibility: 0.75
- sha256: d3665f33a6de1ce65e5529522b19d5df09dfadc71a95b0b18d8672f6dc8b203d
- raw: docs/research/sources/raw/src-pqc-q3-tno-handbook.pdf | markdown: docs/research/sources/md/src-pqc-q3-tno-handbook.md

## Passage 1
- locator: "Mosca inequality"

> This is determined by three variables, namely the time X that the asset must remain secure, the migration time Y , and the time Z left until a quantum computer will be able to break public-key cryptography. A migration is executed in that time if X + Y < Z. This inequality is also known as Mosca’s inequality, named after the researcher that introduced it. The closer X + Y is to Z, the more urgent the migration is. Note that organisations can and should already start preparing for the migration by executing the no-regret moves. 45 The PQC Migration Handbook | GUIDELINES FOR MIGRATING TO POST-QUANTUM CRYPTOGRAPHY | 2nd EDITION 3 Step 2 Migration Planning In the quantum risk assessment of Section 2.4, in certain cases the impact score is directly influenced by the time an asset must remain secure.

## Passage 2
- locator: "Risk scoring"

> 4 The PQC Migration Handbook | GUIDELINES FOR MIGRATING TO POST-QUANTUM CRYPTOGRAPHY | 2nd EDITION Contents 1 Introduction 8 1.1 Goal of this Handbook 9 1.2 The Quantum Threat 10 1.3 Document Structure & Reading Guide 10 1.3.1 11 1.4 Cryptography Background 12 1.5 International Regulations and Advice 14 1.6 No-Regret Moves 15 1.7 Cryptographic Maturity 16 2 Step 1 2.1 PQC Personas 19 2.1.1 2.1.2 2.1.3 2.1.4 21 22 23 24 2.2 2.3 2.4 5 Updates and Revisions Since the First Edition Quantum-Vulnerability Diagnosis Urgent Adopters Regular Adopters Cryptography Experts Determining Persona 19 Quantum-Vulnerability Diagnosis 27 2.2.1 Conducting the Quantum-Vulnerability Diagnosis 28 Cryptographic Asset Management 30 2.3.1 Cryptographic Policies 2.3.2 Estabishment of a Strategy for Cryptographic Discovery 2.3.3 Execution of Cryptographic Asset Discovery 2.3.4 Cryptographic Inventory Format Cryptographic Bill of Materials 2.3.5 Tools for Creating a Cryptographic Inventory 30 31 31 33 35 Quantum Risk Assessment 36 2.4.1 Realistic Attackers using Quantum Computers 2.4.2 Quantum Weakness 2.4.3 Impact Analysis 2.4.4 Migration Effort 2.4.5 Quantum Risk Scores 36 37 39 42 43 The PQC Migration Handbook | GUIDELINES FOR MIGRATING TO POST-QUANTUM CRYPTOGRAPHY | 2nd EDITION Contents 3 Step 2 3.1 When to Start Migrating? 45 3.2 Advice on Migration Planning 48 3.2.1 Business Process Planning 3.2.2 PQC Maturity Assessment 3.2.3 Technical Planning 48 49 50 3.3 Costs of the Migration 51 4 Step 3 4.1 General Strategies 54 4.2 Recommended Cryptographic Primitives 57 4.2.1 Key Exchange/Encapsulation and Digital Signatures 4.2.2 Stateful Digital Signature Algorithms 4.2.3 Symmetric-Key Cryptography 58 59 59 4.3 Migrating Protocols 59 4.4 Cryptographic Agility 64 4.4.1 Forms of Cryptographic Agility 4.4.2 Choosing a Suitable Cryptographic Agility Strategy 67 69 5 Recent Developments 70 5.1 State of Different Standardisation Initiatives 70 5.1.1 5.1.2 NIST PQC Standardisation Other Standardisation Efforts 70 73 Post-Quantum Cryptography and Legislation 75 5.2.1 5.2.2 5.2.3 5.2.4 5.2.5 5.2.6 5.2.7 76 76 76 76 77 77 77 5.2 6 Migration Planning Execution 54 ISO/IEC 27000-Series Network and Information Systems (NIS) Directive General Data Protection Regulation (GDPR) Federal Information Security Modernization Act (FISMA) United States White House Memorandum Commercial National Security Algorithm Suite (CNSA) Sector Specific Legislation The PQC Migration Handbook | 45 GUIDELINES FOR MIGRATING TO POST-QUANTUM CRYPTOGRAPHY | 2nd EDITION Contents 5.3 5.4 International PQC Guidelines and Advice 78 5.3.1 European Commission 5.3.2 Germany, France and The Netherlands 5.3.3 The United Kingdom 78 78 79 Lessons Learnt from Executed PQC Migrations 80 5.4.1 5.4.2 5.4.3 5.4.4 5.4.5 80 81 82 82 83 Google’s Post-Quantum Migrations Post-Quantum TLS at Google and Cloudflare Post-Quantum TLS at Meta Post-quantum Cryptography in Messaging Applications Wrapping-Up Lessons Learnt 6 Background on Primitives 84 6.1 Quantum-Vulnerable Asymmetric Cryptography 84 6.2 Quantum-Safe Asymmetric Cryptography 86 6.2.1 Key Exchange and Key Encapsulation Mechanisms 6.2.2 Stateful Digital Signature Algorithms 6.2.3 Stateless Digital Signature Algorithms 86 89 90 Symmetric Cryptography 92 6.3.1 Ciphers 6.3.2 Hash Functions 6.3.3 Message Authentication Codes (MACs) 92 92 93 Comparison of Post- Quantum Cryptography 95 6.4.1 97 6.3 6.4 Overview of Post-Quantum Cryptography 6.5 Security of Implementations 98 6.6 PQC Implementations 100 Bibliography 7 The PQC Migration Handbook 103 | GUIDELINES FOR MIGRATING TO POST-QUANTUM CRYPTOGRAPHY | 2nd EDITION 1 Introduction This handbook1 aims to help organisations identify the risks posed by quantum computers to their IT infrastructures and to offer actionable strategies for mitigating these risks.

## Claim

This is determined by three variables, namely the time X that the asset must remain secure, the migration time Y , and the time Z left until a quantum computer will be able to break public-key cryptography. A migration is executed in that time if X + Y < Z. This inequality is also known as Mosca’s inequality, named aft

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
