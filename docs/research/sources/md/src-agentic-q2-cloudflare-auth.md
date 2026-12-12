::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#main-content .min-w-0 .flex-1 role="main"}
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.mx-auto .px-4 .pt-6 .pb-12 .lg:px-6 .max-w-(--nb-content-max)}
1.  [Home](/){.hover:text-foreground .whitespace-nowrap
    .transition-colors}
2.  [/]{.text-muted-foreground/50 .mx-1.5
    .flex-shrink-0}[Agents](/agents/){.hover:text-foreground
    .whitespace-nowrap .transition-colors}
3.  [/]{.text-muted-foreground/50 .mx-1.5}
    [...]{.tracking-widest}

    ::: {.border-border .bg-card .absolute .top-full .left-0 .z-40 .mt-1 .max-w-[16rem] .min-w-[10rem] .rounded-lg .border .p-1 .shadow-lg}
    [Model Context Protocol
    (MCP)](/agents/model-context-protocol/){.text-muted-foreground
    .hover:bg-accent .hover:text-foreground .block .truncate .rounded-md
    .px-2.5 .py-1.5 .text-xs .transition-colors}
    :::
4.  [/]{.text-muted-foreground/50 .mx-1.5
    .flex-shrink-0}[Protocol]{.text-foreground .whitespace-nowrap}
5.  [/]{.text-muted-foreground/50 .mx-1.5
    .flex-shrink-0}[Authorization]{.text-foreground .min-w-0 .truncate
    aria-current="page"}

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#_top}
::: {.mt-6 .flex .flex-wrap .items-center .gap-3}
# Authorization {#authorization .text-foreground .mb-0 .leading-tight style="font-size:var(--nb-h1-size);font-weight:var(--nb-h1-weight);letter-spacing:var(--nb-h1-tracking)"}
:::

[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLTMuNSB3LTMuNSIgZGF0YS1pY29uPSJwaDpjbG9jay1jb3VudGVyLWNsb2Nrd2lzZSI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNMTM2IDgwdjQzLjQ3bDM2LjEyIDIxLjY3YTggOCAwIDAgMS04LjI0IDEzLjcybC00MC0yNEE4IDggMCAwIDEgMTIwIDEyOFY4MGE4IDggMCAwIDEgMTYgMG0tOC00OGE5NS40NCA5NS40NCAwIDAgMC02Ny45MiAyOC4xNUM1Mi44MSA2Ny41MSA0Ni4zNSA3NC41OSA0MCA4MlY2NGE4IDggMCAwIDAtMTYgMHY0MGE4IDggMCAwIDAgOCA4aDQwYTggOCAwIDAgMCAwLTE2SDQ5YzcuMTUtOC40MiAxNC4yNy0xNi4zNSAyMi4zOS0yNC41N2E4MCA4MCAwIDEgMSAxLjY2IDExNC43NWE4IDggMCAxIDAtMTEgMTEuNjRBOTYgOTYgMCAxIDAgMTI4IDMyIiAvPjwvc3ZnPg==){.h-3.5
.w-3.5}Last updated Oct 27, 2026]{.text-muted-foreground .inline-flex
.items-center .gap-1.5 .px-2 .py-1 .max-[900px]:hidden
nb-page-actions-updated=""}[\|]{.select-none .text-muted-foreground/40
.max-[900px]:hidden aria-hidden="true"}

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLTMuNSB3LTMuNSIgZGF0YS1uYi1wYWdlLWFjdGlvbnMtY29weS1pY29uPSJ0cnVlIiBkYXRhLWljb249InBoOmNvcHkiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTIxNiAzMkg4OGE4IDggMCAwIDAtOCA4djQwSDQwYTggOCAwIDAgMC04IDh2MTI4YTggOCAwIDAgMCA4IDhoMTI4YTggOCAwIDAgMCA4LTh2LTQwaDQwYTggOCAwIDAgMCA4LThWNDBhOCA4IDAgMCAwLTgtOG0tNTYgMTc2SDQ4Vjk2aDExMlptNDgtNDhoLTMyVjg4YTggOCAwIDAgMC04LThIOTZWNDhoMTEyWiIgLz48L3N2Zz4=){.h-3.5
.w-3.5}![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJ0ZXh0LXN1Y2Nlc3MgaGlkZGVuIGgtMy41IHctMy41IiBkYXRhLW5iLXBhZ2UtYWN0aW9ucy1jaGVjay1pY29uPSJ0cnVlIiBkYXRhLWljb249InBoOmNoZWNrLWNpcmNsZSI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNMTczLjY2IDk4LjM0YTggOCAwIDAgMSAwIDExLjMybC01NiA1NmE4IDggMCAwIDEtMTEuMzIgMGwtMjQtMjRhOCA4IDAgMCAxIDExLjMyLTExLjMyTDExMiAxNDguNjlsNTAuMzQtNTAuMzVhOCA4IDAgMCAxIDExLjMyIDBNMjMyIDEyOEExMDQgMTA0IDAgMSAxIDEyOCAyNGExMDQuMTEgMTA0LjExIDAgMCAxIDEwNCAxMDRtLTE2IDBhODggODggMCAxIDAtODggODhhODguMSA4OC4xIDAgMCAwIDg4LTg4IiAvPjwvc3ZnPg==){.text-success
.hidden .h-3.5 .w-3.5}[Copy as Markdown]{nb-page-actions-label=""
aria-live="polite"}

[\|]{.select-none .text-muted-foreground/40
aria-hidden="true"}[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLTMuNSB3LTMuNSIgZGF0YS1pY29uPSJwaDptYXJrZG93bi1sb2dvIj48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0yMzIgNDhIMjRBMTYgMTYgMCAwIDAgOCA2NHYxMjhhMTYgMTYgMCAwIDAgMTYgMTZoMjA4YTE2IDE2IDAgMCAwIDE2LTE2VjY0YTE2IDE2IDAgMCAwLTE2LTE2bTAgMTQ0SDI0VjY0aDIwOHptLTEwNC04OHY0OGE4IDggMCAwIDEtMTYgMHYtMjguNjlsLTE4LjM0IDE4LjM1YTggOCAwIDAgMS0xMS4zMiAwTDY0IDEyMy4zMVYxNTJhOCA4IDAgMCAxLTE2IDB2LTQ4YTggOCAwIDAgMSAxMy42Ni01LjY2TDg4IDEyNC42OWwyNi4zNC0yNi4zNUE4IDggMCAwIDEgMTI4IDEwNG03Ny42NiAxOC4zNGE4IDggMCAwIDEgMCAxMS4zMmwtMjQgMjRhOCA4IDAgMCAxLTExLjMyIDBsLTI0LTI0YTggOCAwIDAgMSAxMS4zMi0xMS4zMkwxNjggMTMyLjY5VjEwNGE4IDggMCAwIDEgMTYgMHYyOC42OWwxMC4zNC0xMC4zNWE4IDggMCAwIDEgMTEuMzIgMCIgLz48L3N2Zz4=){.h-3.5
.w-3.5}View as Markdown](index.md){.inline-flex .cursor-pointer
.items-center .gap-1.5 .rounded-md .bg-transparent .px-2 .py-1
.text-muted-foreground .no-underline .transition-colors .hover:bg-accent
.hover:text-foreground .focus-visible:outline-2
.focus-visible:outline-ring .focus-visible:outline-offset-2
target="_blank" rel="noopener noreferrer" nb-page-actions-view=""
aria-label="View Page as Markdown"}[\|]{.select-none
.text-muted-foreground/40 .max-[700px]:hidden
aria-hidden="true"}[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLTMuNSB3LTMuNSIgZGF0YS1pY29uPSJwaDpyb2JvdCI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNMjAwIDQ4aC02NFYxNmE4IDggMCAwIDAtMTYgMHYzMkg1NmEzMiAzMiAwIDAgMC0zMiAzMnYxMTJhMzIgMzIgMCAwIDAgMzIgMzJoMTQ0YTMyIDMyIDAgMCAwIDMyLTMyVjgwYTMyIDMyIDAgMCAwLTMyLTMybTE2IDE0NGExNiAxNiAwIDAgMS0xNiAxNkg1NmExNiAxNiAwIDAgMS0xNi0xNlY4MGExNiAxNiAwIDAgMSAxNi0xNmgxNDRhMTYgMTYgMCAwIDEgMTYgMTZabS01Mi01Nkg5MmEyOCAyOCAwIDAgMCAwIDU2aDcyYTI4IDI4IDAgMCAwIDAtNTZtLTI0IDE2djI0aC0yNHYtMjRabS02MCAxMmExMiAxMiAwIDAgMSAxMi0xMmg4djI0aC04YTEyIDEyIDAgMCAxLTEyLTEybTg0IDEyaC04di0yNGg4YTEyIDEyIDAgMCAxIDAgMjRtLTkyLTY4YTEyIDEyIDAgMSAxIDEyIDEyYTEyIDEyIDAgMCAxLTEyLTEybTg4IDBhMTIgMTIgMCAxIDEgMTIgMTJhMTIgMTIgMCAwIDEtMTItMTIiIC8+PC9zdmc+){.h-3.5
.w-3.5}Agent setup](/agent-setup/){.inline-flex .cursor-pointer
.items-center .gap-1.5 .rounded-md .bg-transparent .px-2 .py-1
.text-muted-foreground .no-underline .transition-colors .hover:bg-accent
.hover:text-foreground .focus-visible:outline-2
.focus-visible:outline-ring .focus-visible:outline-offset-2
.max-[700px]:hidden target="_blank" rel="noopener noreferrer"
nb-page-actions-agent=""
aria-label="Setup your agent to build on Cloudflare"}

