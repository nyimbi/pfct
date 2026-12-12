:::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content-container .lg:flex-1 .lg:min-w-0 role="main"}
[]{#background-color .fixed .inset-0 .-z-10 .pointer-events-none}

::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.flex .flex-row-reverse .gap-12 .box-border .w-full .pt-[calc(10rem+var(--banner-height,2.5rem))] .lg:pt-10}
::::::: {#content-side-layout .hidden .xl:flex .self-start .sticky .xl:flex-col .max-w-[28rem] .z-21 .h-[calc(100vh-9.5rem)] .top-[9.5rem] .[[data-banner-state=visible]_&]:h-[calc(100vh-12rem)] .[[data-banner-state=visible]_&]:top-[12rem] layout-item="side-panel"}
:::::: {#table-of-contents-layout .z-10 .hidden .xl:flex .box-border .max-h-full .pl-10 .w-[19rem] layout-item="toc"}
::::: {#table-of-contents .min-w-0 .text-gray-600 .text-sm .leading-6 .w-[16.5rem] .-mt-10 .group/toc role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area" layout-item="toc-content" shell="panel" marker="none" look="default"}
:::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .pt-10 .pb-4 .base-ui-disable-scrollbar data-id="base-ui-_R_beehld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::: {.min-w-0! .w-full .space-y-2 role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
## ![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1UYWJsZU9mQ29udGVudHMiIC8+PC9zdmc+){.size-3 .shrink-0}On this page {#_R_3eehld74t9_ layout-item="toc-title"}

[Back to top]{#_R_3eehld74t9H1_ hidden=""}

- [Request](#request){layout-item="toc-item-link"}
- [Response](#response){layout-item="toc-item-link"}
- [When to Call](#when-to-call){layout-item="toc-item-link"}
- [Data Types](#data-types){layout-item="toc-item-link"}
  - [DiscoverResult](#discoverresult){layout-item="toc-item-link"}
:::
::::
:::::
::::::
:::::::

::::::::::::::::::::::::::::::::::::::::::::::::::: {#content-area .relative .grow .box-border .flex-col .w-full .mx-auto .px-1 .lg:pl-[5.7rem] .lg:-ml-12 .xl:w-[calc(100%-28rem)] .lg:max-w-[calc(var(--content-width,100vw)+5.95rem)] empty-page-layout="" layout-item="content"}
:::::::::: {#header .header .relative .leading-none .@container/page-header layout-item="page-header"}
::::::: {.mt-0.5 .space-y-2.5}
::: {.eyebrow .h-5 .text-primary .dark:text-primary-light .text-sm .font-semibold}
Server Features
:::

::::: {.flex .flex-col .sm:flex-row .items-start .sm:items-center .relative .gap-2 .min-w-0}
# Discovery {#page-title .text-3xl .sm:text-4xl .text-gray-900 .tracking-tight .dark:text-gray-200 .[overflow-wrap:anywhere] .break-all .font-semibold}

:::: {#page-context-menu .items-center .shrink-0 .min-w-[156px] .justify-end .ml-auto .hidden .@[520px]/page-header:flex}
::: {.flex .items-center .gap-2 .text-sm .text-center .font-medium}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0}[[Copy page]{.invisible .col-start-1 .row-start-1
aria-hidden="true"}[Copy page]{.col-start-1 .row-start-1}]{.grid}
:::

![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGZvY3VzYWJsZT0iZmFsc2UiIGNsYXNzPSJzaXplLTMgdHJhbnNpdGlvbi10cmFuc2Zvcm0gdGV4dC1ncmF5LTQwMCBncm91cC1ob3Zlcjp0ZXh0LWdyYXktNjAwIGRhcms6dGV4dC1ncmF5LTYwMCBkYXJrOmdyb3VwLWhvdmVyOnRleHQtZ3JheS00MDAgc2hyaW5rLTAgcm90YXRlLTkwIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2hldnJvblJpZ2h0IiAvPjwvc3ZnPg==){.size-3
.transition-transform .text-gray-400 .group-hover:text-gray-600
.dark:text-gray-600 .dark:group-hover:text-gray-400 .shrink-0
.rotate-90}
::::
:::::
:::::::

:::: {#page-context-menu .flex .items-center .shrink-0 .min-w-[156px] .mt-3 .@[520px]/page-header:hidden}
::: {.flex .items-center .gap-2 .text-sm .text-center .font-medium}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0}[[Copy page]{.invisible .col-start-1 .row-start-1
aria-hidden="true"}[Copy page]{.col-start-1 .row-start-1}]{.grid}
:::

![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGZvY3VzYWJsZT0iZmFsc2UiIGNsYXNzPSJzaXplLTMgdHJhbnNpdGlvbi10cmFuc2Zvcm0gdGV4dC1ncmF5LTQwMCBncm91cC1ob3Zlcjp0ZXh0LWdyYXktNjAwIGRhcms6dGV4dC1ncmF5LTYwMCBkYXJrOmdyb3VwLWhvdmVyOnRleHQtZ3JheS00MDAgc2hyaW5rLTAgcm90YXRlLTkwIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2hldnJvblJpZ2h0IiAvPjwvc3ZnPg==){.size-3
.transition-transform .text-gray-400 .group-hover:text-gray-600
.dark:text-gray-600 .dark:group-hover:text-gray-400 .shrink-0
.rotate-90}
::::
::::::::::

::::::::::::::::::::::::::: {#content .mdx-content .@container/columns-container .relative .mt-8 .prose .prose-gray .dark:prose-invert .[contain:inline-size] .isolate .empty:hidden .mb-14 page-title="Discovery" page-href="/specification/2026-07-28/server/discover"}
::: {#enable-section-numbers}
:::

[`server/discover` lets a client query a server's supported protocol
versions, capabilities, and identity before sending any other requests.
Servers **MUST** implement it.]{data-as="p"}

## [](#request){.anchor-link aria-label="Navigate to header: Request"}[Request]{#_R_59deehld74t9_ .min-w-0 .break-words .cursor-pointer} {#request .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_59deehld74t9_"}

[The request carries no body parameters beyond the standard
`_meta`:]{data-as="p"}

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="15" language="json"}
:::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ta99deehld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvZGUtc25pcHBldC1mZWVkYmFjay1idXR0b246dGV4dC1ncmF5LTUwMCBkYXJrOnRleHQtd2hpdGUvNDAgZGFyazpncm91cC1ob3Zlci9jb2RlLXNuaXBwZXQtZmVlZGJhY2stYnV0dG9uOnRleHQtd2hpdGUvNjAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1SZXBvcnQiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400
.group-hover/code-snippet-feedback-button:text-gray-500
.dark:text-white/40
.dark:group-hover/code-snippet-feedback-button:text-white/60}
:::

::: {#base-ui-_R_1ua99deehld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1va99deehld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#ffffff;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1i99deehld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .github-light-default .dark-plus style="background-color:#ffffff;--shiki-dark-bg:#0B0C0E;color:#1f2328;--shiki-dark:#D4D4D4" language="json" numberoflines="15"}
{
  "jsonrpc": "2.0",
  "id": "discover-1",
  "method": "server/discover",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "ExampleClient",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#ffffff;--fade-color-dark:#0B0C0E"}
:::
::::::::::::

## [](#response){.anchor-link aria-label="Navigate to header: Response"}[Response]{#_R_b9deehld74t9_ .min-w-0 .break-words .cursor-pointer} {#response .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_b9deehld74t9_"}

[The server replies with its supported protocol versions, capabilities,
and identity. This operation supports
[caching](/specification/2026-07-28/server/utilities/caching){.link}.]{data-as="p"}

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="21" language="json"}
:::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1taf9deehld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvZGUtc25pcHBldC1mZWVkYmFjay1idXR0b246dGV4dC1ncmF5LTUwMCBkYXJrOnRleHQtd2hpdGUvNDAgZGFyazpncm91cC1ob3Zlci9jb2RlLXNuaXBwZXQtZmVlZGJhY2stYnV0dG9uOnRleHQtd2hpdGUvNjAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1SZXBvcnQiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400
.group-hover/code-snippet-feedback-button:text-gray-500
.dark:text-white/40
.dark:group-hover/code-snippet-feedback-button:text-white/60}
:::

::: {#base-ui-_R_1uaf9deehld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vaf9deehld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#ffffff;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1if9deehld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .github-light-default .dark-plus style="background-color:#ffffff;--shiki-dark-bg:#0B0C0E;color:#1f2328;--shiki-dark:#D4D4D4" language="json" numberoflines="21"}
{
  "jsonrpc": "2.0",
  "id": "discover-1",
  "result": {
    "resultType": "complete",
    "supportedVersions": ["2026-07-28"],
    "capabilities": {
      "tools": {},
      "resources": {}
    },
    "_meta": {
      "io.modelcontextprotocol/serverInfo": {
        "name": "ExampleServer",
        "version": "1.0.0"
      }
    },
    "instructions": "This server provides weather and resource utilities.",
    "ttlMs": 3600000,
    "cacheScope": "public"
  }
}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#ffffff;--fade-color-dark:#0B0C0E"}
:::
::::::::::::

## [](#when-to-call){.anchor-link aria-label="Navigate to header: When to Call"}[When to Call]{#_R_h9deehld74t9_ .cursor-pointer} {#when-to-call .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_h9deehld74t9_"}

[Calling `server/discover` is optional for clients --- a client may
invoke any RPC inline and handle
[`UnsupportedProtocolVersionError`](/specification/2026-07-28/schema#unsupportedprotocolversionerror){.link}
if the server does not support the requested version. However,
`server/discover` is useful in two scenarios:]{data-as="p"}

- **Presenting server information.** While a client doesn't need to call
  `server/discover` to use the server, it's a convenient way to retrieve
  the server's identity, capabilities, and supported versions in a
  single request. For example, a client can present the capabilities a
  server supports from a single `server/discover` response instead of
  probing with separate `tools/list`, `prompts/list`, and
  `resources/list` requests.
- **stdio backward-compatibility probe.** On stdio, there is no
  per-request HTTP status code to drive fallback. A client that supports
  both modern (per-request `_meta`) and legacy (`initialize` handshake)
  servers **SHOULD** send `server/discover` first; see [stdio: Backward
  Compatibility](/specification/2026-07-28/basic/transports/stdio#backward-compatibility){.link}
  for the fallback rules.

[See [Protocol Version
Negotiation](/specification/2026-07-28/basic/versioning#protocol-version-negotiation){.link}
for the full version-selection flow. For HTTP-specific status codes
returned for unknown methods, see the [Protocol Version
Header](/specification/2026-07-28/basic/transports/streamable-http#protocol-version-header){.link}
section in Transports.]{data-as="p"}

## [](#data-types){.anchor-link aria-label="Navigate to header: Data Types"}[Data Types]{#_R_p9deehld74t9_ .cursor-pointer} {#data-types .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_p9deehld74t9_"}

### [](#discoverresult){.anchor-link aria-label="Navigate to header: DiscoverResult"}[DiscoverResult]{#_R_r9deehld74t9_ .min-w-0 .break-words .cursor-pointer} {#discoverresult .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_r9deehld74t9_"}

[A discovery result includes:]{data-as="p"}

- `supportedVersions`: Protocol versions the server supports. The client
  should choose one of these for subsequent requests.
- `capabilities`: Capabilities the server supports (tools, resources,
  prompts, etc.)
- `_meta['io.modelcontextprotocol/serverInfo']`: Name and version of the
  server software. Servers **SHOULD** include this field.
- `instructions`: Optional natural-language guidance for LLMs on how to
  use this server effectively

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-blue-200 .bg-blue-50 .dark:border-blue-900 .dark:bg-blue-600/20 role="note" aria-label="Note" callout-type="note"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCB0ZXh0LWJsdWUtODAwIGRhcms6dGV4dC1ibHVlLTMwMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhbGxvdXROb3RlIiAvPjwvc3ZnPg==){.size-4
.text-blue-800 .dark:text-blue-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-blue-800 .dark:text-blue-300 component-part="callout-content"}
[`serverInfo` is self-reported by the server and is not verified by the
protocol. It is intended for display, logging, and debugging. Clients
**SHOULD NOT** use it to change their behavior, and **SHOULD NOT** rely
on it for security decisions.]{data-as="p"}
:::
:::::
:::::::::::::::::::::::::::

::::::: {.feedback-toolbar .pb-16 .w-full .flex .flex-col .gap-y-8}
:::::: {.flex .flex-row .flex-wrap .gap-4 .items-center .justify-between}
Was this page helpful?

::::: {.flex .flex-wrap .grow .gap-3 .items-center .justify-end}
::: {.flex .gap-3 .items-center}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWN1cnJlbnQiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1UaHVtYnNVcCIgLz48L3N2Zz4=){.size-4
.shrink-0 .text-current}[Yes]{.small}

![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWN1cnJlbnQiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1UaHVtYnNEb3duIiAvPjwvc3ZnPg==){.size-4
.shrink-0 .text-current}[No]{.small}
:::

::: {.flex .gap-3}
:::
:::::
::::::
:::::::

[![](data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMyA2IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZGF0YS1jb21wb25lbnQtcGFydD0icGFnaW5hdGlvbi1jaGV2cm9uIiBjbGFzcz0iaC0xLjUgc2hyaW5rLTAgc3Ryb2tlLWdyYXktNDAwIG92ZXJmbG93LXZpc2libGUgZ3JvdXAtaG92ZXI6c3Ryb2tlLWdyYXktNjAwIGRhcms6Z3JvdXAtaG92ZXI6c3Ryb2tlLWdyYXktMzAwIj48cGF0aCBkPSJNMyAwTDAgM0wzIDYiIGZpbGw9Im5vbmUiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIiAvPjwvc3ZnPg==){.h-1.5
.shrink-0 .stroke-gray-400 .overflow-visible
.group-hover:stroke-gray-600
.dark:group-hover:stroke-gray-300}](/specification/2026-07-28/server){.group
.flex .items-center .min-w-0 .focus-visible:outline-2
.focus-visible:outline-offset-2 .focus-visible:outline-primary
.dark:focus-visible:outline-primary-light .gap-3 .rounded-sm
.pagination-prev rel="prev" aria-label="Previous: Overview"
component-part="pagination-prev"}

::: {.truncate .group-hover:text-gray-900 .dark:group-hover:text-white component-part="pagination-title"}
Overview
:::

[](/specification/2026-07-28/server/prompts){.group .flex .items-center
.min-w-0 .focus-visible:outline-2 .focus-visible:outline-offset-2
.focus-visible:outline-primary .dark:focus-visible:outline-primary-light
.gap-3 .rounded-sm .ml-auto .pagination-next rel="next"
aria-label="Next: Prompts" component-part="pagination-next"}

::: {.truncate .group-hover:text-gray-900 .dark:group-hover:text-white component-part="pagination-title"}
Prompts
:::

![](data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMyA2IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZGF0YS1jb21wb25lbnQtcGFydD0icGFnaW5hdGlvbi1jaGV2cm9uIiBjbGFzcz0iaC0xLjUgc2hyaW5rLTAgc3Ryb2tlLWdyYXktNDAwIG92ZXJmbG93LXZpc2libGUgZ3JvdXAtaG92ZXI6c3Ryb2tlLWdyYXktNjAwIGRhcms6Z3JvdXAtaG92ZXI6c3Ryb2tlLWdyYXktMzAwIHJvdGF0ZS0xODAiPjxwYXRoIGQ9Ik0zIDBMMCAzTDMgNiIgZmlsbD0ibm9uZSIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIC8+PC9zdmc+){.h-1.5
.shrink-0 .stroke-gray-400 .overflow-visible
.group-hover:stroke-gray-600 .dark:group-hover:stroke-gray-300
.rotate-180}

::::::: {.left-0 .right-0 .sticky .bottom-0 .w-full .overflow-hidden .z-20 .pointer-events-none .print:hidden assistant-bar=""}
:::::: {.chat-assistant-floating-input .w-full .group/assistant-bar .relative .before:content-[\"\"] .before:absolute .before:left-0 .before:right-0 .before:top-[calc(50%-0.5rem)] .sm:before:top-[calc(50%-0.75rem)] .before:h-[200px] .before:bg-background-light .dark:before:bg-background-dark .translate-y-0 .opacity-100}
::::: {.relative .pb-4 .sm:pb-6}
:::: {.flex .flex-col .w-full .rounded-2xl .pointer-events-auto .bg-background-light .dark:bg-background-dark .border .border-gray-200 .dark:border-white/10 .focus-within:border-primary .dark:focus-within:border-primary-light .transition-colors}
::: {.relative .flex .items-end}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTIuNSBzaHJpbmstMCB0ZXh0LXdoaXRlIGRhcms6dGV4dC13aGl0ZSI+PHVzZSBocmVmPSIjbWktbWludC0xLVNlbmQiIC8+PC9zdmc+){.size-2.5
.shrink-0 .text-white .dark:text-white}
:::
::::
:::::
::::::
:::::::

::: {.flex .gap-6 .flex-wrap}
[[github]{.sr-only}![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHctNSBoLTUgYmctZ3JheS00MDAgZGFyazpiZy1ncmF5LTUwMCBob3ZlcjpiZy1ncmF5LTUwMCBkYXJrOmhvdmVyOmJnLWdyYXktNDAwIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL2dpdGh1Yi5zdmcmcXVvdDspOy13ZWJraXQtbWFzay1yZXBlYXQ6bm8tcmVwZWF0Oy13ZWJraXQtbWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL2dpdGh1Yi5zdmcmcXVvdDspO21hc2stcmVwZWF0Om5vLXJlcGVhdDttYXNrLXBvc2l0aW9uOmNlbnRlciI+PC9zdmc+){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .w-5 .h-5 .bg-gray-400
.dark:bg-gray-500 .hover:bg-gray-500
.dark:hover:bg-gray-400}](https://github.com/modelcontextprotocol){.h-fit
target="_blank"
rel="noopener noreferrer"}[[discord]{.sr-only}![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHctNSBoLTUgYmctZ3JheS00MDAgZGFyazpiZy1ncmF5LTUwMCBob3ZlcjpiZy1ncmF5LTUwMCBkYXJrOmhvdmVyOmJnLWdyYXktNDAwIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL2Rpc2NvcmQuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvZm9udGF3ZXNvbWUvdjcuMi4wL2JyYW5kcy9kaXNjb3JkLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .w-5 .h-5 .bg-gray-400
.dark:bg-gray-500 .hover:bg-gray-500
.dark:hover:bg-gray-400}](https://discord.gg/modelcontextprotocol){.h-fit
target="_blank" rel="noopener noreferrer"}
:::

:::: {.flex .items-center .justify-between}
::: sm:flex
[Powered
by![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTI3NCIgaGVpZ2h0PSIzNjciIHZpZXdib3g9IjAgMCAxMjc0IDM2NyIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiBjbGFzcz0iaC0zLjUgdy1hdXRvIHRyYW5zbGF0ZS15LTAuNzUiPjxwYXRoIGQ9Ik0xMTU0LjM4IDM2Ni4wMzhIMTA5Ny44NkwxMTM3LjY5IDI3Ni4xNEwxMDU4LjA0IDk3LjEwNDZIMTExNC45M0wxMTYxLjM1IDIwOS4zMzdDMTE2Mi45NyAyMTMuMjYgMTE2OC41MyAyMTMuMjUzIDExNzAuMTQgMjA5LjMyNUwxMjE2LjIxIDk3LjEwNDZIMTI3My40OUwxMTU0LjM4IDM2Ni4wMzhaIiBmaWxsPSJjdXJyZW50Q29sb3IiIC8+PHBhdGggZD0iTTk4Mi43MTQgMjg2Ljc2MVYxNDIuNjIySDk0NC40MDNWOTcuMTA0MUg5ODIuNzE0VjcyLjQ0ODhDOTgyLjcxNCA0OS45NDI5IDk4OS41NDIgMzIuMjQxNiAxMDAzLjIgMTkuMzQ1QzEwMTYuODUgNi40NDgzMiAxMDM0LjE3IDAgMTA1NS4xNiAwQzEwNjguMDYgMCAxMDc5LjA2IDEuMzkwODEgMTA4OC4xNiA0LjE3MjQ0VjUwLjA2OTNDMTA4Mi4wOSA0Ny43OTM0IDEwNzUuMDEgNDYuNjU1NSAxMDY2LjkyIDQ2LjY1NTVDMTA1NS41NCA0Ni42NTU1IDEwNDcuMzIgNDkuMTg0MyAxMDQyLjI3IDU0LjI0MThDMTAzNy4yMSA1OS4wNDY0IDEwMzQuNjggNjcuMjY0OCAxMDM0LjY4IDc4Ljg5NzFWOTcuMTA0MUgxMDg4LjE2VjE0Mi42MjJIMTAzNC42OFYyODYuNzYxSDk4Mi43MTRaIiBmaWxsPSJjdXJyZW50Q29sb3IiIC8+PHBhdGggZD0iTTg5Ny45MTYgNjYuMDAwNUM4ODkuMDY2IDY2LjAwMDUgODgxLjM1MyA2Mi44Mzk1IDg3NC43NzggNTYuNTE3NkM4NjguMjAzIDQ5Ljk0MjkgODY0LjkxNiA0Mi4xMDM3IDg2NC45MTYgMzMuMDAwMkM4NjQuOTE2IDIzLjg5NjcgODY4LjIwMyAxNi4xODQgODc0Ljc3OCA5Ljg2MjE1Qzg4MS4zNTMgMy4yODczOCA4ODkuMDY2IDAgODk3LjkxNiAwQzkwNy4yNzMgMCA5MTUuMTEyIDMuMjg3MzggOTIxLjQzNCA5Ljg2MjE1QzkyOC4wMDggMTYuMTg0IDkzMS4yOTYgMjMuODk2NyA5MzEuMjk2IDMzLjAwMDJDOTMxLjI5NiA0Mi4xMDM3IDkyOC4wMDggNDkuOTQyOSA5MjEuNDM0IDU2LjUxNzZDOTE1LjExMiA2Mi44Mzk1IDkwNy4yNzMgNjYuMDAwNSA4OTcuOTE2IDY2LjAwMDVaTTg3Mi4xMjMgMjg2Ljc2MVY5Ny4xMDQxSDkyNC4wODlWMjg2Ljc2MUg4NzIuMTIzWiIgZmlsbD0iY3VycmVudENvbG9yIiAvPjxwYXRoIGQ9Ik03ODEuNjM4IDI4Ni43NjFWMi4yNzYwOUg4MzMuNjA0VjI4Ni43NjFINzgxLjYzOFoiIGZpbGw9ImN1cnJlbnRDb2xvciIgLz48cGF0aCBkPSJNNzIyLjkzNCAyODkuMDM3QzcwMS42OTMgMjg5LjAzNyA2ODQuMjQ0IDI4My4yMjEgNjcwLjU4OSAyNzEuNTg4QzY1Ny4xODcgMjU5LjcwMyA2NTAuNDg1IDI0Mi42MzQgNjUwLjQ4NSAyMjAuMzgxVjE0Mi42MjJINjEyLjE3NVY5Ny4xMDQ0SDY1MC40ODVWNDQuMzc5OUg3MDIuNDUxVjk3LjEwNDRINzU1LjkzNFYxNDIuNjIySDcwMi40NTFWMjEwLjE0QzcwMi40NTEgMjIxLjc3MiA3MDQuOTggMjMwLjExNyA3MTAuMDM4IDIzNS4xNzRDNzE1LjA5NSAyMzkuOTc5IDcyMy4zMTMgMjQyLjM4MSA3MzQuNjkzIDI0Mi4zODFDNzQyLjc4NSAyNDIuMzgxIDc0OS44NjUgMjQxLjI0MyA3NTUuOTM0IDIzOC45NjdWMjg0Ljg2NEM3NDYuODMxIDI4Ny42NDYgNzM1LjgzMSAyODkuMDM3IDcyMi45MzQgMjg5LjAzN1oiIGZpbGw9ImN1cnJlbnRDb2xvciIgLz48cGF0aCBkPSJNNDE3LjY3NCAyODYuNzYxVjk3LjEwNDFINDY5LjY0VjExMC45NjdDNDY5LjY0IDExMy4zMTEgNDcyLjgzIDExNC4zNDcgNDc0LjM4MiAxMTIuNTkxQzQ4NS45NjcgOTkuNDg0OCA1MDIuNDY3IDkyLjkzMTcgNTIzLjg4MSA5Mi45MzE3QzU0Ni42NCA5Mi45MzE3IDU2NC40NjggMTAwLjUxOCA1NzcuMzY1IDExNS42OUM1OTAuNTE0IDEzMC42MSA1OTcuMDg5IDE1MC41ODcgNTk3LjA4OSAxNzUuNjIyVjI4Ni43NjFINTQ1LjEyM1YxODQuMzQ2QzU0NS4xMjMgMTcwLjQzOCA1NDIuMjE1IDE1OS42OTEgNTM2LjM5OSAxNTIuMTA1QzUzMC41ODMgMTQ0LjI2NSA1MjIuMzY0IDE0MC4zNDYgNTExLjc0MyAxNDAuMzQ2QzQ5OS4xIDE0MC4zNDYgNDg4Ljg1OCAxNDQuODk4IDQ4MS4wMTkgMTU0LjAwMUM0NzMuNDMzIDE2My4xMDUgNDY5LjY0IDE3Ni41MDcgNDY5LjY0IDE5NC4yMDhWMjg2Ljc2MUg0MTcuNjc0WiIgZmlsbD0iY3VycmVudENvbG9yIiAvPjxwYXRoIGQ9Ik0zNTIuOTgxIDY2LjAwMDVDMzQ0LjEzIDY2LjAwMDUgMzM2LjQxNyA2Mi44Mzk1IDMyOS44NDMgNTYuNTE3NkMzMjMuMjY4IDQ5Ljk0MjkgMzE5Ljk4IDQyLjEwMzcgMzE5Ljk4IDMzLjAwMDJDMzE5Ljk4IDIzLjg5NjcgMzIzLjI2OCAxNi4xODQgMzI5Ljg0MyA5Ljg2MjE1QzMzNi40MTcgMy4yODczOCAzNDQuMTMgMCAzNTIuOTgxIDBDMzYyLjMzNyAwIDM3MC4xNzYgMy4yODczOCAzNzYuNDk4IDkuODYyMTVDMzgzLjA3MyAxNi4xODQgMzg2LjM2IDIzLjg5NjcgMzg2LjM2IDMzLjAwMDJDMzg2LjM2IDQyLjEwMzcgMzgzLjA3MyA0OS45NDI5IDM3Ni40OTggNTYuNTE3NkMzNzAuMTc2IDYyLjgzOTUgMzYyLjMzNyA2Ni4wMDA1IDM1Mi45ODEgNjYuMDAwNVpNMzI3LjE4NyAyODYuNzYxVjk3LjEwNDFIMzc5LjE1M1YyODYuNzYxSDMyNy4xODdaIiBmaWxsPSJjdXJyZW50Q29sb3IiIC8+PHBhdGggZD0iTTIzOC45NjcgMjg2Ljc2MVYxODUuNDg0QzIzOC45NjcgMTU1LjM5MiAyMjkuMTA1IDE0MC4zNDYgMjA5LjM4MSAxNDAuMzQ2QzE5OC4wMDEgMTQwLjM0NiAxODguODk4IDE0NC42NDUgMTgyLjA3IDE1My4yNDJDMTc1LjQ5NSAxNjEuODQgMTcxLjk1NSAxNzQuNjEgMTcxLjQ0OSAxOTEuNTUzVjI4Ni43NjFIMTE5LjQ4NFYxODUuNDg0QzExOS40ODQgMTU1LjM5MiAxMDkuNjIxIDE0MC4zNDYgODkuODk3MiAxNDAuMzQ2Qzc4LjI2NDkgMTQwLjM0NiA2OS4wMzUgMTQ0Ljg5OCA2Mi4yMDczIDE1NC4wMDFDNTUuMzc5NyAxNjMuMTA1IDUxLjk2NTkgMTc2LjUwNyA1MS45NjU5IDE5NC4yMDhWMjg2Ljc2MUgwVjk3LjEwNDFINTEuOTY1OVYxMTEuMTAzQzUxLjk2NTkgMTEzLjQzNSA1NS4xMDE0IDExNC40NjIgNTYuNjMzIDExMi43MDRDNjguMTEzNiA5OS41MjIzIDgzLjM3NDEgOTIuOTMxNyAxMDIuNDE1IDkyLjkzMTdDMTI3LjQzNiA5Mi45MzE3IDE0Ni4yODMgMTAzLjI2MiAxNTguOTUzIDEyMy45MjNDMTU5Ljk1MyAxMjUuNTUzIDE2Mi40MTIgMTI1LjUyNyAxNjMuNDA2IDEyMy44OTRDMTY4Ljg4NCAxMTQuODkxIDE3Ni40OTYgMTA3LjczMSAxODYuMjQzIDEwMi40MTVDMTk3LjM2OSA5Ni4wOTI2IDIwOC42MjIgOTIuOTMxNyAyMjAuMDAyIDkyLjkzMTdDMjQyLjUwNyA5Mi45MzE3IDI1OS45NTYgMTAwLjM5MiAyNzIuMzQ3IDExNS4zMTFDMjg0LjczOCAxMzAuMjMxIDI5MC45MzMgMTUwLjcxNCAyOTAuOTMzIDE3Ni43NlYyODYuNzYxSDIzOC45NjdaIiBmaWxsPSJjdXJyZW50Q29sb3IiIC8+PC9zdmc+){.h-3.5
.w-auto .translate-y-0.75}[This documentation is built and hosted on
Mintlify, a developer documentation
platform]{.sr-only}](https://www.mintlify.com?utm_campaign=poweredBy&utm_medium=referral&utm_source=mcp){.group
.flex .items-baseline .gap-1 .text-sm .text-gray-400 .dark:text-gray-500
.hover:text-gray-600 .dark:hover:text-gray-300 .text-nowrap
target="_blank" rel="noreferrer"}
:::
::::
:::::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
