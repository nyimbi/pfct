# Q7 — Adoption and market evidence for agent access to platforms (MCP registries, platform programs, traffic/pricing, developer surveys)

Research dates: 2026-12-12. Repository: `/Users/nyimbiodero/src/pjs/tooling/pfct`. Protocol: `DEEP-RESEARCH.md`, `RESEARCH.md`, topic plan `docs/research/agentic-interface/README.md` (row Q7). This note does not write to `docs/research/sources/` or any registry; the coordinator archives centrally.

## Question and framing

**Question (Q7).** What adoption/market evidence exists for agent access to platforms — MCP server registries and counts with stated counting method, platform agent programs by Microsoft/Google/Salesforce/Stripe etc., agent traffic/pricing/quota evidence, developer surveys on MCP adoption — and is agent access table-stakes or differentiating in 2026?

**Hidden assumptions made explicit.**

1. "Adoption" is not one quantity. Supply (servers listed), distribution (SDK downloads), organisational production use (surveys), and consumption (traffic, spend) measure different things and are routinely conflated in secondary writing.
2. A registry count is meaningless without its counting method and date: curated-verified, submitted, and auto-ingested GitHub-wide crawls differ by orders of magnitude on the same day (see Contradictions).
3. Vendor announcements are vendor claims. They establish that a program exists and its vendor-stated scope/date; they do not establish usage, revenue, or quality.
4. Private/internal MCP servers are excluded from every public count found. All registry numbers are floors for total servers and ceilings for nothing.

**Framings considered.**

1. *Headline-count framing:* "how many MCP servers exist?" — rejected as primary: the answer is a function of the counter, not of adoption. Retained only as a counting-method comparison.
2. *Funnel framing (chosen):* awareness → experimentation → regular individual use → organisational production → metered traffic/spend. Each stage has different evidence and different publishers; the gaps between stages are the finding.
3. *Program census:* enumerate hyperscaler/platform MCP programs with dates. Retained as the supply-side backbone, every row labelled vendor.

**Chosen:** funnel framing, with the program census as dated evidence that the supply side is now operated by the platforms themselves rather than only by third-party registries.

## Search lanes

Logged verbatim. All fetches 2026-12-12 unless dated otherwise. Parent-measured tooling state (built-in websearch broken, DuckDuckGo anomaly-blocked, Firecrawl cloud sign-in wall) held for the lanes named in the topic README; `rustxng_search` (keenable/seznam engines) was available and used for URL discovery only — every load-bearing claim below rests on a direct fetch, not a search snippet, except where marked "search result only".