::: {.border-border .bg-background/95 .supports-[backdrop-filter]:bg-background/80 .sticky .top-14 .z-20 .-mx-4 .mt-3 .border-y .px-4 .py-2 .backdrop-blur .lg:-mx-6 .lg:px-6 .xl:hidden}
OverviewBuild the authorization serverMake your MCP server a resource
serverSign users in Cloudflare Access Identity providersUse
authentication context in toolsPermission-based tool accessNext
steps![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGFyaWEtaGlkZGVuPSJ0cnVlIiBjbGFzcz0idGV4dC1tdXRlZC1mb3JlZ3JvdW5kIHBvaW50ZXItZXZlbnRzLW5vbmUgYWJzb2x1dGUgdG9wLTEvMiByaWdodC0zIGgtNCB3LTQgLXRyYW5zbGF0ZS15LTEvMiIgZGF0YS1pY29uPSJwaDpjYXJldC1kb3duIj48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Im0yMTMuNjYgMTAxLjY2bC04MCA4MGE4IDggMCAwIDEtMTEuMzIgMGwtODAtODBhOCA4IDAgMCAxIDExLjMyLTExLjMyTDEyOCAxNjQuNjlsNzQuMzQtNzQuMzVhOCA4IDAgMCAxIDExLjMyIDExLjMyIiAvPjwvc3ZnPg==){.text-muted-foreground
.pointer-events-none .absolute .top-1/2 .right-3 .h-4 .w-4
.-translate-y-1/2}
:::

::: {.xl:bg-border .mt-3 .mb-6 .h-px .w-full .bg-transparent role="none"}
:::

When building a [Model Context Protocol (MCP)[
↗︎]{.external-link}](https://modelcontextprotocol.io){target="_blank"
rel="noopener"} server, you need both a way to allow users to login
(authentication) and allow them to grant the MCP client access to
resources on their account (authorization).

The Model Context Protocol uses [a subset of OAuth 2.1 for
authorization[
↗︎]{.external-link}](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization){target="_blank"
rel="noopener"}. OAuth allows your users to grant limited access to
resources, without them having to share API keys or other credentials.

Cloudflare\'s [Workers OAuth Provider[
↗︎]{.external-link}](https://github.com/cloudflare/workers-oauth-provider){target="_blank"
rel="noopener"} implements both sides of MCP authorization on Workers. A
deployment has two roles:

- The **authorization server** signs users in and issues access tokens.
  Build it with `OAuthAuthorizationServer`.
- The **resource server** is your MCP server. It accepts those tokens
  and checks each one with the authorization server over a [Service
  Binding](/workers/runtime-apis/bindings/service-bindings/). Build it
  with `OAuthResourceServer` around
  [`createMcpHandler`](/agents/model-context-protocol/apis/handler-api/).

sequenceDiagram\
    participant C as MCP client\
    participant M as MCP server (resource server)\
    participant A as Authorization server\
\
    C-\>\>M: MCP request without a token\
    M-\>\>C: 401, pointing at the protected resource metadata\
    C-\>\>A: Sign in and authorize (/authorize, /oauth/token)\
    A-\>\>C: Access token for the MCP server\
    C-\>\>M: MCP request with the access token\
    M-\>\>A: validateToken() over the Service Binding\
    A-\>\>M: Token details and the props stored at sign-in\
    M-\>\>C: MCP response\

One authorization server can issue tokens for several MCP servers, and
each can run in its own Worker.

::: {.heading-wrapper .level-h2 tabindex="-1"}
## Build the authorization server

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#build-the-authorization-server){.anchor-link}
:::

Create a Worker for the authorization server and install the library:

::::::::::::: {.w-full nb-pm=""}
:::::::::::: {.flex .w-full .flex-col .overflow-hidden .rounded-lg .text-sm .ring .ring-border .bg-card}
::: {.flex .items-center .gap-2 .px-3 .py-2 .text-[0.8125rem] .font-medium .leading-5 .text-muted-foreground .bg-[var(--nb-surface-sunken)] role="tablist" aria-label="Package manager"}
npm

yarn

pnpm

bun
:::

:::: {#pm-panel-pm-2ab9d626-npm .bg-card .ring-border .relative .overflow-hidden .rounded-lg .text-inherit .ring role="tabpanel" aria-labelledby="pm-tab-pm-2ab9d626-npm" nb-pm-panel=""}
::: {.flex .items-stretch}
``` {.text-foreground .my-0 .min-w-0 .grow .overflow-x-auto .border-0 .bg-transparent .px-4 .py-3 .font-mono .text-sm .leading-relaxed .whitespace-pre nb-pm-code=""}
npm i @cloudflare/workers-oauth-provider
```

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLVsxOHB4XSB3LVsxOHB4XSIgZGF0YS1pY29uPSJwaDpjb3B5Ij48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0yMTYgMzJIODhhOCA4IDAgMCAwLTggOHY0MEg0MGE4IDggMCAwIDAtOCA4djEyOGE4IDggMCAwIDAgOCA4aDEyOGE4IDggMCAwIDAgOC04di00MGg0MGE4IDggMCAwIDAgOC04VjQwYTggOCAwIDAgMC04LThtLTU2IDE3Nkg0OFY5NmgxMTJabTQ4LTQ4aC0zMlY4OGE4IDggMCAwIDAtOC04SDk2VjQ4aDExMloiIC8+PC9zdmc+){.h-[18px]
.w-[18px]}![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoaWRkZW4gaC1bMThweF0gdy1bMThweF0iIGRhdGEtaWNvbj0icGg6Y2hlY2siPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0ibTIyOS42NiA3Ny42NmwtMTI4IDEyOGE4IDggMCAwIDEtMTEuMzIgMGwtNTYtNTZhOCA4IDAgMCAxIDExLjMyLTExLjMyTDk2IDE4OC42OUwyMTguMzQgNjYuMzRhOCA4IDAgMCAxIDExLjMyIDExLjMyIiAvPjwvc3ZnPg==){.hidden
.h-[18px] .w-[18px]}
:::
::::

:::: {#pm-panel-pm-2ab9d626-yarn .bg-card .ring-border .relative .overflow-hidden .rounded-lg .text-inherit .ring role="tabpanel" aria-labelledby="pm-tab-pm-2ab9d626-yarn" hidden="" nb-pm-panel=""}
::: {.flex .items-stretch}
``` {.text-foreground .my-0 .min-w-0 .grow .overflow-x-auto .border-0 .bg-transparent .px-4 .py-3 .font-mono .text-sm .leading-relaxed .whitespace-pre nb-pm-code=""}
yarn add @cloudflare/workers-oauth-provider
```

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLVsxOHB4XSB3LVsxOHB4XSIgZGF0YS1pY29uPSJwaDpjb3B5Ij48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0yMTYgMzJIODhhOCA4IDAgMCAwLTggOHY0MEg0MGE4IDggMCAwIDAtOCA4djEyOGE4IDggMCAwIDAgOCA4aDEyOGE4IDggMCAwIDAgOC04di00MGg0MGE4IDggMCAwIDAgOC04VjQwYTggOCAwIDAgMC04LThtLTU2IDE3Nkg0OFY5NmgxMTJabTQ4LTQ4aC0zMlY4OGE4IDggMCAwIDAtOC04SDk2VjQ4aDExMloiIC8+PC9zdmc+){.h-[18px]
.w-[18px]}![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoaWRkZW4gaC1bMThweF0gdy1bMThweF0iIGRhdGEtaWNvbj0icGg6Y2hlY2siPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0ibTIyOS42NiA3Ny42NmwtMTI4IDEyOGE4IDggMCAwIDEtMTEuMzIgMGwtNTYtNTZhOCA4IDAgMCAxIDExLjMyLTExLjMyTDk2IDE4OC42OUwyMTguMzQgNjYuMzRhOCA4IDAgMCAxIDExLjMyIDExLjMyIiAvPjwvc3ZnPg==){.hidden
.h-[18px] .w-[18px]}
:::
::::

