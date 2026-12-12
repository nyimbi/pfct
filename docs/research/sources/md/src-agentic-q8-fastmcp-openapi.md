::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content-container .flex-1 .px-4 .pt-6 .sm:px-8 .sm:pt-8 .lg:pt-12 .lg:ml-(--sidebar-width,16.5rem) .lg:px-16 .overflow-y-auto .stable-scrollbar-gutter .rounded-2xl .bg-background-light .dark:bg-background-dark .border .border-gray-200/70 .dark:border-white/[0.07] role="main"}
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.flex .flex-row .gap-x-12 .justify-center .mx-auto .w-full .lg:pl-12}
::: {.hidden .xl:block .[:has(>#content-side-layout)>&]:hidden! .order-last .shrink-0 .w-[19rem] aria-hidden="true" side-panel-reserve="toc"}
:::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content-area .w-full .min-w-0 .contain-[inline-size] .max-w-(--content-width,36rem) layout-item="content"}
::::::::::: {#header .header .relative .leading-none .@container/page-header layout-item="page-header"}
::::::: {.mt-0.5 .space-y-2.5}
::: {.eyebrow .h-5 .text-primary .dark:text-primary-light .text-sm .font-semibold}
Web Frameworks
:::

::::: {.flex .flex-col .sm:flex-row .items-start .sm:items-center .relative .gap-2 .min-w-0}
# OpenAPI 🤝 FastMCP {#page-title .text-3xl .sm:text-4xl .text-gray-900 .tracking-tight .dark:text-gray-200 .[overflow-wrap:anywhere] .font-semibold}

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

::: {.mt-2 .text-lg .prose .prose-gray .dark:prose-invert .[&>*]:[overflow-wrap:anywhere]}
Generate MCP servers from any OpenAPI specification
:::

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
:::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content .mdx-content .@container/columns-container .relative .mt-8 .prose .prose-gray .dark:prose-invert .[contain:inline-size] .isolate .empty:hidden .mb-14 page-title="OpenAPI 🤝 FastMCP" page-href="/integrations/openapi"}
[![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNocmluay0wIGJnLSgtLWNvbG9yLXRleHQpIGdyb3VwLWRhdGEtW2Rpc2FibGVkPXRydWVdL2JhZGdlOmJnLSgtLWNvbG9yLXRleHQtZGlzYWJsZWQpIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvcmVndWxhci9naWZ0LnN2ZyZxdW90Oyk7LXdlYmtpdC1tYXNrLXJlcGVhdDpuby1yZXBlYXQ7LXdlYmtpdC1tYXNrLXBvc2l0aW9uOmNlbnRlcjttYXNrLWltYWdlOnVybCgmcXVvdDtodHRwczovL2QzZ2syYzV4aW0xamUyLmNsb3VkZnJvbnQubmV0L2ZvbnRhd2Vzb21lL3Y3LjIuMC9yZWd1bGFyL2dpZnQuc3ZnJnF1b3Q7KTttYXNrLXJlcGVhdDpuby1yZXBlYXQ7bWFzay1wb3NpdGlvbjpjZW50ZXIiPjwvc3ZnPg==){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .shrink-0 .bg-(--color-text)
.group-data-[disabled=true]/badge:bg-(--color-text-disabled)}New in
version `2.0.0`]{.group/badge .print:print-color-exact
.print:[&_img]:m-0! .inline-flex .items-center .w-fit .font-medium
.relative .data-[disabled=\"true\"]:cursor-not-allowed
.data-[shape='pill']:rounded-full .data-[stroke='true']:outline-1
.data-[stroke='true']:outline-offset-[-1px]
.data-[stroke='true']:outline-[rgba(11,12,14,0.08)]
.dark:data-[stroke='true']:outline-[rgba(255,255,255,0.14)]
.bg-(--color-bg) .text-(--color-text)
.data-[disabled='true']:bg-(--color-bg-disabled)
.data-[disabled='true']:text-(--color-text-disabled) .gap-1 .py-1
.pl-2.5 .pr-2.5 .[&_svg]:size-3.5 .[&_img]:size-3.5 .text-sm
.tracking-[-0.1px] .data-[shape=\"rounded\"]:rounded-[8px]
.[--color-bg:#F5F5F4] .dark:[--color-bg:#44403C] .[--color-text:#57534E]
.dark:[--color-text:#A8A29E] .[--color-bg-disabled:#FAFAF9]
.dark:[--color-bg-disabled:#1C1917] .[--color-text-disabled:#D6D3D1]
.dark:[--color-text-disabled:#44403C] .version-badge badge="true"
data-color="gray" data-size="lg" data-shape="rounded" stroke="true"
data-disabled="false"} [FastMCP can automatically generate an MCP server
from any OpenAPI specification, allowing AI models to interact with
existing APIs through the MCP protocol. Instead of manually creating
tools and resources, you provide an OpenAPI spec and FastMCP converts
API endpoints into the appropriate MCP components.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-blue-200 .bg-blue-50 .dark:border-blue-900 .dark:bg-blue-600/20 role="note" aria-label="Note" callout-type="note"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCB0ZXh0LWJsdWUtODAwIGRhcms6dGV4dC1ibHVlLTMwMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhbGxvdXROb3RlIiAvPjwvc3ZnPg==){.size-4
.text-blue-800 .dark:text-blue-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-blue-800 .dark:text-blue-300 component-part="callout-content"}
[Under the hood, OpenAPI integration uses OpenAPIProvider (v3.0.0+) to
source tools from the specification. See
[Providers](/docs/servers/providers/overview){.link} to understand how
FastMCP sources components.]{data-as="p"}
:::
:::::

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-green-200 .bg-green-50 .dark:border-green-900 .dark:bg-green-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Tip" callout-type="tip"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNC41IHRleHQtZ3JlZW4tODAwIGRhcms6dGV4dC1ncmVlbi0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0VGlwIiAvPjwvc3ZnPg==){.size-4.5
.text-green-800 .dark:text-green-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-green-800 .dark:text-green-300 component-part="callout-content"}
[Generating MCP servers from OpenAPI is a great way to get started with
FastMCP, but in practice LLMs achieve **significantly better
performance** with well-designed and curated MCP servers than with
auto-converted OpenAPI servers. This is especially true for complex APIs
with many endpoints and parameters.]{data-as="p"}[We recommend using the
FastAPI integration for bootstrapping and prototyping, not for mirroring
your API to LLM clients. See the post [Stop Converting Your REST APIs to
MCP](https://www.jlowin.dev/blog/stop-converting-rest-apis-to-mcp){.link
target="_blank" rel="noreferrer"} for more details.]{data-as="p"}
:::
:::::

## [](#create-a-server){.anchor-link aria-label="Navigate to header: Create a Server"}[Create a Server]{#_R_99crmhld74t9_ .cursor-pointer} {#create-a-server .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_99crmhld74t9_"}

[To convert an OpenAPI specification to an MCP server, use the
`FastMCP.from_openapi()` class method:]{data-as="p"}

::::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="18" language="python"}
::::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[server.py]{.truncate .min-w-0 title="server.py"}
:::

::::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_7q8d9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_7u8d9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::
:::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1gd9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="18"}
import httpx2
from fastmcp import FastMCP

# Create an HTTP client for your API
client = httpx2.AsyncClient(base_url="https://api.example.com")

# Load your OpenAPI spec
spec = httpx2.get("https://api.example.com/openapi.json").json()

# Create the MCP server
mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    name="My API Server"
)

if __name__ == "__main__":
    mcp.run()
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::::

[Later examples that call `FastMCP.from_openapi()` reuse `spec` and
`client` from this example.]{data-as="p"}

### [](#authentication){.anchor-link aria-label="Navigate to header: Authentication"}[Authentication]{#_R_h9crmhld74t9_ .min-w-0 .break-words .cursor-pointer} {#authentication .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_h9crmhld74t9_"}

[If your API requires authentication, configure it on the HTTP
client:]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="14" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u8l9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1v8l9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1gl9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="14"}
import httpx2
from fastmcp import FastMCP

# Bearer token authentication
api_client = httpx2.AsyncClient(
    base_url="https://api.example.com",
    headers={"Authorization": "Bearer YOUR_TOKEN"}
)

# Create MCP server with authenticated client
mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=api_client,
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

### [](#timeouts){.anchor-link aria-label="Navigate to header: Timeouts"}[Timeouts]{#_R_n9crmhld74t9_ .min-w-0 .break-words .cursor-pointer} {#timeouts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_n9crmhld74t9_"}

[Requests from generated tools, resources, and resource templates use
the timeout configured on the HTTP client you pass to
`FastMCP.from_openapi()`. An `httpx2.AsyncClient` uses a five-second
timeout for network inactivity by default. If your API takes longer to
respond, configure the client before creating the MCP
server:]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="12" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u8r9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1v8r9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1gr9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="12"}
import httpx2
from fastmcp import FastMCP

api_client = httpx2.AsyncClient(
    base_url="https://api.example.com",
    timeout=30.0,
)

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=api_client,
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

[Use `timeout=None` on the HTTP client to disable timeouts, or an
`httpx2.Timeout` instance to configure connect, read, write, and pool
timeouts separately. See the [HTTPX2 timeout
guide](https://pydantic.dev/docs/httpx2/advanced/timeouts/){.link
target="_blank" rel="noreferrer"} for details.]{data-as="p"} [If you
omit the `client` argument, FastMCP creates an HTTP client with a
30-second timeout using the first server URL in your OpenAPI
specification.]{data-as="p"}

## [](#upstream-http-errors){.anchor-link aria-label="Navigate to header: Upstream HTTP errors"}[Upstream HTTP errors]{#_R_119crmhld74t9_ .cursor-pointer} {#upstream-http-errors .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_119crmhld74t9_"}

[When an OpenAPI request receives a non-success status, FastMCP reports
the status and reason to the MCP caller. HTTP 429 retains the rate-limit
message, "Rate limited by upstream API, please retry later". If your
HTTP client returns a redirect response, the error includes its
`Location` header. Redirect following is controlled by the HTTP client
configuration.]{data-as="p"} [JSON error bodies are rendered as JSON;
HTML pages are omitted, and other response text is limited to 1,000
characters with a truncation marker. These details are shared by
generated tools, resources, and resource templates. Configure
`mask_error_details=True` on `FastMCP.from_openapi()` when callers
should not see upstream error details.]{data-as="p"}

## [](#route-mapping){.anchor-link aria-label="Navigate to header: Route Mapping"}[Route Mapping]{#_R_179crmhld74t9_ .cursor-pointer} {#route-mapping .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_179crmhld74t9_"}

[By default, FastMCP converts **every endpoint** in your OpenAPI
specification into an MCP **Tool**. This provides a simple, predictable
starting point that ensures all your API's functionality is immediately
available to the vast majority of LLM clients which only support MCP
tools.]{data-as="p"} [While this is a pragmatic default for maximum
compatibility, you can easily customize this behavior. Internally,
FastMCP uses an ordered list of `RouteMap` objects to determine how to
map OpenAPI routes to various MCP component types.]{data-as="p"} [Each
`RouteMap` specifies a combination of methods, patterns, and tags, as
well as a corresponding MCP component type. Each OpenAPI route is
checked against each `RouteMap` in order, and the first one that matches
every criterion is used to determine its converted MCP type. A special
type, `EXCLUDE`, can be used to exclude routes from the MCP server
entirely.]{data-as="p"}

- **Methods**: HTTP methods to match (e.g. `["GET", "POST"]` or `"*"`
  for all)
- **Pattern**: Regex pattern to match the route path (e.g.
  `r"^/users/.*"` or `r".*"` for all)
- **Tags**: A set of OpenAPI tags that must all be present. An empty set
  (`set()`, the default) means no tag filtering, so the route matches
  regardless of its tags.
- **MCP type**: What MCP component type to create (`TOOL`, `RESOURCE`,
  `RESOURCE_TEMPLATE`, or `EXCLUDE`)
- **MCP tags**: A set of custom tags to add to components created from
  matching routes

[Here is FastMCP's default rule:]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="6" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u9j9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1v9j9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1hj9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="6"}
from fastmcp.server.providers.openapi import RouteMap, MCPType

DEFAULT_ROUTE_MAPPINGS = [
    # All routes become tools
    RouteMap(mcp_type=MCPType.TOOL),
]
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

### [](#custom-route-maps){.anchor-link aria-label="Navigate to header: Custom Route Maps"}[Custom Route Maps]{#_R_1l9crmhld74t9_ .cursor-pointer} {#custom-route-maps .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_1l9crmhld74t9_"}

[When creating your FastMCP server, you can customize routing behavior
by providing your own list of `RouteMap` objects. Your custom maps are
processed before the default route maps, and routes will be assigned to
the first matching custom map.]{data-as="p"} [For example, prior to
FastMCP 2.8.0, GET requests were automatically mapped to `Resource` and
`ResourceTemplate` components based on whether they had path parameters.
(This was changed solely for client compatibility reasons.) You can
restore this behavior by providing custom route maps:]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="16" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u9r9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1v9r9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1hr9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="16"}
from fastmcp import FastMCP
from fastmcp.server.providers.openapi import RouteMap, MCPType

# Restore pre-2.8.0 semantic mapping
semantic_maps = [
    # GET requests with path parameters become ResourceTemplates
    RouteMap(methods=["GET"], pattern=r".*\{.*\}.*", mcp_type=MCPType.RESOURCE_TEMPLATE),
    # All other GET requests become Resources
    RouteMap(methods=["GET"], pattern=r".*", mcp_type=MCPType.RESOURCE),
]

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    route_maps=semantic_maps,
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

[With these maps, `GET` requests are handled semantically, and all other
methods (`POST`, `PUT`, etc.) will fall through to the default rule and
become `Tool`s.]{data-as="p"} [Here is a more complete example that uses
custom route maps to convert all `GET` endpoints under `/analytics/` to
tools while excluding all admin endpoints and all routes tagged
"internal". All other routes will be handled by the default
rules:]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="27" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ua19crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1va19crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1i19crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="27"}
from fastmcp import FastMCP
from fastmcp.server.providers.openapi import RouteMap, MCPType

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    route_maps=[
        # Analytics `GET` endpoints are tools
        RouteMap(
            methods=["GET"], 
            pattern=r"^/analytics/.*", 
            mcp_type=MCPType.TOOL,
        ),

        # Exclude all admin endpoints
        RouteMap(
            pattern=r"^/admin/.*", 
            mcp_type=MCPType.EXCLUDE,
        ),

        # Exclude all routes tagged "internal"
        RouteMap(
            tags={"internal"},
            mcp_type=MCPType.EXCLUDE,
        ),
    ],
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-green-200 .bg-green-50 .dark:border-green-900 .dark:bg-green-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Tip" callout-type="tip"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNC41IHRleHQtZ3JlZW4tODAwIGRhcms6dGV4dC1ncmVlbi0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0VGlwIiAvPjwvc3ZnPg==){.size-4.5
.text-green-800 .dark:text-green-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-green-800 .dark:text-green-300 component-part="callout-content"}
[The default route maps are always applied after your custom maps, so
you do not have to create route maps for every possible
route.]{data-as="p"}
:::
:::::

