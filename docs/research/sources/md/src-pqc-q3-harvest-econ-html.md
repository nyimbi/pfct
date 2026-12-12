# On the Practical Feasibility of Harvest-Now, Decrypt-Later Attacks

###### Abstract

Harvest-now, decrypt-later (HN-DL) attacks threaten today’s encrypted communications by archiving ciphertext until a quantum computer can break the underlying key exchange. This paper reframes HN-DL as an economic problem, quantifying adversary costs across Transport Layer Security (TLS) 1.2, TLS 1.3, QUIC, and Secure Shell (SSH) with an open-source testbed that reproduces the full attack sequence. Our model shows that retaining intercepted traffic is economically trivial, shifting the defensive question from whether an adversary can archive to how much decryption will cost. We evaluate protocol configuration strategies that act along two independent cost axes: storage overhead and quantum workload. Beyond the ongoing migration to post-quantum cryptography, these strategies provide defense in depth with current infrastructure. Encrypted Client Hello forces indiscriminate bulk collection, inflating the archive the adversary must retain, while aggressive rekeying and larger key exchange parameters multiply the quantum computations required to recover plaintext. Because storage inflation penalizes both sides while quantum cost inflation targets the adversary alone, rekeying and key size selection offer the strongest defensive levers.

Keywords: harvest now decrypt later, post-quantum cryptography, forward secrecy, TLS, QUIC, SSH

## 1 Introduction

In a harvest-now, decrypt-later (HN-DL) attack, an adversary records encrypted communications today and decrypts them once a quantum computer can break the underlying key exchange. The threat is most acute for long-lived sensitive data and is shaped by the presence or absence of forward secrecy: the property that compromise of a server’s long-term key does not expose past session keys. Modern protocols achieve forward secrecy through ephemeral key exchange, but older modes and certain resumption paths lack this protection. Large-scale interception of encrypted traffic by state actors is well documented [52, 15, 37], and the accumulating archive grows more valuable as quantum hardware matures [46, 33].

The quantum threat to public-key cryptography makes this urgent. Shor’s algorithm renders RSA and ECC key exchanges polynomial-time solvable, while symmetric ciphers remain secure at doubled key sizes; the adversary therefore targets the key exchange, not the bulk cipher.

The threat has moved beyond academic interest. The National Institute of Standards and Technology (NIST) finalized its first three post-quantum cryptography (PQC) standards in August 2024 [47], and major infrastructure providers are already deploying hybrid key exchange in production. As of late 2025, over half of human-initiated traffic on the Cloudflare network uses post-quantum key agreement [67], and Google has integrated PQC across Chrome and its internal services [65]. Amazon Web Services (AWS) offers hybrid post-quantum Transport Layer Security (TLS) on its Application and Network Load Balancers [1], while Microsoft’s Quantum Safe Program targets full ecosystem transition by 2033 [60]. Apple’s PQ3 protocol introduced post-quantum rekeying for iMessage, achieving what Apple terms “Level 3” messaging security [3]. This industry mobilization reflects a consensus that the harvest window is open and every day of delay enlarges the corpus of quantum-vulnerable ciphertext.

The practical feasibility of HN-DL depends not only on cryptographic weakness but also on storage economics. Petabyte-scale archival costs have collapsed by roughly 95% since 2010, though AI-driven demand has introduced renewed price pressure on semiconductor storage media (Section 5). State-level storage capacity continues to grow. Combined with a single interconnection provider reporting 68 exabytes of data traffic globally in 2024 [18], the volume of available ciphertext is vast. Gaining sustained access to that traffic, whether through backbone fiber taps, Internet Service Provider (ISP) cooperation, or data-center presence, remains a substantial operational prerequisite that our model does not quantify. What we do quantify is the downstream retention problem: once interception capability exists, storing the resulting archive is well within economic reach. We therefore reframe HN-DL as an economic problem, isolating the adversary’s data retention costs and evaluating how existing protocol mechanisms can inflate them.

We offer three principal advances. First, we provide an open-source simulation pipeline [9] reproducing the HN-DL sequence against TLS 1.2, TLS 1.3, QUIC, and Secure Shell (SSH) (Section 4). Second, we quantify mass surveillance storage economics by deriving a per-protocol overhead ratio that maps retention requirements to state intelligence budgets (Section 5). Third, we assess configurable defense in depth strategies that inflate the adversary’s quantum workload. SSH rekeying and larger key exchange parameters multiply the required quantum computations with negligible bandwidth overhead, while Encrypted Client Hello (ECH) degrades metadata triage. We bound the rekeying multiplier analytically and identify the absence of in-band ephemeral rekeying in TLS 1.3 and QUIC as a critical protocol gap (Section 6).

## 2 Related Work

The HN-DL threat sits at the intersection of quantum cryptanalysis, protocol security, traffic analysis, and surveillance economics. This section positions the present work against these bodies of literature.

### 2.1 Quantum Threat and HN-DL Risk Frameworks

The quantum threat to public-key cryptography is well established. Shor’s algorithm solves integer factorization and discrete logarithms in polynomial time on a cryptographically relevant quantum computer (CRQC), breaking RSA, DH, and ECC [12]. Because symmetric ciphers survive at doubled key sizes, HN-DL economics reduce to the key exchange problem.

Mosca’s inequality [45] (Section 3) frames the migration urgency as a race between data shelf-life, migration time, and quantum arrival. The framework is influential but deliberately abstract: it provides no mechanism for quantifying the adversary’s operational cost during the harvest phase, nor does it distinguish between protocols that offer per-session isolation and those that collapse entire corpora under a single key. Kagai [33] extended this model by formalizing HN-DL as a temporal cyberweapon, but both works treat HN-DL as a binary event (vulnerable or not) rather than a graduated economic decision.

NIST IR 8105 [12] catalogues the quantum threat to standard cryptographic primitives and recommends migration timelines, but does not model the adversary’s storage or computational cost. The European Telecommunications Standards Institute (ETSI) explicitly identified the threat model of capturing internet traffic in an encrypted state for later quantum decryption as a near-term concern in its quantum-safe cryptography white paper [22], elevating the risk from an academic concern to a recognized standards-body threat category. Expert surveys by Mosca and Piani [44] provide the timeline input that the Mosca inequality requires but do not themselves supply. The present work fills a complementary gap by introducing a per-session storage accounting () and a quantum computational cost metric () to evaluate the economic burden, validating both experimentally and scaling them to global traffic volumes.

### 2.2 Protocol Defense and Forward Secrecy

Formal analysis establishes the security properties achieved by modern protocols under classical assumptions. TLS 1.3 now dominates deployment, with Cloudflare reporting over 93% of connections [66], while mobile traffic splits between TLS 1.3 (52%) and QUIC (45%) [32]. Cremers et al. [16] provided the first comprehensive symbolic analysis of TLS 1.3, while Dowling et al. [20] contributed a computational proof in the multi-stage key exchange model. For SSH, analogous computational and post-quantum security proofs confirm the robustness of its transport layer [7, 6]. However, these analyses assume the underlying key exchange mechanism remains hard, which is precisely the assumption HN-DL exploits.

Prior work on defending these protocols against cryptanalytic progress and traffic analysis divides into volumetric and cryptographic approaches. Record padding, studied extensively for website fingerprinting [21, 11, 13], provides a measurable increase in the adversary’s storage burden. Yet it remains inherently inefficient because it degrades defender bandwidth concurrently and leaves the entire session vulnerable to a single quantum key compromise. Periodic cryptographic rekeying operates on a different axis entirely. SSH’s rekeying mechanism institutes a strict forward-secrecy boundary that prevents compromise cascades [7, 19], and the IETF is now standardizing analogous in-band rekeying for TLS 1.3 [64] and QUIC [58]. Our work extends this line to the quantum setting: each independent key exchange forces a separate run of Shor’s algorithm, transforming the adversary’s scarcest resource into a per-session cost bound (Section 6.3.2).