| Lane | Query / URL | Result |
|---|---|---|
| direct curl | `https://registry.modelcontextprotocol.io/v0.1/servers?limit=5` and `?limit=1000` | 200 (limit≤100) / 422 for 1000 ("expected number <= 100"); `metadata.count` is page size, no total endpoint (`/v0.1/stats`, `/v0.1/servers/count` → 404) |
| direct curl | `https://registry.modelcontextprotocol.io/v0.1/servers?limit=100` paginated by `nextCursor`, capped at 100 pages | 10,100 entries, 3,303 unique names in first 101 pages (alphabetical, reached `ai.spookylab/mcp`); incomplete — superseded by sharded enumeration below |
| direct curl (background) | sharded enumeration of the official registry API by first letter of server name, 12 threads, counting entries / unique names / `isLatest` | first pass 34/36 shards in 900s (48,283 entries / 18,009 names excl. `c`,`i`; e.g. `a`: 18,874 entries, `d`: 10,482); `c`+`i` rerun as two parallel walks, final total in Findings/Quantities |
| direct curl | `https://raw.githubusercontent.com/punkpeye/awesome-mcp-servers/main/README.md` | 200, 1,845,632 bytes; my count: 5,055 `^- [` bullets under `## Server Implementations` |
| direct curl | GitHub API `repos/punkpeye/awesome-mcp-servers`, `repos/github/github-mcp-server`, `repos/modelcontextprotocol/servers` | stars/forks/pushed_at fetched 2026-12-12 |
| direct curl | npm API `downloads/point` + `range` for `@modelcontextprotocol/sdk` (Dec 2024, Sep 2025, Sep 2026, last-month) | fetched 2026-12-12; sums computed by script |
| direct curl | pypistats `api/packages/mcp/recent`, `api/packages/fastmcp/recent` | fetched 2026-12-12 |
| firecrawl-local scrape | `https://smithery.ai/`, `https://www.smithery.ai/servers`, `https://smithery.ai/future` | homepage: no count; `/servers`: "215 servers"; `/future`: proxy shutdown notice |
| firecrawl-local scrape | `https://mcp.so/`, `https://mcp.so/servers` | no stated total server count in either scrape (negative result) |
| firecrawl-local scrape | `https://www.pulsemcp.com/servers` | "21,443 Servers", submissions paused notice |
| firecrawl-local scrape | `https://glama.ai/mcp/servers` | "142,532 servers. Updated 2026-12-11 23:08" |
| firecrawl-local scrape | `https://registry.modelcontextprotocol.io/` | homepage lists recent servers only; no total in scrape |
| direct curl | `https://www.anthropic.com/news/model-context-protocol` (200) | Nov 25, 2024 launch text fetched |
| firecrawl-local scrape | `https://anthropic.com/news/integrations` | remote MCP Integrations, May 1, 2025, 10 launch services |
| direct curl | `https://openai.com/index/introducing-apps-in-chatgpt/` (200) | Oct 6, 2025 Apps SDK on MCP; "over 800 million ChatGPT users" vendor claim |
| rustxng_search → read_page | query `Microsoft MCP servers announcement Dynamics 365 Azure 2025` → `https://microsoft.com/en-us/microsoft-cloud/blog/general/2025/05/20/the-autonomous-enterprise-...` | Build 2025 Dynamics 365 ERP/CRM MCP servers; direct curl to microsoft.com returned 403, read_page succeeded |
| rustxng_search → firecrawl-local | query `Google MCP servers Workspace announcement developers.googleblog` → `https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services` | Dec 11, 2025 (page date; search metadata said Dec 10): fully-managed remote MCP, first wave Maps/BigQuery/GCE/GKE |
| rustxng_search → read_page | query `Salesforce MCP server Agentforce announcement 2025` → `https://developer.salesforce.com/blogs/2025/10/salesforce-hosted-mcp-servers-are-in-beta-today` | beta release 2025-10-09; direct curl/firecrawl returned Salesforce "Oops" 403 page, read_page succeeded |
| firecrawl-local scrape | `https://docs.stripe.com/mcp` | Public preview; OAuth + agent API keys; no release date on page (dateless vendor docs) |
| direct curl | `https://stripe.com/blog/mcp` | 404 (negative; Stripe docs used instead) |
| firecrawl-local scrape | `https://blog.cloudflare.com/thirteen-new-mcp-servers-from-cloudflare` | 13-table of Cloudflare MCP servers; search metadata dated 2025-05-01 |
| firecrawl-local scrape | `https://blog.cloudflare.com/mcp-security-updates` → local grep for traffic/%/requests/shadow | product announcement (2026-08-14 per search metadata); no traffic volumes published (negative) |
| direct curl | `https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available` | AgentCore GA Oct 13, 2025; Gateway connects to existing MCP servers |
| direct curl | `https://github.com/github/github-mcp-server` (200) | repo page: 35.2k stars, 5.5k forks in scrape; API gave exact 35,189 / 5,527 |
| direct curl | `https://survey.stackoverflow.co/2025/ai` (200) | full AI section with denominators fetched and parsed |
| direct curl + pdftotext | `https://stacklok.com/wp-content/uploads/2026/01/State-of-MCP-in-Software-2026_FINAL.pdf` (landing scrape also fetched) | Dec 2025 survey, n=300 total / 100 per industry; method pages extracted |
| direct curl + pdftotext | `https://voyager.postman.com/doc/postman-state-of-the-api-report-2025.pdf` | n>5,700; MCP awareness/use funnel + Postman AI traffic telemetry extracted |
| direct curl | `https://devecosystem-2025.jetbrains.com/` | 200; landing-page text contains no "MCP" (negative; not evidence the full report lacks MCP) |
| rustxng_search → firecrawl-local | query `"MCP" adoption survey percent...` → `https://www.digitalapplied.com/blog/mcp-adoption-statistics-2026-model-context-protocol` | secondary synthesis with dated registry/npm/PyPI reads and a checked-figures table; used as corroboration/critique, verified independently where possible |
| direct curl | `https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/` | Dec 9, 2025 primary: "97 million monthly SDK downloads, 10,000 active servers" |
| firecrawl-local scrape | `https://developers.google.com/workspace/guides/quota-pricing` | Standard/Scaled tiers, $/1k-request buckets, effective dates — primary pricing evidence |
| firecrawl-local scrape | `https://claude.com/marketplace/connectors-plugins` | "Show all 1303" under Top connectors (fetched 2026-12-12) |

## Findings

Kind guesses use the `RESEARCH.md` vocabulary: `regulator analyst review review_platform vendor_blog press oss vendor comparison repo`. Credibility is a guess from the base table (vendor 0.50, +0.10 if verifiable in product; review 0.70, +0.10 if sample stated; press 0.60; oss 0.60). "Measured" below means I read it from an API/page on 2026-12-12; "reported" means the publisher states it.

