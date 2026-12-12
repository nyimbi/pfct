# OpenSSL 3.5 Series Release Notes

The major changes and known issues for the 3.5 branch of the
OpenSSL toolkit are summarised below. The contents reflect the current
state of the `NEWS`

file inside the
git repository.

More details can be found in the ChangeLog.

## Major changes between OpenSSL 3.5.9 and OpenSSL 3.5.10 [1 Dec 2026]

OpenSSL 3.5.10 is a security patch release. The most severe CVE fixed in this release is Low.

This release incorporates the following bug fixes and mitigations:

-
Fixed out-of-bounds read in TLS 1.3 key-share processing with Suite B flag. (CVE-2026-35190)

-
Fixed unbounded out-of-order fragment reassembly in QUIC streams. (CVE-2026-84785)

-
Fixed possible NULL dereference in non-SMTP DANE clients. (CVE-2026-84786)

-
Fixed use of uninitialized stack data in QUIC automated peer detection. (CVE-2026-88822)

-
Fixed AES-GCM-SIV AAD forgery after a zero-length incremental AAD update. (CVE-2026-88823)

-
Fixed use-after-free on retransmitted QUIC

`CRYPTO`

frames. (CVE-2026-95691) -
Fixed out-of-bounds read and incorrect IV length handling in AES-GCM-SIV. (CVE-2026-95692)

-
Fixed use-after-free in

`PEM_X509_INFO_read_bio_ex()`

on stack append failure. (CVE-2026-107493) -
Fixed unbounded QUIC

`RETIRE_CONNECTION_ID`

frame sending queue. (CVE-2026-107494) -
Fixed infinite loop in

`CMS_encrypt()`

with an EC group order of 1. (CVE-2026-107496) -
Fixed AES-SIV silently ignoring Additional Authenticated Data supplied after plaintext. (CVE-2026-120666)

-
Fixed relative CRL distribution point names rebuilt per CRL in X.509 verification. (CVE-2026-121482)

-
Fixed unbounded memory retention in QUIC server for rejected streams. (CVE-2026-124709)


## Major changes between OpenSSL 3.5.8 and OpenSSL 3.5.9 [29 Sep 2026]

OpenSSL 3.5.9 is a security patch release. The most severe CVE fixed in this release is High.

This release incorporates the following bug fixes and mitigations:

-
Fixed DTLS retransmissions of handshake messages from a stale buffer offset. (CVE-2026-84782)

-
Fixed excessive memory allocation in relative CRLDP processing. (CVE-2026-35189)

-
Fixed QUIC unvalidated amplification credit may be over-accounted. (CVE-2026-35191)

-
Fixed potential CPU DoS via O(n^2) fragment reassembly in QUIC. (CVE-2026-42772)

-
Fixed a timing side-channel leak in generic elliptic curve scalar multiplication. (CVE-2026-54872)

-
Fixed QUIC

`STREAM`

fragment metadata DoS. (CVE-2026-54873) -
Fixed non-constant-time SM2 scalar multiplication on ARM64 and RISC-V. (CVE-2026-54875)

-
Fixed out-of-bounds access after

`SSL_set_SSL_CTX()`

during a handshake. (CVE-2026-72897) -
Fixed QUIC connection-level flow control was not enforced for streams. (CVE-2026-75804)

-
Fixed a NULL pointer dereference in CMP client revocation response handling. (CVE-2026-75805)

-
Fixed an unauthenticated and undersized DTLS 1.2 AEAD record causing DoS. (CVE-2026-75806)

-
Fixed a timing side-channel in SM2 signature generation. (CVE-2026-77696)

-
Fixed an unbounded

`RETIRE_CONNECTION_ID`

backlog in QUIC stack implementation. (CVE-2026-84784) -
Fixed a bug where

`EVP_DecryptFinal()`

incorrectly reported a stale success on AES-SIV authentication failure.

This release incorporates the following potentially significant or incompatible changes:

- Changed the OpenSSL FIPS provider so that every algorithm advertised
with
`fips=yes`

property explicitly exposes a`fips-indicator`

gettable context parameter, that returns 1 for an approved operation. The absence of an indicator is no longer interpreted as approval. Algorithms advertised with`fips=no`

property, including X448MLKEM1024, remain unapproved and return 0 when they expose the indicator.

## Major changes between OpenSSL 3.5.7 and OpenSSL 3.5.8 [25 Aug 2026]

OpenSSL 3.5.8 is a security patch release. The most severe CVE fixed in this release is Moderate.

This release incorporates the following bug fixes and mitigations:

-
Fixed QUIC server being able to trigger double free when processing

`INITIAL`

packet. (CVE-2026-18798) -
Fixed heap buffer overflow in CMS key unwrapping. (CVE-2026-63072)

-
Fixed invalid pointer dereference in CMP server via crafted

`protectionAlg`

. (CVE-2026-63076) -
Fixed unbounded memory growth in QUIC server incoming channel queue. (CVE-2026-14456)

-
Fixed RPK server signature algorithm selection being able to dereference a missing certificate. (CVE-2026-14457)

-
Fixed excessive memory use buffering DTLS records for a future epoch. (CVE-2026-54874)