Post-quantum handshake performance has been extensively benchmarked [50, 61], and formal verification of hybrid protocol transitions confirms the maturation of the destination state [8, 38]. While these migration studies focus on the post-quantum destination, structural defenses such as rekeying and key size selection retain value as defense in depth: should a standardized PQC algorithm prove vulnerable, they bound the resulting exposure window. Our work quantifies what it costs an adversary to violate current protocols retroactively (Section 5) and establishes what defenders can do today to raise that barrier (Section 6).

### 2.3 Surveillance Economics and Storage Cost Modeling

The economics of mass surveillance have received attention from social-science, policy, and intelligence-oversight perspectives. The PCLOB oversight report [52] documented the operational scale of U.S. collection programmes, and Danezis and Wittneben [17] modelled surveillance and target selection using social network theory. On the metadata axis, the ENISA report on encrypted traffic analysis [23] catalogued techniques (application fingerprinting, website fingerprinting, and entropy-based content typing) that allow an adversary to triage and prioritize archived sessions without decryption. None of these works develops a per-protocol, per-session cost metric suitable for quantitative comparison across protocol variants.

In the storage domain, per-byte storage costs have declined steeply over recent decades [35], and cloud-archive pricing provides a contemporary baseline for large-scale storage [42]. These sources provide the cost inputs but no mapping to protocol-level overhead. The protocol overhead ratio used in this work (Section 5) fills this gap: it maps protocol design choices (handshake size, framing overhead, padding) to a single dimensionless quantity that multiplies the adversary’s raw storage cost.

## 3 Threat Model

The archetypal HN-DL adversary is a state-level actor whose operational profile has three elements. First, large-scale interception: historical programs like Section 215 [51] established the precedent for indiscriminate bulk data collection. Modern programs record encrypted internet traffic at volume through passive backbone fiber tapping and server-side acquisition, generating no alerts and leaving no forensic trace [52, 15, 37]. Second, persistent storage: tiered architectures sustain multi-decade retention at marginal per-gigabyte cost (Section 5 quantifies this in detail). Third, deferred quantum cryptanalysis: the adversary waits for a CRQC, then processes the archive. Both U.S. and European national security guidelines acknowledge this threat model: the ANSSI/BSI/NLNCSA position paper explicitly names the “store-now-decrypt-later” scenario [24], and the NSA’s CNSA 2.0 advisory mandates urgent post-quantum migration on timelines consistent with this threat [48] (Section 7 discusses the implications).

The feasibility of this deferred attack depends on when quantum hardware arrives. Mosca [45] formalized the migration urgency as:

| (1) |

where is the data shelf-life, is the migration time to quantum-resistant algorithms, and is the time until Q-Day. Because can exceed a decade for complex infrastructures [12], the urgency for migration is immediate even if lies a decade away. Expert surveys place Q-Day in the 2030–2040 window, with roughly 50% probability of a CRQC breaking RSA-2048 within 15 years [44, 33, 12].

## 4 Protocol Analysis

Forward secrecy (Section 1) partitions protocols into two HN-DL categories. Without it (e.g., TLS 1.2 RSA key transport), compromising the server’s long-term key unlocks every past session. Forward-secret protocols (TLS 1.3, SSH, TLS 1.2 with DHE/ECDHE) resist this classical collapse but remain quantum-vulnerable: the adversary must solve the ephemeral discrete logarithm for each targeted session. Forward secrecy therefore raises the attack cost from a single key compromise to per-session cryptanalysis, but does not eliminate the quantum threat.

This section analyzes TLS 1.2, TLS 1.3, QUIC, and SSH based on these cryptographic properties, then validates each attack path with an end-to-end simulation.

### 4.1 Testbed and Methodology

A Python orchestrator chains protocol-specific capture and derivation modules. The testbed uses patched OpenSSL 3.6.0 and OpenSSH 9.9p2 for traffic generation, tshark (4.0) for packet capture, and Python (3.10) for orchestration and key derivation. All traffic flows over the loopback interface, eliminating packet loss, TCP retransmissions, and MTU fragmentation overhead. Consequently, every measured byte count represents a strict lower bound on the real-world adversary’s storage burden.

To simulate quantum key recovery, source-level patches log the ephemeral private keys a CRQC would obtain by solving the ECDLP. Each derivation module must reconstruct all session secrets exclusively from the PCAP and this simulated quantum output. We verify the reconstruction in two layers: a byte-for-byte comparison against the ground-truth keylog (captured via the standard SSLKEYLOGFILE environment variable for TLS/QUIC and internal state extraction for SSH), followed by tshark decryption of the application data to prove full compromise.

### 4.2 TLS 1.2

#### Key Exchange

TLS 1.2 [53] derives session keys from a pre-master secret via the TLS Pseudorandom Function (PRF). Vulnerability to HN-DL depends entirely on the key-exchange family. In *RSA key transport*, the client encrypts a random pre-master secret under the server’s RSA public key; because no ephemeral material is involved, obtaining the private key decrypts every session that ever used it. In *ephemeral DH* (DHE/ECDHE), fresh one-time key pairs provide forward secrecy against classical adversaries, but a CRQC can solve the discrete logarithm for each recorded exchange. TLS 1.3 removed all non-forward-secret key exchanges by design [55].

#### Testbed Attack

We target the static RSA key transport mode, where no ephemeral exchange protects the session. The Python derivation module extracts the encrypted pre-master secret from the PCAP, decrypts it via PKCS#1 v1.5, and derives all session keys through the TLS 1.2 PRF. The derived master secret matches the SSLKEYLOGFILE ground truth in every run, and tshark decrypts the payload, confirming full retrospective decryption from a single compromised key.

### 4.3 TLS 1.3

#### Key Schedule

TLS 1.3 [55] eliminates static RSA key transport; the server’s certificate key is used solely for authentication, never for key encapsulation. The entire key schedule relies on chained HMAC-based Extract-and-Expand Key Derivation Function (HKDF) operations [55, 36]: EarlySecret incorporates a PSK (or zero), HandshakeSecret mixes in the ephemeral shared secret , and MasterSecret yields the application traffic keys (Appendix A). Because every step is deterministic once and the plaintext transcript are known, the primary HN-DL vector is the recovery of via a CRQC.

This deterministic nature extends through the protocol’s lifecycle features. KeyUpdate derives each new traffic secret from its predecessor via a single HKDF expansion [55]; because no new randomness enters the derivation, recovering the initial from the handshake exposes every subsequent symmetric epoch. Similarly, after a full handshake, peers may derive per-ticket PSKs from the Resumption Master Secret (Appendix A.1). Resumed connections proceed either in PSK-DHE mode (which introduces a fresh ECDHE exchange, preserving forward secrecy) or pure PSK mode (which enables 0-RTT data with no new exchange). Consequently, breaking one session’s ECDHE not only compromises its immediate traffic but transitively exposes all subsequent 0-RTT and pure-PSK sessions relying on its cascade of resumption tickets.

#### Testbed Attack

For 1-RTT connections, the derivation module computes from a simulated-quantum ephemeral key and executes the full RFC 8446 key schedule. All four traffic secrets correctly match the ground truth. For 0-RTT resumption, the pipeline successfully recovers the PSK from a prior session’s derived Resumption Master Secret and generates the early traffic secret for the resumed session. The result exactly matches the ground truth, empirically confirming that a single ECDHE compromise unravels the entire pure-PSK resumption chain.

### 4.4 QUIC

#### Key Exchange

QUIC [31] carries the TLS 1.3 handshake inside its own transport layer [63]. The ClientHello and ServerHello travel in QUIC Initial packets (encrypted with keys derived from the observable Destination Connection ID), while subsequent handshake messages travel in QUIC Handshake packets (encrypted with the handshake traffic secrets). Because the underlying key schedule is identical to TLS 1.3, the HN-DL vulnerability profile is unchanged: recovery of a single ephemeral private key suffices to reconstruct all session secrets. At the transport layer, UDP framing and cleartext connection IDs produce small constant-factor adjustments in storage overhead (Section 5) but do not alter the core cryptographic vulnerability.