| # | Claim (numbers/dates) | Source title | Exact URL | Kind guess | Locator |
|---|---|---|---|---|---|
| 1 | Official MCP Registry, my sharded API enumeration (2026-12-12): paginate `v0.1/servers?limit=100` in first-letter shards, counting entries, unique `server.name`, and `isLatest` flags (API exposes no total: `metadata.count` = page size; `/stats` and `/servers/count` 404). First pass completed 34/36 shards before a 900s timeout: 48,283 entries / 18,009 unique names excluding the two largest shards (`c`, `i`); pre-shard single-cursor run reached 10,100 entries / 3,303 unique names in 101 pages. Final total with `c`+`i` recorded in Quantities. | Official MCP Registry API | https://registry.modelcontextprotocol.io/v0.1/servers?limit=100 | oss (measured by me) | API responses; `isLatest` under `_meta.io.modelcontextprotocol.registry/official` |
| 2 | Official registry on 2026-10-21 held 47,879 server names / 47,267 active (latest version counted once); 166,511 version records; 66% list a remote endpoint; only 1,204 names first published by 2025-12-31; 11,869 added in Sep 2026 alone. Secondary synthesis, dated and method-stated; magnitude corroborated by my independent enumeration (Finding 1) being in the tens of thousands by Dec 2026. | MCP Adoption Statistics 2026 (Digital Applied) | https://www.digitalapplied.com/blog/mcp-adoption-statistics-2026-model-context-protocol | press (secondary, credibility ~0.60; publisher sells transformation services, not an MCP product into the list) | "official registry has grown nearly 40-fold…" + summary table rows 47,267 active |
| 3 | npm downloads of `@modelcontextprotocol/sdk`, measured by me from the npm API on 2026-12-12: Dec 2024 = 102,851; Sep 2025 = 31,258,519; Sep 2026 = 269,930,250; last 30 days (2026-11-11→12-10) = 405,503,720. The Dec 2024 and Sep 2025 figures exactly match the secondary source's readings (102,851; 31.3M), validating its method; its Sep 2026 figure (231.9M, read 2026-10-21) differs from the current API value (269.9M) — see Contradictions. | npm downloads API | https://api.npmjs.org/downloads/point/2026-09-01:2026-09-30/@modelcontextprotocol/sdk | oss (measured) | `downloads` field; range endpoint daily sums recomputed |
| 4 | PyPI downloads, pypistats `recent` fetched 2026-12-12: `mcp` package last_month = 374,265,292; `fastmcp` (third-party) last_month = 117,791,564. Downloads count installs incl. CI reinstalls, not users. | pypistats recent downloads | https://pypistats.org/api/packages/mcp/recent | oss (measured) | `data.last_month` |
| 5 | MCP project/Anthropic, Dec 9, 2025: "Over 97 million monthly SDK downloads, 10,000 active servers and first-class client support across major AI platforms" (vendor/project claim, Dec 2025). Stale by Dec 2026 against Findings 3–4. | MCP joins the Agentic AI Foundation (MCP Blog) | https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/ | vendor (project announcement; ~0.50) | paragraph beginning "In one year, MCP has become…" |
| 6 | Anthropic, Nov 25, 2024: MCP open-sourced; pre-built servers for Google Drive, Slack, GitHub, Git, Postgres, Puppeteer; early adopters Block and Apollo named (vendor claim). | Introducing the Model Context Protocol (Anthropic) | https://www.anthropic.com/news/model-context-protocol | vendor (~0.50) | "Early adopters like Block and Apollo…" |
| 7 | Anthropic, May 1, 2025: remote-MCP Integrations launch with 10 services (Atlassian Jira/Confluence, Zapier, Cloudflare, Intercom, Asana, Square, Sentry, PayPal, Linear, Plaid); Stripe/GitLab/Box "more to follow" (vendor claim). | Claude can now connect to your world (Anthropic) | https://anthropic.com/news/integrations | vendor (~0.50) | "choose from Integrations for 10 popular services" |
| 8 | Claude (Anthropic) marketplace listing count fetched 2026-12-12: "Show all 1303" (Connectors and plugins page). Platform listing count; method unstated (connectors+plugins scope ambiguous on page). Corroborated in magnitude by a third-party count of 1,293 on 2026-12-08 (search result only, not relied on). | Connectors and plugins \| Claude Marketplace | https://claude.com/marketplace/connectors-plugins | vendor (platform listing, measured by me) | "Top connectors / Show all 1303" |
| 9 | OpenAI, Oct 6, 2025: Apps SDK "available in preview", built on MCP as open standard; pilot partners Booking.com, Canva, Coursera, Figma, Expedia, Spotify, Zillow; "reach over 800 million ChatGPT users" (vendor reach claim, not app-usage measurement). Apps in preview for Business/Enterprise/Edu from Nov 13, 2025 update note. | Introducing apps in ChatGPT and the new Apps SDK (OpenAI) | https://openai.com/index/introducing-apps-in-chatgpt/ | vendor (~0.50) | intro paragraphs + Nov 13, 2025 update |
| 10 | Microsoft, May 20, 2025 (Build 2025): new MCP servers for Dynamics 365 ERP and CRM business applications; Copilot Studio connector support; Entra ID auth enforced, agent acts as Dynamics user (vendor claim). | The autonomous enterprise (Microsoft Cloud Blog) | https://microsoft.com/en-us/microsoft-cloud/blog/general/2025/05/20/the-autonomous-enterprise-how-generative-ai-is-reshaping-business-applications | vendor (~0.50) | "announce the new MCP servers for Microsoft Dynamics 365 ERP and CRM…" |
| 11 | Google, Dec 11, 2025: fully-managed remote MCP servers for Google/Google Cloud, first wave Google Maps (Grounding Lite), BigQuery, Compute Engine, GKE; Apigee to expose customer APIs as MCP tools; Cloud API Registry + IAM/audit logging (vendor claim). | Announcing MCP support for Google services (Google Cloud Blog) | https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services | vendor (~0.50) | numbered list 1–4 + "Built-in security and observability" |
| 12 | Google Workspace MCP pricing/quota (primary docs, tiers launched Nov 24, 2026): Standard Tier free, capped 5,000 requests/day/project/product across 8 GA Workspace MCP servers (Gmail, Calendar, Drive, Docs, Sheets, Slides, Chat, Tasks); Scaled Tier unit prices Light $0.10 / Medium $0.20 / Plus $0.25 / Premium $0.50 per 1,000 requests; from Apr 1, 2027 billed MCP servers (Gmail/Calendar/Drive) charge from the first successful request (no free allowance); from Feb 1, 2027 external agents must use MCP or `gwscli`, direct REST capped at Standard quotas; some MCP tools bill as multiple requests. | Understand Google Workspace API and MCP server pricing and billing tiers (Google for Developers) | https://developers.google.com/workspace/guides/quota-pricing | vendor (docs, verifiable in product; ~0.60) | Standard/Scaled Tier bullets + bucket price table |
| 13 | Salesforce, Oct 9, 2025: beta of Salesforce Hosted MCP Servers — expose Salesforce APIs/data as MCP tools without custom code, with Salesforce-managed auth/governance; positioned with Agentforce/MuleSoft (vendor claim). | Salesforce Hosted MCP Servers Are in Beta Today (Salesforce Developer Blog) | https://developer.salesforce.com/blogs/2025/10/salesforce-hosted-mcp-servers-are-in-beta-today | vendor (~0.50) | opening announcement + "Why use Salesforce's Hosted MCP Servers" |
| 14 | Stripe MCP server (docs, Public preview, no date on page): agents interact with Stripe API + knowledge base via `https://mcp.stripe.com`; OAuth (on-behalf-of, per-account/permissions, refresh tokens expire after 14 days) or agent API keys for independent persistent access (vendor docs, dateless — flag). | Model Context Protocol (Stripe Docs) | https://docs.stripe.com/mcp | vendor (docs; ~0.55) | "Manage MCP access and sessions" |
| 15 | Cloudflare, May 1, 2025 (search-metadata date): 13 first-party remote MCP servers listed in a table (Docs, Workers Bindings, Observability, Container, Browser Rendering, Radar, Logpush, AI Gateway, AutoRAG, Audit Logs, DNS Analytics, DEX, CASB); Atlassian/PayPal/Sentry/Webflow named as building on Cloudflare (vendor claim). | Thirteen new MCP servers from Cloudflare (Cloudflare Blog) | https://blog.cloudflare.com/thirteen-new-mcp-servers-from-cloudflare | vendor (~0.50) | server table |
| 16 | Cloudflare MCP-traffic detection (2026): Gateway classifies MCP via `MCP-Protocol-Version` header on TLS-inspected traffic; dashboard shows total MCP requests, unique users/servers, shadow (non-Portal) servers. **No traffic volumes published** — capability evidence only, negative for quantities. | How Cloudflare detects MCP traffic and helps secure it (Cloudflare Blog) | https://blog.cloudflare.com/mcp-security-updates | vendor (~0.50) | "Visibility into MCP traffic" bullets |
| 17 | AWS, Oct 13, 2025: Bedrock AgentCore GA; AgentCore Gateway "now connects to existing MCP servers in addition to transforming APIs and Lambda functions into agent-compatible tools", IAM + OAuth supported (vendor claim). | Amazon Bedrock AgentCore is now generally available (AWS) | https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available | vendor (~0.50) | AgentCore Gateway paragraph |
| 18 | GitHub official MCP server repo (api.github.com, fetched 2026-12-12): 35,189 stars, 5,527 forks, created 2025-03-04, pushed 2026-12-11. `modelcontextprotocol/servers` reference repo: 92,766 stars (secondary read 91,449 on 2026-10-21 — consistent growth). Stars measure attention, not deployments. | GitHub API repo objects | https://api.github.com/repos/github/github-mcp-server | repo (measured; ~0.30 as adoption evidence, higher as existence/activity evidence) | `stargazers_count`, `pushed_at` |
| 19 | Awesome MCP Servers list (punkpeye), my count 2026-12-12: 5,055 entries under Server Implementations (method: count `^- [` bullets in that section of raw README, 1,845,632 bytes); repo 99,055 stars / 22,362 forks (GitHub API). Curated-list count, not a census. | Awesome MCP Servers (GitHub raw README) | https://raw.githubusercontent.com/punkpeye/awesome-mcp-servers/main/README.md | repo (measured by me) | `## Server Implementations` section |
| 20 | Smithery (operator listing, fetched 2026-12-12): `/servers` shows **215 servers**; `/future` announces shutdown of Smithery's MCP Proxy/managed identity on **Oct 31, 2026**, refunds since Aug 5, registry continues as public directory "powered by Arcade.dev" with a "curated set of verified servers". Count method unstated beyond "curated/verified" framing. Homepage meanwhile markets "thousands of tools and services". | Smithery servers + future notice | https://www.smithery.ai/servers ; https://www.smithery.ai/future | vendor (registry operator) | "215 servers" header; `/future` "What stays / What stops working" |
| 21 | PulseMCP directory (fetched 2026-12-12): **21,443 Servers**; notice: "New server submissions and listing changes are still paused while we rework how we ingest and manage listings." Counting method unstated. | PulseMCP MCP Server Directory | https://www.pulsemcp.com/servers | review_platform (~0.70 base; method unstated, paused ingestion lowers weight) | header count + pause notice |
| 22 | Glama MCP directory (fetched 2026-12-12): **142,532 servers. Updated 2026-12-11 23:08**. Counting method unstated on listing page; magnitude implies auto-ingestion (GitHub-wide crawl) rather than submission curation — inference, flagged. | Glama MCP servers | https://glama.ai/mcp/servers | review_platform (~0.70 base; method unstated) | page header |
| 23 | mcp.so: **no total server count stated** on homepage or `/servers` in either scrape (negative result). Ambiguous numerals in scrape (e.g. 16,931) not attributable to a total — not used. | mcp.so | https://mcp.so/servers | review_platform | full-page grep (absent) |
| 24 | Stack Overflow Developer Survey 2025 (fieldwork 2025; page fetched 2026-12-12): AI tools used/planned 84% (51% of professional devs daily); AI agents at work daily 14.1% / weekly 9.0% / monthly 7.8% (n=31,877); among agent-using devs (n=5,797 for the purpose question), **MCP servers 34.4%**, integration with external agents/APIs 38.3%, orchestration 28.1%. Denominators stated per question. | AI \| 2025 Stack Overflow Developer Survey | https://survey.stackoverflow.co/2025/ai | review (0.70 + 0.10 sample stated = ~0.80) | §3.1 "84%… 51% daily"; §3.3 agent-use and MCP-purpose charts with Responses counts |
| 25 | Postman State of the API 2025 (n>5,700 developers/architects/executives; PDF fetched): MCP awareness ~70% ("two-thirds"), regular use **10%**, occasional/experimental 19%, plan to explore 24%, not familiar 31%; only 24% design APIs for AI agents; 51% cite unauthorized agent access as top security risk. Vendor-run survey. | Postman 2025 State of the API Report | https://voyager.postman.com/doc/postman-state-of-the-api-report-2025.pdf | vendor_blog (vendor-run; publisher sells API platform; 0.35 base, sample stated) | "MCP is early, but it's gaining momentum" p.14 area; executive summary trends |
| 26 | Postman telemetry (same report, vendor measurement): OpenAI = 56% of total Postman AI traffic, 4.2M calls over past 12 months. Traffic share inside one vendor's network, not market traffic. | Postman 2025 State of the API Report | https://voyager.postman.com/doc/postman-state-of-the-api-report-2025.pdf | vendor_blog (vendor telemetry) | "OpenAI dominates AI traffic" callout |
| 27 | Stacklok State of MCP in Software 2026 (surveyed Dec 2025; report Jan 2026): n=300 senior technical leaders, 100 each in Software / Financial Services / Retail; 78% US, 12% Canada, 10% UK; ~60% at >5,000-employee organisations. Software subset: limited production 26% + broad production 19% = **45%** in production; all-industry 41% (29%+12%); 49% of software respondents call MCP a top-5 initiative; security = top obstacle at 64%. Vendor-run (Stacklok sells MCP governance). | State of MCP in Software 2026 (Stacklok landing + PDF) | https://stacklok.com/resources/state-of-mcp-in-software-2026 (PDF: https://stacklok.com/wp-content/uploads/2026/01/State-of-MCP-in-Software-2026_FINAL.pdf) | vendor_blog (0.35; method/sample stated in PDF) | PDF: Introduction (n, timing), Respondent Profile, MCP Progress chart; landing bullets |
| 28 | Shopify Catalog MCP (vendor docs/blog): Catalog MCP server lets agents search/discover products across Shopify merchants; early access announced May 21, 2025 with Perplexity named. No merchant/product counts published in fetched pages (search result + docs snippet; weaker locator). | Shopify Catalog MCP server docs | https://shopify.dev/docs/agents/catalog/catalog-mcp | vendor (search-result only for dating) | docs heading (search snippet) |