-
Fixed untrusted Sender DN being used as a format string in CMP response validation. (CVE-2026-63073)

-
Fixed CMP indefinite cache growth of

`extraCerts`

. (CVE-2026-63074) -
Fixed QUIC ACK-only packet retention being able to cause memory exhaustion. (CVE-2026-63075)

-
Fixed possibility of AEAD forgeries with empty ciphertext when using

`EVP_Cipher()`

. (CVE-2026-75803) -
Fixed checking of authentication tags for empty ciphertexts for AEAD ciphers in CCM cipher mode.


## Major changes between OpenSSL 3.5.6 and OpenSSL 3.5.7 [9 Jun 2026]

OpenSSL 3.5.7 is a security patch release. The most severe CVE fixed in this release is High.

This release incorporates the following bug fixes and mitigations:

-
Fixed heap use-after-free in

`PKCS7_verify()`

. (CVE-2026-45447) -
Fixed CMS

`AuthEnvelopedData`

processing may accept forged messages. (CVE-2026-34182) -
Fixed unbounded memory growth in the QUIC

`PATH_CHALLENGE`

handler. (CVE-2026-34183) -
Fixed NULL pointer dereference in QUIC server initial packet handling. (CVE-2026-42764)

-
Fixed AES-OCB IV ignored on

`EVP_Cipher()`

path. (CVE-2026-45445) -
Fixed possible heap buffer overflow in ASN.1 multibyte string conversion. (CVE-2026-7383)

-
Fixed out-of-bounds read in CMS password-based decryption. (CVE-2026-9076)

-
Fixed heap buffer over-read in ASN.1 content parsing. (CVE-2026-34180)

-
Fixed PKCS#12 files with PBMAC1 are accepted with short HMAC keys. (CVE-2026-34181)

-
Fixed possible NULL dereference in password-dased CMS decryption. (CVE-2026-42766)

-
Fixed NULL pointer dereference in CRMF

`EncryptedValue`

decryption. (CVE-2026-42767) -
Fixed multi-

`RecipientInfo`

Bleichenbacher Oracle in`CMS_decrypt()`

and`PKCS7_decrypt()`

. (CVE-2026-42768) -
Fixed trust anchor substitution via

`cert`

/`issuer`

typo in CMP`rootCaKeyUpdate`

. (CVE-2026-42769) -
Fixed FFC-DH peer validation uses attacker-supplied

`q`

. (CVE-2026-42770) -
Fixed incorrect tag processing for empty messages in AES-GCM-SIV and AES-SIV modes. (CVE-2026-45446)

-
Fixed excessive allocation of the handshake message buffer (aka HollowByte).


## Major changes between OpenSSL 3.5.5 and OpenSSL 3.5.6 [7 Apr 2026]

OpenSSL 3.5.6 is a security patch release. The most severe CVE fixed in this release is Moderate.

This release incorporates the following bug fixes and mitigations:

-
Fixed incorrect failure handling in RSA KEM RSASVE encapsulation. (CVE-2026-31790)

-
Fixed loss of key agreement group tuple structure when the

`DEFAULT`

keyword is used in the server-side configuration of the key-agreement group list. (CVE-2026-2673) -
Fixed potential use-after-free in DANE client code. (CVE-2026-28387)

-
Fixed NULL pointer dereference when processing a delta CRL. (CVE-2026-28388)

-
Fixed possible NULL dereference when processing CMS KeyAgreeRecipientInfo. (CVE-2026-28389)

-
Fixed possible NULL dereference when processing CMS KeyTransportRecipientInfo. (CVE-2026-28390)

-
Fixed heap buffer overflow in hexadecimal conversion. (CVE-2026-31789)


## Major changes between OpenSSL 3.5.4 and OpenSSL 3.5.5 [27 Jan 2026]

OpenSSL 3.5.5 is a security patch release. The most severe CVE fixed in this release is High.

This release incorporates the following bug fixes and mitigations:

-
Fixed Improper validation of PBMAC1 parameters in PKCS#12 MAC verification. (CVE-2025-11187)

-
Fixed Stack buffer overflow in CMS

`AuthEnvelopedData`

parsing. (CVE-2025-15467) -
Fixed NULL dereference in

`SSL_CIPHER_find()`

function on unknown cipher ID. (CVE-2025-15468) -
Fixed

`openssl dgst`

one-shot codepath silently truncates inputs >16 MiB. (CVE-2025-15469) -
Fixed TLS 1.3

`CompressedCertificate`

excessive memory allocation. (CVE-2025-66199) -
Fixed Heap out-of-bounds write in

`BIO_f_linebuffer`

on short writes. (CVE-2025-68160) -
Fixed Unauthenticated/unencrypted trailing bytes with low-level OCB function calls. (CVE-2025-69418)

-
Fixed Out of bounds write in

`PKCS12_get_friendlyname()`

UTF-8 conversion. (CVE-2025-69419) -
Fixed Missing

`ASN1_TYPE`

validation in`TS_RESP_verify_response()`

function. (CVE-2025-69420) -
Fixed NULL Pointer Dereference in