#### Testbed Attack

A patched OpenSSL demo (80 lines) links against our instrumented library and provides a QUIC server with keylog support. The Python module decrypts the QUIC Initial packets natively by deriving Initial keys from the Destination Connection ID per RFC 9001. Once the handshake payloads are recovered, the module computes and executes the standard TLS 1.3 key schedule (Appendix A). The pipeline successfully decrypts the remaining handshake and application packets, and all four derived traffic secrets match the SSLKEYLOGFILE ground truth. This confirms that QUIC’s transport-layer encryption of the handshake provides no supplementary protection against HN-DL; once the ephemeral DH problem is solved, the QUIC packet protection keys fall identically to TLS 1.3.

### 4.5 SSH

#### Key Exchange

SSH [39, 40] derives forward secrecy by design: each session performs an ephemeral ECDH exchange for the shared secret , while the host key serves strictly for authentication. The IETF has further deprecated the weakest RSA-based SSH key exchange methods [5]. The derivation is a single stage: the exchange hash binds the handshake transcript, and all six session keys follow directly [40]. Consequently, once is known, all keys are immediately derivable. A CRQC solves the ECDLP from the captured ephemeral public keys, recovers , and computes the full symmetric hierarchy.

Unlike TLS 1.3’s deterministic KeyUpdate chain, SSH supports true cryptographic rekeying. A rekey event initiates a full new Diffie-Hellman exchange, producing a fresh shared secret and exchange hash while retaining the original session identifier [40]. Because fresh ephemeral randomness is injected, each rekey epoch must be broken independently by the adversary. This isolated epoch property is exploited directly as a volumetric mitigation in Section 6.3.

#### Testbed Attack

We target the curve25519-sha256 exchange method (the OpenSSH default). Unlike TLS, SSH lacks a standardized ‘keylogfile’ export. Therefore, our ground truth relies on source-level instrumentation of the OpenSSH service daemon to explicitly export the active ephemeral secrets to a secured file during the handshake. Given the simulated-quantum derivation of the client’s ephemeral key, the Python derivation module computes and applies the RFC 4253 key derivation. All six derived symmetric keys match the instrumented ground truth, validating the full capture-to-decrypt pipeline.

### 4.6 Comparative Taxonomy

Table 1 synthesizes the vulnerability profile of each protocol and mode. We successfully validated every attack path end-to-end; recovering the underlying secret (RSA private key for TLS 1.2 RSA, ephemeral for TLS 1.3 and QUIC, plus the PSK chain for 0-RTT, ephemeral for SSH) deterministically yields the plaintext.

| Protocol / Mode | Forward | Classical | Quantum | Recovery |
|---|---|---|---|---|
| secrecy | HN-DL | HN-DL | scope | |
| TLS 1.2 (RSA) | No | Vulnerable | Vulnerable | All sessions/key |
| TLS 1.2 (DHE/ECDHE) | Yes | Resistant | Vulnerable | Per session |
| TLS 1.3 (1-RTT) | Yes | Resistant | Vulnerable | Per session |
| TLS 1.3 (KeyUpdate) | Yes | Resistant | Vulnerable | Per session† |
| TLS 1.3 (PSK-DHE) | Yes | Resistant | Vulnerable | Per session |
| TLS 1.3 (0-RTT) | No | Vulnerable | Vulnerable | Per PSK chain (0-RTT only) |
| QUIC (ECDHE) | Yes | Resistant | Vulnerable | Per session |
| SSH (ECDH) | Yes | Resistant | Vulnerable | Per exchange |
† Deterministic chain: breaking initial ECDHE exposes all KeyUpdate epochs. |

The critical variable is recovery scope. TLS 1.3’s KeyUpdate chain and PSK resumption cascade widen the blast radius of a single ECDHE compromise beyond its originating session, whereas SSH’s independent rekey exchanges confine exposure to a single epoch. Sections 5 and 6 exploit this distinction to quantify storage costs and show how configuration changes inflate the adversary’s budget.

## 5 Cost Analysis

The previous sections establish that retrospective decryption is deterministic once the ephemeral key is recovered. The remaining question is economic: can an adversary afford to maintain the resulting archives until quantum computers arrive? We assess only the at-rest storage burden. Gaining sustained access to encrypted traffic requires positioning at the right network point, whether through optical fiber taps, ISP cooperation, or state-mandated data-localization infrastructure. These upstream interception costs are operationally significant and highly variable; our model deliberately excludes them to isolate the storage baseline. We construct a byte-level storage model, validate it against testbed captures, and propagate input uncertainty through Monte Carlo simulation.

### 5.1 Per-Session Storage Model

Because secure ciphertexts are computationally indistinguishable from uniform randomness, the Shannon entropy bound dictates they can neither be meaningfully compressed nor deduplicated. The captured byte count represents an absolute, incompressible floor on the adversary’s storage budget.

To formulate the storage footprint of a session carrying bytes of application plaintext, we decompose the traffic into a static initialization phase and a data transmission phase:

| (2) |

Here, is the handshake transcript and encompasses additional session-layer setup (such as the B SSH channel multiplexing negotiation). The plaintext signal is split into discrete application records, where is the protocol’s payload capacity boundary ( B for TLS, B for SSH). Each record payload is encapsulated with a per-record framing penalty mapping the record header , the authentication tag , any requisite alignment padding , and structure bytes . Finally, the records are multiplexed across transport-layer packets, each incurring an L2/3/4 header tax of bytes (54 B for TCP, 42 B for UDP).

Recognizing that by construction, and abstracting the discrete record penalty to its expected mean , the record summation collapses into a linear upper bound:

| (3) |

This linear model separates the core payload () from the cryptographic and transport overhead (). The expected record overhead is derived analytically from the protocol specifications [55, 40]: B exactly for TLS 1.3, and B on average for SSH due to the uniform distribution of block-alignment padding. The transport term fluctuates slightly with volatile network MTU limits; however, an adversary performing continuous stream reassembly prior to archiving can discard the transport headers entirely, forcing this term to vanish. Our idealised loopback captures (Section 4.1) empirically isolate this deterministic cryptographic floor without random network inflation.

Finally, while initial handshake metrics dwarf the per-record framing, they are strictly fixed setup costs for the initial connection. Within our testbed, TLS 1.2 RSA requires a baseline B, TLS 1.3 expands to B, QUIC incorporates connection ID structures to reach B11
1
RFC 9000 mandates that the client’s first Initial datagram be padded to at least B for path MTU discovery [31], injecting B of PADDING frames outside the CRYPTO stream. Because these frames are not bound to the transcript hash, a protocol-aware adversary could strip them, reducing by . This saving is material only for ultra-short sessions; at scale, dominates., and SSH demands B to satisfy its iterative negotiation sequence. This handshake footprint () cannot be pruned, compressed, or summarized by the adversary. Because the key schedules of both TLS and SSH mathematically bind the derived session keys to a cryptographic hash of the exact, byte-for-byte handshake transcript [55, 40], any attempt to strip seemingly extraneous negotiation data will corrupt the derived keys and permanently prevent retrospective decryption.

### 5.2 Protocol Overhead

The protocol overhead ratio isolates the overhead ratio:

| (4) |

As grows, the handshake term vanishes. Under stream reassembly (Section 5.1), the transport term likewise vanishes, leaving the *framing asymptote*

| (5) |

Under maximum packing, for TCP-based protocols. QUIC, constrained to B datagrams, reaches , reflecting the higher per-datagram framing ratio inherent to UDP transport. An optimally efficient adversary could further tighten the archive by discarding AEAD authentication tags, stripping constant header fields, and performing stream reassembly. Appendix B examines this per-record reduction for each protocol and shows that the resulting differs from by less than , yielding no strategically meaningful storage advantage at scale.

