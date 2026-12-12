# ::::::::::::::::: {#main-content .devsite-main-content role="main" has-book-nav="" has-sidebar=""}

- locator-scope: archived extract for src-agentic-q7-google-quota
- url: https://developers.google.com/workspace/guides/quota-pricing
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 609f0a32a23bcbe3ee84cf3766df57e3f714c1c676e4de775fb4c4b98efe3e9e
- raw: docs/research/sources/raw/src-agentic-q7-google-quota.html | markdown: docs/research/sources/md/src-agentic-q7-google-quota.md

## Passage 1
- locator: "Main text"

> - Developers can request higher rate quotas (enrolling unlocks quota requests; you must submit a request if higher limits are required). - External AI agents or similar access tools must use MCP or `gwscli`{translate="no" dir="ltr"} to obtain data from Google Workspace APIs. Starting February 1, 2027, external AI agents calling Google Workspace REST APIs directly are limited to Standard Tier quotas regardless of tier. Internal agentic use cases aren\'t required to use MCP and can choose to use REST APIs, MCP servers, or `gwscli`{translate="no" dir="ltr"}. - You must configure it for the whole Cloud project, not on a per-API or per-MCP basis. - REST APIs include daily no-charge allowances (billing thresholds) for each API and billing tier bucket. Starting April 1, 2027, charges apply only to successful (`2xx`{translate="no" dir="ltr"}) REST API requests consumed after exceeding the daily 

## Passage 2
- locator: "Detail passage"

> **Medium** \$0.20 per 1K requests **Standard mutations, message reads, and outbound messaging**: Creating, updating, or deleting single resources, reading individual messages, and sending email.\ • *Gmail API*: `drafts.create`{translate="no" dir="ltr"}, `drafts.send`{translate="no" dir="ltr"}, `messages.get`{translate="no" dir="ltr"}, `messages.modify`{translate="no" dir="ltr"}, `messages.trash`{translate="no" dir="ltr"}, `labels.create`{translate="no" dir="ltr"}\ • *Drive API*: `files.create`{translate="no" dir="ltr"}, `files.update`{translate="no" dir="ltr"}, `files.copy`{translate="no" dir="ltr"}, `comments.create`{translate="no" dir="ltr"}\ • *MCP*: `create_draft`{translate="no" dir="ltr"}, `label_message`{translate="no" dir="ltr"}, `create_file`{translate="no" dir="ltr"}, `copy_file`{translate="no" dir="ltr"}

## Claim

- Developers can request higher rate quotas (enrolling unlocks quota requests; you must submit a request if higher limits are required). - External AI agents or similar access tools must use MCP or `gwscli`{translate="no" dir="ltr"} to obtain data from Google Workspace APIs. Starting February 1, 2027, external AI agent

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
