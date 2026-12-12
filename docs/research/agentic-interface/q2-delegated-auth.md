# Q2 — Delegated agent authentication: how it is done and attacked

Research date: 2026-12-12. Repository: `/Users/nyimbiodero/src/pjs/tooling/pfct`.
Protocol: `DEEP-RESEARCH.md`, `RESEARCH.md`, topic plan `docs/research/agentic-interface/README.md` (row Q2).

## Question and framing

**Question (verbatim from topic plan):** How is delegated agent authentication done and attacked
(OAuth 2.1 flows for MCP, token exchange, scopes, consent, audience restriction, revocation),
per specs and security analyses? The commission adds: dynamic client registration and resource
indicators, token exchange RFC 8693, scopes/consent/audience restriction, API keys vs OAuth
tradeoffs, revocation, enterprise agent identity. Per specs (modelcontextprotocol.io authorization
pages, IETF RFCs via rfc-editor.org) and security analyses. Vendor docs labelled as vendor claims.

**Assumptions.**
1. "Agent" = an MCP client (or equivalent API client) acting for a resource owner, usually a
   public client with no pre-existing relationship to the authorization server (AS).
2. The hard cases are cross-domain: MCP proxy → third-party API, and enterprise IdP → SaaS API.
3. Presence of a spec mechanism ≠ deployment. Spec text is evidence for *how it is done* in the
   normative sense; deployment prevalence is unknown unless measured (see Quantities/Gaps).

**Framings considered.**
1. *MCP-only survey:* describe MCP authorization only. Rejected as sole framing: token exchange,
   identity chaining and XAA are generic OAuth, and PFCT must stay protocol-neutral (topic plan).
2. *OAuth-generic only:* rejected: MCP adds the specific new attacks (proxy confused deputy via
   consent cookies, token passthrough, CIMD SSRF, localhost redirect impersonation) that generic
   OAuth texts do not name.
3. *Chosen:* MCP authorization spec (2025-11-25, with 2025-06-18 for delta) as the spine, grounded
   in the IETF documents it normatively cites, plus the MCP Security Best Practices attack
   catalogue, plus enterprise-identity drafts (identity chaining, XAA) labelled draft/vendor.

**Sub-questions decomposed (stage 2).**
SQ1 Which grants/flows does MCP mandate or forbid today (OAuth 2.1 draft-13 subset)?
SQ2 How is a previously unknown client registered (pre-registration, CIMD, RFC 7591 DCR) and what new attacks does each admit?
SQ3 How is a token bound to one resource (RFC 8707 `resource`, RFC 9728 metadata, `aud` validation) and what happens on failure (passthrough)?
SQ4 How are scopes selected, challenged and stepped up, and what is the internal tension between "request all" and minimization?
SQ5 How does delegation across domains work (RFC 8693 token exchange, `act` claim, RFC 7523 JWT grant) and how does identity chaining compose it?
SQ6 How does it fail: confused deputy, code interception/injection, open redirect, SSRF via discovery/CIMD, session hijack, token theft, scope overbreadth?
SQ7 What are the revocation/introspection/sender-constraint semantics and their limits (RFC 7009, RFC 7662, RFC 9449 DPoP, RFC 9700)?
SQ8 API keys vs OAuth, and enterprise agent identity (XAA, identity chaining): what is settled spec, what is draft, what is vendor claim?

## Search lanes

Lane used: **direct known-URL curl fetches** (`curl -sL`) and **`firecrawl-local scrape <url>`**
for JS/vendor pages, per commissioning instruction (measured 2026-12-12: built-in websearch
keyless-refused, DuckDuckGo anomaly-blocked, Firecrawl cloud search needs sign-in — re-confirmed
below). No search-engine query was available; URLs were taken from normative cross-references in
the MCP specification itself. Every fetch, verbatim:

```
curl -sL -w "\nHTTP %{http_code} %{url_effective} %{size_download}\n" -o mcp-auth-2025-11-25.html "https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization"
# HTTP 200 https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization 321935
curl -sL -o mcp-auth.md          "https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md"        # HTTP 200 42130 bytes
curl -sL -o mcp-auth-2025-06-18.md "https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization.md"      # HTTP 200 21314 bytes
curl -sL -o mcp-security_bp.md   "https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices.md" # HTTP 200 37956 bytes
curl -sL -o rfc8693.txt https://www.rfc-editor.org/rfc/rfc8693.txt   # HTTP 200 63031
curl -sL -o rfc7591.txt https://www.rfc-editor.org/rfc/rfc7591.txt   # HTTP 200 87811
curl -sL -o rfc8707.txt https://www.rfc-editor.org/rfc/rfc8707.txt   # HTTP 200 25698
curl -sL -o rfc9700.txt https://www.rfc-editor.org/rfc/rfc9700.txt   # HTTP 200 124673
curl -sL -o rfc7662.txt https://www.rfc-editor.org/rfc/rfc7662.txt   # HTTP 200 36591
curl -sL -o rfc7009.txt https://www.rfc-editor.org/rfc/rfc7009.txt   # HTTP 200 23517
curl -sL -o rfc8414.txt https://www.rfc-editor.org/rfc/rfc8414.txt   # HTTP 200 53831
curl -sL -o rfc9126.txt https://www.rfc-editor.org/rfc/rfc9126.txt   # HTTP 200 44395
curl -sL -o rfc9396.txt https://www.rfc-editor.org/rfc/rfc9396.txt   # HTTP 200 65926
curl -sL -o rfc9449.txt https://www.rfc-editor.org/rfc/rfc9449.txt   # HTTP 200 92478
curl -sL -o rfc9728.txt https://www.rfc-editor.org/rfc/rfc9728.txt   # HTTP 200 60352
curl -sL -o rfc6750.txt https://www.rfc-editor.org/rfc/rfc6750.txt   # HTTP 200 38949
curl -sL -o rfc9068.txt https://www.rfc-editor.org/rfc/rfc9068.txt   # HTTP 200 35141
curl -sL -o rfc7636.txt https://www.rfc-editor.org/rfc/rfc7636.txt   # HTTP 200 39482
curl -sL -o rfc7523.txt https://www.rfc-editor.org/rfc/rfc7523.txt   # HTTP 200 26459
curl -sL -o draft-oauth21.html  "https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13"        # HTTP 200 475023
curl -sL -o draft-oauth21.txt   "https://www.ietf.org/archive/id/draft-ietf-oauth-v2-1-13.txt"          # HTTP 200 224331
curl -sL -o draft-id-chaining.html "https://datatracker.ietf.org/doc/html/draft-ietf-oauth-identity-chaining-06" # HTTP 200 176476
curl -sL -o draft-id-chaining.txt  "https://www.ietf.org/archive/id/draft-ietf-oauth-identity-chaining-06.txt"    # HTTP 200 (58K)
curl -sL -o draft-cimd.html "https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00" # HTTP 200 100918
curl -sL -o draft-cimd.txt  "https://www.ietf.org/archive/id/draft-ietf-oauth-client-id-metadata-document-00.txt"   # HTTP 200 26867
firecrawl-local scrape https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks  # success, 18227 bytes JSON (tool-poisoning; adjacent to Q5, used only for boundary)
firecrawl-local scrape https://developers.cloudflare.com/agents/model-context-protocol/authorization/ # success, 28408 bytes JSON — VENDOR doc
firecrawl-local scrape https://www.okta.com/solutions/cross-app-access/                               # success, 10973 bytes JSON — VENDOR doc
firecrawl-local scrape https://simonwillison.net/2025/Mar/28/mcp-confused-deputy/                      # success transport, HTTP 404 page (guessed URL — negative, see below)
firecrawl-local scrape https://openid.net/specs/openid-connect-cross-app-access-1_0.html              # {"success":false,"code":"SCRAPE_TIMEOUT"} — negative
firecrawl-local scrape https://developers.okta.com/docs/guides/xaa-overview/main/                     # {"success":false,"code":"SCRAPE_TIMEOUT"} — negative
firecrawl-local search "MCP OAuth confused deputy token passthrough security analysis"                # sign-in wall: "Firecrawl cloud needs a sign-in for this" — negative
curl -sL -o owasp-mcp.html https://owasp.org/www-project-mcp-top-10/                                  # HTTP 200 117213 bytes (eventually; first attempt exceeded 120 s tool timeout and backgrounded)
curl -sL -o xaa.html https://openid.net/specs/openid-connect-cross-app-access-1_0.html                # HTTP 000 0 bytes — negative (confirmed on background completion)
```

Date for all fetches: 2026-12-12. Scratch copies held under the session temp dir
(`.../T/opencode/q2/`); coordinator archives centrally per commission (this note writes nothing
under `docs/research/sources/`).

## Findings

Kinds are guesses per `RESEARCH.md` vocabulary (coordinator reclassifies at archiving).
`regulator` = standards body (IETF/MCP spec). Vendor = sells into the capability.