At the other extreme, small payloads ( KB) push from (TLS 1.2 RSA) to (SSH), penalising the sessions most likely to carry high-value intelligence: authentication tokens, API credentials, and session keys. Because TLS record lengths appear in the cleartext header, a rational adversary can triage by both metadata and payload size.

Figure 1 validates the model against 32 loopback captures (8 payload sizes 4 protocols, including QUIC) from the testbed of Section 4.1. Below 1 KB, QUIC sits at due to UDP framing and connection-ID overhead. Beyond 100 KB, TCP-based protocols converge to –; QUIC settles near . Residuals satisfy at 100 B and beyond 1 KB.

### 5.3 Storage Economics

ITU estimates end user fixed+mobile broadband Internet traffic at approximately 8.8 ZB/year in 2025 [30]. This volume corresponds to roughly sessions per day. At this scale, nearly all traffic falls in the regime where ; storage cost is strictly bounded by raw ciphertext volume.

A 1% selective harvest requires bytes/year. Full capture demands bytes/year, historically exceeding the estimated exabyte-tier capacities of facilities like the NSA Utah Data Center [35]. However, commercial hyperscalers provide a realistic proxy for modern state capabilities: the world’s largest cloud providers now operate over a thousand hyperscale data centers globally, accounting for vast infrastructure capacity [62]. State actors have also mandated zettabyte-scale expansion directly, such as China’s 1.8 ZB 2025 national target [43] and Russia’s decentralized Yarovaya data-localization laws [59]. Forward secrecy does not reduce the storage burden; it multiplies required quantum computation. TLS 1.2 RSA requires one key recovery per server certificate, whereas TLS 1.3 and QUIC demand an independent ECDLP solution per session, and SSH requires per-session Diffie-Hellman inversion. The adversary faces a two-dimensional cost characterized by the storage footprint and the computational effort , where is the number of ephemeral keys recovered per session and is the quantum computational time required per key, itself a function of the key exchange parameter size (Section 6.3.2). Here, for baseline sessions and under fresh-DH rekeying every bytes of plaintext (Section 6).

Selective targeting optimises this two-dimensional cost by focusing on sectors where data retains value for decades: healthcare [10], government, and finance. These sessions tend to be small ( MB), pushing to 1.2–1.4 for TLS and up to 3.9 for interactive SSH. A rational adversary combines bulk capture of large transfers () with selective archiving of small, high-value sessions. Metadata surveillance is cheaper and yields significant intelligence via traffic analysis [17, 37, 23], but it cannot replace the cryptographic plaintext recovery that HN-DL targets.

Table 2 evaluates harvest fractions against commercial cloud architectures ($12.16–$14.74/TB-year [2, 26]) to establish a fully-loaded, worst-case operational bound that implicitly incorporates infrastructure overheads. This models only the passive retention phase.22
2
The capital expense of traffic interception is highly variable and tightly coupled to the adversary’s operational position. Establishing targeted backbone optical taps demands significant infrastructure investment, while state-mandated data localization (e.g., Russia’s Yarovaya Law [59]) delegates collection costs to compliant ISPs, shifting the expense rather than eliminating it. Because interception costs depend on geopolitical and infrastructural factors beyond our model’s scope, we strictly isolate our quantitative bounds to the deterministic storage mechanics.
Even under this conservative assumption, full global capture represents an USD annual retention expense, safely within the bounds of top-tier state defense budgets. This figure accounts only for storage; the upstream interception infrastructure to actually acquire traffic at that scale constitutes a separate, substantial investment.

However, dedicated state actors operating localized tape libraries push costs significantly lower. Enterprise volume pricing for HPE LTO-9 tape establishes a pure raw media capital expenditure (CapEx) floor of just $5.25/TB [28]. Modern Barium Ferrite (BaFe) magnetic tape yields a confirmed at-rest media lifespan of over 50 years with near-zero energy consumption [25]. For an adversary accumulating data over decades, this eliminates the massive recurrent capital expenditures and energy costs associated with migrating exabytes across decaying hard disk arrays. Tape provides the offline air-gapping mandated for highly classified intelligence archives. Because the media investment is a one-time capital expenditure, a state operator with deployed tape infrastructure is further insulated from the market-driven price volatility that cloud providers pass through to customers. At these rates, once an adversary has positioned itself to intercept traffic, the storage component of an HN-DL attack is economically trivial compared to the computational expense of the “Decrypt-Later” phase.

| Harvest | Daily ingest | Annual volume | Annual cost |
|---|---|---|---|
| fraction | (PB) | (EB) | ($/yr) |
| 1% | 241 | 88 | $1.1B |
| 10% | 2,411 | 880 | $11B |
| 100% | 24,110 | 8,800 | $107B |

These point estimates rest on fixed assumptions about session size, storage pricing, and traffic volume. To assess robustness, we propagate this uncertainty through a Monte Carlo simulation ( draws). Session payload follows a log-normal distribution (median 2 MB, ), spanning from small API calls ( KB) to multi-megabyte page loads consistent with HTTP Archive observations [29]. Storage unit cost is drawn uniformly from around the fully-loaded $12.16/TB-year cloud upper bound to account for vendor and tier variability. For each draw, is recomputed from the sampled payload via Eq. (4) and annual cost follows as , where is the harvest fraction, ZB/year, and the sampled cost.

Figure 2 validates these scale estimates. A 1% selective harvest anchors confidently at USD annually. Storage cost uncertainty strictly drives the variance; session-size dispersion exerts only a negligible second-order effect because dominates bulk traffic physics. Even pessimistic draws preserve the predicted scale, confirming the robustness of the USD threshold in Table 2.

An operational program must retain captured data until decryption becomes feasible. Expert surveys place Q-Day in the 2030–2040 window [44, 33], mandating a total retention span –15 years. The cumulative storage expenditure over this horizon compounds annual traffic growth against media-cost decline :

| (6) |

where is the initial annual volume and the initial unit cost. The factor captures the remaining retention obligation: data harvested in year must be stored for the years until Q-Day.

Extending our Monte Carlo simulation to project long-term exposure, we draw uniform values for traffic growth (), consistent with the compound annual growth rates reported by Cisco [14]. For storage cost evolution, the long-term trend favors declining media prices: HDD cost per gigabyte fell roughly 87% between 2009 and 2022 [4], and LTO tape capacity continues to double per generation [25]. However, AI-driven demand has sharply inflated DRAM and NAND flash prices, with secondary pressure on HDD procurement [56]; magnetic tape, produced via a distinct Barium Ferrite process, has not experienced comparable increases. We therefore model annual storage price change as , spanning a 10% annual price increase through an aggressive 20% decline. This range conservatively applies cloud pricing dynamics to all scenarios; a state operator whose hardware CapEx is already sunk faces a substantially flatter cost curve, immune to commercial price fluctuations. Over a 10-year horizon, the aggregated cost of a 1% selective harvest advances to – USD. Even under this conservative framing, where cloud-grade OpEx volatility is imposed on adversaries who may never pay it, long-term accumulation presents no insurmountable economic barrier to an advanced persistent threat.

This confirms Mosca’s inequality (1): when the required confidentiality lifetime exceeds (time to quantum availability minus migration time), capture today guarantees future compromise. For healthcare records (–50 years [10]), classified communications ( years), and financial audits ( years), the archive retains strategic value well beyond .

## 6 Defense-in-Depth

The adversary’s cost map spans two axes: the storage burden, governed by the protocol overhead ratio , and the quantum computational effort, governed by (Section 5). These axes are fundamentally asymmetric. Inflating requires every additional byte to traverse real network infrastructure; the defender pays active, continuous bandwidth and egress costs while the adversary absorbs the inflated volume passively at marginal cost. Inflating or , by contrast, is inherently adversary-facing: each additional key exchange or larger group parameter forces fresh quantum work with negligible wire overhead. Configuration strategies that operate along the quantum axis are therefore the more cost-effective degrees of freedom.

