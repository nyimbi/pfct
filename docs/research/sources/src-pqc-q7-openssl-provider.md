# provider - OpenSSL operation implementation providers

- locator-scope: archived extract for src-pqc-q7-openssl-provider
- url: https://docs.openssl.org/3.5/man7/provider/
- fetched: 2026-12-13
- tier: T2 | kind: oss | credibility: 0.7
- sha256: d77433b12221c10fd5cc1274a2fffee203272945f9bb0a1e3baf880da44e811c
- raw: docs/research/sources/raw/src-pqc-q7-openssl-provider.html | markdown: docs/research/sources/md/src-pqc-q7-openssl-provider.md

## Passage 1
- locator: "Provider fetch model"

> *no_store* is a flag back to the OpenSSL libraries which, when nonzero, signifies that the OpenSSL libraries will not store a reference to the returned data in their internal store of implementations. The returned OSSL_ALGORITHM(3) is the foundation of any OpenSSL library API that uses providers for their implementation, most commonly in the *fetching* type of functions (see "ALGORITHM FETCHING" in crypto(7)). ### Operations¶ Operations are referred to with numbers, via macros with names starting with `OSSL_OP_` . With each operation comes a set of defined function types that a provider may or may not offer, depending on its needs. Currently available operations are: Digests In the OpenSSL libraries, the corresponding method object is **EVP_MD**. The number for this operation is**OSSL_OP_DIGEST**.

## Passage 2
- locator: "Algorithm properties"

> These are the default, base, fips, legacy and null providers. See crypto(7) for an overview of these providers. ## SEE ALSO¶ EVP_DigestInit_ex(3), EVP_EncryptInit_ex(3), OSSL_LIB_CTX(3), EVP_set_default_properties(3), EVP_MD_fetch(3), EVP_CIPHER_fetch(3), EVP_KEYMGMT_fetch(3), openssl-core.h(7), provider-base(7), provider-digest(7), provider-cipher(7), provider-keyexch(7) ## HISTORY¶ The concept of providers and everything surrounding them was introduced in OpenSSL 3.0. ## COPYRIGHT¶ Copyright 2019-2022 The OpenSSL Project Authors. All Rights Reserved. Licensed under the Apache License 2.0 (the "License"). You may not use this file except in compliance with the License.

## Claim

*no_store* is a flag back to the OpenSSL libraries which, when nonzero, signifies that the OpenSSL libraries will not store a reference to the returned data in their internal store of implementations. The returned OSSL_ALGORITHM(3) is the foundation of any OpenSSL library API that uses providers for their implementatio

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