### [](#excluding-routes){.anchor-link aria-label="Navigate to header: Excluding Routes"}[Excluding Routes]{#_R_259crmhld74t9_ .cursor-pointer} {#excluding-routes .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_259crmhld74t9_"}

[To exclude routes from the MCP server, use a route map to assign them
to `MCPType.EXCLUDE`.]{data-as="p"} [You can use this to remove
sensitive or internal routes by targeting them
specifically:]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="11" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uab9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vab9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1ib9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="11"}
from fastmcp import FastMCP
from fastmcp.server.providers.openapi import RouteMap, MCPType

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    route_maps=[
        RouteMap(pattern=r"^/admin/.*", mcp_type=MCPType.EXCLUDE),
        RouteMap(tags={"internal"}, mcp_type=MCPType.EXCLUDE),
    ],
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

[Or you can use a catch-all rule to exclude everything that your maps
don't handle explicitly:]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="13" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uaf9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vaf9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1if9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="13"}
from fastmcp import FastMCP
from fastmcp.server.providers.openapi import RouteMap, MCPType

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    route_maps=[
        # custom mapping logic goes here
        # ... your specific route maps ...
        # exclude all remaining routes
        RouteMap(mcp_type=MCPType.EXCLUDE),
    ],
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-green-200 .bg-green-50 .dark:border-green-900 .dark:bg-green-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Tip" callout-type="tip"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNC41IHRleHQtZ3JlZW4tODAwIGRhcms6dGV4dC1ncmVlbi0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0VGlwIiAvPjwvc3ZnPg==){.size-4.5
.text-green-800 .dark:text-green-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-green-800 .dark:text-green-300 component-part="callout-content"}
[Using a catch-all exclusion rule will prevent the default route
mappings from being applied, since it will match every remaining route.
This is useful if you want to explicitly allow-list certain
routes.]{data-as="p"}
:::
:::::

### [](#advanced-route-mapping){.anchor-link aria-label="Navigate to header: Advanced Route Mapping"}[Advanced Route Mapping]{#_R_2j9crmhld74t9_ .cursor-pointer} {#advanced-route-mapping .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_2j9crmhld74t9_"}