Only post-quantum cryptography (PQC) provides fundamental security. Yet, structural friction retains value as defense in depth: should a standardized PQC algorithm fail, these layers protect the resulting HN-DL window (Section 7).

All measures below are server-side configurations requiring no client modification.

### 6.1 Degrading Adversary Triage: Encrypted Client Hello (ECH)

A 1% selective harvest of global traffic is a rounding error ( USD) for a tier-one state actor, whereas absolute bulk collection imposes vast infrastructure demands (Section 5.3). To execute cheap selective harvesting, the adversary must identify high-value sessions (e.g., health-records.gov) during initial ingestion. In TLS 1.3, the primary triage selectors are the destination IP address and the cleartext Server Name Indication (SNI) extension.

Encrypted Client Hello (ECH) [54] mathematically conceals the true SNI by encrypting it under a provider public key distributed via DNS, exposing only a generic “outer” SNI on the wire. However, cryptographic cloaking is structurally insufficient if the target’s IP address remains unique. ECH depends on massive coalescence: when a target hides behind a shared Content Delivery Network (CDN) or Anycast network, the adversary only sees the outer SNI and a generic load-balancer IP. The true destination uncouples from the transport metadata.

This prevents zero-cost deterministic triage. An advanced adversary must instead apply Encrypted Traffic Analysis [23, 11], using offline machine learning classifiers on packet timing and sizing metadata to probabilistically identify targets. ECH thus degrades triage into noisy, computationally expensive filtering. It forces false positives that inflate archive volumes and false negatives that miss targets. While it cannot prevent an adversary from simply archiving the entire CDN, ECH remains a defense available today to protect small-volume cohorts from algorithmic harvesting.

### 6.2 Eliminating Legacy Exposure

Two legacy protocol features leave sessions vulnerable to retrospective decryption and should be disabled.

##### TLS 1.2 RSA key transport.

A single long-term RSA key compromise decrypts all sessions ever protected by that key. Disabling static RSA key exchange cipher suites removes this unbounded surface with zero performance penalty.

##### TLS 1.3 0-RTT early data.

0-RTT data is encrypted under a PSK with no fresh ephemeral exchange. The compromise of the originating session cascades deterministically to all subsequent 0-RTT payloads. Disabling it (ssl_early_data off) eliminates the exposure at the accepted cost of one handshake round trip.

##### Bounding PSK resumption cascades.

TLS 1.3 PSK resumption creates a transitive vulnerability: breaking one session’s ECDHE exposes all PSK-derived descendants (Section 4.3). Short ticket lifetimes (e.g., 300 s instead of 86 400 s) limit temporal exposure. Enforcing psk_dhe_ke mode ensures each resumed session introduces independent ECDHE (Section 6.3.2). Frequent rotation of Session Ticket Encryption Keys (STEKs) severs the resumption chain entirely.

### 6.3 Multiplying Quantum Friction: Rekeying

Rekeying targets the quantum axis. Each independent DH exchange forces a fresh run of Shor’s algorithm with negligible storage impact (2–3 KB per rekey). This mechanism elevates the scarcest adversary resource: quantum computation time. As established in Section 5, for a session of length , if rekeying occurs every bytes, the adversary must solve independent instances of the discrete logarithm problem. For full transcript recovery, this instance multiplier is .

This generalizes to a *partial-decryption adversary* requiring only bytes of target plaintext (e.g., initial authentication tokens). The effective quantum multiplier becomes

| (7) |

which collapses to whenever . Figure 3 maps this dynamic. To protect credential-style targets (), the threshold must be driven down to , a regime where handshake overhead rivals the payload itself.

#### 6.3.1 SSH RekeyLimit

SSH supports true in-band ephemeral rekeying: a SSH_MSG_KEXINIT triggers a full Diffie-Hellman exchange within the existing TCP connection, producing a fresh shared secret that constitutes an independent quantum problem. The configurable RekeyLimit parameter defines a nominal plaintext threshold (). However, OpenSSH’s internal implementation bounds this limit based on the total size of encrypted transport packets transmitted (which includes headers, MACs, and padding), rather than bare application payload. Because typical SSH payloads are highly fragmented, each transport packet is padded heavily before encryption. Consequently, the application payload actually transmitted before a rekey triggers is significantly larger than the configured limit; in practice, KB results in an effective payload threshold of KB. This dynamic is empirically validated using the testbed (Section 4.1), sweeping four RekeyLimit parameters (64 KB–10 MB) across five payloads (1 KB–5 MB, 25 captures).

Figure 4 demonstrates this asymmetric efficiency. At a 5 MB payload, the most aggressive limit ( KB, ) imposes only a 2.1% storage penalty , while the quantum instance multiplier scales linearly.

#### 6.3.2 Quantum Cost Implications

The multiplier scales aggregate quantum workload regardless of the per-instance computational cost . Solving 256-bit ECDLP currently demands Toffoli gates across logical qubits, placing in the hours-to-days regime [57, 27]. Selecting larger group parameters inflates independently: Shor’s gate complexity grows superlinearly with key size, so migrating from P-256 to P-384 increases per-instance quantum cost with no measurable bandwidth penalty. The total quantum cost per session, , is therefore inflatable along two orthogonal and composable axes: rekeying frequency () and key exchange parameter size (). Even assuming an aggressive future h on the current P-256 curve, enforcing an SSH rekey interval of 64 KB () extends full transcript decryption latency from an hour to nearly two days.

TLS 1.3 has no equivalent mid-stream mechanism. Its KeyUpdate message derives each new traffic secret from its predecessor via a single HKDF expansion with no fresh randomness (RFC 8446 §7.2); recovering the initial handshake secret therefore exposes every subsequent epoch, leaving regardless of session length. The only alternative is PSK-DHE session resumption, where each resumed connection performs a fresh ECDHE exchange. Reusing the testbed (Section 4.1), per-resumption overhead was measured over chains ( B, B, zero variance), and 15 data-transfer captures across three intervals ( B) confirmed exactly (Figure 4). PSK-DHE rotation thus achieves the same cryptographic scaling as SSH rekeying. The critical difference is transport cost: SSH injects fresh key material inside an existing TCP connection in a single round trip, whereas TLS 1.3 requires establishing a new TLS connection (and therefore a new TCP connection and handshake) for every interval. At aggressive rekey thresholds this latency penalty is prohibitive, making rapid rotation a theoretical bound rather than a viable engineering solution. QUIC inherits the same limitation; its key update (RFC 9001 §6) uses an identical deterministic HKDF chain. The Extended Key Update drafts for TLS [64] and QUIC [58] eliminate this limitation by injecting a fresh Diffie-Hellman exchange into the live session, re-seeding the key schedule with independent entropy and restoring the -scaling that SSH already provides.

### 6.4 The Limits of Storage Inflation: Record Padding

Because raw ciphertext dictates storage volume, inflating protocol overhead mathematically increases the adversary’s burden. RFC 8446 permits padding TLS 1.3 records with zero bytes before AEAD encryption. IND-CPA security forces the harvester to archive every byte.

For block size , a record of plaintext length bytes pads to the next multiple of . The encrypted wire length is:

| (8) |

where B is the header and B the AEAD tag.

This model is empirically validated using the testbed (Section 4.1), sweeping five padding block sizes ( B) across eight payloads (100 B–1 MB, 40 captures). As shown in Figure 5, for 100 B sessions, maximum padding inflates from to .

Massive bandwidth padding is economically mismatched against a state-actor threat model. Every padded byte must traverse real network infrastructure: the defender pays active bandwidth and egress costs in proportion to the inflation, while the state adversary absorbs the volume passively via optical tape arrays. This structural asymmetry is inherent to the axis; storage inflation penalizes both sides, favoring the party with lower marginal cost per byte. Quantum-axis inflation (, ) does not share this limitation. Padding therefore serves primarily as an academic upper bound, while rekeying and key-size selection offer more cost-effective defensive leverage.