## Theory

Adoption of an agent interface is a two-sided standardisation process, and the quantities above sit at different points of one funnel. Formalising the funnel prevents the three standard errors in MCP adoption writing: quoting listings as usage, downloads as users, and awareness as production.

**Funnel.** Let, for a stated population and date:

`A ⊇ T ⊇ R ⊇ P` — aware, tried/experimenting, regular users, production deployments,

with stage ratios `T/A`, `R/T`, `P/R` each < 1 in every measured population found:

- Postman 2025 (API professionals, n>5,700): A = 70%, T ≈ 19% occasional + 10% regular, R = 10% ⇒ `R/A ≈ 0.14`.
- Stack Overflow 2025 (developers): agent use daily-or-weekly = 23.1% of all respondents; MCP among agent users = 34.4% ⇒ MCP practice among all devs ≈ 0.344 × (share using agents for dev tasks). The survey does not give the intersection directly; multiplying the two published marginals (agent-purpose base n=12,301 for industry purposes vs n=5,797 for general purposes) would mix denominators and is **not** done here.
- Stacklok Dec 2025 (senior leaders, large enterprises): P = 41% all-industry, 45% software — an *organisational* production rate in a self-selected, MCP-interested sample, not comparable to individual-use rates. Its own familiarity chart (50% experimenting, 11% building/using in production personally) shows the same funnel inside one sample.

