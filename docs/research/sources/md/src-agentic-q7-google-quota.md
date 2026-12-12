::::::::::::::::: {#main-content .devsite-main-content role="main" has-book-nav="" has-sidebar=""}
:::: devsite-sidebar
::: {.devsite-sidebar-content nosnippet=""}
:::
::::

::::: {.devsite-banner .devsite-banner-announcement .nocontent nosnippet=""}
:::: devsite-banner-message
::: devsite-banner-message-text
Some Google Workspace MCP tools are currently rolling out and might be
temporarily unavailable.
:::
::::
:::::

::: {.devsite-article-meta .nocontent role="navigation" nosnippet=""}
- [Home](https://developers.google.com/){.devsite-breadcrumb-link
  .gc-analytics-event category="Site-Wide Custom Events"
  data-label="Breadcrumbs" data-value="1" track-type="globalNav"
  track-name="breadcrumb" track-metadata-position="1"
  track-metadata-eventdetail=""}

- ::: {.devsite-breadcrumb-guillemet .material-icons aria-hidden="true"}
  :::

  [Google
  Workspace](https://developers.google.com/workspace){.devsite-breadcrumb-link
  .gc-analytics-event category="Site-Wide Custom Events"
  data-label="Breadcrumbs" data-value="2" track-type="globalNav"
  track-name="breadcrumb" track-metadata-position="2"
  track-metadata-eventdetail="Google Workspace"}

- ::: {.devsite-breadcrumb-guillemet .material-icons aria-hidden="true"}
  :::

  [Guides](https://developers.google.com/workspace/guides/get-started){.devsite-breadcrumb-link
  .gc-analytics-event category="Site-Wide Custom Events"
  data-label="Breadcrumbs" data-value="3" track-type="globalNav"
  track-name="breadcrumb" track-metadata-position="3"
  track-metadata-eventdetail=""}
:::

[ Send feedback ]{nosnippet=""}

# Understand Google Workspace API and MCP server pricing and billing tiers[ [ Stay organized with collections ]{slot="popout-heading" nosnippet=""} [ Save and categorize content based on your preferences. ]{slot="popout-contents" nosnippet=""} ]{nosnippet=""} {#understand-google-workspace-api-and-mcp-server-pricing-and-billing-tiers-stay-organized-with-collections-save-and-categorize-content-based-on-your-preferences. .devsite-page-title tabindex="-1"}

::: devsite-page-title-meta
:::

:::::: {.devsite-article-body .clearfix}
Google Workspace APIs and Model Context Protocol (MCP) servers provide
flexible access to Google Workspace services, enabling developers,
integrations, and AI agents to automate workflows and manage
organizational data. As AI agents generate growing demand and data
risks, Google Workspace uses a standardized tiering and pricing model to
meet our performance, safety, security, and privacy commitments while
providing enhanced visibility and control over how AI agents access and
use Google Workspace data.

This document introduces the Google Workspace API pricing model,
explains how daily no-charge allowances and billing tier buckets work,
and illustrates how monthly costs are computed for apps enrolled in the
Scaled Tier.

## Pricing model overview {#pricing-overview data-text="Pricing model overview" tabindex="-1"}

The standardized model defines certain usage tiers for Google Cloud
projects:

- **Standard Tier**: Enforces published usage limits on projects and is
  available at no cost across Google Workspace APIs and MCP servers,
  with no Google Cloud Billing account or credit card required at
  enablement or to get started. This tier is enabled by default for any
  new Google Cloud project and is the default tier for all existing
  projects unless a developer opts in to the Scaled Tier.

  Across generally available (GA) Google Workspace MCP servers (Gmail,
  Google Calendar, Google Drive, Google Docs, Google Sheets, Google
  Slides, Google Chat, and Google Tasks), the Standard Tier is capped at
  **5,000 requests per day, per project, per product**. Submitting
  additional quota requests isn\'t possible on the Standard Tier.
  Requesting higher per-project REST API or MCP quotas requires
  enrolling in the Scaled Tier with a linked Google Cloud Billing
  account or attesting to the internal-use exception for eligible
  internal projects. Usage on the Standard Tier never produces a charge
  on a Google Cloud bill, and daily billing thresholds aren\'t relevant.

  - **Standard Tier with internal-use exception**: Allows Google
    Workspace organizations to request higher per-project REST API and
    MCP server quotas without switching to the Scaled Tier, provided the
    Cloud project is used exclusively by internal organizational users.
    Except for inbound migrations into Google Workspace, these projects
    must not share API or MCP access externally. Internal agentic use
    cases aren\'t required to use MCP and can choose to use REST APIs,
    MCP servers, or the [Google Workspace command-line
    interface](/workspace/guides/workspace-cli), `gwscli`{translate="no"
    dir="ltr"}. For eligibility requirements, see [Turn on the
    internal-use
    exception](/workspace/guides/quota-dashboard#turn-on-internal).

- **Scaled Tier**: This tier provides faster, scaled access for
  developers, production apps, and AI agents (using MCP) that require
  large-scale, high-volume data processing beyond Standard Tier quotas.
  Available for the Gmail API, Google Calendar API, and Google Drive API
  and for GA Google Workspace MCP servers (Scaled Tier MCP billing
  applies to the Gmail, Calendar, and Drive MCP servers).

  Under this tier:

  - Developers can request higher rate quotas (enrolling unlocks quota
    requests; you must submit a request if higher limits are required).
  - External AI agents or similar access tools must use MCP or
    `gwscli`{translate="no" dir="ltr"} to obtain data from Google
    Workspace APIs. Starting February 1, 2027, external AI agents
    calling Google Workspace REST APIs directly are limited to Standard
    Tier quotas regardless of tier. Internal agentic use cases aren\'t
    required to use MCP and can choose to use REST APIs, MCP servers, or
    `gwscli`{translate="no" dir="ltr"}.
  - You must configure it for the whole Cloud project, not on a per-API
    or per-MCP basis.
  - REST APIs include daily no-charge allowances (billing thresholds)
    for each API and billing tier bucket. Starting April 1, 2027,
    charges apply only to successful (`2xx`{translate="no" dir="ltr"})
    REST API requests consumed after exceeding the daily allowance for a
    billing entity (the linked Google Cloud Billing account).
  - MCP servers have no daily no-charge allowance on the Scaled Tier.
    Switching from the Standard Tier to the Scaled Tier removes free MCP
    allowances, so starting April 1, 2027, charges apply from the first
    successful (`2xx`{translate="no" dir="ltr"}) request on billed MCP
    servers (Gmail, Calendar, and Drive).
  - Unlike single REST API calls, some MCP tools count as multiple
    requests because they make multiple API calls. For the list of
    multi-request tools and per-tool daily request counts, see
    [Multi-request MCP tools](#mcp-request-multipliers) and [Method
    mappings in API documentation](#method-mappings).
  - HTTP `3xx`{translate="no" dir="ltr"}, `4xx`{translate="no"
    dir="ltr"}, and `5xx`{translate="no" dir="ltr"} responses aren\'t
    counted toward billing usage. Failed MCP `tools/call`{translate="no"
    dir="ltr"} requests that return HTTP `200`{translate="no" dir="ltr"}
    with `isError: true`{translate="no" dir="ltr"} also don\'t count
    toward Scaled Tier billing. This exclusion covers tool execution and
    argument-translation errors such as invalid arguments, missing
    resources, permission denials, and declined user confirmations.
    Failed calls still count toward 1-minute rate-limit quotas and the
    Standard Tier daily MCP limit of 5,000 requests per day, per
    project, per product.

For more information, see [Usage
tiers](/workspace/guides/quota-usage-tiers#usage-tiers).

## Billing tier buckets and unit pricing {#billing-buckets data-text="Billing tier buckets and unit pricing" tabindex="-1"}

A billing tier bucket is a pricing category (Light, Medium, Plus, or
Premium) that groups API methods and MCP operations based on their
resource intensity, operational complexity, and payload size.

Under the Scaled Tier, REST API operations within a bucket only begin
counting as billable requests after daily traffic exceeds that bucket\'s
independent daily no-charge allowance. By contrast, billed Scaled Tier
MCP servers (Gmail, Calendar, and Drive) have no daily no-charge
allowance, so every successful MCP operation is billed from the first
request at its bucket\'s unit price per 1,000 billable requests (billing
units).

Unlike single REST API calls, some composite MCP tools count as multiple
requests or billing units because a single tool call makes multiple
underlying API calls. For the current list of multi-request tools across
generally available Google Workspace MCP servers, see [Multi-request MCP
tools](#mcp-request-multipliers). For full per-tool breakdowns, see
[Method mappings in API documentation](#method-mappings) and the [API
usage and quotas
table](/workspace/guides/quota-overview#api-usage-quotas).

The Drive API and its MCP server use all four buckets, whereas the Gmail
API and its MCP server use Light, Medium, and Premium. All requests to
the Calendar API and its MCP server use the Plus bucket.

  ----------------------------------------------------------------------------------------
  Billing tier bucket     Unit price              Description and typical operations
  ----------------------- ----------------------- ----------------------------------------
  **Light**               \$0.10 per 1K requests  **Metadata reads and lightweight
                                                  retrieval**: Fetching individual item
                                                  metadata, user profiles, or status
                                                  checks.\
                                                  • *Gmail API*:
                                                  `drafts.get`{translate="no" dir="ltr"},
                                                  `labels.list`{translate="no" dir="ltr"},
                                                  `users.getProfile`{translate="no"
                                                  dir="ltr"}\
                                                  • *Drive API*:
                                                  `files.get`{translate="no" dir="ltr"}
                                                  (metadata), `about.get`{translate="no"
                                                  dir="ltr"},
                                                  `permissions.get`{translate="no"
                                                  dir="ltr"}\
                                                  • *MCP*:
                                                  `get_file_metadata`{translate="no"
                                                  dir="ltr"},
                                                  `get_file_permissions`{translate="no"
                                                  dir="ltr"}, `list_labels`{translate="no"
                                                  dir="ltr"}

  **Medium**              \$0.20 per 1K requests  **Standard mutations, message reads, and
                                                  outbound messaging**: Creating,
                                                  updating, or deleting single resources,
                                                  reading individual messages, and sending
                                                  email.\
                                                  • *Gmail API*:
                                                  `drafts.create`{translate="no"
                                                  dir="ltr"}, `drafts.send`{translate="no"
                                                  dir="ltr"},
                                                  `messages.get`{translate="no"
                                                  dir="ltr"},
                                                  `messages.modify`{translate="no"
                                                  dir="ltr"},
                                                  `messages.trash`{translate="no"
                                                  dir="ltr"},
                                                  `labels.create`{translate="no"
                                                  dir="ltr"}\
                                                  • *Drive API*:
                                                  `files.create`{translate="no"
                                                  dir="ltr"},
                                                  `files.update`{translate="no"
                                                  dir="ltr"}, `files.copy`{translate="no"
                                                  dir="ltr"},
                                                  `comments.create`{translate="no"
                                                  dir="ltr"}\
                                                  • *MCP*: `create_draft`{translate="no"
                                                  dir="ltr"},
                                                  `label_message`{translate="no"
                                                  dir="ltr"}, `create_file`{translate="no"
                                                  dir="ltr"}, `copy_file`{translate="no"
                                                  dir="ltr"}

  **Plus**                \$0.25 per 1K requests  **Complex queries, list operations, and
                                                  all Calendar API requests**: Large
                                                  multi-item searches and all Calendar API
                                                  methods.\
                                                  • *Calendar API*: All methods (for
                                                  example, `events.list`{translate="no"
                                                  dir="ltr"},
                                                  `events.insert`{translate="no"
                                                  dir="ltr"},
                                                  `calendars.get`{translate="no"
                                                  dir="ltr"})\
                                                  • *Drive API*:
                                                  `files.list`{translate="no" dir="ltr"},
                                                  `changes.list`{translate="no"
                                                  dir="ltr"}, `files.watch`{translate="no"
                                                  dir="ltr"}\
                                                  • *MCP*:
                                                  `list_recent_files`{translate="no"
                                                  dir="ltr"},
                                                  `search_files`{translate="no" dir="ltr"}

  **Premium**             \$0.50 per 1K requests  **Bulk sync, batch actions, and thread
                                                  operations**: Binary content downloads,
                                                  export jobs, batch operations, and
                                                  conversation thread lookups.\
                                                  • *Gmail API*:
                                                  `delegates.create`{translate="no"
                                                  dir="ltr"},
                                                  `messages.batchDelete`{translate="no"
                                                  dir="ltr"}, `threads.get`{translate="no"
                                                  dir="ltr"}, `watch`{translate="no"
                                                  dir="ltr"}\
                                                  • *Drive API*:
                                                  `files.download`{translate="no"
                                                  dir="ltr"},
                                                  `files.export`{translate="no"
                                                  dir="ltr"}\
                                                  • *MCP*:
                                                  `download_file_content`{translate="no"
                                                  dir="ltr"},
                                                  `read_file_content`{translate="no"
                                                  dir="ltr"}, `get_thread`{translate="no"
                                                  dir="ltr"},
                                                  `search_threads`{translate="no"
                                                  dir="ltr"}
  ----------------------------------------------------------------------------------------

For governing billing terms and developer policies, see the [Google
Workspace API Billing
Terms](https://workspace.google.com/terms/api-billing/) and [Terms of
service and developer policies](#terms).

### Multi-request MCP tools {#mcp-request-multipliers data-text="Multi-request MCP tools" tabindex="-1"}

The following table lists all generally available Google Workspace MCP
tools that count as more than 1 daily request or billing unit per call:

  Product                                                          Tool                                         Endpoints                                                                      Daily request cost (billing units)   Billing tier bucket
  ---------------------------------------------------------------- -------------------------------------------- ------------------------------------------------------------------------------ ------------------------------------ ---------------------
  [Gmail](/workspace/gmail/api/guides/quotas#gmail-mcp-toolsets)   `list_drafts`{translate="no" dir="ltr"}      `/mcp/v1`{translate="no" dir="ltr"}, `/mcp/v1self`{translate="no" dir="ltr"}   10                                   Medium
  [Gmail](/workspace/gmail/api/guides/quotas#gmail-mcp-toolsets)   `search_threads`{translate="no" dir="ltr"}   `/mcp/v1`{translate="no" dir="ltr"}, `/mcp/v1self`{translate="no" dir="ltr"}   10                                   Premium

All other generally available tools across the Gmail, Drive, Calendar,
Docs, Sheets, Slides, Chat, and Tasks MCP servers count as 1 request per
call toward the Standard Tier daily limit and 1 billing unit where
Scaled Tier MCP billing applies. For full per-tool breakdowns, see each
product\'s MCP quota guide in the [Google Workspace API usage and quotas
table](/workspace/guides/quota-overview#api-usage-quotas).

### Method mappings in API documentation {#method-mappings data-text="Method mappings in API documentation" tabindex="-1"}

To view the complete list of methods assigned to each billing tier
bucket and per-tool MCP daily request costs, see each API\'s quota
guide:

- [Gmail API and MCP server quotas](/workspace/gmail/api/guides/quotas),
  including [Gmail MCP toolset
  quotas](/workspace/gmail/api/guides/quotas#gmail-mcp-toolsets)
- [Calendar API and MCP server
  quotas](/workspace/calendar/api/guides/quotas), including [Calendar
  MCP toolset
  quotas](/workspace/calendar/api/guides/quotas#calendar-mcp-toolsets),
  where all methods use the Plus bucket
- [Drive API and MCP server quotas](/workspace/drive/api/guides/quotas),
  including [Drive MCP toolset
  quotas](/workspace/drive/api/guides/quotas#drive-mcp-toolsets)

::: {.aside .note}
**Note:** In the Google Cloud console, the [Project billing
usage](/workspace/guides/quota-project-billing-usage) tab and [Cost
estimator](/workspace/guides/quota-cost-estimator) tab automatically
group your API requests and MCP operations into their respective billing
tier buckets.
:::

## Daily no-charge allowances for REST APIs {#daily-allowances data-text="Daily no-charge allowances for REST APIs" tabindex="-1"}

Each day, your linked Google Cloud Billing account receives an included
daily no-charge allowance (billing threshold) for each REST API service
and billing tier bucket. Daily allowances reset every day at midnight
Pacific Time (PT).

::: {.aside .special}
**Important:** Daily no-charge allowances apply **only to REST APIs**.
On the Standard Tier, GA Google Workspace MCP servers require no billing
account and are capped at 5,000 no-cost requests per day, per project,
per product. Switching a project to the Scaled Tier removes free MCP
allowances, so Gmail, Calendar, and Drive MCP usage is billed from the
first request with 0 daily no-charge allowance.
:::

### How daily no-charge allowances work {#how-allowances-work data-text="How daily no-charge allowances work" tabindex="-1"}

When building with REST APIs on the Scaled Tier, daily no-charge
allowances operate according to the following principles:

- **Allowances are independent per bucket**: Each REST API service and
  billing tier bucket has its own separate daily no-charge allowance.
  Making calls to a method in one bucket (for example, Bucket A: Gmail
  API Medium) consumes only the allowance for that specific bucket. It
  doesn\'t affect or consume the daily no-charge allowance of other
  buckets (such as Bucket B: Gmail API Premium).
- **Requests within the allowance are unbilled (no charge)**: For any
  REST API method in a given bucket, the initial requests up to that
  bucket\'s daily allowance threshold are free of charge. They\'re
  excluded from billing calculations.
- **Billing begins only after exceeding the threshold**: For REST APIs,
  charges begin applying only after your billing account\'s daily
  request count for that specific bucket exceeds its included allowance.
  You\'re billed only for the incremental calls in that bucket beyond
  the daily no-charge allowance, at that bucket\'s unit price.
- **No retroactive billing**: Exceeding the daily no-charge allowance
  for a REST API bucket never triggers retroactive charges for the calls
  included in the allowance. Those initial requests remain free of
  charge.
- **Daily resets protect against sporadic or seasonal spikes**: Daily
  no-charge allowances reset every day at midnight Pacific Time (PT). If
  your REST API app experiences sporadic or periodic traffic
  surges---such as annual retail sales events (like Black Friday) or
  seasonal school events (such as semester course enrollment)---you\'re
  only billed for overages on the specific days that exceed your daily
  allowance. On all other days when REST API traffic remains within the
  daily allowance, you incur \$0 in REST API charges.

The following table lists the daily no-charge allowances per billing
account across supported Google Workspace REST APIs:

  API service    Billing tier bucket   Daily no-charge allowance (per billing account)
  -------------- --------------------- -------------------------------------------------------------------------
  Gmail API      Light                 70,000,000 requests / day
  Gmail API      Medium                10,000,000 requests / day
  Gmail API      Premium               1,000,000 requests / day
  Calendar API   Plus                  1,000,000 requests / day (all Calendar API methods categorized as Plus)
  Drive API      Light                 20,000,000 requests / day
  Drive API      Medium                7,000,000 requests / day
  Drive API      Plus                  4,000,000 requests / day
  Drive API      Premium               1,000,000 requests / day

::: {.aside .note}
**Note:** If your app\'s daily REST API request volume remains within
these allowances, you incur \$0 in REST API charges on the Scaled Tier.
Scaled Tier Gmail, Calendar, and Drive MCP usage has no daily no-charge
allowance and is billed from the first request starting April 1, 2027.
:::

## Programmatic monthly volume discounts {#volume-discounts data-text="Programmatic monthly volume discounts" tabindex="-1"}

For high-volume apps enrolled in the Scaled Tier, Google Cloud Billing
automatically applies programmatic spend-based discounts. Discounts are
evaluated on separate cumulative monthly spend tracks for Google
Workspace REST APIs and MCP servers across all projects sharing the same
billing account.

Discounts follow a marginal tier schedule:

  Monthly gross spend bracket   Marginal discount rate      Effective discount at bracket top
  ----------------------------- --------------------------- -----------------------------------
  \$0 -- \$20,000               0%                          0%
  \$20,000 -- \$50,000          17%                         \~10% (at \$50,000)
  \$50,000 -- \$100,000         30%                         \~20% (at \$100,000)
  \$100,000 -- \$165,000        70%                         \~40% (at \$165,000)
  Over \$165,000                40% flat across all spend   40%

These discounts apply automatically to your monthly invoice without
requiring upfront commitments or contract negotiations.

## Monitor and estimate your costs {#monitor-costs data-text="Monitor and estimate your costs" tabindex="-1"}

The Google Cloud console provides tools to track your API usage and
estimate monthly costs before enrolling in the Scaled Tier:

- [**Dashboard tab**](/workspace/guides/quota-dashboard): Review average
  per-minute quota utilization, monitor Drive API data egress, and
  assess your Cloud project\'s throttling impact (Low, Medium, or High).

- [**Cost estimator tab**](/workspace/guides/quota-cost-estimator):
  Calculate estimated 30-day billable costs, REST API daily no-charge
  allowances, Scaled Tier Gmail, Calendar, and Drive MCP costs (priced
  from the first request), and volume discounts for your current project
  or across multiple projects that share a billing account.

- [**Project billing usage
  tab**](/workspace/guides/quota-project-billing-usage): Inspect your
  Cloud project\'s 30-day API request and MCP tool call volume
  categorized by API or MCP service and billing tier bucket.

## Pricing calculation examples {#pricing-examples data-text="Pricing calculation examples" tabindex="-1"}

The following REST API examples illustrate how daily no-charge
allowances and volume discounts determine your monthly bill on the
Scaled Tier (note that Scaled Tier MCP server usage has no daily
no-charge allowance and is evaluated on a separate volume discount
track).

### Example 1: REST API usage within daily no-charge allowances {#example-1 data-text="Example 1: REST API usage within daily no-charge allowances" tabindex="-1"}

A project operates an integration that makes 5,000,000 Gmail API Light
requests and 500,000 Gmail API Premium requests each day.

- **Daily Gmail API Light usage**: 5,000,000 requests (below the
  70,000,000 daily allowance) = 0 billable requests.
- **Daily Gmail API Premium usage**: 500,000 requests (below the
  1,000,000 daily allowance) = 0 billable requests.
- **Total billable cost**: **\$0.00**.

Because REST API usage remains within daily no-charge allowances, you
incur \$0 in charges.

### Example 2: REST API app exceeding daily allowances {#example-2 data-text="Example 2: REST API app exceeding daily allowances" tabindex="-1"}

A productivity tool makes 10,000,000 Gmail API Light requests (Bucket A)
and 2,000,000 Gmail API Premium requests (Bucket B) each day
consistently over a 30-day month.

1.  **Evaluate Gmail API Light (Bucket A)**:
    - Daily requests: 10,000,000
    - Daily no-charge allowance: 70,000,000
    - Daily billable requests: 0 (usage remains within the 70,000,000
      allowance; requests are ignored for billing)
    - Daily cost: **\$0.00**
2.  **Evaluate Gmail API Premium (Bucket B)**:
    - Daily requests: 2,000,000
    - Daily no-charge allowance: 1,000,000
    - Daily billable requests: 2,000,000 - 1,000,000 = 1,000,000 (the
      first 1,000,000 requests are free of charge; charges apply only to
      the excess)
    - Daily cost: (1,000,000 / 1,000) × \$0.50 = 1,000 × \$0.50 =
      **\$500.00**
3.  **Calculate 30-day gross cost**:
    - 30-day gross total: 30 × \$500.00 = \$15,000.00
4.  **Apply volume discounts**:
    - Monthly spend of \$15,000 falls within the \$0--\$20,000 bracket
      (0% discount).
    - **Total monthly bill**: **\$15,000.00**.

### Example 3: High-volume REST API enterprise service {#example-3 data-text="Example 3: High-volume REST API enterprise service" tabindex="-1"}

An enterprise data sync service processes high volumes across the Gmail
API and Drive API, generating \$60,000 in gross billable REST API usage
during a 30-day month.

1.  **Calculate marginal discount brackets**:
    - First \$20,000 (at 0% discount): \$20,000.00
    - Next \$30,000 (\$20,000 to \$50,000 at 17% discount): \$30,000 ×
      (1 - 0.17) = \$30,000 × 0.83 = \$24,900.00
    - Remaining \$10,000 (\$50,000 to \$60,000 at 30% discount):
      \$10,000 × (1 - 0.30) = \$10,000 × 0.70 = \$7,000.00
2.  **Calculate net billed total**:
    - Net monthly bill: \$20,000.00 + \$24,900.00 + \$7,000.00 =
      \$51,900.00
    - **Total savings from volume discount**: **\$8,100.00** (\~13.5%
      overall effective discount).

## Billing questions and Google Cloud Support {#billing-questions data-text="Billing questions and Google Cloud Support" tabindex="-1"}

If you are a [Google Cloud Support](https://cloud.google.com/support)
customer, Google Workspace APIs are excluded from the support variable
fee calculation until at least December 2027. Google will communicate
any changes with at least 90 days\' notice.

To get help with Google Cloud Billing questions, use the following
resources:

- To view billing reports, see [Analyze billing data and cost trends
  with
  Reports](https://docs.cloud.google.com/billing/docs/how-to/reports).
- To learn more about billing, read the [Cloud Billing
  documentation](https://docs.cloud.google.com/billing/docs).
- To request help with billing questions, see [Get Cloud Billing
  support](https://docs.cloud.google.com/support/docs/get-billing-support).

## Terms of service and developer policies {#terms data-text="Terms of service and developer policies" tabindex="-1"}

Scaled Tier billing and Google Workspace API usage are subject to the
following terms and policies:

- [Google APIs Terms of Service](https://developers.google.com/terms)
- [Google Workspace API Billing
  Terms](https://workspace.google.com/terms/api-billing/)
- [Google Workspace user data and developer
  policy](/workspace/workspace-api-user-data-developer-policy)
- [Workspace AI Tools
  Addendum](https://workspace.google.com/terms/ai-tools)

For additional details on AI agent requirements and policy enforcement,
see [Google Workspace developer policy and Google
terms](/workspace/guides/quota-usage-tiers#developer-policy-terms).

## Related topics {#related-topics data-text="Related topics" tabindex="-1"}

- [Configure the Google Workspace MCP
  servers](/workspace/guides/configure-mcp-servers)
::::::

[ Send feedback ]{nosnippet=""}

::: devsite-floating-action-buttons
:::

::: {nosnippet=""}
Except as otherwise noted, the content of this page is licensed under
the [Creative Commons Attribution 4.0
License](https://creativecommons.org/licenses/by/4.0/), and code samples
are licensed under the [Apache 2.0
License](https://www.apache.org/licenses/LICENSE-2.0). For details, see
the [Google Developers Site
Policies](https://developers.google.com/site-policies). Java is a
registered trademark of Oracle and/or its affiliates.

Last updated 2026-12-09 UTC.
:::

::: devsite-content-data
[ Need to tell us more? ]{nosnippet=""}

\[\[\[\"Easy to
understand\",\"easyToUnderstand\",\"thumb-up\"\],\[\"Solved my
problem\",\"solvedMyProblem\",\"thumb-up\"\],\[\"Other\",\"otherUp\",\"thumb-up\"\]\],\[\[\"Missing
the information I
need\",\"missingTheInformationINeed\",\"thumb-down\"\],\[\"Too
complicated / too many
steps\",\"tooComplicatedTooManySteps\",\"thumb-down\"\],\[\"Out of
date\",\"outOfDate\",\"thumb-down\"\],\[\"Samples / code
issue\",\"samplesCodeIssue\",\"thumb-down\"\],\[\"Other\",\"otherDown\",\"thumb-down\"\]\],\[\"Last
updated 2026-12-09 UTC.\"\],\[\],\[\]\]
:::
:::::::::::::::::