## 7 Discussion

NIST finalized its primary post-quantum key encapsulation standard (ML-KEM) in 2024. Hybrid key exchanges combining X25519 with ML-KEM-768 are already active in production browsers and global CDNs [47, 67]. Simultaneously, the NSA mandates post-quantum capability for national security systems by 2025, culminating in exclusive use by 2035 [48].

For TLS 1.3, this migration is straightforward: hybrid algorithms integrate directly into the existing supported_groups extension. Similarly, hybrid post-quantum key exchange for SSH is under active standardization and experimentation [34].

The operational bottleneck is *crypto-agility*: the capability to rotate algorithms swiftly upon cryptanalytic compromise. Protocols that hard-code algorithms or require firmware updates (e.g., IoT, SCADA) cannot pivot within relevant timescales. For sectors where data retention spans decades (e.g., 25–50 years in healthcare [10]), Mosca’s inequality dictates that migration deadlines have already passed. Forward secrecy’s limits are absolute: once encrypted traffic transmits, the sender loses cryptographic control over its lifespan. PQC migration arrests future accumulation but cannot rewrite the past.

This irreversibility mandates a defensive triage. Data with confidentiality requirements exceeding the PQC horizon (state secrets, genome records) demands immediate migration. Data whose sensitivity decays rapidly (session cookies, ephemeral messaging) may tolerate delay. The models in Section 5 govern this prioritization: quantifies the storage resource the adversary has already committed, while projects the required quantum effort for future decryption.

The measures evaluated in Section 6 do not cure HN-DL; every classical key exchange remains fundamentally broken by Shor’s algorithm. Their value is defense in depth along the adversary’s cost axes. As Section 6 establishes, the quantum axis () is inherently adversary-facing, while storage inflation () penalizes both sides. The quantum axis is therefore the superior defensive degree of freedom, though collapses when the adversary targets only prefix secrets.

A critical protocol asymmetry constrains this strategy. SSH supports in-band ephemeral rekeying mid-stream (2–3 KB overhead per rekey), but TLS 1.3 (over 93% of connections [66]) and QUIC lack an equivalent deployed mechanism: KeyUpdate is deterministic (), and achieving requires a new connection (Section 6.3.2). The Extended Key Update drafts [64, 58] would remove this constraint, but they have not yet reached production; the quantum cost axis therefore remains unreachable for the protocols that carry the majority of Internet traffic.

Our storage taxonomy assumes a passive network adversary with sustained access to full sessions. Constrained collection strategies (metadata-only retention or statistical packet sampling) face different economic realities decoupled from . Active endpoint compromise bypasses the HN-DL model entirely. The mechanism by which the adversary first gains access to encrypted traffic, whether through backbone taps, ISP cooperation, or data-center presence, falls outside our scope but remains an operationally significant prerequisite [52, 15].

Our cost model deliberately adopts the adversary’s worst case. The $12.16/TB-year cloud reference price is a fully loaded operational figure that bundles hardware amortization, personnel, electricity, cooling, and geographic redundancy. A state actor operating dedicated tape libraries pays none of these recurring charges; the dominant expense is a one-time media CapEx ($5.25/TB for LTO-9 [28]) whose marginal retention cost reduces to floor space and minimal power. Recent AI-driven demand has inflated DRAM and NAND flash prices, with secondary pressure on HDD procurement [56]. Cloud providers absorb and pass through these spikes, widening the tail in our Monte Carlo model. An adversary whose archival hardware is already deployed does not see these price movements; the investment is already paid. Our estimates therefore represent an upper envelope; the true retention cost for a dedicated state program is likely lower and substantially more stable than any scenario our simulation samples.

## 8 Conclusion

Harvest-now, decrypt-later is not a speculative risk: national security agencies warn that adversaries may already be stockpiling ciphertext for future quantum decryption [24, 46]. This paper quantifies HN-DL feasibility across TLS 1.2, TLS 1.3, QUIC, and SSH, demonstrating that retro-decryption is perfectly deterministic once the ephemeral key collapses.

Our overriding finding is economic: once an adversary can access encrypted traffic, retaining it is trivial. Even under a conservative, fully loaded commercial cloud upper bound, storing a 1% global harvest costs only USD per year; dedicated tape archives push the raw media cost lower still. Monte Carlo projection over a 10-year retention horizon confirms this scale even under a 10% annual price increase, itself a cloud-only ceiling that overstates costs for state actors with sunk infrastructure CapEx, placing cumulative expenditure at – USD. Gaining that access, whether through backbone fiber taps, ISP mandates, or data-center presence, remains a separate and operationally significant prerequisite that this work deliberately excludes.

The adversary’s cost map exposes two defensive axes with fundamentally different economics. Inflating (record padding) penalizes both sides proportionally; every additional byte must traverse real network infrastructure, making storage-axis inflation structurally self-harming. Inflating the quantum axis is inherently adversary-facing: aggressive rekeying multiplies required Shor instances (), and larger key exchange parameters inflate per-instance cost (), both with negligible wire overhead. ECH further degrades metadata triage, forcing affordable selective harvesting into unaffordable bulk collection. Administrators must concurrently deprecate non-forward-secret modes (TLS 1.2 RSA, TLS 1.3 0-RTT) that expose entire session histories to a single key compromise.

Permanent defense requires completing the migration toward post-quantum key encapsulation (ML-KEM). The accumulated archive of pre-quantum ciphertext remains an unavoidable liability, and delay in transition expands this exposure daily. The full simulation pipeline and experimental artifacts are released as open-source software [9].

Several open problems remain. TLS 1.3 and QUIC remain locked at ; the Extended Key Update drafts [64, 58] would unlock the quantum cost axis, but deployment has not begun. Our storage asymptote was validated via loopback captures; real-network MTU fragmentation remains a natural extension. The economics of partial PQC deployment also deserve study: because TLS and SSH negotiate key exchange parameters in cleartext, an adversary can discard quantum-resistant sessions and concentrate harvesting on the shrinking classical remainder, an efficiency gain that current triage models do not capture.

## Appendix A TLS 1.3 Derivation Details

Once the ECDHE shared secret is known, the TLS 1.3 key schedule [55, 36] is a deterministic chain: every handshake and application traffic secret follows without additional randomness, computable from the captured transcript alone. This appendix documents two transcript hash pitfalls encountered during offline reconstruction of the key schedule from captured traffic. Both produce silently incorrect keys: HKDF returns output regardless of input correctness, so the error surfaces only when verification against ground truth fails.

### A.1 Session Resumption and PSK Cascade

After a full handshake, the server issues NewSessionTicket messages. Each ticket carries a ticket_nonce bound to a PSK derived from the Resumption Master Secret [55].

Correct offline reconstruction requires careful attention to the transcript hash boundary. The application traffic secrets bind to , the transcript through Server Finished. The res master label, however, extends one message further: it binds to , including Client Finished. In a live TLS stack this distinction is invisible because the running hash accumulates messages as they arrive. In offline reconstruction from a PCAP, both hashes are computed manually; reusing the shorter form for res master yields a wrong Resumption Master Secret and silently breaks decryption of every resumed session in the PSK chain.

The HN-DL implication is a cascade: breaking one session’s ECDHE exchange recovers its MasterSecret, its Resumption Master Secret, and every PSK derived from it. Any resumed session that uses one of those PSKs in pure-PSK mode becomes retroactively decryptable. PSK-DHE mode is not affected: the HandshakeSecret incorporates a fresh ephemeral (EC)DHE shared secret, so the adversary must also solve the discrete logarithm for the resumed session’s ephemeral keys.

### A.2 0-RTT Early Data