:::: {#pm-panel-pm-2ab9d626-pnpm .bg-card .ring-border .relative .overflow-hidden .rounded-lg .text-inherit .ring role="tabpanel" aria-labelledby="pm-tab-pm-2ab9d626-pnpm" hidden="" nb-pm-panel=""}
::: {.flex .items-stretch}
``` {.text-foreground .my-0 .min-w-0 .grow .overflow-x-auto .border-0 .bg-transparent .px-4 .py-3 .font-mono .text-sm .leading-relaxed .whitespace-pre nb-pm-code=""}
pnpm add @cloudflare/workers-oauth-provider
```

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLVsxOHB4XSB3LVsxOHB4XSIgZGF0YS1pY29uPSJwaDpjb3B5Ij48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0yMTYgMzJIODhhOCA4IDAgMCAwLTggOHY0MEg0MGE4IDggMCAwIDAtOCA4djEyOGE4IDggMCAwIDAgOCA4aDEyOGE4IDggMCAwIDAgOC04di00MGg0MGE4IDggMCAwIDAgOC04VjQwYTggOCAwIDAgMC04LThtLTU2IDE3Nkg0OFY5NmgxMTJabTQ4LTQ4aC0zMlY4OGE4IDggMCAwIDAtOC04SDk2VjQ4aDExMloiIC8+PC9zdmc+){.h-[18px]
.w-[18px]}![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoaWRkZW4gaC1bMThweF0gdy1bMThweF0iIGRhdGEtaWNvbj0icGg6Y2hlY2siPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0ibTIyOS42NiA3Ny42NmwtMTI4IDEyOGE4IDggMCAwIDEtMTEuMzIgMGwtNTYtNTZhOCA4IDAgMCAxIDExLjMyLTExLjMyTDk2IDE4OC42OUwyMTguMzQgNjYuMzRhOCA4IDAgMCAxIDExLjMyIDExLjMyIiAvPjwvc3ZnPg==){.hidden
.h-[18px] .w-[18px]}
:::
::::

:::: {#pm-panel-pm-2ab9d626-bun .bg-card .ring-border .relative .overflow-hidden .rounded-lg .text-inherit .ring role="tabpanel" aria-labelledby="pm-tab-pm-2ab9d626-bun" hidden="" nb-pm-panel=""}
::: {.flex .items-stretch}
``` {.text-foreground .my-0 .min-w-0 .grow .overflow-x-auto .border-0 .bg-transparent .px-4 .py-3 .font-mono .text-sm .leading-relaxed .whitespace-pre nb-pm-code=""}
bun add @cloudflare/workers-oauth-provider
```

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLVsxOHB4XSB3LVsxOHB4XSIgZGF0YS1pY29uPSJwaDpjb3B5Ij48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0yMTYgMzJIODhhOCA4IDAgMCAwLTggOHY0MEg0MGE4IDggMCAwIDAtOCA4djEyOGE4IDggMCAwIDAgOCA4aDEyOGE4IDggMCAwIDAgOC04di00MGg0MGE4IDggMCAwIDAgOC04VjQwYTggOCAwIDAgMC04LThtLTU2IDE3Nkg0OFY5NmgxMTJabTQ4LTQ4aC0zMlY4OGE4IDggMCAwIDAtOC04SDk2VjQ4aDExMloiIC8+PC9zdmc+){.h-[18px]
.w-[18px]}![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoaWRkZW4gaC1bMThweF0gdy1bMThweF0iIGRhdGEtaWNvbj0icGg6Y2hlY2siPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0ibTIyOS42NiA3Ny42NmwtMTI4IDEyOGE4IDggMCAwIDEtMTEuMzIgMGwtNTYtNTZhOCA4IDAgMCAxIDExLjMyLTExLjMyTDk2IDE4OC42OUwyMTguMzQgNjYuMzRhOCA4IDAgMCAxIDExLjMyIDExLjMyIiAvPjwvc3ZnPg==){.hidden
.h-[18px] .w-[18px]}
:::
::::
::::::::::::
:::::::::::::

The library serves discovery, client registration, and the token
endpoint. The `/authorize` page is yours: it signs the user in, asks for
consent, and calls `completeAuthorization()`. The `props` you pass there
are encrypted and handed to your MCP server with every request.

:::::::: {}
::::::: {nb-tabs="" nb-sync-key="workersExamples"}
::: {.relative .flex .border-b .border-border role="tablist" nb-tabs-list=""}
[]{.bg-primary .pointer-events-none .absolute .-bottom-px .h-0.5
.rounded-t-sm .transition-[left,width] .duration-200 .ease-out
nb-tabs-indicator="" aria-hidden="true"}
:::

::::: mt-3
::: {role="tabpanel" nb-tabs-content="" nb-tab-label="JavaScript"}
<figure class="nb-code-figure nb-code-figure-titled" data-nb-lang="js">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="js" data-nb-lang="js"><code>import {
   AuthorizationError,
   OAuthAuthorizationServer,
} from &quot;@cloudflare/workers-oauth-provider&quot;;
import { env, WorkerEntrypoint } from &quot;cloudflare:workers&quot;;

// Everything this server can grant.
const SCOPES = [&quot;mcp:read&quot;, &quot;mcp:write&quot;, &quot;offline_access&quot;];

const authorizationServer = new OAuthAuthorizationServer({
   issuer: env.ISSUER, // this Worker&#39;s URL
   resources: [env.MCP_SERVER_URL], // the MCP servers it issues tokens for
   scopesSupported: SCOPES,
   clientIdMetadataDocumentEnabled: true,
   // Optional: Dynamic Client Registration for older MCP clients.
   clientRegistrationEndpoint: &quot;/oauth/register&quot;,
});

async function authorize(request, env) {
   const oauth = authorizationServer.getOAuthApi(env);

   let authRequest;
   try {
       // Validates the client, redirect URI, resource, and PKCE.
       authRequest = await oauth.parseAuthRequest(request);
   } catch (error) {
       if (!(error instanceof AuthorizationError)) throw error;
       if (error.redirectTo) return Response.redirect(error.redirectTo, 302);
       return new Response(error.description, { status: 400 });
   }

   // Replace with your own sign-in and consent page.
   const user = { id: &quot;user-123&quot;, name: &quot;Ada&quot; };

   const { redirectTo } = await oauth.completeAuthorization({
       request: authRequest,
       userId: user.id,
       metadata: {},
       scope: authRequest.scope.filter((scope) =&gt; SCOPES.includes(scope)),
       props: { userId: user.id, name: user.name },
   });
   return Response.redirect(redirectTo, 302);
}

export default class AuthServer extends WorkerEntrypoint {
   fetch(request) {
       if (new URL(request.url).pathname === &quot;/authorize&quot;) {
           return authorize(request, this.env);
       }
       return authorizationServer.fetch(request, this.env, this.ctx);
   }

   // MCP servers call this over their Service Binding.
   validateToken(resource, token) {
       return authorizationServer.validateToken(resource, token, this.env);
   }
}</code></pre>
<figcaption><span
class="nb-code-title-name">auth-server/src/index.js</span><span
class="nb-code-title-lang">js</span></figcaption>
</figure>
:::

::: {role="tabpanel" nb-tabs-content="" nb-tab-label="TypeScript"}
<figure class="nb-code-figure nb-code-figure-titled" data-nb-lang="ts">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="ts" data-nb-lang="ts"><code>import {
   AuthorizationError,
   OAuthAuthorizationServer,
   type AuthRequest,
} from &quot;@cloudflare/workers-oauth-provider&quot;;
import { env, WorkerEntrypoint } from &quot;cloudflare:workers&quot;;

// Everything this server can grant.
const SCOPES = [&quot;mcp:read&quot;, &quot;mcp:write&quot;, &quot;offline_access&quot;];

const authorizationServer = new OAuthAuthorizationServer&lt;Env&gt;({
   issuer: env.ISSUER, // this Worker&#39;s URL
   resources: [env.MCP_SERVER_URL], // the MCP servers it issues tokens for
   scopesSupported: SCOPES,
   clientIdMetadataDocumentEnabled: true,
   // Optional: Dynamic Client Registration for older MCP clients.
   clientRegistrationEndpoint: &quot;/oauth/register&quot;,
});