[![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNocmluay0wIGJnLSgtLWNvbG9yLXRleHQpIGdyb3VwLWRhdGEtW2Rpc2FibGVkPXRydWVdL2JhZGdlOmJnLSgtLWNvbG9yLXRleHQtZGlzYWJsZWQpIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvcmVndWxhci9naWZ0LnN2ZyZxdW90Oyk7LXdlYmtpdC1tYXNrLXJlcGVhdDpuby1yZXBlYXQ7LXdlYmtpdC1tYXNrLXBvc2l0aW9uOmNlbnRlcjttYXNrLWltYWdlOnVybCgmcXVvdDtodHRwczovL2QzZ2syYzV4aW0xamUyLmNsb3VkZnJvbnQubmV0L2ZvbnRhd2Vzb21lL3Y3LjIuMC9yZWd1bGFyL2dpZnQuc3ZnJnF1b3Q7KTttYXNrLXJlcGVhdDpuby1yZXBlYXQ7bWFzay1wb3NpdGlvbjpjZW50ZXIiPjwvc3ZnPg==){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .shrink-0 .bg-(--color-text)
.group-data-[disabled=true]/badge:bg-(--color-text-disabled)}New in
version `2.5.0`]{.group/badge .print:print-color-exact
.print:[&_img]:m-0! .inline-flex .items-center .w-fit .font-medium
.relative .data-[disabled=\"true\"]:cursor-not-allowed
.data-[shape='pill']:rounded-full .data-[stroke='true']:outline-1
.data-[stroke='true']:outline-offset-[-1px]
.data-[stroke='true']:outline-[rgba(11,12,14,0.08)]
.dark:data-[stroke='true']:outline-[rgba(255,255,255,0.14)]
.bg-(--color-bg) .text-(--color-text)
.data-[disabled='true']:bg-(--color-bg-disabled)
.data-[disabled='true']:text-(--color-text-disabled) .gap-1 .py-1
.pl-2.5 .pr-2.5 .[&_svg]:size-3.5 .[&_img]:size-3.5 .text-sm
.tracking-[-0.1px] .data-[shape=\"rounded\"]:rounded-[8px]
.[--color-bg:#F5F5F4] .dark:[--color-bg:#44403C] .[--color-text:#57534E]
.dark:[--color-text:#A8A29E] .[--color-bg-disabled:#FAFAF9]
.dark:[--color-bg-disabled:#1C1917] .[--color-text-disabled:#D6D3D1]
.dark:[--color-text-disabled:#44403C] .version-badge badge="true"
data-color="gray" data-size="lg" data-shape="rounded" stroke="true"
data-disabled="false"} [For advanced use cases that require more complex
logic, you can provide a `route_map_fn` callable. After the route map
logic is applied, this function is called on each matched route and its
assigned MCP component type. It can optionally return a different
component type to override the mapped assignment. If it returns `None`,
the assigned type is used.]{data-as="p"} [In addition to more precise
targeting of methods, patterns, and tags, this function can access any
additional OpenAPI metadata about the route.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-green-200 .bg-green-50 .dark:border-green-900 .dark:bg-green-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Tip" callout-type="tip"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNC41IHRleHQtZ3JlZW4tODAwIGRhcms6dGV4dC1ncmVlbi0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0VGlwIiAvPjwvc3ZnPg==){.size-4.5
.text-green-800 .dark:text-green-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-green-800 .dark:text-green-300 component-part="callout-content"}
[The `route_map_fn` is called on all routes, even those that matched
`MCPType.EXCLUDE` in your custom maps. This gives you an opportunity to
customize the mapping or even override an exclusion.]{data-as="p"}
:::
:::::

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="25" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uat9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vat9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1it9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="25"}
from fastmcp import FastMCP
from fastmcp.server.providers.openapi import RouteMap, MCPType
from fastmcp.utilities.openapi import HTTPRoute

def custom_route_mapper(route: HTTPRoute, mcp_type: MCPType) -> MCPType | None:
    """Advanced route type mapping."""
    # Convert all admin routes to tools regardless of HTTP method
    if "/admin/" in route.path:
        return MCPType.TOOL

    elif "internal" in route.tags:
        return MCPType.EXCLUDE
    
    # Convert user detail routes to templates even if they're POST
    elif route.path.startswith("/users/") and route.method == "POST":
        return MCPType.RESOURCE_TEMPLATE
    
    # Use defaults for all other routes
    return None

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    route_map_fn=custom_route_mapper,
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

## [](#customization){.anchor-link aria-label="Navigate to header: Customization"}[Customization]{#_R_2v9crmhld74t9_ .min-w-0 .break-words .cursor-pointer} {#customization .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_2v9crmhld74t9_"}

### [](#component-names){.anchor-link aria-label="Navigate to header: Component Names"}[Component Names]{#_R_319crmhld74t9_ .cursor-pointer} {#component-names .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_319crmhld74t9_"}

[![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNocmluay0wIGJnLSgtLWNvbG9yLXRleHQpIGdyb3VwLWRhdGEtW2Rpc2FibGVkPXRydWVdL2JhZGdlOmJnLSgtLWNvbG9yLXRleHQtZGlzYWJsZWQpIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvcmVndWxhci9naWZ0LnN2ZyZxdW90Oyk7LXdlYmtpdC1tYXNrLXJlcGVhdDpuby1yZXBlYXQ7LXdlYmtpdC1tYXNrLXBvc2l0aW9uOmNlbnRlcjttYXNrLWltYWdlOnVybCgmcXVvdDtodHRwczovL2QzZ2syYzV4aW0xamUyLmNsb3VkZnJvbnQubmV0L2ZvbnRhd2Vzb21lL3Y3LjIuMC9yZWd1bGFyL2dpZnQuc3ZnJnF1b3Q7KTttYXNrLXJlcGVhdDpuby1yZXBlYXQ7bWFzay1wb3NpdGlvbjpjZW50ZXIiPjwvc3ZnPg==){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .shrink-0 .bg-(--color-text)
.group-data-[disabled=true]/badge:bg-(--color-text-disabled)}New in
version `2.5.0`]{.group/badge .print:print-color-exact
.print:[&_img]:m-0! .inline-flex .items-center .w-fit .font-medium
.relative .data-[disabled=\"true\"]:cursor-not-allowed
.data-[shape='pill']:rounded-full .data-[stroke='true']:outline-1
.data-[stroke='true']:outline-offset-[-1px]
.data-[stroke='true']:outline-[rgba(11,12,14,0.08)]
.dark:data-[stroke='true']:outline-[rgba(255,255,255,0.14)]
.bg-(--color-bg) .text-(--color-text)
.data-[disabled='true']:bg-(--color-bg-disabled)
.data-[disabled='true']:text-(--color-text-disabled) .gap-1 .py-1
.pl-2.5 .pr-2.5 .[&_svg]:size-3.5 .[&_img]:size-3.5 .text-sm
.tracking-[-0.1px] .data-[shape=\"rounded\"]:rounded-[8px]
.[--color-bg:#F5F5F4] .dark:[--color-bg:#44403C] .[--color-text:#57534E]
.dark:[--color-text:#A8A29E] .[--color-bg-disabled:#FAFAF9]
.dark:[--color-bg-disabled:#1C1917] .[--color-text-disabled:#D6D3D1]
.dark:[--color-text-disabled:#44403C] .version-badge badge="true"
data-color="gray" data-size="lg" data-shape="rounded" stroke="true"
data-disabled="false"} [FastMCP automatically generates names for MCP
components based on the OpenAPI specification. By default, it uses the
`operationId` from your OpenAPI spec, up to the first double underscore
(`__`). Routes without an `operationId` use their summary, or the HTTP
method and path when there is no summary.]{data-as="p"} [All component
names are automatically:]{data-as="p"}

- **Slugified**: Spaces and special characters are converted to
  underscores or removed
- **Truncated**: Limited to 56 characters maximum to ensure
  compatibility
- **Unique**: If multiple components have the same name, a number is
  automatically appended to make them unique

[For more control over component names, you can provide an `mcp_names`
dictionary that maps `operationId` values to your desired names. The
`operationId` must be exactly as it appears in the OpenAPI spec. The
provided name will always be slugified and truncated.]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="11" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ubd9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vbd9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1jd9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="11"}
from fastmcp import FastMCP

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    mcp_names={
        "list_users__with_pagination": "user_list",
        "create_user__admin_required": "create_user", 
        "get_user_details__admin_required": "user_detail",
    }
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

[Any `operationId` not found in `mcp_names` will use the default
strategy (operationId up to the first `__`).]{data-as="p"}

### [](#tags){.anchor-link aria-label="Navigate to header: Tags"}[Tags]{#_R_3h9crmhld74t9_ .min-w-0 .break-words .cursor-pointer} {#tags .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_3h9crmhld74t9_"}

[![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNocmluay0wIGJnLSgtLWNvbG9yLXRleHQpIGdyb3VwLWRhdGEtW2Rpc2FibGVkPXRydWVdL2JhZGdlOmJnLSgtLWNvbG9yLXRleHQtZGlzYWJsZWQpIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvcmVndWxhci9naWZ0LnN2ZyZxdW90Oyk7LXdlYmtpdC1tYXNrLXJlcGVhdDpuby1yZXBlYXQ7LXdlYmtpdC1tYXNrLXBvc2l0aW9uOmNlbnRlcjttYXNrLWltYWdlOnVybCgmcXVvdDtodHRwczovL2QzZ2syYzV4aW0xamUyLmNsb3VkZnJvbnQubmV0L2ZvbnRhd2Vzb21lL3Y3LjIuMC9yZWd1bGFyL2dpZnQuc3ZnJnF1b3Q7KTttYXNrLXJlcGVhdDpuby1yZXBlYXQ7bWFzay1wb3NpdGlvbjpjZW50ZXIiPjwvc3ZnPg==){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .shrink-0 .bg-(--color-text)
.group-data-[disabled=true]/badge:bg-(--color-text-disabled)}New in
version `2.8.0`]{.group/badge .print:print-color-exact
.print:[&_img]:m-0! .inline-flex .items-center .w-fit .font-medium
.relative .data-[disabled=\"true\"]:cursor-not-allowed
.data-[shape='pill']:rounded-full .data-[stroke='true']:outline-1
.data-[stroke='true']:outline-offset-[-1px]
.data-[stroke='true']:outline-[rgba(11,12,14,0.08)]
.dark:data-[stroke='true']:outline-[rgba(255,255,255,0.14)]
.bg-(--color-bg) .text-(--color-text)
.data-[disabled='true']:bg-(--color-bg-disabled)
.data-[disabled='true']:text-(--color-text-disabled) .gap-1 .py-1
.pl-2.5 .pr-2.5 .[&_svg]:size-3.5 .[&_img]:size-3.5 .text-sm
.tracking-[-0.1px] .data-[shape=\"rounded\"]:rounded-[8px]
.[--color-bg:#F5F5F4] .dark:[--color-bg:#44403C] .[--color-text:#57534E]
.dark:[--color-text:#A8A29E] .[--color-bg-disabled:#FAFAF9]
.dark:[--color-bg-disabled:#1C1917] .[--color-text-disabled:#D6D3D1]
.dark:[--color-text-disabled:#44403C] .version-badge badge="true"
data-color="gray" data-size="lg" data-shape="rounded" stroke="true"
data-disabled="false"} [FastMCP provides several ways to add tags to
your MCP components, allowing you to categorize and organize them for
better discoverability and filtering. Tags are combined from multiple
sources to create the final set of tags on each component.]{data-as="p"}

#### [](#routemap-tags){.anchor-link aria-label="Navigate to header: RouteMap Tags"}[RouteMap Tags]{#_R_3n9crmhld74t9_ .cursor-pointer} {#routemap-tags .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_3n9crmhld74t9_"}

[You can add custom tags to components created from specific routes
using the `mcp_tags` parameter in `RouteMap`. These tags will be applied
to all components created from routes that match that particular route
map.]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="32" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ubr9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vbr9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1jr9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="32"}
from fastmcp import FastMCP
from fastmcp.server.providers.openapi import RouteMap, MCPType

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    route_maps=[
        # Add custom tags to all POST endpoints
        RouteMap(
            methods=["POST"],
            pattern=r".*",
            mcp_type=MCPType.TOOL,
            mcp_tags={"write-operation", "api-mutation"}
        ),
        
        # Add different tags to detail view endpoints
        RouteMap(
            methods=["GET"],
            pattern=r".*\{.*\}.*",
            mcp_type=MCPType.RESOURCE_TEMPLATE,
            mcp_tags={"detail-view", "parameterized"}
        ),
        
        # Add tags to list endpoints
        RouteMap(
            methods=["GET"],
            pattern=r".*",
            mcp_type=MCPType.RESOURCE,
            mcp_tags={"list-data", "collection"}
        ),
    ],
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

#### [](#global-tags){.anchor-link aria-label="Navigate to header: Global Tags"}[Global Tags]{#_R_3t9crmhld74t9_ .cursor-pointer} {#global-tags .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_3t9crmhld74t9_"}

[You can add tags to **all** components by providing a `tags` parameter
when creating your MCP server. These global tags will be applied to
every component created from your OpenAPI specification.]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="7" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uc19crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vc19crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1k19crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="7"}
from fastmcp import FastMCP

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    tags={"api-v2", "production", "external"}
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

#### [](#openapi-tags-in-client-meta){.anchor-link aria-label="Navigate to header: OpenAPI Tags in Client Meta"}[OpenAPI Tags in Client Meta]{#_R_439crmhld74t9_ .cursor-pointer} {#openapi-tags-in-client-meta .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_439crmhld74t9_"}

[FastMCP automatically includes OpenAPI tags from your specification in
the component's metadata. These tags are available to MCP clients
through the `meta.fastmcp.tags` field, allowing clients to filter and
organize components based on the original OpenAPI tagging:]{data-as="p"}

::::::::::::::::::::::::: {.code-group .p-0.5 .mt-5 .mb-8 .flex .flex-col .not-prose .relative .rounded-2xl .border .border-gray-950/10 .dark:border-white/10 .min-w-0 .bg-gray-50 .dark:bg-white/5 .dark:codeblock-dark .text-gray-950 .dark:text-gray-50 .codeblock-light orientation="horizontal" activation-direction="none"}
::::::::::::: {.flex .items-center .justify-between .gap-2 .relative .pr-2.5 component-part="code-group-tab-bar"}
::::::::: {.min-w-0 .flex-1 .w-0 .rounded-tl-xl role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area"}
:::::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1c79crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::::::: {role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
:::::: {.text-xs .leading-6 .gap-1 .flex orientation="horizontal" activation-direction="none" role="tablist" aria-label="Code examples"}
::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
OpenAPI spec with tags
:::

::: {.absolute .-bottom-1.5 .left-0 .right-0 .h-0.5 .rounded-full .bg-primary .dark:bg-primary-light .peer-empty/title:hidden}
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Access OpenAPI tags in MCP client
:::
::::::
:::::::
::::::::
:::::::::

::::: {.flex .items-center .justify-end .shrink-0 .gap-1.5}
::: {#base-ui-_R_fec79crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_fic79crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::
:::::::::::::

::::::::::::: {.flex .flex-1 .overflow-hidden}
::::::: {#base-ui-_R_1k79crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! orientation="horizontal" activation-direction="none" role="tabpanel" tabindex="0" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white .has-highlighted role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_dk79crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="json" numberoflines="11"}
{
  "paths": {
    "/users": {
      "get": {
        "tags": ["users", "public"],
        "operationId": "list_users",
        "summary": "List all users"
      }
    }
  }
}
```
:::
::::
:::::
::::::
:::::::

::::::: {#base-ui-_R_2k79crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white .has-highlighted role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_ek79crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="9"}
async with client:
    tools = await client.list_tools()
    for tool in tools:
        if tool.meta:
            # OpenAPI tags are now available in fastmcp namespace!
            fastmcp_meta = tool.meta.get('fastmcp', {})
            openapi_tags = fastmcp_meta.get('tags', [])
            if 'users' in openapi_tags:
                print(f"Found user-related tool: {tool.name}")
```
:::
::::
:::::
::::::
:::::::
:::::::::::::
:::::::::::::::::::::::::

[This makes it easy for clients to understand and organize API endpoints
based on their original OpenAPI categorization.]{data-as="p"}

### [](#advanced-customization){.anchor-link aria-label="Navigate to header: Advanced Customization"}[Advanced Customization]{#_R_4b9crmhld74t9_ .cursor-pointer} {#advanced-customization .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_4b9crmhld74t9_"}

[![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNocmluay0wIGJnLSgtLWNvbG9yLXRleHQpIGdyb3VwLWRhdGEtW2Rpc2FibGVkPXRydWVdL2JhZGdlOmJnLSgtLWNvbG9yLXRleHQtZGlzYWJsZWQpIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvcmVndWxhci9naWZ0LnN2ZyZxdW90Oyk7LXdlYmtpdC1tYXNrLXJlcGVhdDpuby1yZXBlYXQ7LXdlYmtpdC1tYXNrLXBvc2l0aW9uOmNlbnRlcjttYXNrLWltYWdlOnVybCgmcXVvdDtodHRwczovL2QzZ2syYzV4aW0xamUyLmNsb3VkZnJvbnQubmV0L2ZvbnRhd2Vzb21lL3Y3LjIuMC9yZWd1bGFyL2dpZnQuc3ZnJnF1b3Q7KTttYXNrLXJlcGVhdDpuby1yZXBlYXQ7bWFzay1wb3NpdGlvbjpjZW50ZXIiPjwvc3ZnPg==){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .shrink-0 .bg-(--color-text)
.group-data-[disabled=true]/badge:bg-(--color-text-disabled)}New in
version `2.5.0`]{.group/badge .print:print-color-exact
.print:[&_img]:m-0! .inline-flex .items-center .w-fit .font-medium
.relative .data-[disabled=\"true\"]:cursor-not-allowed
.data-[shape='pill']:rounded-full .data-[stroke='true']:outline-1
.data-[stroke='true']:outline-offset-[-1px]
.data-[stroke='true']:outline-[rgba(11,12,14,0.08)]
.dark:data-[stroke='true']:outline-[rgba(255,255,255,0.14)]
.bg-(--color-bg) .text-(--color-text)
.data-[disabled='true']:bg-(--color-bg-disabled)
.data-[disabled='true']:text-(--color-text-disabled) .gap-1 .py-1
.pl-2.5 .pr-2.5 .[&_svg]:size-3.5 .[&_img]:size-3.5 .text-sm
.tracking-[-0.1px] .data-[shape=\"rounded\"]:rounded-[8px]
.[--color-bg:#F5F5F4] .dark:[--color-bg:#44403C] .[--color-text:#57534E]
.dark:[--color-text:#A8A29E] .[--color-bg-disabled:#FAFAF9]
.dark:[--color-bg-disabled:#1C1917] .[--color-text-disabled:#D6D3D1]
.dark:[--color-text-disabled:#44403C] .version-badge badge="true"
data-color="gray" data-size="lg" data-shape="rounded" stroke="true"
data-disabled="false"} [By default, FastMCP creates MCP components using
a variety of metadata from the OpenAPI spec, such as incorporating the
OpenAPI description into the MCP component description.]{data-as="p"}
[At times you may want to modify those MCP components in a variety of
ways, such as adding LLM-specific instructions or tags. For fine-grained
customization, you can provide a `mcp_component_fn` when creating the
MCP server. After each MCP component has been created, this function is
called on it and has the opportunity to modify it
in-place.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-green-200 .bg-green-50 .dark:border-green-900 .dark:bg-green-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Tip" callout-type="tip"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNC41IHRleHQtZ3JlZW4tODAwIGRhcms6dGV4dC1ncmVlbi0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0VGlwIiAvPjwvc3ZnPg==){.size-4.5
.text-green-800 .dark:text-green-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-green-800 .dark:text-green-300 component-part="callout-content"}
[Your `mcp_component_fn` is expected to modify the component in-place,
not to return a new component. The result of the function is
ignored.]{data-as="p"}
:::
:::::

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="28" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ucl9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vcl9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1kl9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="28"}
from fastmcp import FastMCP
from fastmcp.server.providers.openapi import (
    OpenAPITool,
    OpenAPIResource,
    OpenAPIResourceTemplate,
)
from fastmcp.utilities.openapi import HTTPRoute

def customize_components(
    route: HTTPRoute, 
    component: OpenAPITool | OpenAPIResource | OpenAPIResourceTemplate,
) -> None:
    # Add custom tags to all components
    component.tags.add("openapi")
    
    # Customize based on component type
    if isinstance(component, OpenAPITool):
        component.description = f"🔧 {component.description} (via API)"
    
    if isinstance(component, OpenAPIResource):
        component.description = f"📊 {component.description}"
        component.tags.add("data")

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    mcp_component_fn=customize_components,
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

## [](#request-parameter-handling){.anchor-link aria-label="Navigate to header: Request Parameter Handling"}[Request Parameter Handling]{#_R_4n9crmhld74t9_ .cursor-pointer} {#request-parameter-handling .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_4n9crmhld74t9_"}

[Tool arguments map to the parameters and request body that the
operation declares. By default, FastMCP logs a warning and drops any
other arguments. With [strict input
validation](/docs/servers/tools#validation-modes){.link} enabled, the
call fails instead, with an error naming the unknown arguments and the
accepted ones, and no request is sent.]{data-as="p"} [The exception is a
JSON request body whose schema allows `additionalProperties`, such as a
Pydantic model with `extra="allow"`. Its tool schema allows additional
properties too, and any argument that is not a declared parameter or
body property is sent as an extra field of the body, in both
modes.]{data-as="p"} [A header parameter that the operation declares
takes the value the tool call supplies. Otherwise, headers you configure
on the HTTP client are sent with each request, except `Host`, which
FastMCP takes from the request URL. When the MCP server runs over HTTP,
FastMCP also forwards headers from the incoming MCP request. Only
`Authorization`, `Cookie`, connection headers such as `Host`, and MCP
transport headers (`Mcp-Session-Id`, `Mcp-Protocol-Version`, ...) are
left out, so any other header the client sends, including a custom
credential like `X-Api-Key`, reaches the API. Forwarded headers only
fill in headers that the outgoing request does not already
set.]{data-as="p"} [Set `forward_client_headers` on
`FastMCP.from_openapi`, `FastMCP.from_fastapi` or `OpenAPIProvider` to
narrow this: `False` forwards no client headers, and a list of names
forwards only those.]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="5" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ud19crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vd19crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1l19crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="5"}
mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=client,
    forward_client_headers=["X-Request-Id", "traceparent"],
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

[All of this applies to tools, resources, and resource
templates.]{data-as="p"} [FastMCP handles each parameter location as
follows.]{data-as="p"}

### [](#query-parameters){.anchor-link aria-label="Navigate to header: Query Parameters"}[Query Parameters]{#_R_579crmhld74t9_ .cursor-pointer} {#query-parameters .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_579crmhld74t9_"}

[By default, FastMCP skips parameters whose value is `None`. Empty
strings are still sent as empty query values, which is useful for APIs
that distinguish between an omitted parameter and an explicitly blank
one.]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="9" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1udb9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vdb9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1lb9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="9"}
# When calling this tool...
await client.call_tool("search_products", {
    "category": "electronics",  # ✅ Included
    "min_price": 100,           # ✅ Included  
    "max_price": None,          # ❌ Excluded
    "brand": "",                # ✅ Included as an empty value
})

# The HTTP request will be: GET /products?category=electronics&min_price=100&brand=
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

### [](#path-parameters){.anchor-link aria-label="Navigate to header: Path Parameters"}[Path Parameters]{#_R_5d9crmhld74t9_ .cursor-pointer} {#path-parameters .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_5d9crmhld74t9_"}

[Path parameters are typically required by REST APIs.
FastMCP:]{data-as="p"}

- Filters out `None` values
- Validates that all required path parameters are provided
- Raises clear errors for missing required parameters

[Path values must not contain `.` or `..` segments, including
percent-encoded forms. Ordinary dotted names such as `report.json` are
accepted.]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="5" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1udl9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vdl9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1ll9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="5"}
# ✅ This works
await client.call_tool("get_user", {"user_id": 123})

# ❌ This raises: "Missing required path parameters: {'user_id'}"
await client.call_tool("get_user", {"user_id": None})
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

### [](#array-parameters){.anchor-link aria-label="Navigate to header: Array Parameters"}[Array Parameters]{#_R_5n9crmhld74t9_ .cursor-pointer} {#array-parameters .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_5n9crmhld74t9_"}

[FastMCP handles array parameters according to OpenAPI
specifications:]{data-as="p"}

- **Query arrays**: Serialized based on `style` and `explode`. When
  omitted, `explode` defaults to `True` for `form` (the default query
  style) and `False` for other styles. With `explode=False`, `form` uses
  commas, `pipeDelimited` uses pipes, and `spaceDelimited` uses spaces.
- **Path arrays**: Serialized as comma-separated values (OpenAPI
  'simple' style)

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="8" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1udt9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vdt9crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1lt9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="8"}
# Query array with style=form, explode=true (defaults)
# ?tags=red&tags=blue&tags=green

# Query array with style=form, explode=false
# ?tags=red,blue,green

# Path array (always comma-separated)
# /items/red,blue,green
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

### [](#headers){.anchor-link aria-label="Navigate to header: Headers"}[Headers]{#_R_5v9crmhld74t9_ .min-w-0 .break-words .cursor-pointer} {#headers .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_5v9crmhld74t9_"}

[Header parameters are automatically converted to strings and included
in the HTTP request.]{data-as="p"}

### [](#cookies){.anchor-link aria-label="Navigate to header: Cookies"}[Cookies]{#_R_639crmhld74t9_ .min-w-0 .break-words .cursor-pointer} {#cookies .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_639crmhld74t9_"}

[Cookie parameters use the OpenAPI `form` style, where `explode`
defaults to `true`. Exploded arrays repeat the parameter name and
exploded objects send one pair per property. With `explode=false`,
arrays join with commas and objects use alternating key/value pairs. In
that non-exploded form, commas, semicolons, and equals signs inside an
item are percent-encoded so item boundaries stay unambiguous. Nested
arrays and objects are rejected because form-style cookies carry only
scalar values.]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="9" language="text"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ue79crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1ve79crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1m79crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="text" numberoflines="9"}
# Array cookie, explode omitted or true
Cookie: tags=red; tags=blue

# Array cookie, explode=false
Cookie: tags=red,blue

# Object cookie, explode=false
Cookie: prefs=theme,dark
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

### [](#multipart-request-bodies){.anchor-link aria-label="Navigate to header: Multipart Request Bodies"}[Multipart Request Bodies]{#_R_699crmhld74t9_ .cursor-pointer} {#multipart-request-bodies .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_699crmhld74t9_"}

[For `multipart/form-data`, non-empty string arrays use one form field
per element. Calling a tool with `{"tags": ["a", "b"]}` sends two `tags`
fields, so a backend reading repeated fields receives
`["a", "b"]`.]{data-as="p"} [This applies when the property's `encoding`
is omitted or explicitly uses the defaults: `style: form`,
`explode: true`, `contentType: text/plain`, `allowReserved: false`, and
no custom headers. Existing scalar fields and binary file parts keep
their serialization.]{data-as="p"} [Other arrays are sent as a single
field holding the list's Python string representation. That covers empty
arrays (sent as `[]`), non-string arrays, and string arrays whose
property declares a custom encoding such as `explode: false`, a JSON
part, or a charset override.]{data-as="p"} [If a backend depended on
Python list strings for non-empty string arrays, adapt it to read
repeated fields.]{data-as="p"}

### [](#json-request-bodies){.anchor-link aria-label="Navigate to header: JSON Request Bodies"}[JSON Request Bodies]{#_R_6j9crmhld74t9_ .cursor-pointer} {#json-request-bodies .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_6j9crmhld74t9_"}

[Dictionary bodies without named properties use one tool argument
containing the entire dictionary. For a dictionary schema titled
`Labels`, calling the tool with `{"labels": {"team": "infra"}}` sends
`{"team": "infra"}` to the API. Schemas without a title use the argument
name `body`.]{data-as="p"} [When a whole-body JSON schema accepts
`null`, passing `{"body": null}` sends the JSON document `null` with the
declared JSON Content-Type. Omitting an optional whole-body argument
sends no request body.]{data-as="p"} [If a whole-body argument shares a
name with a path, query, header, or cookie parameter, the HTTP parameter
receives a location suffix. For example, an array body titled `Values`
and a query parameter named `values` become `values` and
`values__query`; calling with
`{"values": [1, 2], "values__query": "active"}` sends `[1, 2]` as the
body and `?values=active` in the URL.]{data-as="p"} [For request bodies
declared as `application/json` or a `+json` media type, pass strings,
numbers, and booleans as their actual values. FastMCP JSON-encodes them
and preserves the declared Content-Type, including media-type
parameters. Do not JSON-encode a string yourself: passing `"true"` sends
the JSON string `"true"`, while passing `True` sends the JSON boolean
`true`.]{data-as="p"} [Earlier versions sent string bodies as raw text
even when the schema declared JSON. If you worked around that behavior
by pre-encoding a string, remove the extra encoding. Bodies declared as
`text/plain` continue to be sent as raw text.]{data-as="p"}

### [](#composed-request-bodies){.anchor-link aria-label="Navigate to header: Composed Request Bodies"}[Composed Request Bodies]{#_R_6v9crmhld74t9_ .cursor-pointer} {#composed-request-bodies .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_6v9crmhld74t9_"}

[A request body becomes a flat set of tool arguments, which is the shape
LLM tool-calling APIs fill in most reliably. Schemas composed with
`allOf` are resolved first, following `$ref` members, so fields
inherited from a parent schema appear alongside the ones a schema
declares itself.]{data-as="p"} [Schemas that use a `discriminator` are
flattened the same way. FastMCP merges in the fields of every subtype
named in the discriminator's `mapping`, marks them optional, and names
the accepted values on the discriminator's own description. Given a
`Pet` body discriminated by `petType` and mapped onto `Cat` and `Dog`,
the tool takes the discriminator plus whichever fields that variant
uses:]{data-as="p"}

::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="4" language="python"}
::::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uf59crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::

::: {#base-ui-_R_1vf59crmhld74t9_ .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2Fzay1hc3Npc3RhbnQtYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvYXNrLWFzc2lzdGFudC1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLVNwYXJrbGUiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/ask-assistant-button:text-gray-500
.dark:text-white/40
.dark:group-hover/ask-assistant-button:text-white/60}
:::
:::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1n59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .snazzy-light .dark-plus style="background-color:#FAFBFC;--shiki-dark-bg:#0B0C0E;color:#565869;--shiki-dark:#D4D4D4" language="python" numberoflines="4"}
await client.call_tool("create_pet", {
    "petType": "cat",
    "meowVolume": 11,
})
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#FAFBFC;--fade-color-dark:#0B0C0E"}
:::
:::::::::::

[The discriminator stays required; every variant field is optional,
because only one variant applies to any given call.]{data-as="p"} [This
trades local strictness for a schema models complete accurately. The
generated schema permits any combination of variant fields, so sending
`packSize` with `petType: "cat"` passes FastMCP's validation and is
rejected by the API itself, exactly as it would be for any other HTTP
client. Where two variants declare the same field differently, the
declarations are combined with `anyOf` so that neither variant's
constraints are advertised as applying to both.]{data-as="p"}
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

[](/docs/integrations/fastapi){.group .flex .items-center .min-w-0
.focus-visible:outline-2 .focus-visible:outline-offset-2
.focus-visible:outline-primary .dark:focus-visible:outline-primary-light
.border .border-gray-200/70 .dark:border-gray-800/70 .rounded-xl .py-3
.px-4 .hover:border-gray-300 .dark:hover:border-gray-700 .justify-start
.pagination-prev rel="prev" component-part="pagination-prev"}

::::: {.space-y-1 .min-w-0 .max-w-full}
::: {.truncate .font-medium .text-gray-900 .dark:text-gray-200 component-part="pagination-title"}
FastAPI 🤝 FastMCP
:::

::: {.flex .items-center .text-sm .text-gray-500 .dark:text-gray-400 .group-hover:text-gray-600 .dark:group-hover:text-gray-300 .gap-x-1}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTIuNSBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGRhcms6dGV4dC1ncmF5LTYwMCBncm91cC1ob3Zlcjp0ZXh0LWdyYXktNTAwIGRhcms6Z3JvdXAtaG92ZXI6dGV4dC1ncmF5LTUwMCIgZGF0YS1jb21wb25lbnQtcGFydD0icGFnaW5hdGlvbi1jaGV2cm9uIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2hldnJvbkxlZnQiIC8+PC9zdmc+){.size-2.5
.shrink-0 .text-gray-400 .dark:text-gray-600 .group-hover:text-gray-500
.dark:group-hover:text-gray-500}[Previous]{.font-medium
component-part="pagination-label"}
:::
:::::

[](/docs/integrations/chatgpt){.group .flex .items-center .min-w-0
.focus-visible:outline-2 .focus-visible:outline-offset-2
.focus-visible:outline-primary .dark:focus-visible:outline-primary-light
.border .border-gray-200/70 .dark:border-gray-800/70 .rounded-xl .py-3
.px-4 .hover:border-gray-300 .dark:hover:border-gray-700 .justify-end
.pagination-next rel="next" component-part="pagination-next"}

::::: {.space-y-1 .min-w-0 .max-w-full}
::: {.truncate .font-medium .text-gray-900 .dark:text-gray-200 .text-right component-part="pagination-title"}
ChatGPT 🤝 FastMCP
:::

::: {.flex .items-center .text-sm .text-gray-500 .dark:text-gray-400 .group-hover:text-gray-600 .dark:group-hover:text-gray-300 .gap-x-1 .flex-row-reverse}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTIuNSBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGRhcms6dGV4dC1ncmF5LTYwMCBncm91cC1ob3Zlcjp0ZXh0LWdyYXktNTAwIGRhcms6Z3JvdXAtaG92ZXI6dGV4dC1ncmF5LTUwMCIgZGF0YS1jb21wb25lbnQtcGFydD0icGFnaW5hdGlvbi1jaGV2cm9uIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2hldnJvblJpZ2h0IiAvPjwvc3ZnPg==){.size-2.5
.shrink-0 .text-gray-400 .dark:text-gray-600 .group-hover:text-gray-500
.dark:group-hover:text-gray-500}[Next]{.font-medium
component-part="pagination-label"}
:::
:::::

::::::: {.left-0 .right-0 .sticky .bottom-0 .w-full .overflow-hidden .z-20 .pointer-events-none .print:hidden assistant-bar=""}
:::::: {.chat-assistant-floating-input .w-full .group/assistant-bar .relative .before:content-[\"\"] .before:absolute .before:left-0 .before:right-0 .before:top-[calc(50%-0.5rem)] .sm:before:top-[calc(50%-0.75rem)] .before:h-[200px] .before:bg-background-light .dark:before:bg-background-dark .translate-y-0 .opacity-100}
::::: {.relative .pb-4 .sm:pb-6}
:::: {.flex .flex-col .w-full .rounded-2xl .pointer-events-auto .bg-background-light .dark:bg-background-dark .border .border-gray-200 .dark:border-white/10 .focus-within:border-primary .dark:focus-within:border-primary-light .transition-colors}
::: {.relative .flex .items-end}
[⌘I]{.absolute .bottom-3 .text-xs .font-medium .text-gray-400
.dark:text-gray-500 .right-11 .select-none .pointer-events-none
.peer-focus/input:hidden .hidden .sm:inline}

![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTIuNSBzaHJpbmstMCB0ZXh0LXdoaXRlIGRhcms6dGV4dC13aGl0ZSI+PHVzZSBocmVmPSIjbWktbWludC0xLVNlbmQiIC8+PC9zdmc+){.size-2.5
.shrink-0 .text-white .dark:text-white}
:::
::::
:::::
::::::
:::::::

::: {.flex .gap-6 .flex-wrap}
[[discord]{.sr-only}![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHctNSBoLTUgYmctZ3JheS00MDAgZGFyazpiZy1ncmF5LTUwMCBob3ZlcjpiZy1ncmF5LTUwMCBkYXJrOmhvdmVyOmJnLWdyYXktNDAwIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL2Rpc2NvcmQuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvZm9udGF3ZXNvbWUvdjcuMi4wL2JyYW5kcy9kaXNjb3JkLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .w-5 .h-5 .bg-gray-400
.dark:bg-gray-500 .hover:bg-gray-500
.dark:hover:bg-gray-400}](https://discord.gg/uu8dJCgttd){.h-fit
target="_blank"
rel="noopener noreferrer"}[[github]{.sr-only}![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHctNSBoLTUgYmctZ3JheS00MDAgZGFyazpiZy1ncmF5LTUwMCBob3ZlcjpiZy1ncmF5LTUwMCBkYXJrOmhvdmVyOmJnLWdyYXktNDAwIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL2dpdGh1Yi5zdmcmcXVvdDspOy13ZWJraXQtbWFzay1yZXBlYXQ6bm8tcmVwZWF0Oy13ZWJraXQtbWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL2dpdGh1Yi5zdmcmcXVvdDspO21hc2stcmVwZWF0Om5vLXJlcGVhdDttYXNrLXBvc2l0aW9uOmNlbnRlciI+PC9zdmc+){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .w-5 .h-5 .bg-gray-400
.dark:bg-gray-500 .hover:bg-gray-500
.dark:hover:bg-gray-400}](https://github.com/PrefectHQ/fastmcp){.h-fit
target="_blank"
rel="noopener noreferrer"}[[website]{.sr-only}![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHctNSBoLTUgYmctZ3JheS00MDAgZGFyazpiZy1ncmF5LTUwMCBob3ZlcjpiZy1ncmF5LTUwMCBkYXJrOmhvdmVyOmJnLWdyYXktNDAwIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvc29saWQvZWFydGgtYW1lcmljYXMuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvZm9udGF3ZXNvbWUvdjcuMi4wL3NvbGlkL2VhcnRoLWFtZXJpY2FzLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .w-5 .h-5 .bg-gray-400
.dark:bg-gray-500 .hover:bg-gray-500
.dark:hover:bg-gray-400}](https://www.prefect.io){.h-fit target="_blank"
rel="noopener noreferrer"}[[x]{.sr-only}![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHctNSBoLTUgYmctZ3JheS00MDAgZGFyazpiZy1ncmF5LTUwMCBob3ZlcjpiZy1ncmF5LTUwMCBkYXJrOmhvdmVyOmJnLWdyYXktNDAwIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL3gtdHdpdHRlci5zdmcmcXVvdDspOy13ZWJraXQtbWFzay1yZXBlYXQ6bm8tcmVwZWF0Oy13ZWJraXQtbWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL3gtdHdpdHRlci5zdmcmcXVvdDspO21hc2stcmVwZWF0Om5vLXJlcGVhdDttYXNrLXBvc2l0aW9uOmNlbnRlciI+PC9zdmc+){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .w-5 .h-5 .bg-gray-400
.dark:bg-gray-500 .hover:bg-gray-500
.dark:hover:bg-gray-400}](https://x.com/fastmcp){.h-fit target="_blank"
rel="noopener noreferrer"}[[bluesky]{.sr-only}![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHctNSBoLTUgYmctZ3JheS00MDAgZGFyazpiZy1ncmF5LTUwMCBob3ZlcjpiZy1ncmF5LTUwMCBkYXJrOmhvdmVyOmJnLWdyYXktNDAwIiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC9mb250YXdlc29tZS92Ny4yLjAvYnJhbmRzL2JsdWVza3kuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvZm9udGF3ZXNvbWUvdjcuMi4wL2JyYW5kcy9ibHVlc2t5LnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .w-5 .h-5 .bg-gray-400
.dark:bg-gray-500 .hover:bg-gray-500
.dark:hover:bg-gray-400}](https://bsky.app/profile/gofastmcp.com){.h-fit
target="_blank" rel="noopener noreferrer"}
:::

:::: {.flex .items-center .justify-between}
::: sm:flex
[Powered
by![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTI3NCIgaGVpZ2h0PSIzNjciIHZpZXdib3g9IjAgMCAxMjc0IDM2NyIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiBjbGFzcz0iaC0zLjUgdy1hdXRvIHRyYW5zbGF0ZS15LTAuNzUiPjxwYXRoIGQ9Ik0xMTU0LjM4IDM2Ni4wMzhIMTA5Ny44NkwxMTM3LjY5IDI3Ni4xNEwxMDU4LjA0IDk3LjEwNDZIMTExNC45M0wxMTYxLjM1IDIwOS4zMzdDMTE2Mi45NyAyMTMuMjYgMTE2OC41MyAyMTMuMjUzIDExNzAuMTQgMjA5LjMyNUwxMjE2LjIxIDk3LjEwNDZIMTI3My40OUwxMTU0LjM4IDM2Ni4wMzhaIiBmaWxsPSJjdXJyZW50Q29sb3IiIC8+PHBhdGggZD0iTTk4Mi43MTQgMjg2Ljc2MVYxNDIuNjIySDk0NC40MDNWOTcuMTA0MUg5ODIuNzE0VjcyLjQ0ODhDOTgyLjcxNCA0OS45NDI5IDk4OS41NDIgMzIuMjQxNiAxMDAzLjIgMTkuMzQ1QzEwMTYuODUgNi40NDgzMiAxMDM0LjE3IDAgMTA1NS4xNiAwQzEwNjguMDYgMCAxMDc5LjA2IDEuMzkwODEgMTA4OC4xNiA0LjE3MjQ0VjUwLjA2OTNDMTA4Mi4wOSA0Ny43OTM0IDEwNzUuMDEgNDYuNjU1NSAxMDY2LjkyIDQ2LjY1NTVDMTA1NS41NCA0Ni42NTU1IDEwNDcuMzIgNDkuMTg0MyAxMDQyLjI3IDU0LjI0MThDMTAzNy4yMSA1OS4wNDY0IDEwMzQuNjggNjcuMjY0OCAxMDM0LjY4IDc4Ljg5NzFWOTcuMTA0MUgxMDg4LjE2VjE0Mi42MjJIMTAzNC42OFYyODYuNzYxSDk4Mi43MTRaIiBmaWxsPSJjdXJyZW50Q29sb3IiIC8+PHBhdGggZD0iTTg5Ny45MTYgNjYuMDAwNUM4ODkuMDY2IDY2LjAwMDUgODgxLjM1MyA2Mi44Mzk1IDg3NC43NzggNTYuNTE3NkM4NjguMjAzIDQ5Ljk0MjkgODY0LjkxNiA0Mi4xMDM3IDg2NC45MTYgMzMuMDAwMkM4NjQuOTE2IDIzLjg5NjcgODY4LjIwMyAxNi4xODQgODc0Ljc3OCA5Ljg2MjE1Qzg4MS4zNTMgMy4yODczOCA4ODkuMDY2IDAgODk3LjkxNiAwQzkwNy4yNzMgMCA5MTUuMTEyIDMuMjg3MzggOTIxLjQzNCA5Ljg2MjE1QzkyOC4wMDggMTYuMTg0IDkzMS4yOTYgMjMuODk2NyA5MzEuMjk2IDMzLjAwMDJDOTMxLjI5NiA0Mi4xMDM3IDkyOC4wMDggNDkuOTQyOSA5MjEuNDM0IDU2LjUxNzZDOTE1LjExMiA2Mi44Mzk1IDkwNy4yNzMgNjYuMDAwNSA4OTcuOTE2IDY2LjAwMDVaTTg3Mi4xMjMgMjg2Ljc2MVY5Ny4xMDQxSDkyNC4wODlWMjg2Ljc2MUg4NzIuMTIzWiIgZmlsbD0iY3VycmVudENvbG9yIiAvPjxwYXRoIGQ9Ik03ODEuNjM4IDI4Ni43NjFWMi4yNzYwOUg4MzMuNjA0VjI4Ni43NjFINzgxLjYzOFoiIGZpbGw9ImN1cnJlbnRDb2xvciIgLz48cGF0aCBkPSJNNzIyLjkzNCAyODkuMDM3QzcwMS42OTMgMjg5LjAzNyA2ODQuMjQ0IDI4My4yMjEgNjcwLjU4OSAyNzEuNTg4QzY1Ny4xODcgMjU5LjcwMyA2NTAuNDg1IDI0Mi42MzQgNjUwLjQ4NSAyMjAuMzgxVjE0Mi42MjJINjEyLjE3NVY5Ny4xMDQ0SDY1MC40ODVWNDQuMzc5OUg3MDIuNDUxVjk3LjEwNDRINzU1LjkzNFYxNDIuNjIySDcwMi40NTFWMjEwLjE0QzcwMi40NTEgMjIxLjc3MiA3MDQuOTggMjMwLjExNyA3MTAuMDM4IDIzNS4xNzRDNzE1LjA5NSAyMzkuOTc5IDcyMy4zMTMgMjQyLjM4MSA3MzQuNjkzIDI0Mi4zODFDNzQyLjc4NSAyNDIuMzgxIDc0OS44NjUgMjQxLjI0MyA3NTUuOTM0IDIzOC45NjdWMjg0Ljg2NEM3NDYuODMxIDI4Ny42NDYgNzM1LjgzMSAyODkuMDM3IDcyMi45MzQgMjg5LjAzN1oiIGZpbGw9ImN1cnJlbnRDb2xvciIgLz48cGF0aCBkPSJNNDE3LjY3NCAyODYuNzYxVjk3LjEwNDFINDY5LjY0VjExMC45NjdDNDY5LjY0IDExMy4zMTEgNDcyLjgzIDExNC4zNDcgNDc0LjM4MiAxMTIuNTkxQzQ4NS45NjcgOTkuNDg0OCA1MDIuNDY3IDkyLjkzMTcgNTIzLjg4MSA5Mi45MzE3QzU0Ni42NCA5Mi45MzE3IDU2NC40NjggMTAwLjUxOCA1NzcuMzY1IDExNS42OUM1OTAuNTE0IDEzMC42MSA1OTcuMDg5IDE1MC41ODcgNTk3LjA4OSAxNzUuNjIyVjI4Ni43NjFINTQ1LjEyM1YxODQuMzQ2QzU0NS4xMjMgMTcwLjQzOCA1NDIuMjE1IDE1OS42OTEgNTM2LjM5OSAxNTIuMTA1QzUzMC41ODMgMTQ0LjI2NSA1MjIuMzY0IDE0MC4zNDYgNTExLjc0MyAxNDAuMzQ2QzQ5OS4xIDE0MC4zNDYgNDg4Ljg1OCAxNDQuODk4IDQ4MS4wMTkgMTU0LjAwMUM0NzMuNDMzIDE2My4xMDUgNDY5LjY0IDE3Ni41MDcgNDY5LjY0IDE5NC4yMDhWMjg2Ljc2MUg0MTcuNjc0WiIgZmlsbD0iY3VycmVudENvbG9yIiAvPjxwYXRoIGQ9Ik0zNTIuOTgxIDY2LjAwMDVDMzQ0LjEzIDY2LjAwMDUgMzM2LjQxNyA2Mi44Mzk1IDMyOS44NDMgNTYuNTE3NkMzMjMuMjY4IDQ5Ljk0MjkgMzE5Ljk4IDQyLjEwMzcgMzE5Ljk4IDMzLjAwMDJDMzE5Ljk4IDIzLjg5NjcgMzIzLjI2OCAxNi4xODQgMzI5Ljg0MyA5Ljg2MjE1QzMzNi40MTcgMy4yODczOCAzNDQuMTMgMCAzNTIuOTgxIDBDMzYyLjMzNyAwIDM3MC4xNzYgMy4yODczOCAzNzYuNDk4IDkuODYyMTVDMzgzLjA3MyAxNi4xODQgMzg2LjM2IDIzLjg5NjcgMzg2LjM2IDMzLjAwMDJDMzg2LjM2IDQyLjEwMzcgMzgzLjA3MyA0OS45NDI5IDM3Ni40OTggNTYuNTE3NkMzNzAuMTc2IDYyLjgzOTUgMzYyLjMzNyA2Ni4wMDA1IDM1Mi45ODEgNjYuMDAwNVpNMzI3LjE4NyAyODYuNzYxVjk3LjEwNDFIMzc5LjE1M1YyODYuNzYxSDMyNy4xODdaIiBmaWxsPSJjdXJyZW50Q29sb3IiIC8+PHBhdGggZD0iTTIzOC45NjcgMjg2Ljc2MVYxODUuNDg0QzIzOC45NjcgMTU1LjM5MiAyMjkuMTA1IDE0MC4zNDYgMjA5LjM4MSAxNDAuMzQ2QzE5OC4wMDEgMTQwLjM0NiAxODguODk4IDE0NC42NDUgMTgyLjA3IDE1My4yNDJDMTc1LjQ5NSAxNjEuODQgMTcxLjk1NSAxNzQuNjEgMTcxLjQ0OSAxOTEuNTUzVjI4Ni43NjFIMTE5LjQ4NFYxODUuNDg0QzExOS40ODQgMTU1LjM5MiAxMDkuNjIxIDE0MC4zNDYgODkuODk3MiAxNDAuMzQ2Qzc4LjI2NDkgMTQwLjM0NiA2OS4wMzUgMTQ0Ljg5OCA2Mi4yMDczIDE1NC4wMDFDNTUuMzc5NyAxNjMuMTA1IDUxLjk2NTkgMTc2LjUwNyA1MS45NjU5IDE5NC4yMDhWMjg2Ljc2MUgwVjk3LjEwNDFINTEuOTY1OVYxMTEuMTAzQzUxLjk2NTkgMTEzLjQzNSA1NS4xMDE0IDExNC40NjIgNTYuNjMzIDExMi43MDRDNjguMTEzNiA5OS41MjIzIDgzLjM3NDEgOTIuOTMxNyAxMDIuNDE1IDkyLjkzMTdDMTI3LjQzNiA5Mi45MzE3IDE0Ni4yODMgMTAzLjI2MiAxNTguOTUzIDEyMy45MjNDMTU5Ljk1MyAxMjUuNTUzIDE2Mi40MTIgMTI1LjUyNyAxNjMuNDA2IDEyMy44OTRDMTY4Ljg4NCAxMTQuODkxIDE3Ni40OTYgMTA3LjczMSAxODYuMjQzIDEwMi40MTVDMTk3LjM2OSA5Ni4wOTI2IDIwOC42MjIgOTIuOTMxNyAyMjAuMDAyIDkyLjkzMTdDMjQyLjUwNyA5Mi45MzE3IDI1OS45NTYgMTAwLjM5MiAyNzIuMzQ3IDExNS4zMTFDMjg0LjczOCAxMzAuMjMxIDI5MC45MzMgMTUwLjcxNCAyOTAuOTMzIDE3Ni43NlYyODYuNzYxSDIzOC45NjdaIiBmaWxsPSJjdXJyZW50Q29sb3IiIC8+PC9zdmc+){.h-3.5
.w-auto .translate-y-0.75}[This documentation is built and hosted on
Mintlify, a developer documentation
platform]{.sr-only}](https://www.mintlify.com?utm_campaign=poweredBy&utm_medium=referral&utm_source=fastmcp){.group
.flex .items-baseline .gap-1 .text-sm .text-gray-400 .dark:text-gray-500
.hover:text-gray-600 .dark:hover:text-gray-300 .text-nowrap
target="_blank" rel="noreferrer"}
:::
::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::::::: {#content-side-layout .hidden .xl:flex .self-start .sticky .xl:flex-col .max-w-[28rem] .z-21 .h-[calc(100vh-6.5rem)] .top-0 layout-item="side-panel"}
:::::: {#table-of-contents-layout .z-10 .hidden .xl:flex .box-border .max-h-full .pl-10 .w-[19rem] layout-item="toc"}
::::: {#table-of-contents .min-w-0 .text-gray-600 .text-sm .leading-6 .w-[16.5rem] .-mt-10 .group/toc role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area" layout-item="toc-content" shell="panel" marker="rail" look="default"}
:::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .pt-10 .pb-4 .base-ui-disable-scrollbar data-id="base-ui-_R_ermhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::: {.min-w-0! .w-full .space-y-2 role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
## ![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1UYWJsZU9mQ29udGVudHMiIC8+PC9zdmc+){.size-3 .shrink-0}On this page {#_R_6rmhld74t9_ layout-item="toc-title"}

[Back to top]{#_R_6rmhld74t9H1_ hidden=""}

- [Create a Server](#create-a-server){layout-item="toc-item-link"}
  - [Authentication](#authentication){layout-item="toc-item-link"}
  - [Timeouts](#timeouts){layout-item="toc-item-link"}
- [Upstream HTTP
  errors](#upstream-http-errors){layout-item="toc-item-link"}
- [Route Mapping](#route-mapping){layout-item="toc-item-link"}
  - [Custom Route Maps](#custom-route-maps){layout-item="toc-item-link"}
  - [Excluding Routes](#excluding-routes){layout-item="toc-item-link"}
  - [Advanced Route
    Mapping](#advanced-route-mapping){layout-item="toc-item-link"}
- [Customization](#customization){layout-item="toc-item-link"}
  - [Component Names](#component-names){layout-item="toc-item-link"}
  - [Tags](#tags){layout-item="toc-item-link"}
  - [RouteMap Tags](#routemap-tags){layout-item="toc-item-link"}
  - [Global Tags](#global-tags){layout-item="toc-item-link"}
  - [OpenAPI Tags in Client
    Meta](#openapi-tags-in-client-meta){layout-item="toc-item-link"}
  - [Advanced
    Customization](#advanced-customization){layout-item="toc-item-link"}
- [Request Parameter
  Handling](#request-parameter-handling){layout-item="toc-item-link"}
  - [Query Parameters](#query-parameters){layout-item="toc-item-link"}
  - [Path Parameters](#path-parameters){layout-item="toc-item-link"}
  - [Array Parameters](#array-parameters){layout-item="toc-item-link"}
  - [Headers](#headers){layout-item="toc-item-link"}
  - [Cookies](#cookies){layout-item="toc-item-link"}
  - [Multipart Request
    Bodies](#multipart-request-bodies){layout-item="toc-item-link"}
  - [JSON Request
    Bodies](#json-request-bodies){layout-item="toc-item-link"}
  - [Composed Request
    Bodies](#composed-request-bodies){layout-item="toc-item-link"}
:::
::::
:::::
::::::
:::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