`PKCS12_item_decrypt_d2i_ex()`

function. (CVE-2025-69421) -
Fixed Missing

`ASN1_TYPE`

validation in PKCS#12 parsing. (CVE-2026-22795) -
Fixed

`ASN1_TYPE`

Type Confusion in the`PKCS7_digest_from_attributes()`

function. (CVE-2026-22796)

## Major changes between OpenSSL 3.5.3 and OpenSSL 3.5.4 [30 Sep 2025]

OpenSSL 3.5.4 is a security patch release. The most severe CVE fixed in this release is Moderate.

This release incorporates the following bug fixes and mitigations:

-
Fix Out-of-bounds read & write in RFC 3211 KEK Unwrap. (CVE-2025-9230)

-
Fix Timing side-channel in SM2 algorithm on 64 bit ARM. (CVE-2025-9231)

-
Fix Out-of-bounds read in HTTP client no_proxy handling. (CVE-2025-9232)

-
Reverted the synthesised

`OPENSSL_VERSION_NUMBER`

change for the release builds, as it broke some exiting applications that relied on the previous 3.x semantics, as documented in`OpenSSL_version(3)`

.

## Major changes between OpenSSL 3.5.2 and OpenSSL 3.5.3 [16 Sep 2025]

OpenSSL 3.5.3 is a bug fix release.

This release incorporates the following bug fixes and mitigations:

-
Added FIPS 140-3 PCT on DH key generation.

-
Fixed the synthesised

`OPENSSL_VERSION_NUMBER`

. -
Removed PCT on key import in the FIPS provider as it is not required by the standard.


## Major changes between OpenSSL 3.5.1 and OpenSSL 3.5.2 [5 Aug 2025]

OpenSSL 3.5.2 is a bug fix release.

This release incorporates the following bug fixes and mitigations:

- The FIPS provider now performs a PCT on key import for RSA, EC and ECX.

## Major changes between OpenSSL 3.5.0 and OpenSSL 3.5.1 [1 Jul 2025]

OpenSSL 3.5.1 is a security patch release. The most severe CVE fixed in this release is Low.

This release incorporates the following bug fixes and mitigations:

- Fix x509 application adds trusted use instead of rejected use. (CVE-2025-4575)

## Major changes between OpenSSL 3.4 and OpenSSL 3.5.0 [8 Apr 2025]

OpenSSL 3.5.0 is a feature release adding significant new functionality to OpenSSL.

This release incorporates the following potentially significant or incompatible changes:

-
Default encryption cipher for the

`req`

,`cms`

, and`smime`

applications changed from`des-ede3-cbc`

to`aes-256-cbc`

. -
The default TLS supported groups list has been changed to include and prefer hybrid PQC KEM groups. Some practically unused groups were removed from the default list.

-
The default TLS keyshares have been changed to offer X25519MLKEM768 and and X25519.

-
All

`BIO_meth_get_*()`

functions were deprecated.

This release adds the following new features:

-
Support for server side QUIC (RFC 9000)

-
Support for 3rd party QUIC stacks including 0-RTT support

-
Support for PQC algorithms (ML-KEM, ML-DSA and SLH-DSA)

-
A new configuration option

`no-tls-deprecated-ec`

to disable support for TLS groups deprecated in RFC8422 -
A new configuration option

`enable-fips-jitter`

to make the FIPS provider to use the`JITTER`

seed source -
Support for central key generation in CMP

-
Support added for opaque symmetric key objects (EVP_SKEY)

-
Support for multiple TLS keyshares and improved TLS key establishment group configurability

-
API support for pipelining in provided cipher algorithms


Known issues in 3.5.0

- https://github.com/openssl/openssl/issues/27282 Calling SSL_accept on objects returned from SSL_accept_connection results in error. It is expected that making this call will advance the SSL handshake for the passed connection, but currently it does not. This can be handled by calling SSL_do_handshake instead. A fix is planned for OpenSSL 3.5.1

- Changelog
- CVEs and the FIPS provider
- News
- OpenSSL 1.1.1 Series Release Notes
- OpenSSL 3.0 Series Release Notes
- OpenSSL 3.1 Series Release Notes
- OpenSSL 3.2 Series Release Notes
- OpenSSL 3.3 Series Release Notes
- OpenSSL 3.4 Series Release Notes
- OpenSSL 3.5 Series Release Notes
- OpenSSL 3.6 Series Release Notes
- Release and Advisory Timeline
- Security advisory list (json)
- Security advisory list (txt)
- Vulnerabilities
- Vulnerabilities 0.9.6
- Vulnerabilities 0.9.7
- Vulnerabilities 0.9.8
- Vulnerabilities 1.0.0
- Vulnerabilities 1.0.1
- Vulnerabilities 1.0.2
- Vulnerabilities 1.1.0
- Vulnerabilities 1.1.1
- Vulnerabilities 3.0
- Vulnerabilities 3.1
- Vulnerabilities 3.2
- Vulnerabilities 3.3
- Vulnerabilities 3.4
- Vulnerabilities 3.5
- Vulnerabilities 3.6
- Vulnerabilities 4.0
- Vulnerabilities 4.1
- Top of News