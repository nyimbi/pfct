Quantum Computing for Business Executives

13 February 2023 - 9th ETSI-IQC Quantum-Safe Cryptography Workshop - Michele Mosca

How can we entrust information and
tasks to untrusted systems?

Quantum Changes what is “Secure”
Message, M

Encryption key, k

CipherText, (k,M)

Decryption key, k

Decrypted message, M

Quantum Changes Everything

Key
Establishment

Symmetric
Encryption

Authentication

New Paradigm

Each classical
configuration has a
corresponding
quantum amplitude

New Paradigm
Number of
qubits

Amplitudes
to track

Classical bits to keep track of
with non-zero amplitudes

1

2

2

2

22

22

3

23

23 = 8 → 1 byte

10

210

210 = 1,024 → ~ 1 kilobit

20

220

220 = 1,048,576 → ~ 1 megabit

40

240

240 = 1,099,511,627,776 →
~ 1 terabit

If we use k bits of precision to store a single amplitude, we need
approximately k 2N bits to describe the state of N qubits:
exponential growth (in the number of qubits)

Quantum brings immense power
Material and pharmaceutical design

Optimization

Sensing and measuring

Secure communication

New innovations

Are You Quantum Ready?
•

Do you understand what the •
technologies are capable of
and their readiness levels?

Do you have a plan to
benefit from the disruptive
capabilities?

•

Do you understand how the •
new capabilities impact your
organization or sector?

Do you have a plan to
mitigate any quantum
threats?

Execution is
90% Planning
10% Doing
— Kathleen Taylor, Chair of the Board, RBC

Classical Paradigm
Encrypting and
authenticating is easy
(e.g. multiplying
numbers)

Code breaking (e.g. factoring
large numbers) is hard

Quantum Paradigm
Encrypting and
authenticating is easy

Breaking today’s public key
cryptography (i.e. factoring large
numbers, finding discrete logarithms)
is EASY

Vulnerabilities are exploited in many ways
●
●
●
●
●
●
●
●

(D)DOS​
Ransomware​
Spyware​
Identify theft​
Cryptojacking​
Stolen data​
Data leaks​
Shutdown of
infrastructure
● Etc.​

Vulnerabilities, from bad to worse
​Crypto implementation
errors​
Platform implementation
errors​

Fundamentally vulnerable
cryptography
Platform design errors

Corrupt admin​

Admin errors​
Corrupt users​
User errors​

When do we need to start?
As you plan your migration to quantum-safe protocols,
consider:
Security shelf-life (x years)
Migration time (y years)
Collapse time (z years)
If x+y approaches z, act now!

Migration time
Collapse time

Security shelf-life

Plan for security and resilience
Challenge

Mitigation

Critical infrastructure may fail and no quick fix exists

➡ Make sure y<z

Data must remain confidential over time
(record now, decrypt later)

➡ Make sure x+y<z

Rushed preparations are expensive, disruptive,
vulnerable to mistakes

➡ Avoid the need to compress y;
All of the above

Society could lose trust in tools and institutions
underpinning our digital economy

➡ All of the above

Quantum computing potential is restricted due to risk

➡ All of the above

Upgraded algorithms protecting critical systems can be
broken mathematically

➡ Agility, defense-in-depth,
methods not susceptible to
cryptanalysis

Our luck may run out
The cryptographic “breaks” in the
modern era have generally
●

not been feasible in the short term
(so there was time to react), or

●

not been on widely deployed
algorithms.

The stakes have grown astronomically,
and continue to grow.

QRA Methodology
●

Phase 1: Document current cryptographic
protection

●

Phase 2: Research and estimate timelines
for both quantum computers and quantumsafe cryptography

●

Phase 3: Estimate collapse time, “z”

●

Phase 4: Identify asset lifetime, “x”, and
quantum-safe transformation time, “y”

●

Phase 5: Calculate quantum risk,
○

●

(x + y > z ?)

Phase 6: Prioritize you quantum-safe
migration steps

CFDIR Quantum Safe Journey
Quantum Readiness Program Timeline

CFDIR - Canadian National Quantum-Readiness:
Best Practices and Guidelines

Must also Prepare Future Platforms and Tools

Collapse Time Impacted by:
●

best known algorithms for
breaking today’s public key
cryptography

●

best known optimizations to
these algorithms, including
optimizations customized to
specific architectures

Migration time
Collapse time

●

architecture details of quantum computing
platforms (like connectivity)

●

best known fault-tolerant quantum error
correction

●

currently available tools and their
performance benchmarks, like error rates

Security shelf-life

Example of Progress​
Using state-of-the-art
“conventional” surface-code
methods, with reasonable
assumptions​

Less “conventional” alternatives​

Breaking RSA with near-term devices??

https://www.ft.com/content/b15680c0-cf31-448d-9eb6-b30426c29b8b

https://www.nature.com/articles/d41586-023-00017-0

Status of Quantum Computer Development

Next Major Milestone:
Fault-Tolerant Logical Qubits

Tools:
“Post-quantum” and quantum cryptography
PHYSICS

Doesn’t require any
new quantum
hardware

QKD

Quantum-safe
Tool Kit
QRNG
ENGINEERING

PQC
MATH

True Randomness

https://evolutionq.com/qrng-report-2021.html

New quantum feature:​
Eavesdropper detectability​

Enables key establishment without a computational
assumpion. Known as Quantum Key Distribution (QKD).

Symmetric Encryption
Risk

AES
(or similar)​

no computational
assumption; i.e.
“information
theoretically secure”
or “unconditionally
secure”​

One-time
pad​

Ease of Deployment

secure “one-way
function”
assumption

Key Establishment​
Risk

Public Key
Cryptography​

no
computational
assumptions​

Pre-shared
keys/trusted
couriers/QKD​

Ease of Deployment

secure “trapdoor
predicates”​

Authentication​

secure trapdoor
predicate
Dilithium, etc.​

Risk

Hash-based signatures​

no
computational
assumptions​

secure
one-way
function

Kerberos, etc.​

Wegman-Carter, etc​
Ease of Deployment

secure
one-way
function

Ongoing Work to Develop Standards
and Certifications for These Tools

Call to Action
-

-

-

-

Establish quantum-readiness team within your organization
with broad executive support.
Leverage available “best practices” and contribute new
findings back to the community.
Support the vendor ecosystem we will all rely on. Testing
solutions. Deploying sooner where risk equation calls for it.
Engage with broader ecosystem (supply chain, third parties,
standards, etc.) to identify key challenges that need to be
tackled together.

Thank You!
Comments, questions and feedback are very welcome.
Michele Mosca
Professor, Faculty of Mathematics
Co-Founder, Institute for Quantum Computing,
University of Waterloo www.iqc.ca/~mmosca
mmosca@uwaterloo.ca
CEO, evolutionQ Inc. @evolutionQinc
michele.mosca@evolutionq.com

Co-founder, softwareQ Inc. softwareq.ca

Cybersecurity Risk
The World
Economic Forum
cites cybercrime
and cyber
insecurity as one
of the top 10 global
Risks in both the
short and longterm.