async function authorize(request: Request, env: Env): Promise&lt;Response&gt; {
   const oauth = authorizationServer.getOAuthApi(env);

   let authRequest: AuthRequest;
   try {
       // Validates the client, redirect URI, resource, and PKCE.
       authRequest = await oauth.parseAuthRequest(request);
   } catch (error) {
       if (!(error instanceof AuthorizationError)) throw error;
       if (error.redirectTo) return Response.redirect(error.redirectTo, 302);
       return new Response(error.description, { status: 400 });
   }

   // Replace with your own sign-in and consent page.
   const user = { id: &quot;user-123&quot;, name: &quot;Ada&quot; };

   const { redirectTo } = await oauth.completeAuthorization({
       request: authRequest,
       userId: user.id,
       metadata: {},
       scope: authRequest.scope.filter((scope) =&gt; SCOPES.includes(scope)),
       props: { userId: user.id, name: user.name },
   });
   return Response.redirect(redirectTo, 302);
}

export default class AuthServer extends WorkerEntrypoint&lt;Env&gt; {
   fetch(request: Request) {
       if (new URL(request.url).pathname === &quot;/authorize&quot;) {
           return authorize(request, this.env);
       }
       return authorizationServer.fetch(request, this.env, this.ctx);
   }

   // MCP servers call this over their Service Binding.
   validateToken(resource: string, token: string) {
       return authorizationServer.validateToken(resource, token, this.env);
   }
}</code></pre>
<figcaption><span
class="nb-code-title-name">auth-server/src/index.ts</span><span
class="nb-code-title-lang">ts</span></figcaption>
</figure>
:::
:::::
:::::::
::::::::

The authorization server stores grants and tokens in a KV namespace
bound as `OAUTH_KV`. Create one with
`npx wrangler kv namespace create OAUTH_KV`. The
`global_fetch_strictly_public` flag is required for Client ID Metadata
Documents, because the server fetches client-supplied URLs.

::::::: {nb-tabs="" nb-sync-key="wranglerConfig"}
::: {.relative .flex .border-b .border-border role="tablist" nb-tabs-list=""}
[]{.bg-primary .pointer-events-none .absolute .-bottom-px .h-0.5
.rounded-t-sm .transition-[left,width] .duration-200 .ease-out
nb-tabs-indicator="" aria-hidden="true"}
:::

::::: mt-3
::: {role="tabpanel" nb-tabs-content="" nb-tab-label="wrangler.jsonc"}
<figure class="nb-code-figure" data-nb-lang="jsonc">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="jsonc" data-nb-lang="jsonc"><code>{
   &quot;name&quot;: &quot;auth-server&quot;,
   &quot;main&quot;: &quot;src/index.ts&quot;,
   // Set this to today&#39;s date
   &quot;compatibility_date&quot;: &quot;2026-12-12&quot;,
   &quot;compatibility_flags&quot;: [&quot;nodejs_compat&quot;, &quot;global_fetch_strictly_public&quot;],
   &quot;vars&quot;: {
       &quot;ISSUER&quot;: &quot;https://auth-server.&lt;your-subdomain&gt;.workers.dev&quot;,
       &quot;MCP_SERVER_URL&quot;: &quot;https://mcp-server.&lt;your-subdomain&gt;.workers.dev/mcp&quot;,
   },
   &quot;kv_namespaces&quot;: [{ &quot;binding&quot;: &quot;OAUTH_KV&quot;, &quot;id&quot;: &quot;&lt;YOUR_KV_NAMESPACE_ID&gt;&quot; }],
}</code></pre>
</figure>
:::

::: {role="tabpanel" nb-tabs-content="" nb-tab-label="wrangler.toml"}
<figure class="nb-code-figure" data-nb-lang="toml">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="toml" data-nb-lang="toml"><code>name = &quot;auth-server&quot;
main = &quot;src/index.ts&quot;
# Set this to today&#39;s date
compatibility_date = &quot;2026-12-12&quot;
compatibility_flags = [ &quot;nodejs_compat&quot;, &quot;global_fetch_strictly_public&quot; ]

[vars]
ISSUER = &quot;https://auth-server.&lt;your-subdomain&gt;.workers.dev&quot;
MCP_SERVER_URL = &quot;https://mcp-server.&lt;your-subdomain&gt;.workers.dev/mcp&quot;

[[kv_namespaces]]
binding = &quot;OAUTH_KV&quot;
id = &quot;&lt;YOUR_KV_NAMESPACE_ID&gt;&quot;</code></pre>
</figure>
:::
:::::
:::::::

::: {.heading-wrapper .level-h2 tabindex="-1"}
## Make your MCP server a resource server

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#make-your-mcp-server-a-resource-server){.anchor-link}
:::

Wrap your `createMcpHandler` handler in an `OAuthResourceServer`. It
publishes the protected resource metadata that MCP clients use to find
your authorization server, answers requests without a valid token with a
`401`, and rejects tokens issued for any other resource. Your handler
runs only for valid tokens.

:::::::: {}
::::::: {nb-tabs="" nb-sync-key="workersExamples"}
::: {.relative .flex .border-b .border-border role="tablist" nb-tabs-list=""}
[]{.bg-primary .pointer-events-none .absolute .-bottom-px .h-0.5
.rounded-t-sm .transition-[left,width] .duration-200 .ease-out
nb-tabs-indicator="" aria-hidden="true"}
:::

::::: mt-3
::: {role="tabpanel" nb-tabs-content="" nb-tab-label="JavaScript"}
<figure class="nb-code-figure nb-code-figure-titled" data-nb-lang="js">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="js" data-nb-lang="js"><code>import {
   OAuthResourceServer,
   insufficientScope,
} from &quot;@cloudflare/workers-oauth-provider&quot;;
import { McpServer } from &quot;@modelcontextprotocol/server&quot;;
import { createMcpHandler, getMcpAuthContext } from &quot;agents/mcp/server&quot;;
import { env } from &quot;cloudflare:workers&quot;;

function createServer() {
   const server = new McpServer({ name: &quot;my-mcp-server&quot;, version: &quot;1.0.0&quot; });
   const props = getMcpAuthContext()?.props;

   server.registerTool(
       &quot;whoami&quot;,
       { description: &quot;Return the signed-in user&quot; },
       async () =&gt; ({
           content: [{ type: &quot;text&quot;, text: `Hello, ${props.name}!` }],
       }),
   );

   return server;
}

const mcpHandler = createMcpHandler(createServer);

export default new OAuthResourceServer({
   resourceMetadata: {
       resource: env.MCP_SERVER_URL, // the URL MCP clients connect to
       authorization_servers: [env.AUTH_SERVER_URL],
   },
   // Scopes every client must ask for. Advertised, not enforced: check them in the handler.
   requiredScopes: [&quot;mcp:read&quot;],
   validateToken: (env) =&gt; env.AUTH_SERVER.validateToken,
   handler: {
       fetch(request, env, ctx) {
           if (!ctx.auth.scope.includes(&quot;mcp:read&quot;)) {
               return insufficientScope(ctx.auth, [&quot;mcp:read&quot;]);
           }
           // ctx.props is what completeAuthorization() stored.
           // createMcpHandler exposes it to tools through getMcpAuthContext().
           return mcpHandler(request, env, ctx);
       },
   },
});</code></pre>
<figcaption><span
class="nb-code-title-name">mcp-server/src/index.js</span><span
class="nb-code-title-lang">js</span></figcaption>
</figure>
:::

::: {role="tabpanel" nb-tabs-content="" nb-tab-label="TypeScript"}
<figure class="nb-code-figure nb-code-figure-titled" data-nb-lang="ts">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="ts" data-nb-lang="ts"><code>import {
   OAuthResourceServer,
   insufficientScope,
   type AuthorizationServerBinding,
} from &quot;@cloudflare/workers-oauth-provider&quot;;
import { McpServer } from &quot;@modelcontextprotocol/server&quot;;
import { createMcpHandler, getMcpAuthContext } from &quot;agents/mcp/server&quot;;
import { env } from &quot;cloudflare:workers&quot;;

type AuthProps = { userId: string; name: string };

interface Env {
   AUTH_SERVER: AuthorizationServerBinding&lt;AuthProps&gt;;
   AUTH_SERVER_URL: string;
   MCP_SERVER_URL: string;
}