**Worked numeric instance (why denominator discipline matters).** "34.4% use MCP" (Stack Overflow) and "10% use MCP regularly" (Postman) and "45% run MCP in production" (Stacklok software) are simultaneously true because the bases are agent users (n=5,797), API professionals (n>5,700), and 100 senior leaders at large software firms respectively. Any synthesis quoting one without its base is wrong by construction.

**Registry counts as supply, not demand.** A listing count `L(registry, method, date)` counts supply-side artefacts under that registry's inclusion rule. Three rules coexist: curated-verified (Smithery 215 after its proxy shutdown), submission/ingestion-curated (PulseMCP 21,443 with ingestion paused), and auto-crawl (Glama 142,532 — method unstated, magnitude implies crawl; inference). The official registry is the closest to a census of *public, namespace-verified* servers (47,267 active on 2026-10-21 per Finding 2; my Dec 2026 enumeration in Finding 1), and even it excludes private servers entirely. Ratio Glama/PulseMCP ≈ 6.6× on the same week is a pure method effect.

**Downloads as distribution intensity.** npm/PyPI download counts `D` satisfy `D = installs + CI reinstalls + mirrors`, so `users ≤ D` with an unknown, probably large, multiplier. They are valid for *trend and order of magnitude*: TS SDK 102,851 (Dec 2024) → 31,258,519 (Sep 2025) → 269,930,250 (Sep 2026) is a ~2,624× rise in 21 months on identical API definitions (my recomputation; Dec 2024/Sep 2025 match the secondary source exactly, cross-validating it). They are invalid as user counts.

