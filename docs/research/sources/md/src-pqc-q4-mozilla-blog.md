# Accelerating our post-quantum transition

Mozilla’s cryptography engineering team has been focused on preparing for cryptanalytic advances and for the post-quantum transition.

Based on recent news that the U.S. National Security Agency is advising an “immediate transition” to post-quantum cryptography following “recent discoveries that impact the security of some cryptographic systems currently in use”, we are accelerating our post-quantum deployment timeline and taking interim measures to protect our users today.

The nature of the discoveries has not been disclosed to Mozilla, but we understand there has been a substantial advance in classical cryptanalysis of at least one widely deployed public-key cryptosystem.

## How “immediate”

A joint statement from NSA and other US agencies notes that the cryptanalytic advances “do not present an immediate and widespread threat.”

While we do not want to speculate on the exact form of the threat, Mozilla’s cryptography engineering team assumes at least one widely deployed asymmetric cryptosystem could now be within reach of well-resourced state actors. Such a capability would present an “immediate but narrow threat” to high-value targets.

Weakening cryptosystems is not unheard of. Early versions of TLS used RSA with 512-bit keys, which was considered acceptable at the time. As computing capabilities and cryptanalytic insight have grown, so has the minimum acceptable key size, increasing to 1024-bits in 2012 and again to 2048-bits in 2014. Now, much as frontier models have rapidly increased the pace of cybersecurity research, they have brought the same to cryptanalysis.

## What we’ve already done

Firefox has supported post-quantum encryption in TLS since October 2024 and 52% of all Firefox-initiated TLS handshakes are already protected. Wider use is limited by a lack of support from some web servers, which have yet to deploy these algorithms.

Firefox uses formally verified implementations of the post-quantum algorithms ML-KEM and ML-DSA. Formally verified cryptography gives a high level of assurance against implementation bugs, which is particularly important when deploying new cryptosystems.

Mozilla has long invested in systems that let us respond quickly to incidents. In the context of attacks on specific high-value keys, Mozilla’s support for Certificate Transparency makes it challenging for adversaries to use the key without detection. Mozilla’s CRLite and OneCRL certificate revocation systems greatly narrow the window in time in which a compromised signing key could be used. These systems allowed us to protect Firefox users within 3 hours of disclosure of last month’s eMudhra incident.

Mozilla also uses cryptography in various other Firefox components, for example, to verify new updates to Firefox or to authenticate downloaded addons. We predominantly use P-384 and RSA-4096. These algorithms are not believed to be at immediate risk from the latest advance, but still need to be migrated as part of our post-quantum transition.

## What we’re doing

When Firefox connects to a TLS server, it advertises support for a wide range of key exchange mechanisms and offers both hybrid post-quantum (X25519MLKEM768) and classical (P-256, X25519) key shares. We’ll be reconfiguring the key shares Firefox offers. We will continue to prefer X25519MLKEM768 where possible, but promote the use of the stronger P-384 elliptic curve ahead of X25519 and P-256 where hybrid PQ is unavailable.

Support for post-quantum authentication in TLS landed in Firefox last month and is usable by organizations running private certificate infrastructures. As yet, there are no publicly trusted post-quantum certificate authorities. We believe that Merkle Tree Certificates are the right path forward for post-quantum authentication on the web. We will have more details to share on our post-quantum authentication roadmap in coming weeks.

In parallel, we are evaluating interim mitigations to move away from weaker cryptosystems like P-256 in the Web PKI. The majority of intermediate and root certificates already use stronger algorithms like P-384 and RSA-4096. For those few that use weaker algorithms, we will coordinate with the affected certification authorities before sharing a plan.

Some of the cryptography used in some Firefox components does still use weaker algorithms like P-256, Curve25519, or RSA-2048. We’re looking at whether to transition to stronger classical algorithms like P-384 or RSA-4096 as an interim measure, or focus on a direct migration to the post-quantum algorithms.

## What we want others to do

Securing Firefox and other browsers with post-quantum cryptography is only half the battle. A connection is only as secure as its weakest endpoint and we need website operators to do their part.

In particular, we need more website operators to deploy support for post-quantum encryption in TLS. X25519MLKEM768 has been available in Firefox since 2024 and is widely available in server software. Enabling support for this is critical to protecting users against ‘Harvest Now, Decrypt Later’ attacks enabled by quantum computers or further advances in classical cryptanalysis.

Where support for X25519MLKEM768 cannot be deployed, we recommend enabling the use of P-384 for key exchange in TLS. This is supported even by servers limited to TLS 1.2 and may offer better protection in the interim.

For certificates, post-quantum options are not presently available. Server operators can prepare for a transition by supporting automated certificate lifecycle systems like ACME. These ensure that websites can get new certificates when they need them, without requiring manual intervention from overworked staff, and also enable quicker responses to future incidents impacting the Web PKI.