function createServer() {
   const server = new McpServer({ name: &quot;my-mcp-server&quot;, version: &quot;1.0.0&quot; });
   const props = getMcpAuthContext()?.props as AuthProps;

   server.registerTool(
       &quot;whoami&quot;,
       { description: &quot;Return the signed-in user&quot; },
       async () =&gt; ({
           content: [{ type: &quot;text&quot;, text: `Hello, ${props.name}!` }],
       }),
   );

   return server;
}

const mcpHandler = createMcpHandler(createServer);

export default new OAuthResourceServer&lt;Env, AuthProps&gt;({
   resourceMetadata: {
       resource: env.MCP_SERVER_URL, // the URL MCP clients connect to
       authorization_servers: [env.AUTH_SERVER_URL],
   },
   // Scopes every client must ask for. Advertised, not enforced: check them in the handler.
   requiredScopes: [&quot;mcp:read&quot;],
   validateToken: (env) =&gt; env.AUTH_SERVER.validateToken,
   handler: {
       fetch(request, env, ctx) {
           if (!ctx.auth.scope.includes(&quot;mcp:read&quot;)) {
               return insufficientScope(ctx.auth, [&quot;mcp:read&quot;]);
           }
           // ctx.props is what completeAuthorization() stored.
           // createMcpHandler exposes it to tools through getMcpAuthContext().
           return mcpHandler(request, env, ctx);
       },
   },
});</code></pre>
<figcaption><span
class="nb-code-title-name">mcp-server/src/index.ts</span><span
class="nb-code-title-lang">ts</span></figcaption>
</figure>
:::
:::::
:::::::
::::::::

The MCP server reaches the authorization server through a Service
Binding, so token checks never leave Cloudflare\'s network and the MCP
server needs no KV namespace of its own:

::::::: {nb-tabs="" nb-sync-key="wranglerConfig"}
::: {.relative .flex .border-b .border-border role="tablist" nb-tabs-list=""}
[]{.bg-primary .pointer-events-none .absolute .-bottom-px .h-0.5
.rounded-t-sm .transition-[left,width] .duration-200 .ease-out
nb-tabs-indicator="" aria-hidden="true"}
:::

::::: mt-3
::: {role="tabpanel" nb-tabs-content="" nb-tab-label="wrangler.jsonc"}
<figure class="nb-code-figure" data-nb-lang="jsonc">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="jsonc" data-nb-lang="jsonc"><code>{
   &quot;name&quot;: &quot;mcp-server&quot;,
   &quot;main&quot;: &quot;src/index.ts&quot;,
   // Set this to today&#39;s date
   &quot;compatibility_date&quot;: &quot;2026-12-12&quot;,
   &quot;compatibility_flags&quot;: [&quot;nodejs_compat&quot;],
   &quot;vars&quot;: {
       &quot;AUTH_SERVER_URL&quot;: &quot;https://auth-server.&lt;your-subdomain&gt;.workers.dev&quot;,
       &quot;MCP_SERVER_URL&quot;: &quot;https://mcp-server.&lt;your-subdomain&gt;.workers.dev/mcp&quot;,
   },
   &quot;services&quot;: [{ &quot;binding&quot;: &quot;AUTH_SERVER&quot;, &quot;service&quot;: &quot;auth-server&quot; }],
}</code></pre>
</figure>
:::

::: {role="tabpanel" nb-tabs-content="" nb-tab-label="wrangler.toml"}
<figure class="nb-code-figure" data-nb-lang="toml">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="toml" data-nb-lang="toml"><code>name = &quot;mcp-server&quot;
main = &quot;src/index.ts&quot;
# Set this to today&#39;s date
compatibility_date = &quot;2026-12-12&quot;
compatibility_flags = [ &quot;nodejs_compat&quot; ]

[vars]
AUTH_SERVER_URL = &quot;https://auth-server.&lt;your-subdomain&gt;.workers.dev&quot;
MCP_SERVER_URL = &quot;https://mcp-server.&lt;your-subdomain&gt;.workers.dev/mcp&quot;

[[services]]
binding = &quot;AUTH_SERVER&quot;
service = &quot;auth-server&quot;</code></pre>
</figure>
:::
:::::
:::::::

Deploy the authorization server first, because the MCP server binds to
it. Then deploy the MCP server and connect an MCP client to its `/mcp`
URL. The client follows the `401` to the authorization server, signs the
user in, and retries with a token.

`MCP_SERVER_URL` must be exactly the URL clients connect to, because
every token is bound to it. For local development, run
`npx wrangler dev` in each Worker on a different port, and set the URLs
to their `http://localhost` values in each Worker\'s `.dev.vars` file.
The library accepts `http` only on loopback hosts.

::: {.heading-wrapper .level-h2 tabindex="-1"}
## Sign users in

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#sign-users-in){.anchor-link}
:::

Your `/authorize` page should call `completeAuthorization()` only after
it has signed the user in and the user has approved the client. The
library includes helpers for both:

- **Consent page**: `describeConsent()`, `beginConsent()`,
  `approveConsent()`, and `denyConsent()` build a consent page that
  cannot be framed or forged. Refer to [Building a consent page[
  ↗︎]{.external-link}](https://github.com/cloudflare/workers-oauth-provider/blob/main/docs/consent-page.md){target="_blank"
  rel="noopener"}.
- **Sign in with GitHub, Google, or another provider**:
  `beginUpstream()` and `finishUpstream()` send the user to the provider
  after consent, and finish when it redirects back. Store the
  provider\'s access token in `props` to call its API from your tools.
  Refer to [Signing in through another provider[
  ↗︎]{.external-link}](https://github.com/cloudflare/workers-oauth-provider/blob/main/docs/upstream-sign-in.md){target="_blank"
  rel="noopener"}.

::: {.heading-wrapper .level-h3 tabindex="-1"}
### Cloudflare Access

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#cloudflare-access){.anchor-link}
:::

Cloudflare Access can sign users in to your MCP server. Users
authenticate with a [configured identity
provider](/cloudflare-one/integrations/identity-providers/) or a
[one-time
PIN](/cloudflare-one/integrations/identity-providers/one-time-pin/), and
are only granted access if they match your [Access
policies](/cloudflare-one/access-controls/policies/). Refer to [Secure
MCP servers with Access for
SaaS](/cloudflare-one/access-controls/ai-controls/secure-mcp-servers/).

::: {.heading-wrapper .level-h3 tabindex="-1"}
### Identity providers

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#identity-providers){.anchor-link}
:::

You can also sign users in with an identity provider you already use. It
can define scopes that map to your tools and present its own consent
page.

::: {.heading-wrapper .level-h4 tabindex="-1"}
#### Stytch

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#stytch){.anchor-link}
:::

Get started with a [remote MCP server that uses Stytch[
↗︎]{.external-link}](https://stytch.com/docs/guides/connected-apps/mcp-servers){target="_blank"
rel="noopener"} to allow users to sign in with email, Google login or
enterprise SSO and authorize their AI agent to view and manage their
company\'s OKRs on their behalf. Stytch will handle restricting the
scopes granted to the AI agent based on the user\'s role and permissions
within their organization. When authorizing the MCP Client, each user
will see a consent page that outlines the permissions that the agent is
requesting that they are able to grant based on their role.

