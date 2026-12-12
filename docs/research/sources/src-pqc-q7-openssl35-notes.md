# OpenSSL 3.5 Series Release Notes

- locator-scope: archived extract for src-pqc-q7-openssl35-notes
- url: https://www.openssl.org/news/openssl-3.5-notes.html
- fetched: 2026-12-13
- tier: T2 | kind: oss | credibility: 0.7
- sha256: 4071cc54e3f98458c859010d1f2e505721f68eb6cf8def7ad53d39ec3ee19e60
- raw: docs/research/sources/raw/src-pqc-q7-openssl35-notes.html | markdown: docs/research/sources/md/src-pqc-q7-openssl35-notes.md

## Passage 1
- locator: "ML-KEM support"

> - All `BIO_meth_get_*()` functions were deprecated. This release adds the following new features: - Support for server side QUIC (RFC 9000) - Support for 3rd party QUIC stacks including 0-RTT support - Support for PQC algorithms (ML-KEM, ML-DSA and SLH-DSA) - A new configuration option `no-tls-deprecated-ec` to disable support for TLS groups deprecated in RFC8422 - A new configuration option `enable-fips-jitter` to make the FIPS provider to use the`JITTER` seed source - Support for central key generation in CMP - Support added for opaque symmetric key objects (EVP_SKEY) - Support for multiple TLS keyshares and improved TLS key establishment group configurability - API support for pipelining in provided cipher algorithms Known issues in 3.5.0 - https://github.com/openssl/openssl/issues/27282 Calling SSL_accept on objects returned from SSL_accept_connection results in error.

## Passage 2
- locator: "ML-DSA/SLH-DSA support"

> - All `BIO_meth_get_*()` functions were deprecated. This release adds the following new features: - Support for server side QUIC (RFC 9000) - Support for 3rd party QUIC stacks including 0-RTT support - Support for PQC algorithms (ML-KEM, ML-DSA and SLH-DSA) - A new configuration option `no-tls-deprecated-ec` to disable support for TLS groups deprecated in RFC8422 - A new configuration option `enable-fips-jitter` to make the FIPS provider to use the`JITTER` seed source - Support for central key generation in CMP - Support added for opaque symmetric key objects (EVP_SKEY) - Support for multiple TLS keyshares and improved TLS key establishment group configurability - API support for pipelining in provided cipher algorithms Known issues in 3.5.0 - https://github.com/openssl/openssl/issues/27282 Calling SSL_accept on objects returned from SSL_accept_connection results in error.

## Claim

- All `BIO_meth_get_*()` functions were deprecated. This release adds the following new features: - Support for server side QUIC (RFC 9000) - Support for 3rd party QUIC stacks including 0-RTT support - Support for PQC algorithms (ML-KEM, ML-DSA and SLH-DSA) - A new configuration option `no-tls-deprecated-ec` to disable

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