**Metering as the point where agent access becomes a priced product.** Google Workspace (Finding 12) is the first primary evidence found where agent/MCP access has explicit per-request prices ($0.10–$0.50/1k), quotas (5,000/day free), and a forced-migration date (REST-direct capped from Feb 2027; MCP billed from Apr 2027). Theory: once a platform can classify and meter agent traffic (Cloudflare's `MCP-Protocol-Version` classification, Finding 16, is the detection prerequisite), agent access moves from marketing surface to metered product — the observable signature of table-stakes status.

**Boundary conditions.** (i) All public counts exclude private/internal servers; enterprise production surveys (Stacklok) are the only window onto those, with vendor-selected samples. (ii) Forecasts (e.g. Gartner's "40% of enterprise apps will include task-specific agents by end-2026, up from <5% in 2025", via the checked-figures table in Finding 2's source) are not measurements and are excluded from Quantities. (iii) Vendor program announcements prove existence/scope, never uptake.

## Contradictions

1. **"78% of enterprise AI teams run MCP in production"** circulates widely; the secondary checked-figures table (Finding 2 source) states no checked survey gives this figure, and the strongest enterprise source found (Stacklok, n=300) gives 41% all-industry / 45% software. The 78% figure is rejected (no source found in this research either).
2. **Registry counts on the same week (2026-12-11/12): 215 (Smithery) vs 5,055 (Awesome list, my count) vs 21,443 (PulseMCP) vs 142,532 (Glama)** — a 663× spread. Not a factual dispute: four different inclusion rules. Any single-number "MCP has N servers" claim without registry+method+date is unsound.
3. **Smithery marketing vs Smithery fact:** homepage sells "thousands of tools and services" via its proxy while `/future` (fetched same day) announces the proxy/managed-identity shutdown on Oct 31, 2026, refunds since Aug 5, and a residual curated registry of 215 servers. The shutdown is the load-bearing fact; the homepage copy is stale marketing.
4. **npm Sep 2026 discrepancy:** secondary source (read 2026-10-21) reports 231.9M TS-SDK downloads for Sep 2026; the npm API today returns 269,930,250 for 2026-09-01→30. Its Dec 2024 (102,851) and Sep 2025 (31.3M) figures match my recomputation exactly (31,258,519), so the Sep 2026 gap is most plausibly late revision/backfill in npm's data or a window difference — unresolved, flagged, and the direct API value is used here.
5. **Anthropic's Dec 2025 "97M+ monthly SDK downloads"** (Finding 5, primary) vs direct measurement Dec 2026: TS SDK alone 405.5M in the last 30 days and Python `mcp` 374.3M last month (Findings 3–4). The vendor figure was not wrong when published; quoting it in Dec 2026 understates by ~4× per SDK.
6. **"9,400+ public MCP servers"** (widely quoted): secondary checked-figures table finds no primary source for 9,400; nearest primaries are Anthropic's 10,000+ active (Dec 2025, presumably all public servers, method unstated) and the official registry's 47,267 active (2026-10-21, stated method). Rejected as unsourced.
7. **Stacklok 41% vs 45%:** landing copy says "nearly half… in production, 19% broad"; the PDF chart splits are 26% limited + 19% broad = 45% for software, while 41% (29+12) is the all-industry figure. Secondary writing that assigns 41% to software misreads the chart (per Finding 2's checked table). Both numbers above are stated with their bases to avoid repeating the error.

## Gaps

1. **Private/internal MCP servers:** no count exists in any source found; every registry number excludes them. Enterprise production prevalence rests on one vendor survey (Stacklok, n=100 software leaders, US-heavy, large-enterprise only).
2. **Agent traffic volumes:** no publisher found reports total MCP request volumes, growth rates, or per-server usage distributions. Cloudflare publishes detection capability without volumes (Finding 16); Postman's 4.2M calls/56% (Finding 26) is one vendor's network share. The demand side is unmeasured in public.
3. **Revenue/market size for agent access:** no analyst market-size figure with stated method was located; Google's per-1k prices (Finding 12) are the only primary pricing evidence. Stripe/OpenAI monetisation for agents was announced as future ("share more details on how developers can monetize", Finding 9), not priced in fetched pages.
4. **Longitudinal same-method series:** only the secondary synthesis (Finding 2) and an independent researcher harvest it cites (21,643 servers, Aug 2026, "Kraishan") provide time series for the official registry. My single-date enumeration (Finding 1) cannot establish growth by itself.
5. **Survey comparability:** Stack Overflow (devs), Postman (API professionals), Stacklok (senior leaders, large enterprises) and JetBrains (not retrieved for MCP) sample different populations; no two MCP-adoption percentages are directly comparable without the funnel/denominator treatment in Theory.
6. **Registry quality/de-duplication:** no source found reports what share of Glama/PulseMCP listings are maintained, unique, or runnable. Listing counts therefore cannot support quality or fitness claims — only existence-of-supply claims.

## Quantities

All counts carry date + method or are flagged unstated. "Vendor claim" = reported by the seller/foundation, not independently measured.

| Quantity | Value | Unit / counting method | Date | Source (Finding #) |
|---|---|---|---|---|
| Official MCP Registry active servers | 47,267 | latest version per name, active only; registry API read by secondary source | 2026-10-21 | Finding 2 (press/secondary) |
| Official MCP Registry server names (incl. inactive) | 47,879 | unique names; 166,511 version records | 2026-10-21 | Finding 2 |
| Official MCP Registry count, my enumeration | 48,283 entries / 18,009 unique names in 34/36 first-letter shards (excl. `c`, `i`); final total with `c`+`i` shards: see Finding 1 | full pagination by shard, unique names + isLatest | 2026-12-12 | Finding 1 (measured) |
| Official registry remote-endpoint share | 66% (30,986) | active servers listing ≥1 remote; Streamable HTTP 30,256; SSE offered 1,077 | 2026-10-21 | Finding 2 |
| Official registry growth | 1,204 names by 2025-12-31 → 25,761 by 2026-08-31 → 47,879 by 2026-10-21; Sep 2026 alone +11,869 | first-published date per name in current registry | 2026-10-21 read | Finding 2 |
| Anthropic "active servers" | 10,000+ | method unstated (vendor/project) | 2025-12-09 | Finding 5 (vendor claim) |
| Smithery listed servers | 215 | curated verified set (method unstated beyond that); post-shutdown registry | fetched 2026-12-12 | Finding 20 |
| PulseMCP listed servers | 21,443 | method unstated; submissions paused | fetched 2026-12-12 | Finding 21 |
| Glama listed servers | 142,532 | method unstated; page updated stamp given | 2026-12-11 23:08 | Finding 22 |
| Awesome MCP Servers entries | 5,055 | my count of `^- [` bullets under Server Implementations, raw README | 2026-12-12 | Finding 19 (measured) |
| Claude marketplace listings | 1,303 ("Show all") | platform listing; connectors+plugins scope ambiguous | fetched 2026-12-12 | Finding 8 |
| npm TS SDK downloads | 102,851 (Dec 2024); 31,258,519 (Sep 2025); 269,930,250 (Sep 2026); 405,503,720 (last 30d) | npm API, installs incl. CI | fetched 2026-12-12 | Finding 3 (measured) |
| PyPI `mcp` downloads | 374,265,292 last_month | pypistats recent; excl. mirrors per source definition | fetched 2026-12-12 | Finding 4 (measured) |
| PyPI `fastmcp` downloads | 117,791,564 last_month | pypistats recent | fetched 2026-12-12 | Finding 4 (measured) |
| Anthropic monthly SDK downloads | 97M+ | vendor/project claim, TS+Python | 2025-12-09 | Finding 5 (stale) |
| Stack Overflow: MCP among agent users | 34.4% | survey, n=5,797 answering purpose question; multi-select | fieldwork 2025 | Finding 24 |
| Stack Overflow: agents daily at work | 14.1% | survey, n=31,877 | fieldwork 2025 | Finding 24 |
| Postman: MCP regular use | 10% (aware ~70%) | vendor survey n>5,700 | 2025 | Finding 25 |
| Postman: design APIs for agents | 24% | vendor survey n>5,700 | 2025 | Finding 25 |
| Postman AI traffic | OpenAI 56% share; 4.2M calls/12mo | vendor telemetry, own network | 2025 report | Finding 26 (vendor) |
| Stacklok: orgs in production (software) | 45% (26 limited + 19 broad) | vendor survey, n=100 software leaders of 300 | Dec 2025 | Finding 27 |
| Stacklok: orgs in production (all 3 industries) | 41% (29 + 12) | vendor survey n=300 | Dec 2025 | Finding 27 |
| Stacklok: security as top obstacle | 64% | vendor survey (software) | Dec 2025 | Finding 27 |
| Google Workspace MCP quota (free) | 5,000 req/day/project/product | Standard Tier cap, 8 GA MCP servers | from 2026-11-24 | Finding 12 (vendor docs) |
| Google Workspace MCP prices (Scaled) | $0.10 / $0.20 / $0.25 / $0.50 per 1,000 req | Light/Medium/Plus/Premium buckets; MCP billed from 1st request from 2027-04-01 (Gmail/Calendar/Drive) | tiers launched 2026-11-24; billing 2027-04-01 | Finding 12 |
| GitHub MCP server repo | 35,189 stars; 5,527 forks | GitHub API | fetched 2026-12-12 | Finding 18 (measured) |
| Cloudflare MCP servers (first-party) | 13 servers | vendor table | 2025-05-01 | Finding 15 (vendor) |
| Anthropic Integrations launch partners | 10 services | vendor announcement | 2025-05-01 | Finding 7 (vendor) |

Research cost quantity (per `DEEP-RESEARCH.md` §6): this note used ~10 search queries, ~25 direct fetches, 2 PDF extractions, and 1 API enumeration script; token spend unmeasured by the harness for this subagent (recorded as `unmeasured` — no per-tier metering available in this session).

Coordinator addendum (2026-12-13): the c+i exclusion in Finding 1 is closed by full enumeration — GET /v0.1/servers?limit=100 paginated by nextCursor to exhaustion (3,482 pages, 3,482-2 cursor chains, 2026-12-13T07:18Z): 348,118 entries, 90,908 unique names, 90,906 isLatest entries, 89,573 active-latest names. Per-first-letter: c = 51,814 entries / 20,967 names; i = 247,244 / 51,609 (io.github.* dominated); non-c/i subtotal 49,060 / 18,332 vs Finding 1's 48,283 / 18,009 (34/36 shards, 2026-12-12) — consistent with one day of growth. Summary: `fragments/registry-enumeration-2026-12-13.json`. F-AGENTIC-Q7-02 updated accordingly.

## Decisions

1. **Official-registry count method:** paginate the public API myself (unique `server.name`, `isLatest`) rather than quoting any secondary total, because the API exposes no total field. The Oct 21, 2026 secondary count (47,267 active) is retained as Finding 2 with its date/method, explicitly as corroboration, not as my measurement.
2. **Vendor label applied to every platform program** (Microsoft, Google, Salesforce, Stripe, AWS, Cloudflare, OpenAI, Anthropic, Shopify): rows prove existence/scope/date only. No scale score anywhere in this note rests on a vendor announcement alone.
3. **Unsourced figures excluded from Quantities:** "78% production", "9,400+ servers", HubSpot/Salesforce deployment counts — recorded in Contradictions as rejected, with the checking source named.
4. **Downloads reported as installs, never users**, with the CI-reinstall caveat stated at first use; trend ratios computed only within identical API definitions.
5. **Secondary synthesis (Digital Applied) used as press-tier corroboration**, and its checkable numbers (npm Dec 2024/Sep 2025) independently re-measured; where re-measurement disagreed (Sep 2026 npm), the direct API value is used and the discrepancy flagged rather than averaged.
6. **Survey percentages always carry population + n + date** (funnel discipline, Theory). No cross-population averaging.

## Rejected options

- **mcp.so ambiguous numerals** (e.g. "16,931" appearing in scrape without a total label): not attributable to a counting method; excluded, recorded as negative result.
- **JetBrains MCP adoption figure:** landing-page scrape contains no MCP mention; without the full report data I will not claim either presence or absence of an MCP measure in that survey.
- **Gartner forecast as adoption evidence:** "40% of enterprise apps will include task-specific agents by end-2026" is a forecast (via Finding 2's checked table); excluded from Quantities, usable only as a labelled forecast.
- **Single-number server census:** choosing any one registry's count as "the" MCP server count was rejected (Contradictions #2); the method-spread is itself the finding.
- **Stripe blog URL** (`stripe.com/blog/mcp` → 404): rejected as a source; Stripe's own MCP docs page used instead, with its dateless status flagged.

## Negative results

1. **mcp.so publishes no total server count** on homepage or `/servers` (two scrapes, full-text grep). Negative.
2. **Smithery homepage states no count** ("thousands of tools" marketing copy only); the count (215) was found only on `/servers`, after the proxy-shutdown restructuring.
3. **Official MCP Registry API has no total-count endpoint** (`metadata.count` = page size; `/v0.1/stats` and `/v0.1/servers/count` return 404, fetched 2026-12-12).
4. **Cloudflare's MCP-traffic announcement publishes no traffic volumes** (no request counts, growth rates, or shadow-traffic prevalence) despite being a traffic-detection product launch.
5. **No independent agent-traffic or MCP revenue/market-size measurement located** in ~10 logged queries: every traffic number found is one vendor's own telemetry (Postman) or a price list (Google).
6. **Salesforce Developer Blog and microsoft.com block direct curl/firecrawl** (403/"Oops" pages, fetched 2026-12-12); content recovered via read_page on search-returned URLs. Recorded so the coordinator's archiver budget for the 403 route.
7. **JetBrains Developer Ecosystem 2025 landing page contains no MCP mention** in fetched text (2,825 chars extracted; JS-driven report, so this is a not-found, not a proof of absence).

## Depth review

Scores 0–3 per `DEEP-RESEARCH.md` §9, judged by the researcher (single pass, no second reviewer available in this subagent session — recorded honestly per the AI-native execution rules).

| Axis | Score | Sentence |
|---|---|---|
| Specificity | 3 | Load-bearing claims carry numbers, dates, denominators, and URLs (e.g. npm Sep 2026 = 269,930,250 by direct API recomputation; Stack Overflow MCP 34.4% with n=5,797). |
| Independence | 2 | Independent/measurement sources exist (my API enumerations, Stack Overflow survey), but the enterprise-production claim rests on one vendor survey (Stacklok) and the registry time-series on one secondary synthesis; no analyst-grade independent MCP adoption study was found. |
| Corroboration | 2 | Registry magnitude corroborated three ways (my enumeration, secondary Oct-21 read, independent Aug-2026 harvest cited); platform programs each rest on the vendor's own announcement alone, by necessity — existence is corroborated by counterparties (e.g. Anthropic naming Cloudflare/Stripe) only partially. |
| Contradiction | 3 | Multiple vendor/popular claims contradicted with evidence: 78% figure, 9,400 count, Smithery homepage vs shutdown, stale 97M downloads figure. |
| Completeness | 2 | Covers registries, programs (7 platforms), pricing/quota, traffic telemetry, and 3 surveys; misses private-server prevalence, per-server usage distributions, and any revenue sizing (Gaps 1–3). |
| Actionability | 2 | Funnel + counting-method rules give the synthesis usable wording ("quote count, source, date, method"); the table-stakes call (below) is a judgement, not a measurement the next lane can re-run mechanically. |

**Weakest claim.** Table-stakes inference: that metered pricing (Google Workspace, Finding 12) plus hyperscaler programs (Findings 10, 11, 13, 17) make agent access table-stakes in 2026. It rests on vendor supply announcements and one vendor's price list; no demand-side volume confirms buyers are paying at scale. It is an inference from supply structure, labelled as such here.

**What evidence would change the conclusion.** (i) Published MCP request volumes from a neutral measurer (e.g. Cloudflare Radar-style aggregate) showing flat/declining agent traffic; (ii) a second independent enterprise survey putting production use <10%; (iii) Google removing MCP-specific pricing/quota tiers. Any of these would downgrade "table-stakes trajectory" to "differentiating, supply-led".

**What was not checked, and why.** JetBrains full report data (JS payload not extracted); Kraishan's Aug-2026 harvest primary (cited only through the secondary synthesis); Anthropic's Dec-2025 "10,000 active servers" method (no method statement found on the fetched page); per-registry de-duplication/quality rates (no source found). Each is a named gap above rather than silently skipped.

**What was fixed during the research.** (1) Initial single-cursor registry enumeration hit a 100-page cap mid-alphabet (3,303 names, incomplete) — replaced with a sharded enumeration and the no-total-endpoint negative recorded, instead of reporting the partial count as a total. (2) The secondary source's Sep-2026 npm figure (231.9M) was initially taken at face value; direct recomputation gave 269,930,250 — direct API adopted, discrepancy flagged (Contradictions #4). (3) Stacklok's 41%/45% confusion caught via the secondary checked-figures table and the PDF chart splits; both figures now carry explicit bases (Contradictions #7).