[![Deploy to
Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/cloudflare/ai/tree/main/demos/mcp-stytch-b2b-okr-manager){target="_blank"
rel="noopener"}

For more consumer use cases, deploy a remote MCP server for a To Do app
that uses Stytch for authentication and MCP client authorization. Users
can sign in with email and immediately access the To Do lists associated
with their account, and grant access to any AI assistant to help them
manage their tasks.

[![Deploy to
Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/cloudflare/ai/tree/main/demos/mcp-stytch-consumer-todo-list){target="_blank"
rel="noopener"}

::: {.heading-wrapper .level-h4 tabindex="-1"}
#### Auth0

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#auth0){.anchor-link}
:::

Get started with a remote MCP server that uses Auth0 to authenticate
users through email, social logins, or enterprise SSO to interact with
their todos and personal data through AI agents. The MCP server securely
connects to API endpoints on behalf of users, showing exactly which
resources the agent will be able to access once it gets consent from the
user. In this implementation, access tokens are automatically refreshed
during long running interactions.

To set it up, first deploy the protected API endpoint:

[![Deploy to
Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/cloudflare/ai/tree/main/demos/remote-mcp-auth0/todos-api){target="_blank"
rel="noopener"}

Then, deploy the MCP server that handles authentication through Auth0
and securely connects AI agents to your API endpoint.

[![Deploy to
Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/cloudflare/ai/tree/main/demos/remote-mcp-auth0/mcp-auth0-oidc){target="_blank"
rel="noopener"}

::: {.heading-wrapper .level-h4 tabindex="-1"}
#### WorkOS

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#workos){.anchor-link}
:::

Get started with a remote MCP server that uses WorkOS\'s AuthKit to
authenticate users and manage the permissions granted to AI agents. In
this example, the MCP server dynamically exposes tools based on the
user\'s role and access rights. All authenticated users get access to
the `add` tool, but only users who have been assigned the
`image_generation` permission in WorkOS can grant the AI agent access to
the image generation tool. This showcases how MCP servers can
conditionally expose capabilities to AI agents based on the
authenticated user\'s role and permission.

[![Deploy to
Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/cloudflare/ai/tree/main/demos/remote-mcp-authkit){target="_blank"
rel="noopener"}

::: {.heading-wrapper .level-h4 tabindex="-1"}
#### Descope

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#descope){.anchor-link}
:::

Get started with a remote MCP server that uses [Descope[
↗︎]{.external-link}](https://www.descope.com/){target="_blank"
rel="noopener"}\'s Agentic Identity Hub to authenticate and authorize
users (for example, email, social login, SSO) to interact with their
data through AI agents. Define scopes on the MCP Server resource in
Descope to manage fine-grained, per-tool permissions.

::::: {.aside .aside-card .flex .items-start .gap-3 .rounded-lg .px-4 .py-3 .my-4 role="note" aria-label="Caution" style="--_c: var(--nb-warning); --_t: var(--nb-warning-muted);" astro-cid-znle5jil=""}
[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLVsxZW1dIHctWzFlbV0iIGRhdGEtYXN0cm8tY2lkLXpubGU1amlsPSJ0cnVlIiBkYXRhLWljb249InBoOndhcm5pbmciPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTIzNi44IDE4OC4wOUwxNDkuMzUgMzYuMjJhMjQuNzYgMjQuNzYgMCAwIDAtNDIuNyAwTDE5LjIgMTg4LjA5YTIzLjUxIDIzLjUxIDAgMCAwIDAgMjMuNzJBMjQuMzUgMjQuMzUgMCAwIDAgNDAuNTUgMjI0aDE3NC45YTI0LjM1IDI0LjM1IDAgMCAwIDIxLjMzLTEyLjE5YTIzLjUxIDIzLjUxIDAgMCAwIC4wMi0yMy43Mm0tMTMuODcgMTUuNzFhOC41IDguNSAwIDAgMS03LjQ4IDQuMkg0MC41NWE4LjUgOC41IDAgMCAxLTcuNDgtNC4yYTcuNTkgNy41OSAwIDAgMSAwLTcuNzJsODcuNDUtMTUxLjg3YTguNzUgOC43NSAwIDAgMSAxNSAwbDg3LjQ1IDE1MS44N2E3LjU5IDcuNTkgMCAwIDEtLjA0IDcuNzJNMTIwIDE0NHYtNDBhOCA4IDAgMCAxIDE2IDB2NDBhOCA4IDAgMCAxLTE2IDBtMjAgMzZhMTIgMTIgMCAxIDEtMTItMTJhMTIgMTIgMCAwIDEgMTIgMTIiIC8+PC9zdmc+){.h-[1em]
.w-[1em]}]{.flex .h-[1.375em] .shrink-0 .items-center aria-hidden="true"
astro-cid-znle5jil=""}

:::: {.flex .min-w-0 .flex-1 .flex-col .gap-0.5 astro-cid-znle5jil=""}
Caution

::: {.aside-card-body .text-sm .leading-normal astro-cid-znle5jil=""}
If you enable Dynamic Client Registration on a Descope MCP Server
resource, also configure an approval step. Without one, any client can
self-register and immediately request permissions with no human review.
:::
::::
:::::

[![Deploy to
Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/cloudflare/ai/tree/main/demos/remote-mcp-server-descope-auth){target="_blank"
rel="noopener"}

For every option, refer to the [Workers OAuth Provider documentation[
↗︎]{.external-link}](https://github.com/cloudflare/workers-oauth-provider#readme){target="_blank"
rel="noopener"}. If you run an existing `OAuthProvider` deployment,
which combines both roles in one Worker, refer to the [1.x migration
guide[
↗︎]{.external-link}](https://github.com/cloudflare/workers-oauth-provider/blob/main/docs/migration-1.x.md){target="_blank"
rel="noopener"}.

::: {.heading-wrapper .level-h2 tabindex="-1"}
## Use authentication context in tools

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#use-authentication-context-in-tools){.anchor-link}
:::

The `props` you passed to `completeAuthorization()` reach the resource
server handler as `ctx.props`, and `createMcpHandler` exposes them to
your server through `getMcpAuthContext()`. The verified token\'s scopes
and client are on `ctx.auth` in the handler.

The `whoami` tool in the [MCP server
example](#make-your-mcp-server-a-resource-server) reads `props.name`
this way.

Props often hold upstream access tokens. Do not log or return them.

::: {.heading-wrapper .level-h2 tabindex="-1"}
## Permission-based tool access

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#permission-based-tool-access){.anchor-link}
:::

You can control which tools are available based on user permissions.
There are two approaches: check permissions inside the tool handler, or
register tools only for users who can use them. `getMcpAuthContext()`
works inside the server factory, so the factory can decide which tools
to register for each request.

:::::::: {}
::::::: {nb-tabs="" nb-sync-key="workersExamples"}
::: {.relative .flex .border-b .border-border role="tablist" nb-tabs-list=""}
[]{.bg-primary .pointer-events-none .absolute .-bottom-px .h-0.5
.rounded-t-sm .transition-[left,width] .duration-200 .ease-out
nb-tabs-indicator="" aria-hidden="true"}
:::

::::: mt-3
::: {role="tabpanel" nb-tabs-content="" nb-tab-label="JavaScript"}
<figure class="nb-code-figure" data-nb-lang="js">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="js" data-nb-lang="js"><code>import {
   OAuthResourceServer,
   insufficientScope,
} from &quot;@cloudflare/workers-oauth-provider&quot;;
import { McpServer } from &quot;@modelcontextprotocol/server&quot;;
import { createMcpHandler, getMcpAuthContext } from &quot;agents/mcp/server&quot;;
import { env } from &quot;cloudflare:workers&quot;;

// Stored with completeAuthorization() when the user signed in.

function createServer() {
   const server = new McpServer({ name: &quot;Permissions Demo&quot;, version: &quot;1.0.0&quot; });
   const props = getMcpAuthContext()?.props;

   server.registerTool(
       &quot;publicTool&quot;,
       { description: &quot;Available to all users&quot; },
       async () =&gt; ({
           content: [{ type: &quot;text&quot;, text: &quot;Public result&quot; }],
       }),
   );

   // Check inside the handler: the model sees the tool and the denial.
   server.registerTool(
       &quot;adminAction&quot;,
       { description: &quot;Requires admin permission&quot; },
       async () =&gt; {
           if (!props.permissions.includes(&quot;admin&quot;)) {
               return {
                   isError: true,
                   content: [
                       { type: &quot;text&quot;, text: &quot;Permission denied: requires admin&quot; },
                   ],
               };
           }
           return {
               content: [{ type: &quot;text&quot;, text: &quot;Admin action completed&quot; }],
           };
       },
   );

   // Register conditionally: the model never sees the tool.
   if (props.permissions.includes(&quot;special_feature&quot;)) {
       server.registerTool(
           &quot;specialTool&quot;,
           { description: &quot;Special feature&quot; },
           async () =&gt; ({
               content: [{ type: &quot;text&quot;, text: &quot;Special feature result&quot; }],
           }),
       );
   }

   return server;
}

const mcpHandler = createMcpHandler(createServer);

export default new OAuthResourceServer({
   resourceMetadata: {
       resource: env.MCP_SERVER_URL,
       authorization_servers: [env.AUTH_SERVER_URL],
   },
   requiredScopes: [&quot;mcp:read&quot;],
   validateToken: (env) =&gt; env.AUTH_SERVER.validateToken,
   handler: {
       fetch(request, env, ctx) {
           if (!ctx.auth.scope.includes(&quot;mcp:read&quot;)) {
               return insufficientScope(ctx.auth, [&quot;mcp:read&quot;]);
           }
           return mcpHandler(request, env, ctx);
       },
   },
});</code></pre>
</figure>
:::

::: {role="tabpanel" nb-tabs-content="" nb-tab-label="TypeScript"}
<figure class="nb-code-figure" data-nb-lang="ts">
<pre
class="astro-code astro-code-themes github-light github-dark nb-shiki-c6xiwz"
tabindex="0" data-language="ts" data-nb-lang="ts"><code>import {
   OAuthResourceServer,
   insufficientScope,
   type AuthorizationServerBinding,
} from &quot;@cloudflare/workers-oauth-provider&quot;;
import { McpServer } from &quot;@modelcontextprotocol/server&quot;;
import { createMcpHandler, getMcpAuthContext } from &quot;agents/mcp/server&quot;;
import { env } from &quot;cloudflare:workers&quot;;

// Stored with completeAuthorization() when the user signed in.
type AuthProps = { userId: string; permissions: string[] };

interface Env {
   AUTH_SERVER: AuthorizationServerBinding&lt;AuthProps&gt;;
}

function createServer() {
   const server = new McpServer({ name: &quot;Permissions Demo&quot;, version: &quot;1.0.0&quot; });
   const props = getMcpAuthContext()?.props as AuthProps;

   server.registerTool(
       &quot;publicTool&quot;,
       { description: &quot;Available to all users&quot; },
       async () =&gt; ({
           content: [{ type: &quot;text&quot;, text: &quot;Public result&quot; }],
       }),
   );

   // Check inside the handler: the model sees the tool and the denial.
   server.registerTool(
       &quot;adminAction&quot;,
       { description: &quot;Requires admin permission&quot; },
       async () =&gt; {
           if (!props.permissions.includes(&quot;admin&quot;)) {
               return {
                   isError: true,
                   content: [
                       { type: &quot;text&quot;, text: &quot;Permission denied: requires admin&quot; },
                   ],
               };
           }
           return {
               content: [{ type: &quot;text&quot;, text: &quot;Admin action completed&quot; }],
           };
       },
   );

   // Register conditionally: the model never sees the tool.
   if (props.permissions.includes(&quot;special_feature&quot;)) {
       server.registerTool(
           &quot;specialTool&quot;,
           { description: &quot;Special feature&quot; },
           async () =&gt; ({
               content: [{ type: &quot;text&quot;, text: &quot;Special feature result&quot; }],
           }),
       );
   }

   return server;
}

const mcpHandler = createMcpHandler(createServer);

export default new OAuthResourceServer&lt;Env, AuthProps&gt;({
   resourceMetadata: {
       resource: env.MCP_SERVER_URL,
       authorization_servers: [env.AUTH_SERVER_URL],
   },
   requiredScopes: [&quot;mcp:read&quot;],
   validateToken: (env) =&gt; env.AUTH_SERVER.validateToken,
   handler: {
       fetch(request, env, ctx) {
           if (!ctx.auth.scope.includes(&quot;mcp:read&quot;)) {
               return insufficientScope(ctx.auth, [&quot;mcp:read&quot;]);
           }
           return mcpHandler(request, env, ctx);
       },
   },
});</code></pre>
</figure>
:::
:::::
:::::::
::::::::

Checking inside the handler returns an error message to the LLM, which
can explain the denial to the user. Conditionally registering tools
means the LLM never sees tools the user cannot access, so it cannot try
to call them.

To gate access on OAuth scopes instead, check `ctx.auth.scope` in the
resource server handler and return `insufficientScope(ctx.auth, [...])`
when a scope is missing. The client then asks the user for the extra
scope and retries. To use scopes inside tools, store the granted scopes
in `props` when you call `completeAuthorization()`.

::: {.heading-wrapper .level-h2 tabindex="-1"}
## Next steps

[[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iY3VycmVudGNvbG9yIiBkPSJtMTIuMTEgMTUuMzktMy44OCAzLjg4YTIuNTIgMi41MiAwIDAgMS0zLjUgMCAyLjQ3IDIuNDcgMCAwIDEgMC0zLjVsMy44OC0zLjg4YTEgMSAwIDAgMC0xLjQyLTEuNDJsLTMuODggMy44OWE0LjQ4IDQuNDggMCAwIDAgNi4zMyA2LjMzbDMuODktMy44OGExIDEgMCAxIDAtMS40Mi0xLjQyWm04LjU4LTEyLjA4YTQuNDkgNC40OSAwIDAgMC02LjMzIDBsLTMuODkgMy44OGExIDEgMCAwIDAgMS40MiAxLjQybDMuODgtMy44OGEyLjUyIDIuNTIgMCAwIDEgMy41IDAgMi40NyAyLjQ3IDAgMCAxIDAgMy41bC0zLjg4IDMuODhhMSAxIDAgMSAwIDEuNDIgMS40MmwzLjg4LTMuODlhNC40OSA0LjQ5IDAgMCAwIDAtNi4zM1pNOC44MyAxNS4xN2ExIDEgMCAwIDAgMS4xLjIyIDEgMSAwIDAgMCAuMzItLjIybDQuOTItNC45MmExIDEgMCAwIDAtMS40Mi0xLjQybC00LjkyIDQuOTJhMSAxIDAgMCAwIDAgMS40MloiIC8+PC9zdmc+)]{.anchor-icon
aria-hidden="true"}](#next-steps){.anchor-link}
:::

::: {.pointer-events-none .absolute .z-30 .bg-background .dark:bg-background style="width:14px;height:14px;border:1px solid var(--color-border);border-radius:3px;left:-7px;top:-7px;" aria-hidden="true"}
:::

::: {.pointer-events-none .absolute .z-30 .bg-background .dark:bg-background style="width:14px;height:14px;border:1px solid var(--color-border);border-radius:3px;right:-7px;top:-7px;" aria-hidden="true"}
:::

::: {.pointer-events-none .absolute .z-30 .bg-background .dark:bg-background style="width:14px;height:14px;border:1px solid var(--color-border);border-radius:3px;left:-7px;bottom:-7px;" aria-hidden="true"}
:::

::: {.pointer-events-none .absolute .z-30 .bg-background .dark:bg-background style="width:14px;height:14px;border:1px solid var(--color-border);border-radius:3px;right:-7px;bottom:-7px;" aria-hidden="true"}
:::

### [Workers OAuth Provider](https://github.com/cloudflare/workers-oauth-provider){.text-foreground! .focus-visible:outline-ring .no-underline .group-hover/card:underline .after:absolute .after:inset-0 .after:content-[''] .focus-visible:outline-2 .focus-visible:outline-offset-2} {#workers-oauth-provider .text-foreground .m-0 .text-base .leading-snug .font-semibold .mt-0}

::: {.text-foreground/90 .mt-2 .text-base .leading-relaxed .[&_a]:relative .[&_a]:z-[1] .[&>p]:my-0}
OAuth provider library for Workers.
:::

::: {.pointer-events-none .absolute .z-30 .bg-background .dark:bg-background style="width:14px;height:14px;border:1px solid var(--color-border);border-radius:3px;left:-7px;top:-7px;" aria-hidden="true"}
:::

::: {.pointer-events-none .absolute .z-30 .bg-background .dark:bg-background style="width:14px;height:14px;border:1px solid var(--color-border);border-radius:3px;right:-7px;top:-7px;" aria-hidden="true"}
:::

::: {.pointer-events-none .absolute .z-30 .bg-background .dark:bg-background style="width:14px;height:14px;border:1px solid var(--color-border);border-radius:3px;left:-7px;bottom:-7px;" aria-hidden="true"}
:::

::: {.pointer-events-none .absolute .z-30 .bg-background .dark:bg-background style="width:14px;height:14px;border:1px solid var(--color-border);border-radius:3px;right:-7px;bottom:-7px;" aria-hidden="true"}
:::

### [MCP portals](/cloudflare-one/access-controls/ai-controls/mcp-portals/){.text-foreground! .focus-visible:outline-ring .no-underline .group-hover/card:underline .after:absolute .after:inset-0 .after:content-[''] .focus-visible:outline-2 .focus-visible:outline-offset-2} {#mcp-portals .text-foreground .m-0 .text-base .leading-snug .font-semibold .mt-0}

::: {.text-foreground/90 .mt-2 .text-base .leading-relaxed .[&_a]:relative .[&_a]:z-[1] .[&>p]:my-0}
Set up MCP portals to provide governance and security.
:::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLTQgdy00IHRyYW5zaXRpb24tdHJhbnNmb3JtIGdyb3VwLWhvdmVyOi10cmFuc2xhdGUteC0wLjUiIGRhdGEtaWNvbj0icGg6Y2FyZXQtbGVmdCI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNMTY1LjY2IDIwMi4zNGE4IDggMCAwIDEtMTEuMzIgMTEuMzJsLTgwLTgwYTggOCAwIDAgMSAwLTExLjMybDgwLTgwYTggOCAwIDAgMSAxMS4zMiAxMS4zMkw5MS4zMSAxMjhaIiAvPjwvc3ZnPg==){.h-4
.w-4 .transition-transform
.group-hover:-translate-x-0.5}[Previous]{.text-muted-foreground .block
.text-xs}[Tools]{.text-foreground
.font-medium}](/agents/model-context-protocol/protocol/tools/){.group
.text-muted-foreground .hover:text-foreground .flex .items-center .gap-2
.text-sm .transition-colors}[[Next]{.text-muted-foreground .block
.text-xs}[Transport]{.text-foreground
.font-medium}![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLTQgdy00IHRyYW5zaXRpb24tdHJhbnNmb3JtIGdyb3VwLWhvdmVyOnRyYW5zbGF0ZS14LTAuNSIgZGF0YS1pY29uPSJwaDpjYXJldC1yaWdodCI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJtMTgxLjY2IDEzMy42NmwtODAgODBhOCA4IDAgMCAxLTExLjMyLTExLjMyTDE2NC42OSAxMjhMOTAuMzQgNTMuNjZhOCA4IDAgMCAxIDExLjMyLTExLjMybDgwIDgwYTggOCAwIDAgMSAwIDExLjMyIiAvPjwvc3ZnPg==){.h-4
.w-4 .transition-transform
.group-hover:translate-x-0.5}](/agents/model-context-protocol/protocol/transport/){.group
.text-muted-foreground .hover:text-foreground .flex .items-center .gap-2
.text-right .text-sm .transition-colors}

::::: {.mt-10 .flex .flex-col .gap-5 .xl:hidden}
:::: {#feedback-form-content}
Was this helpful?

::: {.mt-3 .flex .gap-2}
[![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdib3g9IjAgMCAyNTYgMjU2IiBmaWxsPSJjdXJyZW50Q29sb3IiPjxwYXRoIGQ9Ik0yMzQsODAuMTJBMjQsMjQsMCwwLDAsMjE2LDcySDE2MFY1NmE0MCw0MCwwLDAsMC00MC00MCw4LDgsMCwwLDAtNy4xNiw0LjQyTDc1LjA2LDk2SDMyYTE2LDE2LDAsMCwwLTE2LDE2djg4YTE2LDE2LDAsMCwwLDE2LDE2SDIwNGEyNCwyNCwwLDAsMCwyMy44Mi0yMWwxMi05NkEyNCwyNCwwLDAsMCwyMzQsODAuMTJaTTMyLDExMkg3MnY4OEgzMlpNMjIzLjk0LDk3bC0xMiw5NmE4LDgsMCwwLDEtNy45NCw3SDg4VjEwNS44OWwzNi43MS03My40M0EyNCwyNCwwLDAsMSwxNDQsNTZWODBhOCw4LDAsMCwwLDgsOGg2NGE4LDgsMCwwLDEsNy45NCw5WiIgLz48L3N2Zz4=)]{.size-[18px]
.opacity-70 aria-hidden="true"}Yes

[![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdib3g9IjAgMCAyNTYgMjU2IiBmaWxsPSJjdXJyZW50Q29sb3IiPjxwYXRoIGQ9Ik0yMzkuODIsMTU3bC0xMi05NkEyNCwyNCwwLDAsMCwyMDQsNDBIMzJBMTYsMTYsMCwwLDAsMTYsNTZ2ODhhMTYsMTYsMCwwLDAsMTYsMTZINzUuMDZsMzcuNzgsNzUuNThBOCw4LDAsMCwwLDEyMCwyNDBhNDAsNDAsMCwwLDAsNDAtNDBWMTg0aDU2YTI0LDI0LDAsMCwwLDIzLjgyLTI3Wk03MiwxNDRIMzJWNTZINzJabTE1MCwyMS4yOWE3Ljg4LDcuODgsMCwwLDEtNiwyLjcxSDE1MmE4LDgsMCwwLDAtOCw4djI0YTI0LDI0LDAsMCwxLTE5LjI5LDIzLjU0TDg4LDE1MC4xMVY1NkgyMDRhOCw4LDAsMCwxLDcuOTQsN2wxMiw5NkE3Ljg3LDcuODcsMCwwLDEsMjIyLDE2NS4yOVoiIC8+PC9zdmc+)]{.size-[18px]
.opacity-70 aria-hidden="true"}No
:::
::::

[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLTMuNSB3LTMuNSIgYXJpYS1oaWRkZW49InRydWUiIGRhdGEtaWNvbj0icGg6cGVuY2lsLXNpbXBsZSI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJtMjI3LjMxIDczLjM3bC00NC42OC00NC42OWExNiAxNiAwIDAgMC0yMi42MyAwTDM2LjY5IDE1MkExNS44NiAxNS44NiAwIDAgMCAzMiAxNjMuMzFWMjA4YTE2IDE2IDAgMCAwIDE2IDE2aDQ0LjY5YTE1Ljg2IDE1Ljg2IDAgMCAwIDExLjMxLTQuNjlMMjI3LjMxIDk2YTE2IDE2IDAgMCAwIDAtMjIuNjNNOTIuNjkgMjA4SDQ4di00NC42OWw4OC04OEwxODAuNjkgMTIwWk0xOTIgMTA4LjY4TDE0Ny4zMSA2NGwyNC0yNEwyMTYgODQuNjhaIiAvPjwvc3ZnPg==){.h-3.5
.w-3.5}Edit
page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/agents/model-context-protocol/protocol/authorization.mdx){.group
.inline-flex .items-center .gap-2 .text-[13px] .text-muted-foreground
.no-underline .transition-colors .hover:text-foreground target="_blank"
rel="noopener"}[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDI1NiAyNTYiIGNsYXNzPSJoLTMuNSB3LTMuNSIgYXJpYS1oaWRkZW49InRydWUiIGRhdGEtaWNvbj0icGg6Z2l0aHViLWxvZ28iPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTIwOC4zMSA3NS42OEE1OS43OCA1OS43OCAwIDAgMCAyMDIuOTMgMjhhOCA4IDAgMCAwLTYuOTMtNGE1OS43NSA1OS43NSAwIDAgMC00OCAyNGgtMjRhNTkuNzUgNTkuNzUgMCAwIDAtNDgtMjRhOCA4IDAgMCAwLTYuOTMgNGE1OS43OCA1OS43OCAwIDAgMC01LjM4IDQ3LjY4QTU4LjE0IDU4LjE0IDAgMCAwIDU2IDEwNHY4YTU2LjA2IDU2LjA2IDAgMCAwIDQ4LjQ0IDU1LjQ3QTM5LjggMzkuOCAwIDAgMCA5NiAxOTJ2OEg3MmEyNCAyNCAwIDAgMS0yNC0yNGE0MCA0MCAwIDAgMC00MC00MGE4IDggMCAwIDAgMCAxNmEyNCAyNCAwIDAgMSAyNCAyNGE0MCA0MCAwIDAgMCA0MCA0MGgyNHYxNmE4IDggMCAwIDAgMTYgMHYtNDBhMjQgMjQgMCAwIDEgNDggMHY0MGE4IDggMCAwIDAgMTYgMHYtNDBhMzkuOCAzOS44IDAgMCAwLTguNDQtMjQuNTNBNTYuMDYgNTYuMDYgMCAwIDAgMjE2IDExMnYtOGE1OC4xNCA1OC4xNCAwIDAgMC03LjY5LTI4LjMyTTIwMCAxMTJhNDAgNDAgMCAwIDEtNDAgNDBoLTQ4YTQwIDQwIDAgMCAxLTQwLTQwdi04YTQxLjc0IDQxLjc0IDAgMCAxIDYuOS0yMi40OGE4IDggMCAwIDAgMS4xLTcuNjlhNDMuOCA0My44IDAgMCAxIC43OS0zMy41OGE0My44OCA0My44OCAwIDAgMSAzMi4zMiAyMC4wNmE4IDggMCAwIDAgNi43MSAzLjY5aDMyLjM1YTggOCAwIDAgMCA2Ljc0LTMuNjlhNDMuODcgNDMuODcgMCAwIDEgMzIuMzItMjAuMDZhNDMuOCA0My44IDAgMCAxIC43NyAzMy41OGE4LjA5IDguMDkgMCAwIDAgMSA3LjY1YTQxLjcgNDEuNyAwIDAgMSA3IDIyLjUyWiIgLz48L3N2Zz4=){.h-3.5
.w-3.5}Report
issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose){.group
.inline-flex .items-center .gap-2 .text-[13px] .text-muted-foreground
.no-underline .transition-colors .hover:text-foreground target="_blank"
rel="noopener"}
:::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