0-RTT early data is encrypted under keys derived solely from a prior session’s PSK, without a fresh ECDHE exchange [55]. Because no fresh ephemeral secret enters the early key schedule, the confidentiality of 0-RTT data is retroactively broken by a single ECDHE compromise anywhere in the PSK chain; this is inherent to the protocol design (RFC 8446, §E.1.3).

A second transcript hash pitfall arises here. The PSK binder is a MAC proving knowledge of the PSK, so it cannot include itself in its own input; RFC 8446 §4.2.11.2 therefore computes it over a *truncated* ClientHello that excludes the binders list. The early traffic secret, however, uses the *full* ClientHello including the binders (RFC 8446 §7.1). An implementer who reuses the truncated form for traffic key derivation obtains silently incorrect early traffic keys.

## Appendix B Minimal-Archive Analysis

An adversary could reduce the data-phase overhead by stripping per-record fields not required for retrospective decryption.

##### AEAD tags.

Authentication tags are not inputs to the decryption function. AES-GCM decrypts via AES-CTR on the ciphertext body independently of the GHASH tag [41], and ChaCha20 produces its keystream independently of the Poly1305 tag [49]. All 16-byte tags are therefore unconditionally strippable. Beyond tags, each protocol imposes structural constraints that prevent further reduction.

##### TLS 1.3.

Each record carries a five-byte cleartext header followed by the AEAD ciphertext [55]. The first three bytes are constant (0x17 03 03) and reconstructible; the two-byte length field is needed for record boundaries. The nonce is implicit (sequence number write_iv; RFC 8446, §5.3), and the inner content type is encrypted inside the payload. Result: B vs. B.

##### SSH (chacha20-poly1305).

The Binary Packet Protocol [40] frames each packet with a 4-byte packet_length encrypted under (needed as boundary delimiter), followed by padding_length, payload, and random padding (averaging 7.5 B for 8-byte alignment), all encrypted under . Padding and payload are indistinguishable without decryption, so the entire ciphertext must be retained; only the 16-byte Poly1305 tag is strippable. Result: B vs. B.

##### QUIC.

1-RTT short-header packets [31] contain a header-protected flags byte (Key Phase, Packet Number Length), a Destination Connection ID (typically 8 B, needed for demultiplexing), and a Packet Number (typically 2 B, needed for the AEAD nonce; RFC 9001, §5.3). All three are essential; only the 16-byte tag is strippable. Result: B vs. B.

##### Impact.

Table 3 summarises the achievable savings. The maximum difference is (QUIC) and below for TCP-based protocols, confirming that per-record stripping yields no strategically meaningful storage advantage.

| Protocol | ||||
|---|---|---|---|---|
| TLS 1.3 | 22 B | 3 B | 1.0013 | 1.0002 |
| SSH | 28.5 B | 12.5 B | 1.0009 | 1.0004 |
| QUIC | 27 B | 11 B | 1.020 | 1.008 |

## Acknowledgment

This work was supported by the Spanish Government through the grant DIstributed Smart Communications with Verifiable Energy-optimal Yields (DISCOVERY), PID2023-148716OB-C33, funded by MICIU/AEI/10.13039/501100011033. It was also supported by the Comunidad de Madrid through the grant “RAMONES-CM”, TEC-2024/COM-504.

## References