| # | Claim | Source title | Exact URL | Kind (guess) | Locator |
|---|---|---|---|---|---|
| F1 | MCP authorization is **OPTIONAL**; HTTP transports SHOULD conform, STDIO SHOULD NOT (credentials from environment instead), other transports MUST follow established best practices. A protected MCP server is an OAuth resource server, an MCP client is an OAuth client, the AS is separate-or-colocated and out of scope. | Authorization — Model Context Protocol (2025-11-25) | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md | regulator | "Protocol Requirements"; "Roles" |
| F2 | The basis is a **selected subset** of: OAuth 2.1 draft-ietf-oauth-v2-1-**13**, RFC 8414 (AS metadata), RFC 7591 (DCR), RFC 9728 (Protected Resource Metadata), draft Client ID Metadata Documents (-00). AS MUST implement OAuth 2.1 for confidential and public clients; MCP servers MUST implement RFC 9728 and clients MUST use it for discovery; AS MUST offer RFC 8414 and/or OIDC Discovery, clients MUST support both. | Authorization — MCP (2025-11-25) | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md | regulator | "Standards Compliance"; "Overview" items 1–5 |
| F3 | Discovery flow: unauthenticated request → `401` with `WWW-Authenticate: Bearer resource_metadata="…", scope="files:read"` (RFC 6750 §3) → fetch Protected Resource Metadata (`authorization_servers`, `scopes_supported`) → fetch AS metadata trying, for path issuers: RFC 8414 path-insertion, then OIDC path-insertion, then OIDC path-appending. Clients MUST support header-URL and well-known fallback (`/.well-known/oauth-protected-resource[/path]`, then root). Multiple ASes may be listed; selection is the client's (RFC 9728 §7.6). | Authorization — MCP (2025-11-25) | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md | regulator | "Protected Resource Metadata Discovery Requirements"; "Authorization Server Metadata Discovery" |
| F4 | **Scope challenge set is authoritative and has no required relation** to `scopes_supported`: it MAY be subset, superset, or neither; clients MUST NOT assume any relationship and MUST treat the challenge scopes as authoritative for the current request. Insufficient scope at runtime → `403` + `error="insufficient_scope"` + `scope` + `resource_metadata` (RFC 6750 §3.1); client SHOULD step up (re-authorize with larger set, bounded retries). | Authorization — MCP (2025-11-25) | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md | regulator | "WWW-Authenticate…scope parameter"; "Scope Challenge Handling" |
| F5 | Client registration priority: (1) pre-registered, (2) **Client ID Metadata Documents** (HTTPS URL as `client_id`, MUST contain `client_id`/`client_name`/`redirect_uris`, AS MUST fetch, exact-match `client_id`, validate redirect URIs, SHOULD cache), (3) **DCR as fallback/back-compat**, (4) manual entry. DCR in 2025-11-25 is **MAY** and "included for backwards compatibility"; in 2025-06-18 it was **SHOULD**. AS advertises CIMD via `client_id_metadata_document_supported: true`. | Authorization — MCP (2025-11-25); delta vs (2025-06-18) | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md ; https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization.md | regulator | "Client Registration Approaches", "Dynamic Client Registration"; 2025-06-18 "Overview" item 2 |
| F6 | CIMD admits two named attacks: **AS-as-SSRF-target** (AS fetches an attacker-chosen URL; SHOULD avoid private/loopback, consider network policy; MCP BP extends to client-side discovery SSRF incl. `169.254.169.254`, DNS rebinding, redirect chains) and **localhost redirect impersonation** (attacker presents the legitimate client's metadata URL, binds any localhost port as `redirect_uri`, user sees the legitimate client's name). Mitigations: display hostname/redirect host, warnings for localhost-only, optional attestation/trust policies (domain allowlists, reputation, domain age). CIMD §6.6 recommends max **5 KB** metadata response. | Authorization — MCP (2025-11-25) "Client ID Metadata Document Security"; draft-ietf-oauth-client-id-metadata-document-00 §6.4–6.6 | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md ; https://www.ietf.org/archive/id/draft-ietf-oauth-client-id-metadata-document-00.txt | regulator | MCP "Authorization Server Abuse Protection", "Localhost Redirect URI Risks", "Trust Policies"; CIMD draft §6.5, §6.6 |
| F7 | **Resource Indicators are mandatory for clients, audience validation mandatory for servers:** clients MUST send RFC 8707 `resource` (canonical server URI, no fragment, SHOULD most-specific, no trailing slash convention) in **both** authorization and token requests regardless of AS support; servers MUST validate the token was issued for them (`aud`, RFC 9068) and MUST reject others with 401/403. RFC 8707: AS SHOULD audience-restrict to indicated resource(s); single-resource is recommended where possible. | Authorization — MCP (2025-11-25); RFC 8707 | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md ; https://www.rfc-editor.org/rfc/rfc8707.txt | regulator | MCP "Resource Parameter Implementation", "Access Token Privilege Restriction"; RFC 8707 §2 |
| F8 | **Token passthrough is forbidden:** an MCP server that receives a client token MUST NOT forward it unmodified to a downstream API; it MUST obtain its own token from the upstream AS as a client. Risks named: control circumvention (rate-limit/validation keyed on audience), audit-trail loss (opaque upstream token hides which MCP client acted), trust-boundary collapse, stolen-token proxying. | Authorization — MCP (2025-11-25); Security Best Practices "Token Passthrough" | https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices.md | regulator | "Token Passthrough — Risks/Mitigation"; MCP auth "MUST NOT accept or transit any other tokens" |
| F9 | **Confused deputy (MCP proxy variant) requires the conjunction:** static upstream `client_id` ∧ dynamic registration downstream ∧ upstream consent cookie ∧ no per-client consent at the proxy. Attack: attacker dynamically registers with `redirect_uri=attacker.com`, sends victim a crafted link; consent cookie skips the upstream consent screen; code is delivered via the proxy to the attacker. Mitigation (MUSTs): per-client consent registry checked *before* upstream flow, consent UI naming client/scopes/redirect_uri with CSRF + anti-framing, `__Host-`+Secure+HttpOnly+SameSite=Lax consent cookies bound to `client_id`, exact redirect matching, `state` issued single-use (≈10 min) **only after** MCP-level consent. | Security Best Practices — MCP (2025-11-25) | https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices.md | regulator | "Confused Deputy Problem — Vulnerable Conditions, Attack Description, Mitigation" |
| F10 | OAuth 2.1 (draft-13) hardening vs 2.0: authorization-code grant extended with **PKCE by default**; implicit grant (`response_type=token`) **removed** (leakage/injection, cannot be sender-constrained); resource-owner-password grant **omitted**; bearer tokens in URI query string omitted; refresh tokens for public clients MUST be sender-constrained or one-time-use/rotated; exact-match redirect URIs. MCP adds: clients MUST use `S256` when capable and MUST refuse to proceed if AS metadata lacks `code_challenge_methods_supported`. | draft-ietf-oauth-v2-1-13 §10–10.1; RFC 9700 §§2.1.2, 2.2.2, 2.3; RFC 7636 | https://www.ietf.org/archive/id/draft-ietf-oauth-v2-1-13.txt ; https://www.rfc-editor.org/rfc/rfc9700.txt ; https://www.rfc-editor.org/rfc/rfc7636.txt | regulator | OAuth 2.1 draft "§10 changes", §10.1; RFC 9700 §2.3 "Access Token Privilege Restriction"; MCP auth "Authorization Code Protection" |
| F11 | RFC 9700 (OAuth 2.0 Security BCP, Jan 2025): tokens SHOULD be audience-restricted to a specific/small set of resource servers and every RS MUST verify per request; sender-constrained tokens (mTLS RFC 8705 / DPoP RFC 9449) SHOULD prevent misuse of stolen/leaked tokens; public clients MUST use PKCE; refresh tokens for public clients MUST be sender-constrained or rotated. **None of these is imposed as a MUST on MCP servers by the MCP spec** beyond Bearer-header use and `aud` validation (F7/F10). | RFC 9700 | https://www.rfc-editor.org/rfc/rfc9700.txt | regulator | §2.2.2, §2.3, §4.10.1–4.10.2 |
| F12 | **RFC 8693 token exchange** distinguishes *impersonation* (A indistinguishable from B) from *delegation* (A keeps its identity, acts for B; composite token carries subject + `actor_token`/`act` chain). Request: `grant_type=urn:ietf:params:oauth:grant-type:token-exchange`, REQUIRED `subject_token(+type)`, OPTIONAL `actor_token(+type)`, `resource`/`audience`/`scope`. Rights requested = **Cartesian product** of scopes × target services (§2.1.1). Exchange does **not** by itself revoke/link input↔output tokens; revocation propagation "may still be appropriate… not a general property". Unauthenticated exchange lets a compromised token be laundered into other tokens — hence client authentication matters. | RFC 8693 | https://www.rfc-editor.org/rfc/rfc8693.txt | regulator | §1.1, §2.1, §2.1.1, §2.2.1 |
| F13 | **Identity chaining across domains** (draft-ietf-oauth-identity-chaining-06, expires 2026-03-16): compose RFC 8693 (domain A AS issues JWT authorization grant) + RFC 7523 JWT grant (present to domain B AS → access token for B), preserving user/authorization context and claims transcription across domains without interactive re-consent where trust exists. Use cases include enterprise-SSO-to-API and CI→external resources. Security §5.3: domain-A AS SHOULD authenticate the client and verify it is authorized to use the subject token. **This is an Internet-Draft, not an RFC.** | draft-ietf-oauth-identity-chaining-06 | https://www.ietf.org/archive/id/draft-ietf-oauth-identity-chaining-06.txt | regulator | Abstract; §1, §2, §2.3–2.4, §5.3, App. A.4–A.5 |
| F14 | Revocation/introspection are **separate, optional endpoints**: RFC 7009 revocation (POST, HTTPS MUST, invalidation immediate, MAY cascade to tokens from same grant; invalid token → success, no error oracle) and RFC 7662 introspection (`active` = not expired, not revoked, valid for the introspecting RS; endpoint MUST be TLS-protected). MCP spec (2025-11-25) **does not require** MCP servers to introspect or ASes to expose revocation; it requires short-lived tokens + refresh rotation for public clients as theft mitigation. | RFC 7009; RFC 7662; MCP Authorization | https://www.rfc-editor.org/rfc/rfc7009.txt ; https://www.rfc-editor.org/rfc/rfc7662.txt ; https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization.md | regulator | RFC 7009 §1–2; RFC 7662 §2; MCP auth "Token Theft" |
| F15 | Remaining MCP attack catalogue (Security BP): **session hijacking** (session ID as auth = forbidden; MUST verify token per request, bind session to user derived from token), **OAuth URL XSS/RCE** (`javascript:`/shell-opened authorization URLs; MUST allowlist http/https, no shell execution), **stdio proxy escalation** (XSS → stolen proxy token → arbitrary local command spawn), **scope overbreadth** (omnibus `*`/`all` scopes in `scopes_supported` + client requesting all = large blast radius on theft). | Security Best Practices — MCP (2025-11-25) | https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices.md | regulator | "Session Hijacking", "OAuth Authorization URL Validation", "stdio Transport Security…", "Scope Minimization" |
| F16 | **Vendor claim (Cloudflare):** their Workers OAuth Provider implements both AS (`OAuthAuthorizationServer`) and RS (`OAuthResourceServer`) roles for MCP, token validated per-request over a Service Binding; one AS can issue for several MCP servers. Framed as "OAuth allows users to grant limited access… without sharing API keys". Implementation existence is verifiable in their OSS library; the security framing is marketing-shaped. | Authorization — Cloudflare Agents docs | https://developers.cloudflare.com/agents/model-context-protocol/authorization/ | vendor | Headings "Build the authorization server"; sequence diagram |
| F17 | **Vendor claim (Okta/XAA):** Cross App Access is presented as an OAuth extension for agent-to-app/app-to-app access that moves decisions to the IdP, replacing "hardcoded integrations, unmanaged tokens, static API keys, and long-lived secrets", giving enterprise IT policy control and audit visibility over agent connections. The normative XAA spec itself could not be fetched (negative result), so every XAA mechanism claim here is vendor-asserted, not spec-verified. | Win enterprise deals by adopting the XAA protocol — Okta | https://www.okta.com/solutions/cross-app-access/ | vendor | "Switch to protocol-based trust", "Enforce enterprise-grade policies" |
| F18 | DCR (RFC 7591) trust model: registration may require an **initial access token** and/or a signed **software statement** (issuer-vouched metadata, which MUST take precedence over self-asserted JSON); the AS MUST weigh all three; duplicate `software_id`+version registrations are suspect (possible impersonation to trick users into authorizing). A `client_id` is public — sharing one across instances invites impersonation at the authorization endpoint. | RFC 7591 | https://www.rfc-editor.org/rfc/rfc7591.txt | regulator | §2, §2.3, §5 "Security Considerations" |
| F19 | OWASP MCP Top 10 (landing page, beta phase at fetch) independently ranks the delegated-auth failures: **MCP01 Token Mismanagement & Secret Exposure** (hard-coded/long-lived tokens, secrets in logs/memory retrieved via prompt injection), **MCP02 Privilege Escalation via Scope Creep** (loosely defined permissions expand, weak scope enforcement), **MCP07 Insufficient Authentication & Authorization** (servers/tools/agents fail to verify identities or enforce access control). Corroborates F8/F9/F15/F14 from a non-spec, non-vendor source; detail pages (GitHub) were not fetched in this note. | OWASP MCP Top 10 | https://owasp.org/www-project-mcp-top-10/ | oss | Overview table MCP01, MCP02, MCP07; "Road Map — Beta Release… We are here right now" |

