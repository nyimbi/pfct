::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content-container .px-5 .lg:pr-10 .lg:pl-[5.5rem] .lg:pt-10 .mx-auto .max-w-6xl .flex .flex-row-reverse .gap-x-12 .w-full .pt-36 .[[data-banner-state=visible]_&]:pt-[calc(10rem+var(--banner-height,2.5rem))] .[[data-banner-state=visible]_&]:lg:pt-10 role="main"}
::::::: {#content-side-layout .hidden .xl:flex .self-start .sticky .xl:flex-col .max-w-[28rem] .z-21 .h-[calc(100vh-9.5rem)] .top-[9.5rem] .[[data-banner-state=visible]_&]:h-[calc(100vh-15rem)] .[[data-banner-state=visible]_&]:top-[12rem] layout-item="side-panel"}
:::::: {#table-of-contents-layout .z-10 .hidden .xl:flex .box-border .max-h-full .pl-10 .w-[19rem] layout-item="toc"}
::::: {#table-of-contents .min-w-0 .text-gray-600 .text-sm .leading-6 .w-[16.5rem] .-mt-10 .group/toc role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area" layout-item="toc-content" shell="panel" marker="rail" look="default"}
:::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .pt-10 .pb-4 .base-ui-disable-scrollbar data-id="base-ui-_R_armhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::: {.min-w-0! .w-full .space-y-2 role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
## ![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1UYWJsZU9mQ29udGVudHMiIC8+PC9zdmc+){.size-3 .shrink-0}On this page {#_R_2rmhld74t9_ layout-item="toc-title"}

[Back to top]{#_R_2rmhld74t9H1_ hidden=""}

- [Pause using
  interrupt](#pause-using-interrupt){layout-item="toc-item-link"}
- [Resuming
  interrupts](#resuming-interrupts){layout-item="toc-item-link"}
- [Define an interrupt response
  schema](#define-an-interrupt-response-schema){layout-item="toc-item-link"}
- [Common patterns](#common-patterns){layout-item="toc-item-link"}
  - [Stream with human-in-the-loop (HITL)
    interrupts](#stream-with-human-in-the-loop-hitl-interrupts){layout-item="toc-item-link"}
  - [Handling multiple
    interrupts](#handling-multiple-interrupts){layout-item="toc-item-link"}
  - [Approve or reject](#approve-or-reject){layout-item="toc-item-link"}
  - [Review and edit
    state](#review-and-edit-state){layout-item="toc-item-link"}
  - [Interrupts in
    tools](#interrupts-in-tools){layout-item="toc-item-link"}
  - [Validating human
    input](#validating-human-input){layout-item="toc-item-link"}
- [Rules of
  interrupts](#rules-of-interrupts){layout-item="toc-item-link"}
  - [Do not wrap interrupt calls in
    try/except](#do-not-wrap-interrupt-calls-in-try%2Fexcept){layout-item="toc-item-link"}
  - [Do not reorder interrupt calls within a
    node](#do-not-reorder-interrupt-calls-within-a-node){layout-item="toc-item-link"}
  - [Do not return complex values in interrupt
    calls](#do-not-return-complex-values-in-interrupt-calls){layout-item="toc-item-link"}
  - [Side effects called before interrupt must be
    idempotent](#side-effects-called-before-interrupt-must-be-idempotent){layout-item="toc-item-link"}
  - [When approval lives outside the
    graph](#when-approval-lives-outside-the-graph){layout-item="toc-item-link"}
- [Using with subgraphs called as
  functions](#using-with-subgraphs-called-as-functions){layout-item="toc-item-link"}
- [Debugging with
  interrupts](#debugging-with-interrupts){layout-item="toc-item-link"}
  - [Using LangSmith
    Studio](#using-langsmith-studio){layout-item="toc-item-link"}
:::
::::
:::::
::::::
:::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content-area .grow .w-full .mx-auto .[contain:inline-size] .xl:w-[calc(100%-28rem)] .max-w-(--content-width,none) layout-item="content"}
::::::::: {#header .header .relative .leading-none .@container/page-header layout-item="page-header"}
:::::: {.mt-0.5 .space-y-2.5}
1.  Capabilities

::::: {.flex .flex-col .sm:flex-row .items-start .sm:items-center .relative .gap-2 .min-w-0}
# Interrupts {#page-title .text-3xl .sm:text-4xl .text-gray-900 .tracking-tight .dark:text-gray-200 .[overflow-wrap:anywhere] .break-all .font-semibold}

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
::::::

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
:::::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content .mdx-content .@container/columns-container .relative .mt-8 .prose .prose-gray .dark:prose-invert .[contain:inline-size] .isolate .empty:hidden .mb-14 page-title="Interrupts" page-href="/oss/python/langgraph/interrupts"}
[Interrupts allow you to pause graph execution at specific points and
wait for external input before continuing. This enables
human-in-the-loop patterns where you need external input to proceed.
When an interrupt is triggered, LangGraph saves the graph state using
its [persistence](/oss/python/langgraph/persistence){.link} layer and
waits indefinitely until you resume execution.]{data-as="p"} [Interrupts
work by calling the `interrupt()` function at any point in your graph
nodes. The function accepts any JSON-serializable value which is
surfaced to the caller. When you're ready to continue, you resume
execution by re-invoking the graph using `Command`, which then becomes
the return value of the `interrupt()` call from inside the
node.]{data-as="p"} [Unlike static breakpoints (which pause before or
after specific nodes), interrupts are **dynamic**: they can be placed
anywhere in your code and can be conditional based on your application
logic.]{data-as="p"}

- **Checkpointing keeps your place:** the checkpointer writes the exact
  graph state so you can resume later, even when in an error state.
- **`thread_id` is your pointer:** set
  `config={"configurable": {"thread_id": ...}}` to tell the checkpointer
  which state to load.
- **Interrupt payloads surface via `chunk["interrupts"]`:** when
  streaming with `version="v2"`, the values you pass to `interrupt()`
  appear in the `interrupts` field of `values` stream parts so you know
  what the graph is waiting on.

[The `thread_id` you choose is effectively your persistent cursor.
Reusing it resumes the same checkpoint; using a new value starts a
brand-new thread with an empty state.]{data-as="p"}

## [](#pause-using-interrupt){.anchor-link aria-label="Navigate to header: Pause using interrupt"}[Pause using `interrupt`]{#_R_b9crmhld74t9_ .cursor-pointer} {#pause-using-interrupt .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_b9crmhld74t9_"}

[The
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} function pauses graph execution and
returns a value to the caller. When you call
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} within a node, LangGraph saves the
current graph state and waits for you to resume execution with
input.]{data-as="p"} [To use
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"}, you need:]{data-as="p"}

1.  A **checkpointer** to persist the graph state (use a durable
    checkpointer in production)
2.  A **thread ID** in your config so the runtime knows which state to
    resume from
3.  To call `interrupt()` where you want to pause (payload must be
    JSON-serializable)

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="8" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u8j9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1gj9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="8"}
from langgraph.types import interrupt

def approval_node(state: State):
    # Pause and ask for approval
    approved = interrupt("Do you approve this action?")

    # When you resume, Command(resume=...) returns that value here
    return {"approved": approved}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[When you call
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"}, here's what happens:]{data-as="p"}

1.  [**Graph execution gets suspended** at the exact point where
    [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
    target="_blank" rel="noreferrer"} is called]{data-as="p"}
2.  [**State is saved** using the checkpointer so execution can be
    resumed later, In production, this should be a persistent
    checkpointer (e.g. backed by a database)]{data-as="p"}
3.  [**Value is returned** to the caller on `result.interrupts` when
    using `version="v2"` (or under `__interrupt__` with the default v1
    invoke API). It can be any JSON-serializable value (string, object,
    array, etc.)]{data-as="p"}
4.  [**Graph waits indefinitely** until you resume execution with a
    response]{data-as="p"}
5.  [**Response is passed back** into the node when you resume, becoming
    the return value of the `interrupt()` call]{data-as="p"}

## [](#resuming-interrupts){.anchor-link aria-label="Navigate to header: Resuming interrupts"}[Resuming interrupts]{#_R_p9crmhld74t9_ .cursor-pointer} {#resuming-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_p9crmhld74t9_"}

[After an interrupt pauses execution, you resume the graph by invoking
it again with a `Command` that contains the resume value. The resume
value is passed back to the `interrupt` call, allowing the node to
continue execution with the external input.]{data-as="p"} [With
`version="v2"`, `graph.invoke(...)` returns a
[`GraphOutput`](https://reference.langchain.com/python/langgraph/types/GraphOutput){.link
target="_blank" rel="noreferrer"}. Its `interrupts` field holds the
payloads passed to `interrupt()`, and its `value` field holds the graph
state.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="15" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u8v9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1gv9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="15"}
from langgraph.types import Command

# Initial run - hits the interrupt and pauses
# thread_id is the persistent pointer (stores a stable ID in production)
config = {"configurable": {"thread_id": "thread-1"}}
result = graph.invoke({"input": "data"}, config=config, version="v2")

# result is a GraphOutput with .value and .interrupts
# .interrupts contains the payloads passed to interrupt()
print(result.interrupts)
# > (Interrupt(value='Do you approve this action?'),)

# Resume with the human's response
# The resume payload becomes the return value of interrupt() inside the node
resumed = graph.invoke(Command(resume=True), config=config, version="v2")
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

:::::::: {.card .block .font-normal .group .relative .my-2 .ring-2 .ring-transparent .rounded-2xl .bg-white .dark:bg-background-dark .border .border-gray-950/10 .dark:border-white/10 .overflow-hidden .w-full .cursor-pointer .hover:border-primary! .dark:hover:border-primary-light! aria-labelledby="_R_119crmhld74t9_" tabindex="0" role="link"}
::::::: {.px-6 .py-5 .relative .flex .items-center .gap-x-4 component-part="card-content-container"}
::: {.absolute .text-gray-400 .dark:text-gray-500 .group-hover:text-primary .dark:group-hover:text-primary-light .top-5 .right-5}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJtLTAuNSBzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1FeHRlcm5hbExpbmsiIC8+PC9zdmc+){.m-0.5
.size-3 .shrink-0}
:::

::: {.size-6 .fill-gray-800 .dark:fill-gray-100 .text-gray-800 .dark:text-gray-100 .[&>svg]:size-6 aria-hidden="true" component-part="card-icon"}
![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNpemUtNiBtLTAhIHNocmluay0wIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2NoYXJ0LWxpbmUuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvdGFibGVyL3YzLjQ0LjAvb3V0bGluZS9jaGFydC1saW5lLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyO21hc2stc2l6ZToxMDAlIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .size-6 .m-0! .shrink-0
.bg-primary .dark:bg-primary-light}
:::

:::: w-full
## View example trace {#_R_119crmhld74t9_ .not-prose .font-semibold .text-base .text-gray-800 .dark:text-white contenteditable="false" component-part="card-title"}

::: {#_R_119crmhld74t9H1_ .prose .font-normal .text-base .text-gray-600 .dark:text-gray-400 .leading-6 .mt-0 component-part="card-content"}
[Open a public LangSmith run for this example.]{data-as="p"}
:::
::::
:::::::
::::::::

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-blue-200 .bg-blue-50 .dark:border-blue-900 .dark:bg-blue-600/20 role="note" aria-label="Note" callout-type="note"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCB0ZXh0LWJsdWUtODAwIGRhcms6dGV4dC1ibHVlLTMwMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhbGxvdXROb3RlIiAvPjwvc3ZnPg==){.size-4
.text-blue-800 .dark:text-blue-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-blue-800 .dark:text-blue-300 component-part="callout-content"}
[Without `version="v2"`, `graph.invoke(...)` surfaces interrupts under
`result["__interrupt__"]`.]{data-as="p"}
:::
:::::

[**Key points about resuming:**]{data-as="p"}

- You must use the **same thread ID** when resuming that was used when
  the interrupt occurred
- The value passed to `Command(resume=...)` becomes the return value of
  the
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} call
- The node restarts from the beginning of the node where the
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} was called when resumed, so any code
  before the
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} runs again
- You can pass any JSON-serializable value as the resume value, subject
  to validation when you specify a typed `response_schema`

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-yellow-200 .bg-yellow-50 .dark:border-yellow-900 .dark:bg-yellow-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Warning" callout-type="warning"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9ImZsZXgtbm9uZSBzaXplLTUgdGV4dC15ZWxsb3ctODAwIGRhcms6dGV4dC15ZWxsb3ctMzAwIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2FsbG91dFdhcm5pbmciIC8+PC9zdmc+){.flex-none
.size-5 .text-yellow-800 .dark:text-yellow-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-yellow-800 .dark:text-yellow-300 component-part="callout-content"}
[`Command(resume=...)` is the **only** `Command` pattern intended as
input to `invoke()`/`stream()`. The other `Command` parameters
(`update`, `goto`, `graph`) are designed for [returning from node
functions](/oss/python/langgraph/graph-api#command){.link}. Do not pass
`Command(update=...)` as input to continue multi-turn conversations.
Pass a plain input dict instead.]{data-as="p"}
:::
:::::

## [](#define-an-interrupt-response-schema){.anchor-link aria-label="Navigate to header: Define an interrupt response schema"}[Define an interrupt response schema]{#_R_1b9crmhld74t9_ .cursor-pointer} {#define-an-interrupt-response-schema .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_1b9crmhld74t9_"}

[The `response_schema` argument to
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} describes the input expected when you
resume the graph. Clients can use the schema to render typed input
forms.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-blue-200 .bg-blue-50 .dark:border-blue-900 .dark:bg-blue-600/20 role="note" aria-label="Note" callout-type="note"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCB0ZXh0LWJsdWUtODAwIGRhcms6dGV4dC1ibHVlLTMwMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhbGxvdXROb3RlIiAvPjwvc3ZnPg==){.size-4
.text-blue-800 .dark:text-blue-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-blue-800 .dark:text-blue-300 component-part="callout-content"}
[Interrupt response schemas require `langgraph>=1.2.12`.]{data-as="p"}
:::
:::::

[Pass a Pydantic model class, a `TypedDict` from `typing_extensions`, or
a dataclass to validate resume values. LangGraph converts the type to
JSON Schema and includes it in `Interrupt.response_schema`, separately
from the interrupt's `value` payload. The schema is available on
interrupts returned to the caller and in checkpoint task
interrupts.]{data-as="p"} [This example uses the approval schema from
LangGraph's interrupt tests:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="38" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u9l9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1hl9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="38"}
from typing import Any

from pydantic import BaseModel
from typing_extensions import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, StateGraph
from langgraph.types import Command, interrupt


class Decision(BaseModel):
    approved: bool
    note: str | None = None


class State(TypedDict):
    answer: Any


def node(state: State) -> State:
    answer = interrupt({"question": "approve?"}, response_schema=Decision)
    return {"answer": answer}


graph = (
    StateGraph(State)
    .add_node("node", node)
    .add_edge(START, "node")
    .compile(checkpointer=InMemorySaver())
)
config = {"configurable": {"thread_id": "1"}}

result = graph.invoke({"answer": None}, config)
pending = result["__interrupt__"][0]
assert pending.response_schema == Decision.model_json_schema()

result = graph.invoke(Command(resume={"approved": True}), config)
assert result["answer"] == Decision(approved=True)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[With a typed schema, `interrupt()` returns the validated object: a
Pydantic model instance, a dictionary for a `TypedDict`, or a dataclass
instance. Pydantic's validation and coercion rules apply. Invalid input
raises `pydantic.ValidationError`; you can retry with a corrected
`Command(resume=...)` using the same thread ID.]{data-as="p"} [You can
also pass a JSON Schema dictionary as `response_schema`. LangGraph
exposes that dictionary unchanged but does **not** validate resume
values against it. When you omit `response_schema`, its value is `None`,
and resume values pass through without schema validation.]{data-as="p"}
[Studio renders interrupt response schemas as typed input fields instead
of a JSON editor. This preview of the Studio component uses example data
with approval, note, and numeric amount fields.]{data-as="p"} [[![Studio
interrupt form with an approval toggle, a note field, and a numeric
amount set to
125.50](https://mintcdn.com/langchain-5e9cc07a/u62GP5wl5NeQqwjE/images/langgraph-interrupt-response-schema.png?fit=max&auto=format&n=u62GP5wl5NeQqwjE&q=85&s=b10304786d356849862616a60b74aa3d){.object-contain
path="images/langgraph-interrupt-response-schema.png" width="900"
height="800" decoding="async" sizes="(max-width: 1024px) 100vw, 704px"
srcset="https://mintcdn.com/langchain-5e9cc07a/u62GP5wl5NeQqwjE/images/langgraph-interrupt-response-schema.png?w=280&fit=max&auto=format&n=u62GP5wl5NeQqwjE&q=85&s=4d63a4cd8b5e5d317716a9d66106988f 280w, https://mintcdn.com/langchain-5e9cc07a/u62GP5wl5NeQqwjE/images/langgraph-interrupt-response-schema.png?w=560&fit=max&auto=format&n=u62GP5wl5NeQqwjE&q=85&s=9e35f135da43396551fd7206d15411aa 560w, https://mintcdn.com/langchain-5e9cc07a/u62GP5wl5NeQqwjE/images/langgraph-interrupt-response-schema.png?w=840&fit=max&auto=format&n=u62GP5wl5NeQqwjE&q=85&s=7bb14e589d043ea63c91763fa8b14cde 840w, https://mintcdn.com/langchain-5e9cc07a/u62GP5wl5NeQqwjE/images/langgraph-interrupt-response-schema.png?w=1100&fit=max&auto=format&n=u62GP5wl5NeQqwjE&q=85&s=2e881803d8c5c72dd0c3c221adbb8369 1100w, https://mintcdn.com/langchain-5e9cc07a/u62GP5wl5NeQqwjE/images/langgraph-interrupt-response-schema.png?w=1650&fit=max&auto=format&n=u62GP5wl5NeQqwjE&q=85&s=88287d98f8891dd2bc4c1fcdee3a3d2d 1650w, https://mintcdn.com/langchain-5e9cc07a/u62GP5wl5NeQqwjE/images/langgraph-interrupt-response-schema.png?w=2500&fit=max&auto=format&n=u62GP5wl5NeQqwjE&q=85&s=50997322e656b43718dc59eef034f18b 2500w"
optimize="true"
style="aspect-ratio:900 / 800"}]{.contents}]{.zoom-image-trigger
.contents .cursor-zoom-in ramka-trigger=""}

![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTQgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1FeHBhbmQiIC8+PC9zdmc+){.size-4
.shrink-0}

## [](#common-patterns){.anchor-link aria-label="Navigate to header: Common patterns"}[Common patterns]{#_R_1v9crmhld74t9_ .cursor-pointer} {#common-patterns .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_1v9crmhld74t9_"}

[The key thing that interrupts unlock is the ability to pause execution
and wait for external input. This is useful for a variety of use cases,
including:]{data-as="p"}

- ![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIGljb24gaW5saW5lIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2NpcmNsZS1jaGVjay5zdmcmcXVvdDspOy13ZWJraXQtbWFzay1yZXBlYXQ6bm8tcmVwZWF0Oy13ZWJraXQtbWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2NpcmNsZS1jaGVjay5zdmcmcXVvdDspO21hc2stcmVwZWF0Om5vLXJlcGVhdDttYXNrLXBvc2l0aW9uOmNlbnRlcjttYXNrLXNpemU6MTAwJTt3aWR0aDoxNnB4O2hlaWdodDoxNnB4O2Rpc3BsYXk6aW5saW5lLWJsb2NrO3ZlcnRpY2FsLWFsaWduOm1pZGRsZSI+PC9zdmc+){.forced-colors:forced-color-adjust-none
  .forced-colors:bg-[color:CanvasText]! .icon .inline .bg-primary
  .dark:bg-primary-light} [Approval
  workflows](#approve-or-reject){.link}: Pause before executing critical
  actions (API calls, database changes, financial transactions)
- ![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIGljb24gaW5saW5lIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2xpbmsuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvdGFibGVyL3YzLjQ0LjAvb3V0bGluZS9saW5rLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyO21hc2stc2l6ZToxMDAlO3dpZHRoOjE2cHg7aGVpZ2h0OjE2cHg7ZGlzcGxheTppbmxpbmUtYmxvY2s7dmVydGljYWwtYWxpZ246bWlkZGxlIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
  .forced-colors:bg-[color:CanvasText]! .icon .inline .bg-primary
  .dark:bg-primary-light} [Handling multiple
  interrupts](#handling-multiple-interrupts){.link}: Pair interrupt IDs
  with resume values when resuming multiple interrupts in a single
  invocation
- ![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIGljb24gaW5saW5lIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL3BlbmNpbC5zdmcmcXVvdDspOy13ZWJraXQtbWFzay1yZXBlYXQ6bm8tcmVwZWF0Oy13ZWJraXQtbWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL3BlbmNpbC5zdmcmcXVvdDspO21hc2stcmVwZWF0Om5vLXJlcGVhdDttYXNrLXBvc2l0aW9uOmNlbnRlcjttYXNrLXNpemU6MTAwJTt3aWR0aDoxNnB4O2hlaWdodDoxNnB4O2Rpc3BsYXk6aW5saW5lLWJsb2NrO3ZlcnRpY2FsLWFsaWduOm1pZGRsZSI+PC9zdmc+){.forced-colors:forced-color-adjust-none
  .forced-colors:bg-[color:CanvasText]! .icon .inline .bg-primary
  .dark:bg-primary-light} [Review and
  edit](#review-and-edit-state){.link}: Let humans review and modify LLM
  outputs or tool calls before continuing
- ![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIGljb24gaW5saW5lIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL3Rvb2wuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvdGFibGVyL3YzLjQ0LjAvb3V0bGluZS90b29sLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyO21hc2stc2l6ZToxMDAlO3dpZHRoOjE2cHg7aGVpZ2h0OjE2cHg7ZGlzcGxheTppbmxpbmUtYmxvY2s7dmVydGljYWwtYWxpZ246bWlkZGxlIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
  .forced-colors:bg-[color:CanvasText]! .icon .inline .bg-primary
  .dark:bg-primary-light} [Interrupting tool
  calls](#interrupts-in-tools){.link}: Pause before executing tool calls
  to review and edit the tool call before execution
- ![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIGljb24gaW5saW5lIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL3NoaWVsZC1jaGVjay5zdmcmcXVvdDspOy13ZWJraXQtbWFzay1yZXBlYXQ6bm8tcmVwZWF0Oy13ZWJraXQtbWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL3NoaWVsZC1jaGVjay5zdmcmcXVvdDspO21hc2stcmVwZWF0Om5vLXJlcGVhdDttYXNrLXBvc2l0aW9uOmNlbnRlcjttYXNrLXNpemU6MTAwJTt3aWR0aDoxNnB4O2hlaWdodDoxNnB4O2Rpc3BsYXk6aW5saW5lLWJsb2NrO3ZlcnRpY2FsLWFsaWduOm1pZGRsZSI+PC9zdmc+){.forced-colors:forced-color-adjust-none
  .forced-colors:bg-[color:CanvasText]! .icon .inline .bg-primary
  .dark:bg-primary-light} [Validating human
  input](#validating-human-input){.link}: Pause before proceeding to the
  next step to validate human input

### [](#stream-with-human-in-the-loop-hitl-interrupts){.anchor-link aria-label="Navigate to header: Stream with human-in-the-loop (HITL) interrupts"}[Stream with human-in-the-loop (HITL) interrupts]{#_R_259crmhld74t9_ .cursor-pointer} {#stream-with-human-in-the-loop-hitl-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_259crmhld74t9_"}

[When building interactive agents with human-in-the-loop workflows, you
can stream message chunks for real-time feedback and handle interrupts
in the same loop. Stream until the run pauses, ask the user, then stream
again with a resume `Command`. Repeat until a run finishes without
interrupting.]{data-as="p"} [Use the `"messages"` and `"values"` stream
modes, with `subgraphs=True` if the graph has subgraphs:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="26" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uab9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1ib9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="26"}
from langchain.messages import AIMessage
from langgraph.types import Command

stream_input: dict | Command = initial_input

while True:
    interrupts = ()
    for chunk in graph.stream(
        stream_input,
        config=config,
        stream_mode=["messages", "values"],
        subgraphs=True,
        version="v2",
    ):
        if chunk["type"] == "messages":
            message, _ = chunk["data"]
            if isinstance(message, AIMessage) and message.text:
                display_streaming_content(message.text)
        elif chunk["type"] == "values" and chunk["interrupts"]:
            interrupts = chunk["interrupts"]

    if not interrupts:
        break

    user_response = get_user_input(interrupts[0].value)
    stream_input = Command(resume=user_response)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

:::::::: {.card .block .font-normal .group .relative .my-2 .ring-2 .ring-transparent .rounded-2xl .bg-white .dark:bg-background-dark .border .border-gray-950/10 .dark:border-white/10 .overflow-hidden .w-full .cursor-pointer .hover:border-primary! .dark:hover:border-primary-light! aria-labelledby="_R_2d9crmhld74t9_" tabindex="0" role="link"}
::::::: {.px-6 .py-5 .relative .flex .items-center .gap-x-4 component-part="card-content-container"}
::: {.absolute .text-gray-400 .dark:text-gray-500 .group-hover:text-primary .dark:group-hover:text-primary-light .top-5 .right-5}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJtLTAuNSBzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1FeHRlcm5hbExpbmsiIC8+PC9zdmc+){.m-0.5
.size-3 .shrink-0}
:::

::: {.size-6 .fill-gray-800 .dark:fill-gray-100 .text-gray-800 .dark:text-gray-100 .[&>svg]:size-6 aria-hidden="true" component-part="card-icon"}
![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNpemUtNiBtLTAhIHNocmluay0wIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2NoYXJ0LWxpbmUuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvdGFibGVyL3YzLjQ0LjAvb3V0bGluZS9jaGFydC1saW5lLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyO21hc2stc2l6ZToxMDAlIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .size-6 .m-0! .shrink-0
.bg-primary .dark:bg-primary-light}
:::

:::: w-full
## View example trace {#_R_2d9crmhld74t9_ .not-prose .font-semibold .text-base .text-gray-800 .dark:text-white contenteditable="false" component-part="card-title"}

::: {#_R_2d9crmhld74t9H1_ .prose .font-normal .text-base .text-gray-600 .dark:text-gray-400 .leading-6 .mt-0 component-part="card-content"}
[Open a public LangSmith run for this example.]{data-as="p"}
:::
::::
:::::::
::::::::

- **`version="v2"`**: All chunks are `StreamPart` dicts with `type`,
  `ns`, and `data` keys. `"values"` parts also carry pending interrupts
  on `chunk["interrupts"]`.
- **`chunk["type"]`**: Narrow on the stream mode (`"messages"`,
  `"values"`, etc.) for type inference
- **`chunk["ns"]`**: Identifies the source graph (empty tuple for root,
  populated for subgraphs)
- **`subgraphs=True`**: Streams message chunks from nested graphs too.
  An interrupt raised in a subgraph reaches the root graph's parts
  either way.
- **`Command(resume=...)`**: Resumes graph execution with user-provided
  data

### [](#handling-multiple-interrupts){.anchor-link aria-label="Navigate to header: Handling multiple interrupts"}[Handling multiple interrupts]{#_R_2h9crmhld74t9_ .cursor-pointer} {#handling-multiple-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_2h9crmhld74t9_"}

[When parallel branches interrupt simultaneously (for example, fan-out
to multiple nodes that each call `interrupt()`), you may need to resume
multiple interrupts in a single invocation. When resuming multiple
interrupts with a single invocation, map each interrupt ID to its resume
value. This ensures each response is paired with the correct interrupt
at runtime.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="49" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ual9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1il9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="49"}
from typing import Annotated, TypedDict
import operator

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict):
    vals: Annotated[list[str], operator.add]


def node_a(state):
    answer = interrupt("question_a")
    return {"vals": [f"a:{answer}"]}


def node_b(state):
    answer = interrupt("question_b")
    return {"vals": [f"b:{answer}"]}


graph = (
    StateGraph(State)
    .add_node("a", node_a)
    .add_node("b", node_b)
    .add_edge(START, "a")
    .add_edge(START, "b")
    .add_edge("a", END)
    .add_edge("b", END)
    .compile(checkpointer=InMemorySaver())
)

config = {"configurable": {"thread_id": "1"}}

# Step 1: invoke with version="v2" to get typed GraphOutput
# Both parallel nodes hit interrupt() and pause
interrupted_result = graph.invoke({"vals": []}, config, version="v2")
print(interrupted_result.interrupts)
# > (Interrupt(value='question_a', id='...'), Interrupt(value='question_b', id='...'))

# Step 2: resume all pending interrupts at once
resume_map = {
    i.id: f"answer for {i.value}" for i in interrupted_result.interrupts
}
result = graph.invoke(Command(resume=resume_map), config, version="v2")

print("Final state:", result.value)
# Final state: {'vals': ['a:answer for question_a', 'b:answer for question_b']}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

:::::::: {.card .block .font-normal .group .relative .my-2 .ring-2 .ring-transparent .rounded-2xl .bg-white .dark:bg-background-dark .border .border-gray-950/10 .dark:border-white/10 .overflow-hidden .w-full .cursor-pointer .hover:border-primary! .dark:hover:border-primary-light! aria-labelledby="_R_2n9crmhld74t9_" tabindex="0" role="link"}
::::::: {.px-6 .py-5 .relative .flex .items-center .gap-x-4 component-part="card-content-container"}
::: {.absolute .text-gray-400 .dark:text-gray-500 .group-hover:text-primary .dark:group-hover:text-primary-light .top-5 .right-5}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJtLTAuNSBzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1FeHRlcm5hbExpbmsiIC8+PC9zdmc+){.m-0.5
.size-3 .shrink-0}
:::

::: {.size-6 .fill-gray-800 .dark:fill-gray-100 .text-gray-800 .dark:text-gray-100 .[&>svg]:size-6 aria-hidden="true" component-part="card-icon"}
![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNpemUtNiBtLTAhIHNocmluay0wIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2NoYXJ0LWxpbmUuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvdGFibGVyL3YzLjQ0LjAvb3V0bGluZS9jaGFydC1saW5lLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyO21hc2stc2l6ZToxMDAlIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .size-6 .m-0! .shrink-0
.bg-primary .dark:bg-primary-light}
:::

:::: w-full
## View example trace {#_R_2n9crmhld74t9_ .not-prose .font-semibold .text-base .text-gray-800 .dark:text-white contenteditable="false" component-part="card-title"}

::: {#_R_2n9crmhld74t9H1_ .prose .font-normal .text-base .text-gray-600 .dark:text-gray-400 .leading-6 .mt-0 component-part="card-content"}
[Open a public LangSmith run for this example.]{data-as="p"}
:::
::::
:::::::
::::::::

### [](#approve-or-reject){.anchor-link aria-label="Navigate to header: Approve or reject"}[Approve or reject]{#_R_2p9crmhld74t9_ .cursor-pointer} {#approve-or-reject .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_2p9crmhld74t9_"}

[One of the most common uses of interrupts is to pause before a critical
action and ask for approval. For example, you might want to ask a human
to approve an API call, a database change, or any other important
decision.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="15" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uat9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1it9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="15"}
from typing import Literal
from langgraph.types import interrupt, Command

def approval_node(state: State) -> Command[Literal["proceed", "cancel"]]:
    # Pause execution. The payload shows up in result.interrupts (v2) or result["__interrupt__"] (v1)
    is_approved = interrupt({
        "question": "Do you want to proceed with this action?",
        "details": state["action_details"]
    })

    # Route based on the response
    if is_approved:
        return Command(goto="proceed")  # Runs after the resume payload is provided
    else:
        return Command(goto="cancel")
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[When you resume the graph, pass `True` to approve or `False` to
reject:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="5" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ub19crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1j19crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="5"}
# To approve
graph.invoke(Command(resume=True), config=config, version="v2")

# To reject
graph.invoke(Command(resume=False), config=config, version="v2")
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

::: {#full-example .absolute .top-[-8rem] .[[data-banner-state=visible]_&]:top-[-10.5rem]}
:::

::: {.flex .size-4 .shrink-0 .items-center .justify-center component-part="accordion-caret-right"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtMyBzaHJpbmstMCB0ZXh0LWdyYXktNjAwIHRyYW5zaXRpb24tdHJhbnNmb3JtIGR1cmF0aW9uLTIwMCBkYXJrOnRleHQtZ3JheS00MDAgLXJvdGF0ZS05MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhcmV0RG93biIgLz48L3N2Zz4=){.size-3
.shrink-0 .text-gray-600 .transition-transform .duration-200
.dark:text-gray-400 .-rotate-90}
:::

::: {.leading-tight .text-left .w-full .min-w-0 contenteditable="false" component-part="accordion-title-container"}
Full example
:::

::::::::::::::::: {#full-example-accordion-children .px-5 .pb-3.5 .prose .prose-gray .dark:prose-invert .overflow-x-auto .cursor-default role="region" aria-labelledby="full-example-accordion-title" component-part="accordion-content"}
:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="56" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ubb39crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1jb39crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="56"}
from typing import Literal, Optional, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class ApprovalState(TypedDict):
    action_details: str
    status: Optional[Literal["pending", "approved", "rejected"]]


def approval_node(state: ApprovalState) -> Command[Literal["proceed", "cancel"]]:
    # Expose details so the caller can render them in a UI
    decision = interrupt(
        {
            "question": "Approve this action?",
            "details": state["action_details"],
        }
    )

    # Route to the appropriate node after resume
    return Command(goto="proceed" if decision else "cancel")


def proceed_node(state: ApprovalState):
    return {"status": "approved"}


def cancel_node(state: ApprovalState):
    return {"status": "rejected"}


builder = StateGraph(ApprovalState)
builder.add_node("approval", approval_node)
builder.add_node("proceed", proceed_node)
builder.add_node("cancel", cancel_node)
builder.add_edge(START, "approval")
builder.add_edge("proceed", END)
builder.add_edge("cancel", END)

# Use a more durable checkpointer in production
checkpointer = InMemorySaver()
graph = builder.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "approval-123"}}
initial = graph.invoke(
    {"action_details": "Transfer $500", "status": "pending"},
    config=config,
    version="v2",
)
print(initial.interrupts)  # -> (Interrupt(value={'question': ..., 'details': ...}),)

# Resume with the decision; True routes to proceed, False to cancel
resumed = graph.invoke(Command(resume=True), config=config, version="v2")
print(resumed.value["status"])
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

:::::::: {.card .block .font-normal .group .relative .my-2 .ring-2 .ring-transparent .rounded-2xl .bg-white .dark:bg-background-dark .border .border-gray-950/10 .dark:border-white/10 .overflow-hidden .w-full .cursor-pointer .hover:border-primary! .dark:hover:border-primary-light! aria-labelledby="_R_5b39crmhld74t9_" tabindex="0" role="link"}
::::::: {.px-6 .py-5 .relative .flex .items-center .gap-x-4 component-part="card-content-container"}
::: {.absolute .text-gray-400 .dark:text-gray-500 .group-hover:text-primary .dark:group-hover:text-primary-light .top-5 .right-5}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJtLTAuNSBzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1FeHRlcm5hbExpbmsiIC8+PC9zdmc+){.m-0.5
.size-3 .shrink-0}
:::

::: {.size-6 .fill-gray-800 .dark:fill-gray-100 .text-gray-800 .dark:text-gray-100 .[&>svg]:size-6 aria-hidden="true" component-part="card-icon"}
![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNpemUtNiBtLTAhIHNocmluay0wIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2NoYXJ0LWxpbmUuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvdGFibGVyL3YzLjQ0LjAvb3V0bGluZS9jaGFydC1saW5lLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyO21hc2stc2l6ZToxMDAlIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .size-6 .m-0! .shrink-0
.bg-primary .dark:bg-primary-light}
:::

:::: w-full
## View example trace {#_R_5b39crmhld74t9_ .not-prose .font-semibold .text-base .text-gray-800 .dark:text-white contenteditable="false" component-part="card-title"}

::: {#_R_5b39crmhld74t9H1_ .prose .font-normal .text-base .text-gray-600 .dark:text-gray-400 .leading-6 .mt-0 component-part="card-content"}
[Open a public LangSmith run for this example.]{data-as="p"}
:::
::::
:::::::
::::::::
:::::::::::::::::

### [](#review-and-edit-state){.anchor-link aria-label="Navigate to header: Review and edit state"}[Review and edit state]{#_R_359crmhld74t9_ .cursor-pointer} {#review-and-edit-state .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_359crmhld74t9_"}

[Sometimes you want to let a human review and edit part of the graph
state before continuing. This is useful for correcting LLMs, adding
missing information, or making adjustments.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="11" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ub99crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1j99crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="11"}
from langgraph.types import interrupt

def review_node(state: State):
    # Pause and show the current content for review (surfaces in result.interrupts with v2)
    edited_content = interrupt({
        "instruction": "Review and edit this content",
        "content": state["generated_text"]
    })

    # Update the state with the edited version
    return {"generated_text": edited_content}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[When resuming, provide the edited content:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="5" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ubd9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1jd9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="5"}
graph.invoke(
    Command(resume="The edited and improved text"),  # Value becomes the return from interrupt()
    config=config,
    version="v2",
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

::: {#full-example-1 .absolute .top-[-8rem] .[[data-banner-state=visible]_&]:top-[-10.5rem]}
:::

::: {.flex .size-4 .shrink-0 .items-center .justify-center component-part="accordion-caret-right"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtMyBzaHJpbmstMCB0ZXh0LWdyYXktNjAwIHRyYW5zaXRpb24tdHJhbnNmb3JtIGR1cmF0aW9uLTIwMCBkYXJrOnRleHQtZ3JheS00MDAgLXJvdGF0ZS05MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhcmV0RG93biIgLz48L3N2Zz4=){.size-3
.shrink-0 .text-gray-600 .transition-transform .duration-200
.dark:text-gray-400 .-rotate-90}
:::

::: {.leading-tight .text-left .w-full .min-w-0 contenteditable="false" component-part="accordion-title-container"}
Full example
:::

::::::::::::::::: {#full-example-1-accordion-children .px-5 .pb-3.5 .prose .prose-gray .dark:prose-invert .overflow-x-auto .cursor-default role="region" aria-labelledby="full-example-1-accordion-title" component-part="accordion-content"}
:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="41" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ubbf9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1jbf9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="41"}
from typing import TypedDict

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class ReviewState(TypedDict):
    generated_text: str


def review_node(state: ReviewState):
    # Ask a reviewer to edit the generated content
    updated = interrupt(
        {
            "instruction": "Review and edit this content",
            "content": state["generated_text"],
        }
    )
    return {"generated_text": updated}


builder = StateGraph(ReviewState)
builder.add_node("review", review_node)
builder.add_edge(START, "review")
builder.add_edge("review", END)

checkpointer = MemorySaver()
graph = builder.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "review-42"}}
initial = graph.invoke({"generated_text": "Initial draft"}, config=config, version="v2")
print(initial.interrupts)  # -> (Interrupt(value={'instruction': ..., 'content': ...}),)

# Resume with the edited text from the reviewer
final_state = graph.invoke(
    Command(resume="Improved draft after review"),
    config=config,
    version="v2",
)
print(final_state.value["generated_text"])  # -> "Improved draft after review"
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

:::::::: {.card .block .font-normal .group .relative .my-2 .ring-2 .ring-transparent .rounded-2xl .bg-white .dark:bg-background-dark .border .border-gray-950/10 .dark:border-white/10 .overflow-hidden .w-full .cursor-pointer .hover:border-primary! .dark:hover:border-primary-light! aria-labelledby="_R_5bf9crmhld74t9_" tabindex="0" role="link"}
::::::: {.px-6 .py-5 .relative .flex .items-center .gap-x-4 component-part="card-content-container"}
::: {.absolute .text-gray-400 .dark:text-gray-500 .group-hover:text-primary .dark:group-hover:text-primary-light .top-5 .right-5}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJtLTAuNSBzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1FeHRlcm5hbExpbmsiIC8+PC9zdmc+){.m-0.5
.size-3 .shrink-0}
:::

::: {.size-6 .fill-gray-800 .dark:fill-gray-100 .text-gray-800 .dark:text-gray-100 .[&>svg]:size-6 aria-hidden="true" component-part="card-icon"}
![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIHNpemUtNiBtLTAhIHNocmluay0wIGJnLXByaW1hcnkgZGFyazpiZy1wcmltYXJ5LWxpZ2h0IiBhcmlhLWhpZGRlbj0idHJ1ZSIgZm9jdXNhYmxlPSJmYWxzZSIgc3R5bGU9Ii13ZWJraXQtbWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2NoYXJ0LWxpbmUuc3ZnJnF1b3Q7KTstd2Via2l0LW1hc2stcmVwZWF0Om5vLXJlcGVhdDstd2Via2l0LW1hc2stcG9zaXRpb246Y2VudGVyO21hc2staW1hZ2U6dXJsKCZxdW90O2h0dHBzOi8vZDNnazJjNXhpbTFqZTIuY2xvdWRmcm9udC5uZXQvdGFibGVyL3YzLjQ0LjAvb3V0bGluZS9jaGFydC1saW5lLnN2ZyZxdW90Oyk7bWFzay1yZXBlYXQ6bm8tcmVwZWF0O21hc2stcG9zaXRpb246Y2VudGVyO21hc2stc2l6ZToxMDAlIj48L3N2Zz4=){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .size-6 .m-0! .shrink-0
.bg-primary .dark:bg-primary-light}
:::

:::: w-full
## View example trace {#_R_5bf9crmhld74t9_ .not-prose .font-semibold .text-base .text-gray-800 .dark:text-white contenteditable="false" component-part="card-title"}

::: {#_R_5bf9crmhld74t9H1_ .prose .font-normal .text-base .text-gray-600 .dark:text-gray-400 .leading-6 .mt-0 component-part="card-content"}
[Open a public LangSmith run for this example.]{data-as="p"}
:::
::::
:::::::
::::::::
:::::::::::::::::

### [](#interrupts-in-tools){.anchor-link aria-label="Navigate to header: Interrupts in tools"}[Interrupts in tools]{#_R_3h9crmhld74t9_ .cursor-pointer} {#interrupts-in-tools .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_3h9crmhld74t9_"}

[You can also place interrupts directly inside tool functions. This
makes the tool itself pause for approval whenever it's called, and
allows for human review and editing of the tool call before it is
executed.]{data-as="p"} [First, define a tool that uses
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"}:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="23" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ubn9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1jn9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="23"}
from langchain.tools import tool
from langgraph.types import interrupt

@tool
def send_email(to: str, subject: str, body: str):
    """Send an email to a recipient."""

    # Pause before sending. The payload surfaces in result.interrupts (v2)
    response = interrupt({
        "action": "send_email",
        "to": to,
        "subject": subject,
        "body": body,
        "message": "Approve sending this email?"
    })

    if response.get("action") == "approve":
        # Resume value can override inputs before executing
        final_to = response.get("to", to)
        final_subject = response.get("subject", subject)
        final_body = response.get("body", body)
        return f"Email sent to {final_to} with subject '{final_subject}'"
    return "Email cancelled by user"
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[This approach is useful when you want the approval logic to live with
the tool itself, making it reusable across different parts of your
graph. The LLM can call the tool naturally, and the interrupt will pause
execution whenever the tool is invoked, allowing you to approve, edit,
or cancel the action.]{data-as="p"}

::: {#full-example-2 .absolute .top-[-8rem] .[[data-banner-state=visible]_&]:top-[-10.5rem]}
:::

::: {.flex .size-4 .shrink-0 .items-center .justify-center component-part="accordion-caret-right"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtMyBzaHJpbmstMCB0ZXh0LWdyYXktNjAwIHRyYW5zaXRpb24tdHJhbnNmb3JtIGR1cmF0aW9uLTIwMCBkYXJrOnRleHQtZ3JheS00MDAgLXJvdGF0ZS05MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhcmV0RG93biIgLz48L3N2Zz4=){.size-3
.shrink-0 .text-gray-600 .transition-transform .duration-200
.dark:text-gray-400 .-rotate-90}
:::

::: {.leading-tight .text-left .w-full .min-w-0 contenteditable="false" component-part="accordion-title-container"}
Full example
:::

::::::::::: {#full-example-2-accordion-children .px-5 .pb-3.5 .prose .prose-gray .dark:prose-invert .overflow-x-auto .cursor-default role="region" aria-labelledby="full-example-2-accordion-title" component-part="accordion-content"}
:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="99" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_fjbr9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_dbr9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="99"}
import sqlite3
import operator
from typing import TypedDict, Annotated, Literal
from langchain.tools import tool
from langchain_anthropic import ChatAnthropic
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt
from langchain.messages import AnyMessage, SystemMessage, ToolMessage


class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]


@tool
def send_email(to: str, subject: str, body: str):
    """Send an email to a recipient."""

    # Pause before sending. The payload surfaces in result.interrupts (v2)
    response = interrupt({
        "action": "send_email",
        "to": to,
        "subject": subject,
        "body": body,
        "message": "Approve sending this email?",
    })

    if response.get("action") == "approve":
        final_to = response.get("to", to)
        final_subject = response.get("subject", subject)
        final_body = response.get("body", body)

        # Actually send the email (your implementation here)
        print(f"[send_email] to={final_to} subject={final_subject} body={final_body}")
        return f"Email sent to {final_to}"

    return "Email cancelled by user"


model = ChatAnthropic(model="claude-sonnet-4-6").bind_tools([send_email])
tools_by_name = {"send_email": send_email}


def agent_node(state: AgentState):
    # LLM may decide to call the tool; interrupt pauses before sending
    result = model.invoke(state["messages"])
    return {"messages": [result]}

def tool_node(state: AgentState):
    """Performs the tool call"""
    result = []
    for tool_call in state["messages"][-1].tool_calls:
        tool = tools_by_name[tool_call["name"]]
        observation = tool.invoke(tool_call["args"])
        result.append(ToolMessage(content=observation, tool_call_id=tool_call["id"]))
    return {"messages": result}

def should_continue(state: AgentState) -> Literal["tool_node", END]:
    """Decide if we should continue the loop or stop based upon whether the LLM made a tool call"""
    messages = state["messages"]
    last_message = messages[-1]

    if last_message.tool_calls:
        return "tool_node"
    return END

builder = StateGraph(AgentState)
builder.add_node("agent", agent_node)
builder.add_node("tool_node", tool_node)

builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", should_continue, ["tool_node", END])  # Routes to "tools" or END
builder.add_edge("tool_node", "agent")  # Loop back after tools

checkpointer = SqliteSaver(
    sqlite3.connect("tool-approval.db", check_same_thread=False)
)
graph = builder.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "email-workflow"}}
initial = graph.invoke(
    {
        "messages": [
            {"role": "user", "content": "Send an email to alice@example.com about the meeting"}
        ]
    },
    config=config,
    version="v2",
)
print(initial.interrupts)  # -> (Interrupt(value={'action': 'send_email', ...}),)

# Resume with approval and optionally edited arguments
resumed = graph.invoke(
    Command(resume={"action": "approve", "subject": "Updated subject"}),
    config=config,
    version="v2",
)
print(resumed.value["messages"][-1])  # -> Tool result returned by send_email
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::
:::::::::::

### [](#validating-human-input){.anchor-link aria-label="Navigate to header: Validating human input"}[Validating human input]{#_R_3t9crmhld74t9_ .cursor-pointer} {#validating-human-input .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_3t9crmhld74t9_"}

[Sometimes you need to validate input from humans and re-prompt if the
value is invalid. The recommended approach is to call `interrupt()`
**once per node invocation**, return from the node with the error
message stored in state, and use a **conditional edge** to loop back to
the node until a valid value is provided.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-yellow-200 .bg-yellow-50 .dark:border-yellow-900 .dark:bg-yellow-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Warning" callout-type="warning"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9ImZsZXgtbm9uZSBzaXplLTUgdGV4dC15ZWxsb3ctODAwIGRhcms6dGV4dC15ZWxsb3ctMzAwIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2FsbG91dFdhcm5pbmciIC8+PC9zdmc+){.flex-none
.size-5 .text-yellow-800 .dark:text-yellow-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-yellow-800 .dark:text-yellow-300 component-part="callout-content"}
[**Avoid `while True` + `interrupt()` loops inside a single node.**
Because the node re-runs from the beginning on every resume (see [Rules
of interrupts](#rules-of-interrupts){.link}), a loop that calls
`interrupt()` multiple times causes each resume to replay all previous
iterations: the first resume replays 1 iteration, the second replays 2,
and so on.]{data-as="p"}
:::
:::::

[The correct pattern:]{data-as="p"}

1.  Store the re-prompt question in state (e.g. `pending_question`).
2.  In the node, call `interrupt()` **exactly once**, passing the
    current question from state.
3.  If the answer is invalid, return the updated `pending_question` so
    the next invocation re-prompts.
4.  Use `add_conditional_edges` to route back to the node until a valid
    value is collected.

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="27" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uc79crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1k79crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="27"}
from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt


class FormState(TypedDict):
    age: int | None
    pending_question: str | None


def get_age_node(state: FormState):
    question = state.get("pending_question") or "What is your age?"
    answer = interrupt(question)  # called exactly once per invocation
    if isinstance(answer, int) and answer > 0:
        return {"age": answer, "pending_question": None}
    return {"pending_question": f"'{answer}' is not a valid age. Please enter a positive number."}


def route(state: FormState):
    return END if state.get("age") is not None else "collect_age"


builder = StateGraph(FormState)
builder.add_node("collect_age", get_age_node)
builder.add_edge(START, "collect_age")
builder.add_conditional_edges("collect_age", route)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[In this example, an invalid answer causes the node to return the
updated question. During the same graph run, the conditional edge
invokes the node again, and this new invocation pauses at `interrupt()`.
On a later resume, the node still restarts from the beginning, so any
code before `interrupt()` runs again. See [Rules of
interrupts](#rules-of-interrupts){.link}.]{data-as="p"}

::: {#full-example-3 .absolute .top-[-8rem] .[[data-banner-state=visible]_&]:top-[-10.5rem]}
:::

::: {.flex .size-4 .shrink-0 .items-center .justify-center component-part="accordion-caret-right"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtMyBzaHJpbmstMCB0ZXh0LWdyYXktNjAwIHRyYW5zaXRpb24tdHJhbnNmb3JtIGR1cmF0aW9uLTIwMCBkYXJrOnRleHQtZ3JheS00MDAgLXJvdGF0ZS05MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhcmV0RG93biIgLz48L3N2Zz4=){.size-3
.shrink-0 .text-gray-600 .transition-transform .duration-200
.dark:text-gray-400 .-rotate-90}
:::

::: {.leading-tight .text-left .w-full .min-w-0 contenteditable="false" component-part="accordion-title-container"}
Full example
:::

::::::::::: {#full-example-3-accordion-children .px-5 .pb-3.5 .prose .prose-gray .dark:prose-invert .overflow-x-auto .cursor-default role="region" aria-labelledby="full-example-3-accordion-title" component-part="accordion-content"}
:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="45" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_fjcb9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_dcb9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="45"}
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class FormState(TypedDict):
    age: int | None
    pending_question: str | None


def get_age_node(state: FormState):
    question = state.get("pending_question") or "What is your age?"
    answer = interrupt(question)  # called exactly once per node invocation
    print(f"I got {answer}")  # runs exactly once per resume
    if isinstance(answer, int) and answer > 0:
        return {"age": answer, "pending_question": None}
    return {"pending_question": f"'{answer}' is not a valid age. Please enter a positive number."}


def route(state: FormState):
    # Loop back to collect_age until we have a valid age
    return END if state.get("age") is not None else "collect_age"


builder = StateGraph(FormState)
builder.add_node("collect_age", get_age_node)
builder.add_edge(START, "collect_age")
builder.add_conditional_edges("collect_age", route)

checkpointer = InMemorySaver()
graph = builder.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "form-1"}}
first = graph.invoke({"age": None, "pending_question": None}, config=config, version="v2")
print(first.interrupts)  # -> (Interrupt(value='What is your age?', ...),)

# Provide invalid data; the node re-prompts via the conditional edge
retry = graph.invoke(Command(resume="thirty"), config=config, version="v2")
print(retry.interrupts)  # -> (Interrupt(value="'thirty' is not a valid age...", ...),)

# Provide valid data; route() returns END and the graph finishes
final = graph.invoke(Command(resume=30), config=config, version="v2")
print(final.value["age"])  # -> 30
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::
:::::::::::

## [](#rules-of-interrupts){.anchor-link aria-label="Navigate to header: Rules of interrupts"}[Rules of interrupts]{#_R_4d9crmhld74t9_ .cursor-pointer} {#rules-of-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_4d9crmhld74t9_"}

[When you call
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} within a node, LangGraph suspends
execution by raising an exception that signals the runtime to pause.
This exception propagates up through the call stack and is caught by the
runtime, which notifies the graph to save the current state and wait for
external input.]{data-as="p"} [When execution resumes (after you provide
the requested input), the runtime restarts the entire node from the
beginning---it does not resume from the exact line where
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} was called. This means any code that
ran before the
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} will execute again. Because of this,
there's a few important rules to follow when working with interrupts to
ensure they behave as expected.]{data-as="p"}

### [](#do-not-wrap-interrupt-calls-in-try/except){.anchor-link aria-label="Navigate to header: Do not wrap interrupt calls in try/except"}[Do not wrap `interrupt` calls in try/except]{#_R_4j9crmhld74t9_ .cursor-pointer} {#do-not-wrap-interrupt-calls-in-try/except .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_4j9crmhld74t9_"}

[The way that
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} pauses execution at the point of the
call is by throwing a special exception. If you wrap the
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} call in a try/except block, you will
catch this exception and the interrupt will not be passed back to the
graph.]{data-as="p"}

- ✅ Separate
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} calls from error-prone code
- ✅ Use specific exception types in try/except blocks

:::::::::::::::::::::::::: {.code-group .p-0.5 .mt-5 .mb-8 .flex .flex-col .not-prose .relative .rounded-2xl .border .border-gray-950/10 .dark:border-white/10 .min-w-0 .bg-gray-50 .dark:bg-white/5 .dark:codeblock-dark .text-gray-950 .dark:text-gray-50 .codeblock-light orientation="horizontal" activation-direction="none"}
:::::::::::: {.flex .items-center .justify-between .gap-2 .relative .pr-2.5 component-part="code-group-tab-bar"}
::::::::: {.min-w-0 .flex-1 .w-0 .rounded-tl-xl role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area"}
:::::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1cp9crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::::::: {role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
:::::: {.text-xs .leading-6 .gap-1 .flex orientation="horizontal" activation-direction="none" role="tablist" aria-label="Code examples"}
::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Separating logic
:::

::: {.absolute .-bottom-1.5 .left-0 .right-0 .h-0.5 .rounded-full .bg-primary .dark:bg-primary-light .peer-empty/title:hidden}
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Explicit exception handling
:::
::::::
:::::::
::::::::
:::::::::

:::: {.flex .items-center .justify-end .shrink-0 .gap-1.5}
::: {#base-ui-_R_fecp9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::::::::

::::::::::::::: {.flex .flex-1 .overflow-hidden}
:::::::: {#base-ui-_R_1kp9crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! orientation="horizontal" activation-direction="none" role="tabpanel" tabindex="0" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_dkp9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="9"}
def node_a(state: State):
    # ✅ Good: interrupting first, then handling
    # error conditions separately
    interrupt("What's your name?")
    try:
        fetch_data()  # This can fail
    except Exception as e:
        print(e)
    return state
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_2kp9crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_ekp9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="9"}
def node_a(state: State):
    # ✅ Good: catching specific exception types
    # will not catch the interrupt exception
    try:
        name = interrupt("What's your name?")
        fetch_data()  # This can fail
    except NetworkException as e:
        print(e)
    return state
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::
:::::::::::::::
::::::::::::::::::::::::::

- 🔴 Do not wrap
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} calls in bare try/except blocks

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="8" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uct9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1kt9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="8"}
def node_a(state: State):
    # ❌ Bad: wrapping interrupt in bare try/except
    # will catch the interrupt exception
    try:
        interrupt("What's your name?")
    except Exception as e:
        print(e)
    return state
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

### [](#do-not-reorder-interrupt-calls-within-a-node){.anchor-link aria-label="Navigate to header: Do not reorder interrupt calls within a node"}[Do not reorder `interrupt` calls within a node]{#_R_4v9crmhld74t9_ .cursor-pointer} {#do-not-reorder-interrupt-calls-within-a-node .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_4v9crmhld74t9_"}

[It's common to use multiple interrupts in a single node, however this
can lead to unexpected behavior if not handled carefully.]{data-as="p"}
[When a node contains multiple interrupt calls, LangGraph keeps a list
of resume values specific to the task executing the node. Whenever
execution resumes, it starts at the beginning of the node. For each
interrupt encountered, LangGraph checks if a matching value exists in
the task's resume list. Matching is **strictly index-based**, so the
order of interrupt calls within the node is important.]{data-as="p"}

- ✅ Keep
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} calls consistent across node
  executions

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="11" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ud79crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1l79crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="11"}
def node_a(state: State):
    # ✅ Good: interrupt calls happen in the same order every time
    name = interrupt("What's your name?")
    age = interrupt("What's your age?")
    city = interrupt("What's your city?")

    return {
        "name": name,
        "age": age,
        "city": city
    }
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

- 🔴 Do not conditionally skip
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} calls within a node
- 🔴 Do not loop
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} calls using logic that isn't
  deterministic across executions, including `while True` validation
  loops. Use a conditional edge instead (see [Validating human
  input](#validating-human-input){.link})

:::::::::::::::::::::::::: {.code-group .p-0.5 .mt-5 .mb-8 .flex .flex-col .not-prose .relative .rounded-2xl .border .border-gray-950/10 .dark:border-white/10 .min-w-0 .bg-gray-50 .dark:bg-white/5 .dark:codeblock-dark .text-gray-950 .dark:text-gray-50 .codeblock-light orientation="horizontal" activation-direction="none"}
:::::::::::: {.flex .items-center .justify-between .gap-2 .relative .pr-2.5 component-part="code-group-tab-bar"}
::::::::: {.min-w-0 .flex-1 .w-0 .rounded-tl-xl role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area"}
:::::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1db9crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::::::: {role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
:::::: {.text-xs .leading-6 .gap-1 .flex orientation="horizontal" activation-direction="none" role="tablist" aria-label="Code examples"}
::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Skipping interrupts
:::

::: {.absolute .-bottom-1.5 .left-0 .right-0 .h-0.5 .rounded-full .bg-primary .dark:bg-primary-light .peer-empty/title:hidden}
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Looping interrupts
:::
::::::
:::::::
::::::::
:::::::::

:::: {.flex .items-center .justify-end .shrink-0 .gap-1.5}
::: {#base-ui-_R_fedb9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::::::::

::::::::::::::: {.flex .flex-1 .overflow-hidden}
:::::::: {#base-ui-_R_1lb9crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! orientation="horizontal" activation-direction="none" role="tabpanel" tabindex="0" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_dlb9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="12"}
def node_a(state: State):
    # ❌ Bad: conditionally skipping interrupts changes the order
    name = interrupt("What's your name?")

    # On first run, this might skip the interrupt
    # On resume, it might not skip it - causing index mismatch
    if state.get("needs_age"):
        age = interrupt("What's your age?")

    city = interrupt("What's your city?")

    return {"name": name, "city": city}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_2lb9crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_elb9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="9"}
def node_a(state: State):
    # ❌ Bad: looping based on non-deterministic data
    # The number of interrupts changes between executions
    results = []
    for item in state.get("dynamic_list", []):  # List might change between runs
        result = interrupt(f"Approve {item}?")
        results.append(result)

    return {"results": results}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::
:::::::::::::::
::::::::::::::::::::::::::

### [](#do-not-return-complex-values-in-interrupt-calls){.anchor-link aria-label="Navigate to header: Do not return complex values in interrupt calls"}[Do not return complex values in `interrupt` calls]{#_R_5d9crmhld74t9_ .cursor-pointer} {#do-not-return-complex-values-in-interrupt-calls .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_5d9crmhld74t9_"}

[Depending on which checkpointer is used, complex values may not be
serializable (e.g. you can't serialize a function). To make your graphs
adaptable to any deployment, it's best practice to only use values that
can be reasonably serialized.]{data-as="p"}

- ✅ Pass simple, JSON-serializable types to
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"}
- ✅ Pass dictionaries/objects with simple values

:::::::::::::::::::::::::: {.code-group .p-0.5 .mt-5 .mb-8 .flex .flex-col .not-prose .relative .rounded-2xl .border .border-gray-950/10 .dark:border-white/10 .min-w-0 .bg-gray-50 .dark:bg-white/5 .dark:codeblock-dark .text-gray-950 .dark:text-gray-50 .codeblock-light orientation="horizontal" activation-direction="none"}
:::::::::::: {.flex .items-center .justify-between .gap-2 .relative .pr-2.5 component-part="code-group-tab-bar"}
::::::::: {.min-w-0 .flex-1 .w-0 .rounded-tl-xl role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area"}
:::::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1dj9crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::::::: {role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
:::::: {.text-xs .leading-6 .gap-1 .flex orientation="horizontal" activation-direction="none" role="tablist" aria-label="Code examples"}
::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Simple values
:::

::: {.absolute .-bottom-1.5 .left-0 .right-0 .h-0.5 .rounded-full .bg-primary .dark:bg-primary-light .peer-empty/title:hidden}
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Structured data
:::
::::::
:::::::
::::::::
:::::::::

:::: {.flex .items-center .justify-end .shrink-0 .gap-1.5}
::: {#base-ui-_R_fedj9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::::::::

::::::::::::::: {.flex .flex-1 .overflow-hidden}
:::::::: {#base-ui-_R_1lj9crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! orientation="horizontal" activation-direction="none" role="tabpanel" tabindex="0" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_dlj9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="7"}
def node_a(state: State):
    # ✅ Good: passing simple types that are serializable
    name = interrupt("What's your name?")
    count = interrupt(42)
    approved = interrupt(True)

    return {"name": name, "count": count, "approved": approved}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_2lj9crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_elj9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="9"}
def node_a(state: State):
    # ✅ Good: passing dictionaries with simple values
    response = interrupt({
        "question": "Enter user details",
        "fields": ["name", "email", "age"],
        "current_values": state.get("user", {})
    })

    return {"user": response}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::
:::::::::::::::
::::::::::::::::::::::::::

- 🔴 Do not pass functions, class instances, or other complex objects to
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"}

:::::::::::::::::::::::::: {.code-group .p-0.5 .mt-5 .mb-8 .flex .flex-col .not-prose .relative .rounded-2xl .border .border-gray-950/10 .dark:border-white/10 .min-w-0 .bg-gray-50 .dark:bg-white/5 .dark:codeblock-dark .text-gray-950 .dark:text-gray-50 .codeblock-light orientation="horizontal" activation-direction="none"}
:::::::::::: {.flex .items-center .justify-between .gap-2 .relative .pr-2.5 component-part="code-group-tab-bar"}
::::::::: {.min-w-0 .flex-1 .w-0 .rounded-tl-xl role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area"}
:::::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1dn9crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::::::: {role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
:::::: {.text-xs .leading-6 .gap-1 .flex orientation="horizontal" activation-direction="none" role="tablist" aria-label="Code examples"}
::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Functions
:::

::: {.absolute .-bottom-1.5 .left-0 .right-0 .h-0.5 .rounded-full .bg-primary .dark:bg-primary-light .peer-empty/title:hidden}
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Class instances
:::
::::::
:::::::
::::::::
:::::::::

:::: {.flex .items-center .justify-end .shrink-0 .gap-1.5}
::: {#base-ui-_R_fedn9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::::::::

::::::::::::::: {.flex .flex-1 .overflow-hidden}
:::::::: {#base-ui-_R_1ln9crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! orientation="horizontal" activation-direction="none" role="tabpanel" tabindex="0" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_dln9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="11"}
def validate_input(value):
    return len(value) > 0

def node_a(state: State):
    # ❌ Bad: passing a function to interrupt
    # The function cannot be serialized
    response = interrupt({
        "question": "What's your name?",
        "validator": validate_input  # This will fail
    })
    return {"name": response}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_2ln9crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_eln9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="14"}
class DataProcessor:
    def __init__(self, config):
        self.config = config

def node_a(state: State):
    processor = DataProcessor({"mode": "strict"})

    # ❌ Bad: passing a class instance to interrupt
    # The instance cannot be serialized
    response = interrupt({
        "question": "Enter data to process",
        "processor": processor  # This will fail
    })
    return {"result": response}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::
:::::::::::::::
::::::::::::::::::::::::::

### [](#side-effects-called-before-interrupt-must-be-idempotent){.anchor-link aria-label="Navigate to header: Side effects called before interrupt must be idempotent"}[Side effects called before `interrupt` must be idempotent]{#_R_5p9crmhld74t9_ .cursor-pointer} {#side-effects-called-before-interrupt-must-be-idempotent .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_5p9crmhld74t9_"}

[Because interrupts work by re-running the nodes they were called from,
side effects called before
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} should (ideally) be idempotent. For
context, idempotency means that the same operation can be applied
multiple times without changing the result beyond the initial
execution.]{data-as="p"} [As an example, you might have an API call to
update a record inside of a node. If
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} is called after that call is made, it
will be re-run multiple times when the node is resumed, potentially
overwriting the initial update or creating duplicate
records.]{data-as="p"}

- ✅ Use idempotent operations before
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"}
- ✅ Place side effects after
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} calls
- ✅ Separate side effects into separate nodes when possible
- ✅ After a long interrupt, re-read external state (price, inventory,
  policy) before the mutating side effect. Do not assume the pre-pause
  world is still valid.

[In the post-approval examples below, side effects run only when
approval succeeds. If a node fails after committing a side effect but
before completing, retrying the node can repeat the effect. Use
idempotent operations or deduplicate writes in the external
system.]{data-as="p"}

::::::::::::::::::::::::::::::::: {.code-group .p-0.5 .mt-5 .mb-8 .flex .flex-col .not-prose .relative .rounded-2xl .border .border-gray-950/10 .dark:border-white/10 .min-w-0 .bg-gray-50 .dark:bg-white/5 .dark:codeblock-dark .text-gray-950 .dark:text-gray-50 .codeblock-light orientation="horizontal" activation-direction="none"}
::::::::::::: {.flex .items-center .justify-between .gap-2 .relative .pr-2.5 component-part="code-group-tab-bar"}
:::::::::: {.min-w-0 .flex-1 .w-0 .rounded-tl-xl role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area"}
::::::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1e39crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
:::::::: {role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::::::: {.text-xs .leading-6 .gap-1 .flex orientation="horizontal" activation-direction="none" role="tablist" aria-label="Code examples"}
::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Idempotent operations
:::

::: {.absolute .-bottom-1.5 .left-0 .right-0 .h-0.5 .rounded-full .bg-primary .dark:bg-primary-light .peer-empty/title:hidden}
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Side effects after interrupt
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Separating into different nodes
:::
:::::::
::::::::
:::::::::
::::::::::

:::: {.flex .items-center .justify-end .shrink-0 .gap-1.5}
::: {#base-ui-_R_fee39crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
:::::::::::::

::::::::::::::::::::: {.flex .flex-1 .overflow-hidden}
:::::::: {#base-ui-_R_1m39crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! orientation="horizontal" activation-direction="none" role="tabpanel" tabindex="0" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_dm39crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="11"}
def node_a(state: State):
    # ✅ Good: using upsert operation which is idempotent
    # Running this multiple times will have the same result
    db.upsert_user(
        user_id=state["user_id"],
        status="pending_approval"
    )

    approved = interrupt("Approve this change?")

    return {"approved": approved}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_2m39crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_em39crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="12"}
def node_a(state: State):
    # ✅ Good: placing side effect after the interrupt
    # Approval gates this side effect; retries still need idempotency
    approved = interrupt("Approve this change?")

    if approved:
        db.create_audit_log(
            user_id=state["user_id"],
            action="approved"
        )

    return {"approved": approved}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_3m39crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_fm39crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="16"}
def approval_node(state: State):
    # ✅ Good: only handling the interrupt in this node
    approved = interrupt("Approve this change?")

    return {"approved": approved}

def notification_node(state: State):
    # ✅ Good: side effect happens in a separate node
    # Approval gates this side effect; retries still need idempotency
    if (state.approved):
        send_notification(
            user_id=state["user_id"],
            status="approved"
        )

    return state
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::
:::::::::::::::::::::
:::::::::::::::::::::::::::::::::

- 🔴 Do not perform non-idempotent operations before
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"}
- 🔴 Do not create new records without checking if they exist

:::::::::::::::::::::::::: {.code-group .p-0.5 .mt-5 .mb-8 .flex .flex-col .not-prose .relative .rounded-2xl .border .border-gray-950/10 .dark:border-white/10 .min-w-0 .bg-gray-50 .dark:bg-white/5 .dark:codeblock-dark .text-gray-950 .dark:text-gray-50 .codeblock-light orientation="horizontal" activation-direction="none"}
:::::::::::: {.flex .items-center .justify-between .gap-2 .relative .pr-2.5 component-part="code-group-tab-bar"}
::::::::: {.min-w-0 .flex-1 .w-0 .rounded-tl-xl role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area"}
:::::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1e79crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::::::: {role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
:::::: {.text-xs .leading-6 .gap-1 .flex orientation="horizontal" activation-direction="none" role="tablist" aria-label="Code examples"}
::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Creating records
:::

::: {.absolute .-bottom-1.5 .left-0 .right-0 .h-0.5 .rounded-full .bg-primary .dark:bg-primary-light .peer-empty/title:hidden}
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Appending to lists
:::
::::::
:::::::
::::::::
:::::::::

:::: {.flex .items-center .justify-end .shrink-0 .gap-1.5}
::: {#base-ui-_R_fee79crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::::::::

::::::::::::::: {.flex .flex-1 .overflow-hidden}
:::::::: {#base-ui-_R_1m79crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! orientation="horizontal" activation-direction="none" role="tabpanel" tabindex="0" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_dm79crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="12"}
def node_a(state: State):
    # ❌ Bad: creating a new record before interrupt
    # This will create duplicate records on each resume
    audit_id = db.create_audit_log({
        "user_id": state["user_id"],
        "action": "pending_approval",
        "timestamp": datetime.now()
    })

    approved = interrupt("Approve this change?")

    return {"approved": approved, "audit_id": audit_id}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_2m79crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_em79crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="8"}
def node_a(state: State):
    # ❌ Bad: appending to a list before interrupt
    # This will add duplicate entries on each resume
    db.append_to_history(state["user_id"], "approval_requested")

    approved = interrupt("Approve this change?")

    return {"approved": approved}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::
:::::::::::::::
::::::::::::::::::::::::::

### [](#when-approval-lives-outside-the-graph){.anchor-link aria-label="Navigate to header: When approval lives outside the graph"}[When approval lives outside the graph]{#_R_699crmhld74t9_ .cursor-pointer} {#when-approval-lives-outside-the-graph .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_699crmhld74t9_"}

[Some workflows use an external system for approval and job execution.
In that case, treat the resume value as acknowledgement that the
operator returned, not as the approval decision itself.]{data-as="p"}

- Submit the governed job in one node and checkpoint its identifier
  before a separate interrupt.
- On resume, observe that job's status in the external system. If
  approval is still pending, call
  [`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
  target="_blank" rel="noreferrer"} again instead of submitting a new
  job.
- If permission can change during the pause, confirm it is still granted
  before performing the approved action. If revocation must take effect
  immediately, enforce that check where the effect is committed.
- If the request changes, submit a new governed job instead of rewriting
  the original through the resume payload.

## [](#using-with-subgraphs-called-as-functions){.anchor-link aria-label="Navigate to header: Using with subgraphs called as functions"}[Using with subgraphs called as functions]{#_R_6f9crmhld74t9_ .cursor-pointer} {#using-with-subgraphs-called-as-functions .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_6f9crmhld74t9_"}

[When invoking a subgraph within a node, the parent graph will resume
execution from the **beginning of the node** where the subgraph was
invoked and the
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} was triggered. Similarly, the
**subgraph** will also resume from the beginning of the node where
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} was called.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="11" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uej9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1mj9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="11"}
def node_in_parent_graph(state: State):
    some_code()  # <-- This will re-execute when resumed
    # Invoke a subgraph as a function.
    # The subgraph contains an `interrupt` call.
    subgraph_result = subgraph.invoke(some_input)
    # ...

def node_in_subgraph(state: State):
    some_other_code()  # <-- This will also re-execute when resumed
    result = interrupt("What's your name?")
    # ...
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

## [](#debugging-with-interrupts){.anchor-link aria-label="Navigate to header: Debugging with interrupts"}[Debugging with interrupts]{#_R_6l9crmhld74t9_ .cursor-pointer} {#debugging-with-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_6l9crmhld74t9_"}

[To debug and test a graph, you can use static interrupts as breakpoints
to step through the graph execution one node at a time. Static
interrupts are triggered at defined points either before or after a node
executes. You can set these by specifying `interrupt_before` and
`interrupt_after` when compiling the graph.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-blue-200 .bg-blue-50 .dark:border-blue-900 .dark:bg-blue-600/20 role="note" aria-label="Note" callout-type="note"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCB0ZXh0LWJsdWUtODAwIGRhcms6dGV4dC1ibHVlLTMwMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhbGxvdXROb3RlIiAvPjwvc3ZnPg==){.size-4
.text-blue-800 .dark:text-blue-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-blue-800 .dark:text-blue-300 component-part="callout-content"}
[Static interrupts are **not** recommended for human-in-the-loop
workflows. Use the
[`interrupt`](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} function instead.]{data-as="p"}
:::
:::::

:::::::::::::::::::::: {.tabs .tabs .tab-container}
- :::: {#at-compile-time}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-primary .dark:text-primary-light .border-current component-part="tab-button" active="true" testid="tab-At compile time"}
  At compile time
  :::
  ::::

- :::: {#at-run-time}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-gray-900 .border-transparent .hover:border-gray-300 .dark:text-gray-200 .dark:hover:border-gray-700 component-part="tab-button" active="false" testid="tab-At run time"}
  At run time
  :::
  ::::

::::::::::::::::::::: {}
::::::::::: {#panel-at-compile-time-0 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! role="tabpanel" aria-labelledby="at-compile-time" tabindex="0" component-part="tab-content"}
:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="18" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_3slmr9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_35mr9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="18"}
graph = builder.compile(
    interrupt_before=["node_a"],
    interrupt_after=["node_b", "node_c"],
    checkpointer=checkpointer,
)

# Pass a thread ID to the graph
config = {
    "configurable": {
        "thread_id": "some_thread"
    }
}

# Run the graph until the breakpoint
graph.invoke(inputs, config=config)

# Resume the graph
graph.invoke(None, config=config)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

1.  The breakpoints are set during `compile` time.
2.  `interrupt_before` specifies the nodes where execution should pause
    before the node is executed.
3.  `interrupt_after` specifies the nodes where execution should pause
    after the node is executed.
4.  A checkpointer is required to enable breakpoints.
5.  The graph is run until the first breakpoint is hit.
6.  The graph is resumed by passing in `None` for the input. This will
    run the graph until the next breakpoint is hit.
:::::::::::

::::::::::: {#panel-at-run-time-1 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! .hidden role="tabpanel" aria-labelledby="at-run-time" tabindex="0" component-part="tab-content"}
:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="21" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_3smmr9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_36mr9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="21"}
config = {
    "configurable": {
        "thread_id": "some_thread"
    }
}

# Run the graph until the breakpoint
graph.invoke(
    inputs,
    interrupt_before=["node_a"],
    interrupt_after=["node_b", "node_c"],
    config=config,
)

# Resume the graph. Pass the same interrupt settings again.
graph.invoke(
    None,
    interrupt_before=["node_a"],
    interrupt_after=["node_b", "node_c"],
    config=config,
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

1.  Pass `interrupt_before` and `interrupt_after` on each `invoke` call.
    These are run-time settings and do not persist across invocations.
2.  `interrupt_before` specifies the nodes where execution should pause
    before the node is executed.
3.  `interrupt_after` specifies the nodes where execution should pause
    after the node is executed.
4.  The graph is run until the first breakpoint is hit.
5.  Resume by passing `None` for the input and the same interrupt
    settings. The graph runs until the next breakpoint. If you omit the
    interrupt settings on resume, execution continues without those
    breakpoints.
:::::::::::
:::::::::::::::::::::
::::::::::::::::::::::

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-green-200 .bg-green-50 .dark:border-green-900 .dark:bg-green-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Tip" callout-type="tip"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNC41IHRleHQtZ3JlZW4tODAwIGRhcms6dGV4dC1ncmVlbi0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0VGlwIiAvPjwvc3ZnPg==){.size-4.5
.text-green-800 .dark:text-green-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-green-800 .dark:text-green-300 component-part="callout-content"}
[To debug your interrupts, use
[LangSmith](/langsmith/observability){.link}.]{data-as="p"}
:::
:::::

### [](#using-langsmith-studio){.anchor-link aria-label="Navigate to header: Using LangSmith Studio"}[Using LangSmith Studio]{#_R_6v9crmhld74t9_ .cursor-pointer} {#using-langsmith-studio .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_6v9crmhld74t9_"}

[You can use [LangSmith Studio](/langsmith/studio){.link} to set static
interrupts in your graph in the UI before running the graph. You can
also use the UI to inspect the graph state at any point in the
execution.]{data-as="p"}
[[![image](https://mintcdn.com/langchain-5e9cc07a/dL5Sn6Cmy9pwtY0V/oss/images/static-interrupt.png?fit=max&auto=format&n=dL5Sn6Cmy9pwtY0V&q=85&s=5aa4e7cea2ab147cef5b4e210dd6c4a1){.object-contain
path="oss/images/static-interrupt.png" width="1252" height="1040"
decoding="async" sizes="(max-width: 1024px) 100vw, 704px"
srcset="https://mintcdn.com/langchain-5e9cc07a/dL5Sn6Cmy9pwtY0V/oss/images/static-interrupt.png?w=280&fit=max&auto=format&n=dL5Sn6Cmy9pwtY0V&q=85&s=52d02b507d0a6a879f7fb88d9c6767d0 280w, https://mintcdn.com/langchain-5e9cc07a/dL5Sn6Cmy9pwtY0V/oss/images/static-interrupt.png?w=560&fit=max&auto=format&n=dL5Sn6Cmy9pwtY0V&q=85&s=e363cd4980edff9bab422f4f1c0ee3c8 560w, https://mintcdn.com/langchain-5e9cc07a/dL5Sn6Cmy9pwtY0V/oss/images/static-interrupt.png?w=840&fit=max&auto=format&n=dL5Sn6Cmy9pwtY0V&q=85&s=49d26a3641953c23ef3fbc51e828c305 840w, https://mintcdn.com/langchain-5e9cc07a/dL5Sn6Cmy9pwtY0V/oss/images/static-interrupt.png?w=1100&fit=max&auto=format&n=dL5Sn6Cmy9pwtY0V&q=85&s=2dba15683b3baa1a61bc3bcada35ae1e 1100w, https://mintcdn.com/langchain-5e9cc07a/dL5Sn6Cmy9pwtY0V/oss/images/static-interrupt.png?w=1650&fit=max&auto=format&n=dL5Sn6Cmy9pwtY0V&q=85&s=9f9a2c0f2631c0e69cd248f6319933fe 1650w, https://mintcdn.com/langchain-5e9cc07a/dL5Sn6Cmy9pwtY0V/oss/images/static-interrupt.png?w=2500&fit=max&auto=format&n=dL5Sn6Cmy9pwtY0V&q=85&s=5a46b765b436ab5d0dc2f41c01ffad80 2500w"
optimize="true"
style="aspect-ratio:1252 / 1040"}]{.contents}]{.zoom-image-trigger
.contents .cursor-zoom-in ramka-trigger=""}

![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTQgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1FeHBhbmQiIC8+PC9zdmc+){.size-4
.shrink-0}

------------------------------------------------------------------------

::::::::: source-links
::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-zinc-500/20 .bg-zinc-50/50 .dark:border-zinc-500/30 .dark:bg-zinc-500/10 callout-type="callout"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIGJnLWdyYXktODAwIGRhcms6YmctZ3JheS0xMDAgc2l6ZS00IG0tMCEgc2hyaW5rLTAiIGFyaWEtaGlkZGVuPSJ0cnVlIiBmb2N1c2FibGU9ImZhbHNlIiBzdHlsZT0iLXdlYmtpdC1tYXNrLWltYWdlOnVybCgmcXVvdDtodHRwczovL2QzZ2syYzV4aW0xamUyLmNsb3VkZnJvbnQubmV0L3RhYmxlci92My40NC4wL291dGxpbmUvdGVybWluYWwtMi5zdmcmcXVvdDspOy13ZWJraXQtbWFzay1yZXBlYXQ6bm8tcmVwZWF0Oy13ZWJraXQtbWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL3Rlcm1pbmFsLTIuc3ZnJnF1b3Q7KTttYXNrLXJlcGVhdDpuby1yZXBlYXQ7bWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1zaXplOjEwMCUiPjwvc3ZnPg==){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .bg-gray-800 .dark:bg-gray-100
.size-4 .m-0! .shrink-0}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-zinc-900 .dark:text-zinc-200 component-part="callout-content"}
[[Connect these docs](/use-these-docs){.link} to your agent of choice
via MCP for real-time answers.]{data-as="p"}
:::
:::::

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-zinc-500/20 .bg-zinc-50/50 .dark:border-zinc-500/30 .dark:bg-zinc-500/10 callout-type="callout"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iZm9yY2VkLWNvbG9yczpmb3JjZWQtY29sb3ItYWRqdXN0LW5vbmUgZm9yY2VkLWNvbG9yczpiZy1bY29sb3I6Q2FudmFzVGV4dF0hIGJnLWdyYXktODAwIGRhcms6YmctZ3JheS0xMDAgc2l6ZS00IG0tMCEgc2hyaW5rLTAiIGFyaWEtaGlkZGVuPSJ0cnVlIiBmb2N1c2FibGU9ImZhbHNlIiBzdHlsZT0iLXdlYmtpdC1tYXNrLWltYWdlOnVybCgmcXVvdDtodHRwczovL2QzZ2syYzV4aW0xamUyLmNsb3VkZnJvbnQubmV0L3RhYmxlci92My40NC4wL291dGxpbmUvZWRpdC5zdmcmcXVvdDspOy13ZWJraXQtbWFzay1yZXBlYXQ6bm8tcmVwZWF0Oy13ZWJraXQtbWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1pbWFnZTp1cmwoJnF1b3Q7aHR0cHM6Ly9kM2drMmM1eGltMWplMi5jbG91ZGZyb250Lm5ldC90YWJsZXIvdjMuNDQuMC9vdXRsaW5lL2VkaXQuc3ZnJnF1b3Q7KTttYXNrLXJlcGVhdDpuby1yZXBlYXQ7bWFzay1wb3NpdGlvbjpjZW50ZXI7bWFzay1zaXplOjEwMCUiPjwvc3ZnPg==){.forced-colors:forced-color-adjust-none
.forced-colors:bg-[color:CanvasText]! .bg-gray-800 .dark:bg-gray-100
.size-4 .m-0! .shrink-0}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-zinc-900 .dark:text-zinc-200 component-part="callout-content"}
[[Edit this page on
GitHub](https://github.com/langchain-ai/docs/edit/main/src/oss/langgraph/interrupts.mdx){.link
target="_blank" rel="noreferrer"} or [file an
issue](https://github.com/langchain-ai/docs/issues/new/choose){.link
target="_blank" rel="noreferrer"}.]{data-as="p"}
:::
:::::
:::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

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

[](/oss/python/langgraph/streaming){.group .flex .items-center .min-w-0
.focus-visible:outline-2 .focus-visible:outline-offset-2
.focus-visible:outline-primary .dark:focus-visible:outline-primary-light
.border .border-gray-200/70 .dark:border-gray-800/70 .rounded-xl .py-3
.px-4 .hover:border-gray-300 .dark:hover:border-gray-700 .justify-start
.pagination-prev rel="prev" component-part="pagination-prev"}

::::: {.space-y-1 .min-w-0 .max-w-full}
::: {.truncate .font-medium .text-gray-900 .dark:text-gray-200 component-part="pagination-title"}
Streaming
:::

::: {.flex .items-center .text-sm .text-gray-500 .dark:text-gray-400 .group-hover:text-gray-600 .dark:group-hover:text-gray-300 .gap-x-1}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTIuNSBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGRhcms6dGV4dC1ncmF5LTYwMCBncm91cC1ob3Zlcjp0ZXh0LWdyYXktNTAwIGRhcms6Z3JvdXAtaG92ZXI6dGV4dC1ncmF5LTUwMCIgZGF0YS1jb21wb25lbnQtcGFydD0icGFnaW5hdGlvbi1jaGV2cm9uIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2hldnJvbkxlZnQiIC8+PC9zdmc+){.size-2.5
.shrink-0 .text-gray-400 .dark:text-gray-600 .group-hover:text-gray-500
.dark:group-hover:text-gray-500}[Previous]{.font-medium
component-part="pagination-label"}
:::
:::::

[](/oss/python/langgraph/use-time-travel){.group .flex .items-center
.min-w-0 .focus-visible:outline-2 .focus-visible:outline-offset-2
.focus-visible:outline-primary .dark:focus-visible:outline-primary-light
.border .border-gray-200/70 .dark:border-gray-800/70 .rounded-xl .py-3
.px-4 .hover:border-gray-300 .dark:hover:border-gray-700 .justify-end
.pagination-next rel="next" component-part="pagination-next"}

::::: {.space-y-1 .min-w-0 .max-w-full}
::: {.truncate .font-medium .text-gray-900 .dark:text-gray-200 .text-right component-part="pagination-title"}
Use time-travel
:::

::: {.flex .items-center .text-sm .text-gray-500 .dark:text-gray-400 .group-hover:text-gray-600 .dark:group-hover:text-gray-300 .gap-x-1 .flex-row-reverse}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTIuNSBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGRhcms6dGV4dC1ncmF5LTYwMCBncm91cC1ob3Zlcjp0ZXh0LWdyYXktNTAwIGRhcms6Z3JvdXAtaG92ZXI6dGV4dC1ncmF5LTUwMCIgZGF0YS1jb21wb25lbnQtcGFydD0icGFnaW5hdGlvbi1jaGV2cm9uIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2hldnJvblJpZ2h0IiAvPjwvc3ZnPg==){.size-2.5
.shrink-0 .text-gray-400 .dark:text-gray-600 .group-hover:text-gray-500
.dark:group-hover:text-gray-500}[Next]{.font-medium
component-part="pagination-label"}
:::
:::::

::::::: {.left-0 .right-0 .sticky .bottom-0 .w-full .overflow-hidden .z-20 .pointer-events-none .print:hidden .invisible assistant-bar="" aria-hidden="true" inert=""}
:::::: {.chat-assistant-floating-input .w-full .group/assistant-bar .relative .before:content-[\"\"] .before:absolute .before:left-0 .before:right-0 .before:top-[calc(50%-0.5rem)] .sm:before:top-[calc(50%-0.75rem)] .before:h-[200px] .before:bg-background-light .dark:before:bg-background-dark .translate-y-0 .opacity-100}
::::: {.relative .pb-4 .sm:pb-6}
:::: {.flex .flex-col .w-full .pointer-events-auto .bg-background-light .dark:bg-background-dark .border .border-gray-200 .dark:border-white/10 .focus-within:border-primary .dark:focus-within:border-primary-light .transition-colors .cursor-pointer .rounded-full .shadow-none .py-2 .px-2}
::: {.relative .flex .items-end}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTIuNSBzaHJpbmstMCB0ZXh0LXdoaXRlIGRhcms6dGV4dC13aGl0ZSI+PHVzZSBocmVmPSIjbWktbWludC0xLVNlbmQiIC8+PC9zdmc+){.size-2.5
.shrink-0 .text-white .dark:text-white}
:::
::::
:::::
::::::
:::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