- [1] (2025)AWS application and network load balancers now support post-quantum key exchange for TLS(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §1.
- [2] (2026)Amazon S3 pricing(Website) Note: S3 Glacier Deep Archive at $0.00099/GB-month. Accessed: 2026-02-25 External Links: Link Cited by: §5.3.
- [3] (2024)iMessage with PQ3: the new state of the art in quantum-secure messaging at scale(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §1.
- [4] (2022)Hard drive cost per gigabyte(Website) Note: Accessed: 2026-02-27 External Links: Link Cited by: Figure 2, §5.3.
- [5] (2022) Key Exchange (KEX) Method Updates and Recommendations for Secure Shell (SSH). Request for Comments, RFC Editor. Note: RFC 9142 External Links: Document, Link Cited by: §4.5.
- [6] (2025) Post-quantum cryptographic analysis of ssh. In 2025 IEEE Symposium on Security and Privacy (SP), pp. 595–613. Cited by: §2.2.
- [7] (2014) Multi-ciphersuite security of the secure shell (ssh) protocol. In Proceedings of the 2014 ACM SIGSAC Conference on Computer and Communications Security, pp. 369–381. Cited by: §2.2, §2.2.
- [8] (2024) Formal verification of the pqxdhpost-quantum key agreement protocol for end-to-end secure messaging. In 33rd USENIX Security Symposium (USENIX Security 24), pp. 469–486. Cited by: §2.2.
- [9] (2026) HN-DL: harvest now, decrypt later simulation. Note: https://github.com/perlab-uc3m/hndl-dev Cited by: §1, §8.
- [10] (2023) Cost benefit analysis of implementing quantum safe security in healthcare clouds. Note: Preprint Cited by: §5.3, §5.3, §7.
- [11] (2014) A systematic approach to developing and evaluating website fingerprinting defenses. In Proceedings of the 2014 ACM SIGSAC conference on computer and communications security, pp. 227–238. Cited by: §2.2, §6.1.
- [12] (2016) Report on post-quantum cryptography. Vol. 12, US Department of Commerce, National Institute of Standards and Technology …. Cited by: §2.1, §2.1, §3.
- [13] (2017) Website fingerprinting defenses at the application layer. Proceedings on Privacy Enhancing Technologies. Cited by: §2.2.
- [14] (2020) Cisco annual internet report (2018–2023). Technical report Cisco Systems. Note: Accessed: 2026-02-23 External Links: Link Cited by: Figure 2, §5.3.
- [15] (2013) Liberty and security in a changing world: report and recommendations of the President’s Review Group on Intelligence and Communications Technologies. Technical report The White House. Note: Accessed: 2026-02-23 External Links: Link Cited by: §1, §3, §7.
- [16] (2017) A comprehensive symbolic analysis of tls 1.3. In Proceedings of the 2017 ACM SIGSAC conference on computer and communications security, pp. 1773–1788. Cited by: §2.2.
- [17] (2006) The economics of mass surveillance and the questionable value of anonymous communications.. In WEIS, Cited by: §2.3, §5.3.
- [18] (2024)Annual report 2024(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §1.
- [19] (1999) How to forget a secret. In Annual Symposium on Theoretical Aspects of Computer Science, pp. 500–509. Cited by: §2.2.
- [20] (2021) A cryptographic analysis of the tls 1.3 handshake protocol. Journal of Cryptology 34 (4), pp. 37. Cited by: §2.2.
- [21] (2012) Peek-a-boo, i still see you: why efficient traffic analysis countermeasures fail. In 2012 IEEE symposium on security and privacy, pp. 332–346. Cited by: §2.2.
- [22] (2015) Quantum safe cryptography and security: an introduction, benefits, enablers and challenges. White Paper Technical Report 8, European Telecommunications Standards Institute. Note: 1st edition, June 2015. Accessed: 2026-02-23 Cited by: §2.1.
- [23] (2019) Encrypted traffic analysis. Technical report ENISA. Note: Accessed: 2026-02-23 Cited by: §2.3, §5.3, §6.1.
- [24] (2024) Position paper on quantum key distribution. Technical report ANSSI and BSI and NLNCSA and Swedish Armed Forces. Note: Joint position paper. Accessed: 2026-02-23 Cited by: §3, §8.
- [25] (2024) TAPE: new game, new rules – 2024 market update. White Paper Horison Information Strategies. External Links: Link Cited by: §5.3, §5.3.
- [26] (2026)Cloud storage pricing(Website) Note: Archive Storage at $0.0012/GB-month (single region). Accessed: 2026-02-25 External Links: Link Cited by: §5.3.
- [27] (2020) Improved quantum circuits for elliptic curve discrete logarithms. In International conference on post-quantum cryptography, pp. 425–444. Cited by: §6.3.2.
- [28] (2024) HPE lto-9 ultrium 45tb rw data cartridge (q2079a) technical specifications. Technical report HPE Storage Media Division. Note: Native capacity 18TB; Volume pricing observed at $1,889.71 for 20 cartridges ($5.25/TB) External Links: Link Cited by: §5.3, §7.
- [29] (2024)Page weight report(Website) Note: Median desktop page weight 2.3 MB (2024). Accessed: 2026-02-23 External Links: Link Cited by: §5.3.
- [30] (2025)Measuring digital development: facts and figures 2025(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §5.3.
- [31] (2021) QUIC: A UDP-Based Multiplexed and Secure Transport. Request for Comments, RFC Editor. Note: RFC 9000 External Links: Document, Link Cited by: Appendix B, §4.4, footnote 1.
- [32] (2025) PARROT: portable android reproducible traffic observation tool. arXiv preprint arXiv:2509.09537. Cited by: §2.2.
- [33] (2025) Harvest-now, decrypt-later: a temporal cybersecurity risk in the quantum transition. In Telecom, Vol. 6, pp. 100. Cited by: §1, §2.1, §3, §5.3.
- [34] (2020) Post-quantum public key algorithms for the Secure Shell (SSH) protocol. Internet-Draft Technical Report draft-kampanakis-curdle-pq-ssh-00, Internet Engineering Task Force, Internet Engineering Task Force. Note: Work in Progress External Links: Link Cited by: §7.
- [35] (2014)Attacks on the press: surveillance and the Utah data center(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §2.3, §5.3.
- [36] (2010) HMAC-based Extract-and-Expand Key Derivation Function (HKDF). Request for Comments, RFC Editor. Note: RFC 5869 External Links: Document, Link Cited by: Appendix A, §4.3.
- [37] (2013) Making sense from snowden: what’s significant in the NSA surveillance revelations. IEEE Security & Privacy 11 (4), pp. 54–63. External Links: Document, Link Cited by: §1, §3, §5.3.
- [38] (2025) A formal analysis of apple’s imessagepq3 protocol. In 34th USENIX Security Symposium (USENIX Security 25), pp. 5015–5034. Cited by: §2.2.
- [39] (2006) The Secure Shell (SSH) Protocol Architecture. Request for Comments, RFC Editor. Note: RFC 4251 External Links: Document, Link Cited by: §4.5.
- [40] (2006) The Secure Shell (SSH) Transport Layer Protocol. Request for Comments, RFC Editor. Note: RFC 4253 External Links: Document, Link Cited by: Appendix B, §4.5, §4.5, §5.1, §5.1.
- [41] (2008) An Interface and Algorithms for Authenticated Encryption. Request for Comments, RFC Editor. Note: RFC 5116 External Links: Document, Link Cited by: Appendix B.
- [42] (2026)Azure blob storage pricing(Website) Note: Archive tier pricing (pay-as-you-go). Accessed: 2026-02-23 External Links: Link Cited by: §2.3.
- [43] (2023) Action plan for the high-quality development of computing power infrastructure. Technical report Center for Security and Emerging Technology (CSET), Georgetown University. Note: Translated by Etcetera Language Group, Inc. Target of 1,800 exabytes of national storage capacity by 2025. External Links: Link Cited by: §5.3.
- [44] (2024) Quantum threat timeline report 2024. Technical report Global Risk Institute. Note: Accessed: 2026-02-23 External Links: Link Cited by: §2.1, §3, §5.3.
- [45] (2018) Cybersecurity in an era with quantum computers: will we be ready?. IEEE Security & Privacy 16 (5), pp. 38–41. Cited by: §2.1, §3.
- [46] (2022)What is Post-Quantum Cryptography?(Website) Note: Accessed 2025-10-02 External Links: Link Cited by: §1, §8.
- [47] (2024) Module-lattice-based key-encapsulation mechanism standard. Federal Information Processing Standards Publication Technical Report 203, NIST. External Links: Document, Link Cited by: §1, §7.
- [48] (2022) Announcing the Commercial National Security Algorithm Suite 2.0. Technical report National Security Agency, Cybersecurity Directorate. Note: Accessed: 2026-02-23 Cited by: §3, §7.
- [49] (2018) ChaCha20 and Poly1305 for IETF Protocols. Request for Comments, RFC Editor. Note: RFC 8439 External Links: Document, Link Cited by: Appendix B.
- [50] (2020) Benchmarking post-quantum cryptography in tls. In International Conference on Post-Quantum Cryptography, pp. 72–91. Cited by: §2.2.
- [51] (2014) Report on the telephone records program conducted under section 215 of the USA PATRIOT Act and on the operations of the Foreign Intelligence Surveillance Court. Technical report Privacy and Civil Liberties Oversight Board. External Links: Link Cited by: §3.
- [52] (2023) Report on the surveillance program operated pursuant to section 702 of the foreign intelligence surveillance act. Technical report Privacy and Civil Liberties Oversight Board. Note: Accessed: 2026-02-23 External Links: Link Cited by: §1, §2.3, §3, §7.
- [53] (2008) The Transport Layer Security (TLS) Protocol Version 1.2. Request for Comments, RFC Editor. Note: RFC 5246 External Links: Document, Link Cited by: §4.2.
- [54] (2025) TLS Encrypted Client Hello. Internet-Draft Technical Report draft-ietf-tls-esni-25, Internet Engineering Task Force, Internet Engineering Task Force. Note: Work in Progress External Links: Link Cited by: §6.1.
- [55] (2018) The Transport Layer Security (TLS) Protocol Version 1.3. Request for Comments, RFC Editor. Note: RFC 8446 External Links: Document, Link Cited by: §A.1, §A.2, Appendix A, Appendix B, §4.2, §4.3, §4.3, §5.1, §5.1.
- [56] (2025)The AI frenzy is driving a memory chip supply crisis(Website) Note: Accessed: 2026-02-27 External Links: Link Cited by: Figure 2, §5.3, §7.
- [57] (2017) Quantum resource estimates for computing elliptic curve discrete logarithms. In International Conference on the Theory and Application of Cryptology and Information Security, pp. 241–270. Cited by: §6.3.2.
- [58] (2026) Extended Key Update for QUIC. Internet-Draft Technical Report draft-ietf-quic-extended-key-update-02, Internet Engineering Task Force, Internet Engineering Task Force. Note: Work in Progress External Links: Link Cited by: §2.2, §6.3.2, §7, §8.
- [59] (2016)Federal laws №374-fz and №375-fz (yarovaya law)(Website) Note: Mandatory state-directed telecommunications data retention. Cited by: §5.3, footnote 2.
- [60] (2025)Quantum-safe security: Progress towards next-generation cryptography(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §1.
- [61] (2020) Post-quantum tls without handshake signatures. In Proceedings of the 2020 ACM SIGSAC conference on computer and communications security, pp. 1461–1480. Cited by: §2.2.
- [62] (2025)Hyperscale data center count hits 1,136; average size increases; US accounts for 54% of total capacity(Website) Note: Accessed: 2026-02-25 External Links: Link Cited by: §5.3.
- [63] (2021) Using TLS to Secure QUIC. Request for Comments, RFC Editor. Note: RFC 9001 External Links: Document, Link Cited by: §4.4.
- [64] (2026) Extended Key Update for Transport Layer Security (TLS) 1.3. Internet-Draft Technical Report draft-ietf-tls-extended-key-update-09, Internet Engineering Task Force, Internet Engineering Task Force. Note: Work in Progress External Links: Link Cited by: §2.2, §6.3.2, §7, §8.
- [65] (2026)The quantum era is coming. Are we ready to secure it?(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §1.
- [66] (2024)The state of the post-quantum Internet(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §2.2, §7.
- [67] (2025)State of the post-quantum Internet in 2025(Website) Note: Accessed: 2026-02-23 External Links: Link Cited by: §1, §7.