**Citation discharge (worked, per RESEARCH.md §5) — load-bearing claim F9.**
Requirement: a proxy MUST obtain per-client consent before forwarding to a third-party AS
(MCP Security BP, "Confused Deputy Problem — Mitigation": "MCP proxy servers **MUST** implement
per-client consent…"). Conditions: (1) proxy uses static upstream `client_id`; (2) downstream
DCR allowed; (3) upstream sets consent cookie; (4) no per-client consent at proxy. Discharge:
(1)–(4) are exactly the BP's "Vulnerable Conditions" list. Derivation: under (1)–(4) an attacker
code can be delivered to an attacker `redirect_uri` without the victim seeing a consent screen.
Stop: the BP says nothing about non-proxy (direct) MCP servers, nor about CIMD-based proxies —
for CIMD the analogue is F6, not F9.

## Theory

**Delegation token as a tuple.** An access token is usable at resource `r` iff (conjunction):
`aud ∋ r` (RFC 8707/9728/9068) ∧ `scopes(token) ⊇ required(r,op)` (RFC 6750 challenge) ∧
`exp > now` ∧ `¬revoked` (RFC 7009/7662, if checked) ∧ sender-constraint `cnf` matches presenter
(RFC 9449 DPoP / RFC 8705 mTLS, OPTIONAL in MCP) ∧ consent(subject, client) ∈ registry (F9).
MCP mandates the first two and expiry handling; the rest are SHOULD/deployment choices. Every
attack in F6/F8/F9/F15 is the failure of exactly one conjunct: passthrough drops `aud`,
confused-deputy drops consent-binding to `client_id`, localhost-CIMD drops client-identity
binding, session-hijack substitutes session-id for the whole tuple.

**Delegation vs impersonation (RFC 8693 §1.1, formal).** Impersonation: `rights(A)=rights(B)`
within a context, `id(A)` unobservable downstream. Delegation: `id(A)≠id(B)`, token carries
both plus an `act` chain `B→A1→A2…`. Auditability requires delegation semantics; impersonation
destroys attribution (the BP's "accountability and audit trail" risk in F8 is this, restated).

**Cartesian blow-up (RFC 8693 §2.1.1).** Requested rights `R = Scopes × Resources`. Worked
instance: a proxy asking for `{files:read, files:write, user:profile}` runnable at 4 downstream
APIs requests 12 (scope,resource) rights in one token; the AS may refuse with `invalid_target`.
This is why F7 (single-resource `resource` parameter, MCP canonical-URI rule) and F15
(scope minimization) are the same theorem applied twice: minimize `|R|` at issuance, because
theft impact is monotone in `|R|`.

**Confused deputy as a conjunction (F9).** Exploitability `E = static_id ∧ DCR ∧ consent_cookie
∧ ¬per_client_consent`. Removing any conjunct kills the attack; CIMD (F5) removes DCR for
proxy_clients but introduces the SSRF/localhost conjuncts (F6) — the attack surface moves,
it does not shrink to zero. This is the quantitative content behind "registration mechanism
choice is a security decision", not a UX detail.

**Revocation is not compositional.** RFC 8693 §2.1: output-token validity is not tightly linked
to input-token validity; propagation is deployment-specific. Corollary for PFCT: "user revoked
the agent" is only enforceable if (a) the AS exposes RFC 7009 and the client/RS calls it, or
(b) tokens are short-lived/introspected (RFC 7662), or (c) sender-constrained. MCP mandates
none of (a)–(c) beyond short-life guidance (F14) — a genuine gap between the delegation story
("scoped, revocable, attributable", topic plan) and the normative text.

**API keys vs OAuth, in this model.** An API key is a bearer secret with no `aud`, no scope-set,
no subject/actor split, no expiry or revocation semantics unless the vendor bolts them on; in
tuple terms it satisfies only "presenter knows secret". OAuth's advantage is exactly the extra
conjuncts above. Its cost is the registration/discovery/consent machinery (F3, F5) and its new
attack conjuncts (F6, F9). STDIO MCP's "credentials from the environment" (F1) is the API-key
model retained for the local case where the tuple's network conjuncts buy nothing.

## Contradictions

1. **DCR: SHOULD (2025-06-18) → MAY/back-compat (2025-11-25), displaced by CIMD.**
   Both texts fetched. Implication: any PFCT check written against 2025-06-18 that requires DCR
   support is already stale; the durable property is "a no-prior-relationship registration path
   exists and its trust consequences are handled", not DCR specifically.
2. **Scope selection: "request all `scopes_supported`" (auth spec) vs "minimal first, elevate
   incrementally" (Security BP Scope Minimization).** The auth spec's Scope Selection Strategy
   says clients SHOULD request all `scopes_supported` (relying on consent + server subsetting);
   the BP says stolen omnibus tokens are the harm and prescribes `mcp:tools-basic`-style minimal
   starts. Both are MUST/SHOULD text in the same spec bundle. Unresolved in the sources; PFCT
   should check the *server's* challenge precision and subsetting behavior, not mandate either
   client strategy.
3. **"OAuth 2.1" is still a draft.** MCP normatively references draft-ietf-oauth-v2-1-13
   (expires 2025-11-29; status: Internet-Draft). Claims of the form "OAuth 2.1 requires X" are
   claims about a draft that incorporates RFC 9700 by reference. The stable ground is RFC 9700
   + RFC 7636; PFCT wording should cite those, with 2.1 as the bundle name.
4. **Bearer MUST vs sender-constraint SHOULD.** MCP MUSTs `Authorization: Bearer` on every
   request and MUST validate `aud`, but does not MUST DPoP/mTLS; RFC 9700 says sender-constraining
   prevents stolen-token misuse. A fully MCP-conformant deployment can therefore still be
   replayable by anyone who steals a token from client storage/logs (MCP "Token Theft" admits
   this). Vendor pages (F16/F17) present their stacks as solving this; the spec does not require it.
5. **Vendor XAA claims vs unavailable spec.** Okta (vendor, F17) describes XAA as the enterprise
   answer to unmanaged agents/API keys. The OpenID XAA spec URL timed out twice (curl and
   firecrawl-local) and Okta's developer guide timed out once, so no mechanism-level XAA claim in
   this note is spec-verified. Treat XAA as *reported/vendor*, never as established, until fetched.

## Gaps

- **Enterprise agent identity is unsettled.** Identity chaining is draft-06 expiring 2026-03-16
  (F13); XAA spec unfetchable (F17). Whether "agent identity" converges on chaining, XAA, both,
  or neither is not decidable from fetched sources. PFCT cluster wording must not name either as
  required; the durable property is cross-domain subject+actor preservation with audit.
- **No measured attack prevalence.** No fetched source quantifies how often passthrough,
  confused-deputy proxies, or localhost-CIMD impersonation occur in deployed MCP servers.
  Severity is therefore argued from spec analysis (F8, F9), not incidence data.
- **Revocation propagation across token exchange** is explicitly out of the general model
  (RFC 8693 §2.1). No fetched source specifies a standard way for "revoke the agent" to cascade
  proxy→downstream. This is a capability gap PFCT can legitimately name.
- **Consent UX evidence absent.** Specs mandate consent screens/registries (F9) but no fetched
  source measures whether users/agents' operators understand CIMD hostnames, redirect URIs, or
  scope lists. (Belongs also to Q4/Q6; noted, not researched here.)
- **PAR (RFC 9126) and RAR (RFC 9396)** were fetched (above) but MCP does not reference them in
  the 2025-11-25 text; whether deployments use them is unknown. Recorded as fetched-but-unused,
  not as findings.

## Quantities

| Quantity | Unit | Source | Date |
|---|---|---|---|
| MCP spec versions compared | count (2) | modelcontextprotocol.io `.md` fetches (42130 + 21314 bytes) | 2026-12-12 fetch; specs 2025-06-18 / 2025-11-25 |
| OAuth 2.1 draft referenced | `-13`, expires 2025-11-29 | draft-ietf-oauth-v2-1-13.txt (224331 bytes) | draft May 2025 |
| Identity-chaining draft | `-06`, expires 2026-03-16 | draft-ietf-oauth-identity-chaining-06.txt | draft 2025-09-12 |
| CIMD recommended max metadata size | 5 kilobytes | draft-cimd §6.6 | 2025-10 |
| `state` lifetime in MCP proxy mitigation | ~10 minutes (example) | Security BP, "OAuth State Parameter Validation" | 2025-11-25 spec |
| Rights in one exchange request | `|Scopes| × |Resources|` (worked: 3×4=12) | RFC 8693 §2.1.1 (theory section above) | RFC 8693 (2020-01) |
| RFCs/drafts fetched OK | 16 texts (8693, 7591, 8707, 9700, 7662, 7009, 8414, 9126, 9396, 9449, 9728, 6750, 9068, 7636, 7523 + oauth21 draft) | fetch log above | 2026-12-12 |
| MCP servers implementing OAuth / DCR / CIMD (deployment counts) | unknown — no source fetched states a counting method | — | — |
| Vendor customer/adoption counts for XAA or MCP OAuth | unknown (vendor pages fetched give no auditable count) | F16, F17 | 2026-12-12 |

## Decisions

- **Spine = MCP 2025-11-25 auth + Security BP, grounded in its cited RFCs.** Alternative rejected:
  starting from generic OAuth and treating MCP as an instance — would have missed F6/F8/F9, which
  exist only in MCP texts. Evidence that would reverse: a generic-OAuth PFCT lane already covering
  confused-deputy/passthrough with MCP citations (none found in `docs/research/` prior corpus per
  topic README; coordinator to confirm).
- **2025-06-18 kept as delta evidence, not duplicated.** Used only where it differs (DCR SHOULD→MAY).
- **Vendor sources labelled and capped.** Cloudflare (F16) and Okta (F17) are `vendor` kind; their
  claims are recorded as claims. Neither is used to support a normative finding.
- **Identity chaining = draft, XAA = vendor-reported.** Both recorded; neither promoted to
  "how it is done" status. Reversal condition: XAA spec fetched and read (see Gaps).
- **No archiving by this researcher** (commission): scratch copies in session temp; coordinator
  archives to `docs/research/sources/` with sha256 and merges registries.

## Rejected options

- *Using the guessed Simon Willison confused-deputy URL as a source:* fetched page is a 404
  (negative result below). Rejected; the MCP BP itself (F9) is the primary for that attack.
- *Treating Invariant's tool-poisoning post as Q2 evidence:* fetched successfully, but it is a
  tool-description attack (Q5 territory), not delegated-auth. Noted at the boundary only.
- *Citing RFC 9126 (PAR) / RFC 9396 (RAR) as MCP mechanisms:* fetched, but the 2025-11-25 MCP
  text never references them. Listing them as "how MCP auth is done" would be invention.
- *Asserting API-key compromise rates or OAuth adoption shares:* no fetched source states a
  method or number. Recorded as `unknown` in Quantities instead.

## Negative results

1. `firecrawl-local search "MCP OAuth confused deputy token passthrough security analysis"` →
   "Firecrawl cloud needs a sign-in for this… Run `firecrawl-local login`, or set
   `FIRECRAWL_API_KEY`." Search lane unavailable; all evidence is direct-URL fetch. (Consistent
   with commissioning measurement, 2026-12-12.)
2. `https://simonwillison.net/2025/Mar/28/mcp-confused-deputy/` (guessed URL) → rendered **404
   Page not found**. The URL as guessed does not exist; no claim rests on it.
3. `https://openid.net/specs/openid-connect-cross-app-access-1_0.html` → curl `HTTP 000 0 bytes`
   (confirmed on background-shell completion) and `firecrawl-local scrape` →
   `{"success":false,"code":"SCRAPE_TIMEOUT"}`. XAA normative text **not obtained**.
4. `https://developers.okta.com/docs/guides/xaa-overview/main/` → `SCRAPE_TIMEOUT`. Okta
   developer-level XAA documentation not obtained; only the marketing/solutions page (F17).
5. `https://owasp.org/www-project-mcp-top-10/` → first attempt exceeded the 120 s tool timeout
   (backgrounded); on completion HTTP 200, 117213 bytes. The fetched page is the project landing
   page only (beta; detail hosted on GitHub, not fetched here) — used at title/description level
   as F19, not as mechanism evidence. Full OWASP mechanism detail remains Q5's to fetch.
6. No fetched source gives deployment counts for MCP OAuth/DCR/CIMD, XAA adoption, or attack
   incidence. Recorded as `unknown` (Quantities), not estimated.

## Depth review

Scores 0–3 per `DEEP-RESEARCH.md` §9 (score before repair → after repair; this is a single
researcher pass, no second reviewer was available in-session).

- **Specificity: 3.** Claims carry section numbers, draft numbers with expiry dates, exact header
  values, byte counts and a worked 3×4=12 rights instance. Before: n/a (written to this bar).
- **Independence: 2.** Primary sources are standards bodies (IETF, MCP spec) plus two labelled
  vendor pages that sell into the capability, and the OWASP MCP Top 10 landing page (F19,
  obtained after the background fetch completed; title-level only, beta). No independent
  mechanism-level security analysis was obtained: search lane is sign-in-walled and the guessed
  secondary-analysis URL 404'd. Score stays 2 until Q5 fetches OWASP detail or equivalent.
- **Corroboration: 2.** Load-bearing MCP claims are corroborated across two texts (auth spec +
  Security BP, e.g. F8/F9; auth spec + RFC 8707, F7). XAA (F17) and Cloudflare deployment claims
  (F16) each rest on one vendor page — capped as vendor claims, stated as such.
- **Contradiction: 3.** Five contradictions recorded with both sides cited, including one inside
  the spec bundle itself (DCR demotion; scope-selection vs minimization). Vendor-vs-spec gaps
  named (points 4–5).
- **Completeness: 2.** Covers SQ1–SQ8 for *spec-defined* auth. Misses: XAA normative text
  (unfetchable), deployment prevalence (no source), consent-UX evidence (routed to Q4/Q6).
  The capability definition PFCT needs (scoped/aributable/revocable delegation) is covered;
  enterprise-identity mechanism choice is explicitly left open (Gaps).
- **Actionability: 3.** Each gap names a checkable property (per-client consent registry, `aud`
  validation, no passthrough, revocation cascade) rather than a theme; Implications are folded
  into Theory's conjunct list, which maps 1:1 onto lane checks.

**Weakest claim:** F17 (XAA) — a vendor marketing page standing in for an unfetched spec. It is
labelled vendor-reported throughout and no finding depends on it, but it is the only claim whose
mechanism details could not be verified at all.
**What would change the conclusion:** fetching the XAA spec (would settle whether enterprise
agent identity is spec-defined or vendor-defined, and whether identity chaining is redundant);
a measured census of MCP server auth implementations (would convert F6/F8/F9 from spec-analysis
to incidence-backed severities); an RFC 8693 revocation-propagation profile (would close the
revocation gap).
**What I did not check, and why:** OWASP MCP Top 10 detail pages (landing page only obtained, F19;
Q5 owns OWASP anyway); non-guessed secondary analyses of the confused-deputy attack (no working
search lane; guessed URL 404'd); PAR/RAR deployment (fetched texts, zero MCP references — recorded unused).
**What I fixed after asking:** demoted XAA-level language wherever it appeared in drafts
of this note to "vendor-reported"; removed draft assertions that MCP mandates DPoP/introspection
(F11/F14 now state the opposite with citations); added the 2025-06-18 delta (F5) after noticing
the DCR MUST-level had changed between versions.
