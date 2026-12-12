:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content-container .px-5 .lg:pr-10 .lg:pl-[5.5rem] .lg:pt-10 .mx-auto .max-w-6xl .flex .flex-row-reverse .gap-x-12 .w-full .pt-36 .[[data-banner-state=visible]_&]:pt-[calc(10rem+var(--banner-height,2.5rem))] .[[data-banner-state=visible]_&]:lg:pt-10 role="main"}
::::::: {#content-side-layout .hidden .xl:flex .self-start .sticky .xl:flex-col .max-w-[28rem] .z-21 .h-[calc(100vh-9.5rem)] .top-[9.5rem] .[[data-banner-state=visible]_&]:h-[calc(100vh-15rem)] .[[data-banner-state=visible]_&]:top-[12rem] layout-item="side-panel"}
:::::: {#table-of-contents-layout .z-10 .hidden .xl:flex .box-border .max-h-full .pl-10 .w-[19rem] layout-item="toc"}
::::: {#table-of-contents .min-w-0 .text-gray-600 .text-sm .leading-6 .w-[16.5rem] .-mt-10 .group/toc role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area" layout-item="toc-content" shell="panel" marker="rail" look="default"}
:::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .pt-10 .pb-4 .base-ui-disable-scrollbar data-id="base-ui-_R_armhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
::: {.min-w-0! .w-full .space-y-2 role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
## ![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTMgc2hyaW5rLTAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1UYWJsZU9mQ29udGVudHMiIC8+PC9zdmc+){.size-3 .shrink-0}On this page {#_R_2rmhld74t9_ layout-item="toc-title"}

[Back to top]{#_R_2rmhld74t9H1_ hidden=""}

- [Interrupt decision
  types](#interrupt-decision-types){layout-item="toc-item-link"}
- [Configuring
  interrupts](#configuring-interrupts){layout-item="toc-item-link"}
- [Conditional
  interrupts](#conditional-interrupts){layout-item="toc-item-link"}
- [Set the interrupt
  mode](#set-the-interrupt-mode){layout-item="toc-item-link"}
- [Pause once per tool
  call](#pause-once-per-tool-call){layout-item="toc-item-link"}
  - [Read the
    interrupts](#read-the-interrupts){layout-item="toc-item-link"}
  - [Read the response
    schema](#read-the-response-schema){layout-item="toc-item-link"}
  - [Resume each call by
    ID](#resume-each-call-by-id){layout-item="toc-item-link"}
  - [Correct an invalid
    answer](#correct-an-invalid-answer){layout-item="toc-item-link"}
  - [Order middleware for per-call
    review](#order-middleware-for-per-call-review){layout-item="toc-item-link"}
- [Responding to
  interrupts](#responding-to-interrupts){layout-item="toc-item-link"}
  - [Decision types](#decision-types){layout-item="toc-item-link"}
  - [Multiple
    decisions](#multiple-decisions){layout-item="toc-item-link"}
- [Streaming with
  human-in-the-loop](#streaming-with-human-in-the-loop){layout-item="toc-item-link"}
- [Execution
  lifecycle](#execution-lifecycle){layout-item="toc-item-link"}
- [Custom HITL logic](#custom-hitl-logic){layout-item="toc-item-link"}
:::
::::
:::::
::::::
:::::::

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content-area .grow .w-full .mx-auto .[contain:inline-size] .xl:w-[calc(100%-28rem)] .max-w-(--content-width,none) layout-item="content"}
::::::::: {#header .header .relative .leading-none .@container/page-header layout-item="page-header"}
:::::: {.mt-0.5 .space-y-2.5}
1.  Advanced usage

::::: {.flex .flex-col .sm:flex-row .items-start .sm:items-center .relative .gap-2 .min-w-0}
# Human-in-the-loop {#page-title .text-3xl .sm:text-4xl .text-gray-900 .tracking-tight .dark:text-gray-200 .[overflow-wrap:anywhere] .break-all .font-semibold}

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

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content .mdx-content .@container/columns-container .relative .mt-8 .prose .prose-gray .dark:prose-invert .[contain:inline-size] .isolate .empty:hidden .mb-14 page-title="Human-in-the-loop" page-href="/oss/python/langchain/human-in-the-loop"}
[The Human-in-the-Loop (HITL)
[middleware](/oss/python/langchain/middleware/built-in#human-in-the-loop){.link}
lets you add human oversight to agent tool calls. When a model proposes
an action that might require review---for example, writing to a file or
executing SQL---the middleware can pause execution and wait for a
decision.]{data-as="p"} [It does this by checking each tool call against
a configurable policy. If intervention is needed, the middleware issues
an
[interrupt](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} that halts execution. The graph state
is saved using LangGraph's [persistence
layer](/oss/python/langgraph/persistence){.link}, so execution can pause
safely and resume later.]{data-as="p"} [A human decision then determines
what happens next: the action can be approved as-is (`approve`),
modified before running (`edit`), rejected with feedback (`reject`), or
responded to directly (`respond`) for "ask user" style
tools.]{data-as="p"}

## [](#interrupt-decision-types){.anchor-link aria-label="Navigate to header: Interrupt decision types"}[Interrupt decision types]{#_R_79crmhld74t9_ .cursor-pointer} {#interrupt-decision-types .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_79crmhld74t9_"}

[The
[middleware](/oss/python/langchain/middleware/built-in#human-in-the-loop){.link}
defines four built-in ways a human can respond to an
interrupt:]{data-as="p"}

:::::: {.min-w-0 .[--page-padding:20px] .flex .w-[calc(100%+(var(--page-padding)*2))] .my-[1em] .py-[1em] .-mx-(--page-padding) .max-w-none .[contain:inline-size] role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area" table-wrapper="true"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_b9crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport" role="region" aria-label="Scrollable table"}
:::: {.flex role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.px-(--page-padding) .grow .max-w-none .table}
  Decision Type   Description                                                                                                       Example Use Case
  --------------- ----------------------------------------------------------------------------------------------------------------- ---------------------------------------------------
  ✅ `approve`    Execute the tool with the original arguments as proposed by the agent.                                            Send an email draft exactly as written
  ✏️ `edit`       Modify the tool arguments before execution.                                                                       Change the recipient before sending an email
  ❌ `reject`     Skip executing this tool call entirely and return rejection feedback to the agent.                                Deny file deletion and explain why
  💬 `respond`    Return the human's message directly as a synthetic tool result, skipping execution, for "ask user" style tools.   Answer an `"ask_user"` prompt with a direct reply
:::
::::
:::::
::::::

[The available decision types for each tool depend on the policy you
configure in `interrupt_on`.]{data-as="p"} [When multiple tool calls are
paused at the same time, each action requires a separate
decision.]{data-as="p"} [In the default batched mode, provide decisions
in the same order as the actions appear in the interrupt request. In
[per-call mode](#pause-once-per-tool-call){.link}, each tool call has
its own interrupt and takes one decision.]{data-as="p"} [Use `reject`
when the human is denying the requested action. Use `respond` only when
the human is acting as the tool, such as answering an `ask_user` prompt.
Do not use `respond` to deny side-effecting tools, because its message
is treated as a successful tool result.]{data-as="p"} [For `reject` and
`respond`, the middleware creates the tool message itself, because the
tool does not run. It marks that message with [notification
metadata](/oss/python/langchain/messages#notifications){.link}: the
`source` is `hitl_interrupt_decision` and `data` holds the `decision`.
Tool output after `approve` or `edit` is not marked.]{data-as="p"} [To
tell these messages apart from real tool output in your frontend, read
the metadata with `get_notification_metadata`.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-blue-200 .bg-blue-50 .dark:border-blue-900 .dark:bg-blue-600/20 role="note" aria-label="Note" callout-type="note"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCB0ZXh0LWJsdWUtODAwIGRhcms6dGV4dC1ibHVlLTMwMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhbGxvdXROb3RlIiAvPjwvc3ZnPg==){.size-4
.text-blue-800 .dark:text-blue-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-blue-800 .dark:text-blue-300 component-part="callout-content"}
[Marking these tool messages requires `langchain>=1.5.2`.]{data-as="p"}
:::
:::::

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-green-200 .bg-green-50 .dark:border-green-900 .dark:bg-green-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Tip" callout-type="tip"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNC41IHRleHQtZ3JlZW4tODAwIGRhcms6dGV4dC1ncmVlbi0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0VGlwIiAvPjwvc3ZnPg==){.size-4.5
.text-green-800 .dark:text-green-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-green-800 .dark:text-green-300 component-part="callout-content"}
[When **editing** tool arguments, make changes conservatively.
Significant modifications to the original arguments may cause the model
to re-evaluate its approach and potentially execute the tool multiple
times or take unexpected actions.]{data-as="p"}
:::
:::::

## [](#configuring-interrupts){.anchor-link aria-label="Navigate to header: Configuring interrupts"}[Configuring interrupts]{#_R_t9crmhld74t9_ .cursor-pointer} {#configuring-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_t9crmhld74t9_"}

[To use HITL, add the
[middleware](/oss/python/langchain/middleware/built-in#human-in-the-loop){.link}
to the agent's `middleware` list when creating the agent.]{data-as="p"}
[You configure it with a mapping of tool actions to the decision types
that are allowed for each action. The middleware will interrupt
execution when a tool call matches an action in the
mapping.]{data-as="p"} [This example uses the default batched mode. To
pause once per tool call, see [Set the interrupt
mode](#set-the-interrupt-mode){.link}.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="25" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u959crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1h59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="25"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware 
from langgraph.checkpoint.memory import InMemorySaver 


agent = create_agent(
    model="gpt-6.1-sol",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,  # All decisions (approve, edit, reject, respond) allowed
                "execute_sql": {"allowed_decisions": ["approve", "reject"]},  # No editing allowed
                "read_data": False, # Safe operation, no approval needed
            },
            # Prefix for interrupt messages - combined with tool name and args to form the full message
            # e.g., "Tool execution pending approval: execute_sql with query='DELETE FROM...'"
            # Individual tools can override this by specifying a "description" in their interrupt config
            description_prefix="Tool execution pending approval",
        ),
    ],
    # Human-in-the-loop requires checkpointing to handle interrupts.
    # In production, use a persistent checkpointer like AsyncPostgresSaver or MongoDBSaver.
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-neutral-200 .bg-neutral-50 .dark:border-neutral-700 .dark:bg-white/10 role="note" aria-label="Info" callout-type="info"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9ImZsZXgtbm9uZSBzaXplLTUgdGV4dC1uZXV0cmFsLTgwMCBkYXJrOnRleHQtbmV1dHJhbC0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0SW5mbyIgLz48L3N2Zz4=){.flex-none
.size-5 .text-neutral-800 .dark:text-neutral-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-neutral-800 .dark:text-neutral-300 component-part="callout-content"}
[You must configure a checkpointer to persist the graph state across
interrupts. In production, use a persistent checkpointer like
[`AsyncPostgresSaver`](https://reference.langchain.com/python/langgraph/checkpoints/#langgraph.checkpoint.postgres.aio.AsyncPostgresSaver){.link
target="_blank" rel="noreferrer"} or
[`MongoDBSaver`](https://pypi.org/project/langgraph-checkpoint-mongodb/){.link
target="_blank" rel="noreferrer"}. For testing or prototyping, use
[`InMemorySaver`](https://reference.langchain.com/python/langgraph/checkpoints/#langgraph.checkpoint.memory.InMemorySaver){.link
target="_blank" rel="noreferrer"}.]{data-as="p"}[When invoking the
agent, pass a `config` that includes the **thread ID** to associate
execution with a conversation thread. See the [LangGraph interrupts
documentation](/oss/python/langgraph/interrupts){.link} for
details.]{data-as="p"}
:::
:::::

::: {#configuration-options .absolute .top-[-8rem] .[[data-banner-state=visible]_&]:top-[-10.5rem]}
:::

::: {.flex .size-4 .shrink-0 .items-center .justify-center component-part="accordion-caret-right"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtMyBzaHJpbmstMCB0ZXh0LWdyYXktNjAwIHRyYW5zaXRpb24tdHJhbnNmb3JtIGR1cmF0aW9uLTIwMCBkYXJrOnRleHQtZ3JheS00MDAgLXJvdGF0ZS05MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhcmV0RG93biIgLz48L3N2Zz4=){.size-3
.shrink-0 .text-gray-600 .transition-transform .duration-200
.dark:text-gray-400 .-rotate-90}
:::

::: {.leading-tight .text-left .w-full .min-w-0 contenteditable="false" component-part="accordion-title-container"}
Configuration options
:::

::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#configuration-options-accordion-children .px-5 .pb-3.5 .prose .prose-gray .dark:prose-invert .overflow-x-auto .cursor-default role="region" aria-labelledby="configuration-options-accordion-title" component-part="accordion-content"}
:::::::::: {.field .pt-2.5 .pb-5 .my-2.5 .border-gray-50 .dark:border-gray-800/50 .border-b}
:::::::: {#param-interrupt-on .flex .font-mono .text-sm .group/param-head .param-head .break-all}
[](#param-interrupt-on){.anchor-link
aria-label="Navigate to header: interrupt_on"}[]{.sr-only role="status"}

::::::: {.flex-1 .flex .flex-col .content-start .py-0.5 .mr-5}
:::::: {.flex .items-center .flex-wrap .gap-2}
interrupt_on

::::: {.inline .items-center .gap-2 .text-xs .font-medium .[&_div]:inline .[&_div]:mr-2 .[&_div]:leading-5 component-part="field-meta"}
::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
dict
:::

::: {.px-2 .py-0.5 .rounded-md .bg-red-100/50 .dark:bg-red-400/10 .text-red-600 .dark:text-red-300 .font-medium .whitespace-nowrap component-part="field-required-pill"}
required
:::
:::::
::::::
:::::::
::::::::

::: {.mt-4 .prose-sm .prose-gray .dark:prose-invert .[&_.prose>p:first-child]:mt-0 .[&_.prose>p:last-child]:mb-0 component-part="field-content"}
[Mapping of tool names to approval configs. Values can be `True`
(interrupt with default config), `False` (auto-approve), or an
`InterruptOnConfig` object.]{data-as="p"}
:::
::::::::::

:::::::::: {.field .pt-2.5 .pb-5 .my-2.5 .border-gray-50 .dark:border-gray-800/50 .border-b}
:::::::: {#param-description-prefix .flex .font-mono .text-sm .group/param-head .param-head .break-all}
[](#param-description-prefix){.anchor-link
aria-label="Navigate to header: description_prefix"}[]{.sr-only
role="status"}

::::::: {.flex-1 .flex .flex-col .content-start .py-0.5 .mr-5}
:::::: {.flex .items-center .flex-wrap .gap-2}
description_prefix

::::: {.inline .items-center .gap-2 .text-xs .font-medium .[&_div]:inline .[&_div]:mr-2 .[&_div]:leading-5 component-part="field-meta"}
::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
string
:::

::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
[default:]{.text-stone-400 .dark:text-stone-500}\"Tool execution
requires approval\"
:::
:::::
::::::
:::::::
::::::::

::: {.mt-4 .prose-sm .prose-gray .dark:prose-invert .[&_.prose>p:first-child]:mt-0 .[&_.prose>p:last-child]:mb-0 component-part="field-content"}
[Prefix for action request descriptions]{data-as="p"}
:::
::::::::::

:::::::::: {.field .pt-2.5 .pb-5 .my-2.5 .border-gray-50 .dark:border-gray-800/50 .border-b}
:::::::: {#param-interrupt-mode .flex .font-mono .text-sm .group/param-head .param-head .break-all}
[](#param-interrupt-mode){.anchor-link
aria-label="Navigate to header: interrupt_mode"}[]{.sr-only
role="status"}

::::::: {.flex-1 .flex .flex-col .content-start .py-0.5 .mr-5}
:::::: {.flex .items-center .flex-wrap .gap-2}
interrupt_mode

::::: {.inline .items-center .gap-2 .text-xs .font-medium .[&_div]:inline .[&_div]:mr-2 .[&_div]:leading-5 component-part="field-meta"}
::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
string
:::

::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
[default:]{.text-stone-400 .dark:text-stone-500}\"batched\"
:::
:::::
::::::
:::::::
::::::::

::: {.mt-4 .prose-sm .prose-gray .dark:prose-invert .[&_.prose>p:first-child]:mt-0 .[&_.prose>p:last-child]:mb-0 component-part="field-content"}
[How the agent pauses for review. `"batched"` raises one interrupt per
model turn, answered with an ordered list. `"per_call"` raises one
interrupt per gated call, answered by interrupt ID. `"per_call"`
requires `langchain>=1.4.6`. See [Set the interrupt
mode](#set-the-interrupt-mode){.link}.]{data-as="p"}
:::
::::::::::

::::::::: {.field .pt-2.5 .pb-5 .my-2.5 .border-gray-50 .dark:border-gray-800/50 .border-b}
::::::: {#param-edit-notice .flex .font-mono .text-sm .group/param-head .param-head .break-all}
[](#param-edit-notice){.anchor-link
aria-label="Navigate to header: edit_notice"}[]{.sr-only role="status"}

:::::: {.flex-1 .flex .flex-col .content-start .py-0.5 .mr-5}
::::: {.flex .items-center .flex-wrap .gap-2}
edit_notice

:::: {.inline .items-center .gap-2 .text-xs .font-medium .[&_div]:inline .[&_div]:mr-2 .[&_div]:leading-5 component-part="field-meta"}
::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
string \| None
:::
::::
:::::
::::::
:::::::

::: {.mt-4 .prose-sm .prose-gray .dark:prose-invert .[&_.prose>p:first-child]:mt-0 .[&_.prose>p:last-child]:mb-0 component-part="field-content"}
[Text added before the result of a call that a reviewer replaced with an
`edit` decision, so the model knows the call changed. Defaults to a note
that a human reviewer replaced the call. Pass `None` to add
nothing.]{data-as="p"}
:::
:::::::::

[**`InterruptOnConfig` options:**]{data-as="p"}

::::::::: {.field .pt-2.5 .pb-5 .my-2.5 .border-gray-50 .dark:border-gray-800/50 .border-b}
::::::: {#param-allowed-decisions .flex .font-mono .text-sm .group/param-head .param-head .break-all}
[](#param-allowed-decisions){.anchor-link
aria-label="Navigate to header: allowed_decisions"}[]{.sr-only
role="status"}

:::::: {.flex-1 .flex .flex-col .content-start .py-0.5 .mr-5}
::::: {.flex .items-center .flex-wrap .gap-2}
allowed_decisions

:::: {.inline .items-center .gap-2 .text-xs .font-medium .[&_div]:inline .[&_div]:mr-2 .[&_div]:leading-5 component-part="field-meta"}
::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
list\[string\]
:::
::::
:::::
::::::
:::::::

::: {.mt-4 .prose-sm .prose-gray .dark:prose-invert .[&_.prose>p:first-child]:mt-0 .[&_.prose>p:last-child]:mb-0 component-part="field-content"}
[List of allowed decisions: `'approve'`, `'edit'`, `'reject'`, or
`'respond'`]{data-as="p"}
:::
:::::::::

::::::::: {.field .pt-2.5 .pb-5 .my-2.5 .border-gray-50 .dark:border-gray-800/50 .border-b}
::::::: {#param-description .flex .font-mono .text-sm .group/param-head .param-head .break-all}
[](#param-description){.anchor-link
aria-label="Navigate to header: description"}[]{.sr-only role="status"}

:::::: {.flex-1 .flex .flex-col .content-start .py-0.5 .mr-5}
::::: {.flex .items-center .flex-wrap .gap-2}
description

:::: {.inline .items-center .gap-2 .text-xs .font-medium .[&_div]:inline .[&_div]:mr-2 .[&_div]:leading-5 component-part="field-meta"}
::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
string \| callable
:::
::::
:::::
::::::
:::::::

::: {.mt-4 .prose-sm .prose-gray .dark:prose-invert .[&_.prose>p:first-child]:mt-0 .[&_.prose>p:last-child]:mb-0 component-part="field-content"}
[Static string or callable function for custom description]{data-as="p"}
:::
:::::::::

::::::::: {.field .pt-2.5 .pb-5 .my-2.5 .border-gray-50 .dark:border-gray-800/50 .border-b}
::::::: {#param-when .flex .font-mono .text-sm .group/param-head .param-head .break-all}
[](#param-when){.anchor-link
aria-label="Navigate to header: when"}[]{.sr-only role="status"}

:::::: {.flex-1 .flex .flex-col .content-start .py-0.5 .mr-5}
::::: {.flex .items-center .flex-wrap .gap-2}
when

:::: {.inline .items-center .gap-2 .text-xs .font-medium .[&_div]:inline .[&_div]:mr-2 .[&_div]:leading-5 component-part="field-meta"}
::: {.flex .items-center .gap-1 .rounded-md .bg-stone-100/50 .px-2 .py-0.5 .font-medium .text-stone-600 .dark:bg-white/5 .dark:text-stone-200 .break-all component-part="field-info-pill"}
callable
:::
::::
:::::
::::::
:::::::

::: {.mt-4 .prose-sm .prose-gray .dark:prose-invert .[&_.prose>p:first-child]:mt-0 .[&_.prose>p:last-child]:mb-0 component-part="field-content"}
[Optional predicate that receives a
[ToolCallRequest](https://reference.langchain.com/python/langgraph.prebuilt/tool_node/ToolCallRequest){.link
target="_blank" rel="noreferrer"} and returns `True` to interrupt or
`False` to auto-approve. Use it to gate interrupts on a call's
arguments. Requires `langchain>=1.3.3`.]{data-as="p"}
:::
:::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::

## [](#conditional-interrupts){.anchor-link aria-label="Navigate to header: Conditional interrupts"}[Conditional interrupts]{#_R_1b9crmhld74t9_ .cursor-pointer} {#conditional-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_1b9crmhld74t9_"}

[By default, every tool call listed in `interrupt_on` pauses for review.
To pause only some calls, add a `when` predicate to a tool's
`InterruptOnConfig`. The predicate receives a `ToolCallRequest` and
returns `True` to interrupt or `False` to auto-approve, so you can gate
on the tool's arguments.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-blue-200 .bg-blue-50 .dark:border-blue-900 .dark:bg-blue-600/20 role="note" aria-label="Note" callout-type="note"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCB0ZXh0LWJsdWUtODAwIGRhcms6dGV4dC1ibHVlLTMwMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhbGxvdXROb3RlIiAvPjwvc3ZnPg==){.size-4
.text-blue-800 .dark:text-blue-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-blue-800 .dark:text-blue-300 component-part="callout-content"}
[Conditional interrupts require `langchain>=1.3.3`.]{data-as="p"}
:::
:::::

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="36" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1u9h9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1hh9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="36"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware, ToolCallRequest
from langgraph.checkpoint.memory import InMemorySaver


def writes_outside_workspace(request: ToolCallRequest) -> bool:
    """Pause writes to paths outside the workspace directory."""
    path = request.tool_call["args"].get("path", "")
    return not path.startswith("/workspace/")


def is_write_query(request: ToolCallRequest) -> bool:
    """Pause SQL that isn't a read-only SELECT."""
    query = request.tool_call["args"].get("query", "")
    return not query.lstrip().upper().startswith("SELECT")


agent = create_agent(
    model="gpt-6.1-sol",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": {
                    "allowed_decisions": ["approve", "edit", "reject"],
                    "when": writes_outside_workspace,
                },
                "execute_sql": {
                    "allowed_decisions": ["approve", "reject"],
                    "when": is_write_query,
                },
            },
        ),
    ],
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[When the `when` predicate returns `False`, the call runs without
interrupting. When it returns `True`, or when you omit `when`, the call
pauses as usual. Calls that evaluate to `False` never pause, so a
reviewer only sees the actions that need a decision.]{data-as="p"} [The
predicate runs again when the agent resumes, so it must return the same
result for the same call. If it returns `False` on resume, the tool runs
and the reviewer's answer is ignored, even a `reject`. In batched mode,
if the result changes for only some of the calls, the middleware raises
a `ValueError`.]{data-as="p"}

## [](#set-the-interrupt-mode){.anchor-link aria-label="Navigate to header: Set the interrupt mode"}[Set the interrupt mode]{#_R_1n9crmhld74t9_ .cursor-pointer} {#set-the-interrupt-mode .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_1n9crmhld74t9_"}

[The middleware pauses in one of two modes, set with
`interrupt_mode`:]{data-as="p"}

- **`"per_call"`**: Each tool call that needs review raises its own
  interrupt as it starts. Each interrupt carries a
  [`response_schema`](/oss/python/langgraph/interrupts#define-an-interrupt-response-schema){.link}
  of the answers it accepts. You answer it with one decision, keyed by
  the interrupt ID.
- **`"batched"`** (default): One interrupt per model turn lists every
  call that needs review. You answer with a list of decisions in the
  same order.

[Use per-call mode for new agents. LangChain plans to make it the
default in the next major release. For a side-by-side comparison and the
problems per-call mode solves, see the [human-in-the-loop
overview](/oss/python/concepts/human-in-the-loop){.link}.]{data-as="p"}

## [](#pause-once-per-tool-call){.anchor-link aria-label="Navigate to header: Pause once per tool call"}[Pause once per tool call]{#_R_1v9crmhld74t9_ .cursor-pointer} {#pause-once-per-tool-call .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_1v9crmhld74t9_"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-blue-200 .bg-blue-50 .dark:border-blue-900 .dark:bg-blue-600/20 role="note" aria-label="Note" callout-type="note"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCB0ZXh0LWJsdWUtODAwIGRhcms6dGV4dC1ibHVlLTMwMCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNhbGxvdXROb3RlIiAvPjwvc3ZnPg==){.size-4
.text-blue-800 .dark:text-blue-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-blue-800 .dark:text-blue-300 component-part="callout-content"}
[Per-call interrupts require `langchain>=1.4.6`.]{data-as="p"}
:::
:::::

[Set `interrupt_mode="per_call"` to review each tool call separately.
This agent gates `write_file` and `execute_sql`, and lets `read_data`
run without review:]{data-as="p"}

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.code-group .p-0.5 .mt-5 .mb-8 .flex .flex-col .not-prose .relative .rounded-2xl .border .border-gray-950/10 .dark:border-white/10 .min-w-0 .bg-gray-50 .dark:bg-white/5 .dark:codeblock-dark .text-gray-950 .dark:text-gray-50 .codeblock-light orientation="horizontal" activation-direction="none"}
::::::::::::::::: {.flex .items-center .justify-between .gap-2 .relative .pr-2.5 component-part="code-group-tab-bar"}
:::::::::::::: {.min-w-0 .flex-1 .w-0 .rounded-tl-xl role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px" component-part="scroll-area"}
::::::::::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1a59crmhld74t9_-viewport" tabindex="-1" style="overflow:scroll" component-part="scroll-area-viewport"}
:::::::::::: {role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::::::::::: {.text-xs .leading-6 .gap-1 .flex orientation="horizontal" activation-direction="none" role="tablist" aria-label="Code examples"}
::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Google
:::

::: {.absolute .-bottom-1.5 .left-0 .right-0 .h-0.5 .rounded-full .bg-primary .dark:bg-primary-light .peer-empty/title:hidden}
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
OpenAI
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Anthropic
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
OpenRouter
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Fireworks
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Baseten
:::

::: {.peer/title .flex .items-center .gap-1.5 .px-1.5 .rounded-lg .z-10 .group-focus-visible:outline-1 .group-focus-visible:outline-primary .dark:group-focus-visible:outline-primary-light .group-hover:bg-gray-200/50 .dark:group-hover:bg-gray-700/70 .group-hover:text-primary .dark:group-hover:text-primary-light}
Ollama
:::
:::::::::::
::::::::::::
:::::::::::::
::::::::::::::

:::: {.flex .items-center .justify-end .shrink-0 .gap-1.5}
::: {#base-ui-_R_fea59crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
:::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::: {.flex .flex-1 .overflow-hidden}
:::::::: {#base-ui-_R_1i59crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! orientation="horizontal" activation-direction="none" role="tabpanel" tabindex="0" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_pi59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="39"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    return f"Wrote {len(content)} characters to {path}"


@tool
def execute_sql(query: str) -> str:
    """Run a SQL query."""
    return "Deleted 42 rows"


@tool
def read_data(table: str) -> str:
    """Read rows from a table."""
    return f"3 rows from {table}"


agent = create_agent(
    model="google_genai:gemini-4-hydrogen",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,
                "execute_sql": {"allowed_decisions": ["approve", "reject"]},
                "read_data": False,
            },
            interrupt_mode="per_call",
        ),
    ],
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_2i59crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_qi59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="39"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    return f"Wrote {len(content)} characters to {path}"


@tool
def execute_sql(query: str) -> str:
    """Run a SQL query."""
    return "Deleted 42 rows"


@tool
def read_data(table: str) -> str:
    """Read rows from a table."""
    return f"3 rows from {table}"


agent = create_agent(
    model="openai:gpt-6.1-sol",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,
                "execute_sql": {"allowed_decisions": ["approve", "reject"]},
                "read_data": False,
            },
            interrupt_mode="per_call",
        ),
    ],
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_3i59crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_ri59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="39"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    return f"Wrote {len(content)} characters to {path}"


@tool
def execute_sql(query: str) -> str:
    """Run a SQL query."""
    return "Deleted 42 rows"


@tool
def read_data(table: str) -> str:
    """Read rows from a table."""
    return f"3 rows from {table}"


agent = create_agent(
    model="anthropic:claude-sonnet-5",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,
                "execute_sql": {"allowed_decisions": ["approve", "reject"]},
                "read_data": False,
            },
            interrupt_mode="per_call",
        ),
    ],
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_4i59crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_si59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="39"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    return f"Wrote {len(content)} characters to {path}"


@tool
def execute_sql(query: str) -> str:
    """Run a SQL query."""
    return "Deleted 42 rows"


@tool
def read_data(table: str) -> str:
    """Read rows from a table."""
    return f"3 rows from {table}"


agent = create_agent(
    model="openrouter:z-ai/glm-5.2",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,
                "execute_sql": {"allowed_decisions": ["approve", "reject"]},
                "read_data": False,
            },
            interrupt_mode="per_call",
        ),
    ],
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_5i59crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_ti59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="39"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    return f"Wrote {len(content)} characters to {path}"


@tool
def execute_sql(query: str) -> str:
    """Run a SQL query."""
    return "Deleted 42 rows"


@tool
def read_data(table: str) -> str:
    """Read rows from a table."""
    return f"3 rows from {table}"


agent = create_agent(
    model="fireworks:accounts/fireworks/models/glm-5p2",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,
                "execute_sql": {"allowed_decisions": ["approve", "reject"]},
                "read_data": False,
            },
            interrupt_mode="per_call",
        ),
    ],
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_6i59crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_ui59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="39"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    return f"Wrote {len(content)} characters to {path}"


@tool
def execute_sql(query: str) -> str:
    """Run a SQL query."""
    return "Deleted 42 rows"


@tool
def read_data(table: str) -> str:
    """Read rows from a table."""
    return f"3 rows from {table}"


agent = create_agent(
    model="baseten:zai-org/GLM-5.2",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,
                "execute_sql": {"allowed_decisions": ["approve", "reject"]},
                "read_data": False,
            },
            interrupt_mode="per_call",
        ),
    ],
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::

:::::::: {#base-ui-_R_7i59crmhld74t9_ .w-full .min-w-full .max-w-full .h-full .max-h-full .relative .focus-visible:outline-hidden .before:content-[''] .before:absolute .before:inset-0 .before:z-10 .before:pointer-events-none .before:rounded-xt .focus-visible:before:outline .focus-visible:before:outline-1 .focus-visible:before:-outline-offset-2 .focus-visible:before:outline-primary .dark:focus-visible:before:outline-primary-light .data-hidden:hidden .[&_[data-component-part=code-block-root]]:rounded-xt! data-hidden="" orientation="horizontal" activation-direction="none" hidden="" role="tabpanel" tabindex="0" inert="" index="-1"}
:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:100%;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .base-ui-disable-scrollbar data-id="base-ui-_R_vi59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .flex-none .text-sm .h-full .leading-6 component-part="code-group-tab-content"}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="39"}
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    return f"Wrote {len(content)} characters to {path}"


@tool
def execute_sql(query: str) -> str:
    """Run a SQL query."""
    return "Deleted 42 rows"


@tool
def read_data(table: str) -> str:
    """Read rows from a table."""
    return f"3 rows from {table}"


agent = create_agent(
    model="ollama:north-mini-code-1.0",
    tools=[write_file, execute_sql, read_data],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "write_file": True,
                "execute_sql": {"allowed_decisions": ["approve", "reject"]},
                "read_data": False,
            },
            interrupt_mode="per_call",
        ),
    ],
    checkpointer=InMemorySaver(),
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::
:::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

### [](#read-the-interrupts){.anchor-link aria-label="Navigate to header: Read the interrupts"}[Read the interrupts]{#_R_279crmhld74t9_ .cursor-pointer} {#read-the-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_279crmhld74t9_"}

[When the model calls all three tools in one turn, `read_data` runs
right away. The two gated calls each raise an interrupt:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="12" language="python"}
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
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="12"}
config = {"configurable": {"thread_id": "1"}}
result = agent.invoke(
    {"messages": [{"role": "user", "content": "Archive old orders, then delete them."}]},
    config=config,
    version="v2",
)

# One interrupt per gated tool call, in no fixed order
for interrupt in result.interrupts:
    print(interrupt.value)
# > {'type': 'tool_approval', 'tool_call_id': 'call_write', 'name': 'write_file', 'args': {'path': 'orders_archive.csv', 'content': 'id,total\n1,20\n'}, 'description': "Tool execution requires approval\n\nTool: write_file\nArgs: {'path': 'orders_archive.csv', 'content': 'id,total\\n1,20\\n'}"}
# > {'type': 'tool_approval', 'tool_call_id': 'call_sql', 'name': 'execute_sql', 'args': {'query': "DELETE FROM orders WHERE created_at < '2025-01-01'"}, 'description': 'Tool execution requires approval\n\nTool: execute_sql\nArgs: {\'query\': "DELETE FROM orders WHERE created_at < \'2025-01-01\'"}'}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[Each interrupt value has `type: "tool_approval"`, so a client can tell
it apart from other interrupts. The `tool_call_id`, `name`, and `args`
fields identify the call under review.]{data-as="p"}

### [](#read-the-response-schema){.anchor-link aria-label="Navigate to header: Read the response schema"}[Read the response schema]{#_R_2f9crmhld74t9_ .cursor-pointer} {#read-the-response-schema .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_2f9crmhld74t9_"}

[Each interrupt also carries a `response_schema`: a JSON schema with one
branch per decision the tool allows, matched on the decision's `type`.
The `execute_sql` schema has `approve` and `reject` branches. The
`write_file` schema has all four. For a tool that allows one decision,
`response_schema` is that decision's schema alone, with no
`oneOf`.]{data-as="p"} [Each tab shows one `write_file` branch, an
answer that matches it, and the
[ToolMessage](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage){.link
target="_blank" rel="noreferrer"} the model receives. For readability,
the branches below expand `$ref` definitions in place and omit the
`title` and `description` fields.]{data-as="p"}

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.tabs .tabs .tab-container}
- :::: {#approve}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-primary .dark:text-primary-light .border-current component-part="tab-button" active="true" testid="tab-approve"}
  approve
  :::
  ::::

- :::: {#edit}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-gray-900 .border-transparent .hover:border-gray-300 .dark:text-gray-200 .dark:hover:border-gray-700 component-part="tab-button" active="false" testid="tab-edit"}
  edit
  :::
  ::::

- :::: {#reject}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-gray-900 .border-transparent .hover:border-gray-300 .dark:text-gray-200 .dark:hover:border-gray-700 component-part="tab-button" active="false" testid="tab-reject"}
  reject
  :::
  ::::

- :::: {#respond}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-gray-900 .border-transparent .hover:border-gray-300 .dark:text-gray-200 .dark:hover:border-gray-700 component-part="tab-button" active="false" testid="tab-respond"}
  respond
  :::
  ::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {}
::::::::::::::::::::::::::::::::: {#panel-approve-0 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! role="tabpanel" aria-labelledby="approve" tabindex="0" component-part="tab-content"}
[Run the call as proposed.]{data-as="p"}

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="1" language="json"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Schema branch]{.truncate .min-w-0 title="Schema branch"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uihil9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_chil9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="json" numberoflines="1"}
{"properties": {"type": {"const": "approve", "type": "string"}}, "required": ["type"], "type": "object"}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="1" language="python"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Answer]{.truncate .min-w-0 title="Answer"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uipil9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_cpil9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="1"}
{"type": "approve"}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="2" language="text"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Model receives]{.truncate .min-w-0 title="Model receives"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uj1il9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_d1il9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="text" numberoflines="2"}
Wrote 14 characters to orders_archive.csv
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::
:::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::: {#panel-edit-1 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! .hidden role="tabpanel" aria-labelledby="edit" tabindex="0" component-part="tab-content"}
[Run the call with new arguments. `edited_action.name` must stay
`write_file`, and `edited_action.args` must match `write_file`'s
argument schema. Arguments the tool does not declare are ignored, as
they are when the model sends them.]{data-as="p"}

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="22" language="json"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Schema branch]{.truncate .min-w-0 title="Schema branch"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uiiil9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_ciil9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="json" numberoflines="22"}
{
  "properties": {
    "type": {"const": "edit", "type": "string"},
    "edited_action": {
      "properties": {
        "name": {"const": "write_file", "type": "string"},
        "args": {
          "properties": {
            "path": {"type": "string"},
            "content": {"type": "string"}
          },
          "required": ["path", "content"],
          "type": "object"
        }
      },
      "required": ["name", "args"],
      "type": "object"
    }
  },
  "required": ["type", "edited_action"],
  "type": "object"
}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="7" language="python"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Answer]{.truncate .min-w-0 title="Answer"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uiqil9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_cqil9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="7"}
{
    "type": "edit",
    "edited_action": {
        "name": "write_file",
        "args": {"path": "archive/orders_2024.csv", "content": "id,total\n1,20\n"},
    },
}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::

[The model receives the tool's result after a note that a reviewer
replaced the call. Set `edit_notice` on the middleware to change the
note, or pass `None` to remove it.]{data-as="p"}

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="5" language="text"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Model receives]{.truncate .min-w-0 title="Model receives"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1ujail9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_dail9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="text" numberoflines="5"}
Note: a human reviewer replaced this tool call before it ran. The call recorded in your message is the one you produced, not the one that executed. This was intentional and authorized. Do not re-issue your original call. Executed instead: write_file with arguments {"path": "archive/orders_2024.csv", "content": "id,total\n1,20\n"}.

Tool response:
Wrote 14 characters to archive/orders_2024.csv
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::
:::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::: {#panel-reject-2 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! .hidden role="tabpanel" aria-labelledby="reject" tabindex="0" component-part="tab-content"}
[Skip the call. The `message` is optional and tells the model
why.]{data-as="p"}

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="1" language="json"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Schema branch]{.truncate .min-w-0 title="Schema branch"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uijil9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_cjil9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="json" numberoflines="1"}
{"properties": {"type": {"const": "reject", "type": "string"}, "message": {"type": "string"}}, "required": ["type"], "type": "object"}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="1" language="python"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Answer]{.truncate .min-w-0 title="Answer"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uiril9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_cril9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="1"}
{"type": "reject", "message": "Write to the archive/ folder instead."}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="2" language="text"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Model receives (error status)]{.truncate .min-w-0
title="Model receives (error status)"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uj3il9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_d3il9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="text" numberoflines="2"}
User rejected the tool call for `write_file` with reason: Write to the archive/ folder instead.
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::
:::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::: {#panel-respond-3 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! .hidden role="tabpanel" aria-labelledby="respond" tabindex="0" component-part="tab-content"}
[Skip the call and answer in place of the tool. The `message` is
required. The model receives it as a successful tool result, so use
`reject` to deny a call.]{data-as="p"}

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="1" language="json"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Schema branch]{.truncate .min-w-0 title="Schema branch"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uikil9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_ckil9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="json" numberoflines="1"}
{"properties": {"type": {"const": "respond", "type": "string"}, "message": {"type": "string"}}, "required": ["type", "message"], "type": "object"}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="1" language="python"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Answer]{.truncate .min-w-0 title="Answer"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uisil9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_csil9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="1"}
{"type": "respond", "message": "Saved orders_archive.csv to the shared drive myself."}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::

:::::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .bg-gray-50 .dark:bg-white/5 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .p-0.5 has-header="" numberoflines="2" language="text"}
:::::: {.flex .text-gray-400 .text-xs .rounded-t-[14px] .leading-6 .font-medium .pl-4 .pr-2.5 .py-1 component-part="code-block-header"}
::: {.grow-0 .flex .items-center .gap-1.5 .text-gray-700 .dark:text-gray-300 .min-w-0 component-part="code-block-header-filename"}
[Model receives]{.truncate .min-w-0 title="Model receives"}
:::

:::: {.flex-1 .flex .items-center .justify-end .gap-1.5 .print:hidden}
::: {#base-ui-_R_1uj4il9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::
::::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-xt .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_d4il9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="text" numberoflines="2"}
Saved orders_archive.csv to the shared drive myself.
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::::
:::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

### [](#resume-each-call-by-id){.anchor-link aria-label="Navigate to header: Resume each call by ID"}[Resume each call by ID]{#_R_2n9crmhld74t9_ .cursor-pointer} {#resume-each-call-by-id .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_2n9crmhld74t9_"}

[Answer each interrupt with one decision, keyed by its ID:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="13" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uar9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1ir9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="13"}
from langgraph.types import Command

decisions = {}
for interrupt in result.interrupts:
    if interrupt.value["name"] == "execute_sql":
        decisions[interrupt.id] = {
            "type": "reject",
            "message": "Archive the rows before deleting them.",
        }
    else:
        decisions[interrupt.id] = {"type": "approve"}

result = agent.invoke(Command(resume=decisions), config=config, version="v2")
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[You can also answer interrupts one at a time. An interrupt you do not
answer stays pending, and its tool runs once it gets an
answer.]{data-as="p"}

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-yellow-200 .bg-yellow-50 .dark:border-yellow-900 .dark:bg-yellow-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Warning" callout-type="warning"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9ImZsZXgtbm9uZSBzaXplLTUgdGV4dC15ZWxsb3ctODAwIGRhcms6dGV4dC15ZWxsb3ctMzAwIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2FsbG91dFdhcm5pbmciIC8+PC9zdmc+){.flex-none
.size-5 .text-yellow-800 .dark:text-yellow-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-yellow-800 .dark:text-yellow-300 component-part="callout-content"}
[If one of several answers sent together is invalid, the tools for the
others can run while their interrupts still show as pending. Answering
them again runs those tools twice. Check answers against
`response_schema` before you send them together, or send one at a
time.]{data-as="p"}
:::
:::::

### [](#correct-an-invalid-answer){.anchor-link aria-label="Navigate to header: Correct an invalid answer"}[Correct an invalid answer]{#_R_319crmhld74t9_ .cursor-pointer} {#correct-an-invalid-answer .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_319crmhld74t9_"}

[LangGraph checks each answer against the interrupt's `response_schema`
before it saves the answer. An invalid answer raises a `ValidationError`
and nothing is saved, so you can send a corrected answer to the same
interrupt ID. Here, the edit leaves out `content`:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="22" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ub59crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1j59crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="22"}
from pydantic import ValidationError

write_file_interrupt = next(
    interrupt for interrupt in result.interrupts if interrupt.value["name"] == "write_file"
)
edit = {
    "type": "edit",
    "edited_action": {"name": "write_file", "args": {"path": "archive/orders_2024.csv"}},
}

try:
    agent.invoke(Command(resume={write_file_interrupt.id: edit}), config=config, version="v2")
except ValidationError as error:
    for problem in error.errors():
        print(".".join(str(part) for part in problem["loc"]), problem["msg"])
# > edit.edited_action.args.content Field required

# Nothing was saved, so answer the same interrupt again
edit["edited_action"]["args"]["content"] = "id,total\n1,20\n"
result = agent.invoke(
    Command(resume={write_file_interrupt.id: edit}), config=config, version="v2"
)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[Each error names the field that failed, so you can show it to the
reviewer. For a tool whose arguments are a raw JSON schema instead of a
Pydantic model, `response_schema` shows the arguments, but LangGraph
does not check edits against them.]{data-as="p"}

### [](#order-middleware-for-per-call-review){.anchor-link aria-label="Navigate to header: Order middleware for per-call review"}[Order middleware for per-call review]{#_R_399crmhld74t9_ .cursor-pointer} {#order-middleware-for-per-call-review .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_399crmhld74t9_"}

[In per-call mode, the review happens as the tool call starts, inside
the tool-call middleware chain:]{data-as="p"}

- List `HumanInTheLoopMiddleware` before tool retry or error-handling
  middleware, such as
  [ToolRetryMiddleware](https://reference.langchain.com/python/langchain/agents/middleware/tool_retry/ToolRetryMiddleware){.link
  target="_blank" rel="noreferrer"} and
  [ToolErrorMiddleware](https://reference.langchain.com/python/langchain/agents/middleware/tool_error/ToolErrorMiddleware){.link
  target="_blank" rel="noreferrer"}, so it wraps them. Otherwise a
  retried call asks the reviewer again, and an invalid answer is retried
  or returned to the model as a tool error.
- When the agent resumes, middleware listed before
  `HumanInTheLoopMiddleware` runs again up to the pause, so it must not
  have side effects before it calls its handler. The tool runs only
  after the answer.
- A [`when` predicate](#conditional-interrupts){.link} runs as each call
  starts, so the
  [ToolCallRequest](https://reference.langchain.com/python/langgraph.prebuilt/tool_node/ToolCallRequest){.link
  target="_blank" rel="noreferrer"} it receives includes the tool.

## [](#responding-to-interrupts){.anchor-link aria-label="Navigate to header: Responding to interrupts"}[Responding to interrupts]{#_R_3f9crmhld74t9_ .cursor-pointer} {#responding-to-interrupts .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_3f9crmhld74t9_"}

[When you invoke the agent, it runs until it either completes or an
interrupt is raised. An interrupt is triggered when a tool call matches
the policy you configured in `interrupt_on`. With `version="v2"`, the
result is a `GraphOutput` with an `interrupts` attribute containing the
actions that require review. You can then present those actions to a
reviewer and resume execution once decisions are provided.]{data-as="p"}
[The examples in this section and the decision types below use the
default batched mode. For per-call mode, see [Pause once per tool
call](#pause-once-per-tool-call){.link}.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="51" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ubl9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1jl9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="51"}
from langgraph.types import Command

# Human-in-the-loop leverages LangGraph's persistence layer.
# You must provide a thread ID to associate the execution with a conversation thread,
# so the conversation can be paused and resumed (as is needed for human review).
config = {"configurable": {"thread_id": "some_id"}}
# Run the graph until the interrupt is hit.
result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Delete old records from the database",
            }
        ]
    },
    config=config,
    version="v2",
)

# result is a GraphOutput with .value and .interrupts
print(result.interrupts)
# > (
# >    Interrupt(
# >       value={
# >          'action_requests': [
# >             {
# >                'name': 'execute_sql',
# >                'args': {'query': 'DELETE FROM records WHERE created_at < NOW() - INTERVAL \'30 days\';'},
# >                'description': 'Tool execution pending approval\n\nTool: execute_sql\nArgs: {...}'
# >             }
# >          ],
# >          'review_configs': [
# >             {
# >                'action_name': 'execute_sql',
# >                'allowed_decisions': ['approve', 'reject']
# >             }
# >          ]
# >       }
# >    ),
# > )


# Resume with approval decision
agent.invoke(
    Command(
        resume={"decisions": [{"type": "approve"}]}  # or "reject"
    ),
    config=config, # Same thread ID to resume the paused conversation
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

### [](#decision-types){.anchor-link aria-label="Navigate to header: Decision types"}[Decision types]{#_R_3n9crmhld74t9_ .cursor-pointer} {#decision-types .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_3n9crmhld74t9_"}

::::::::::::::::::::::::::::::::::::::::::: {.tabs .tabs .tab-container}
- :::: {#approve-2}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-primary .dark:text-primary-light .border-current component-part="tab-button" active="true" testid="tab-approve"}
  approve
  :::
  ::::

- :::: {#edit-2}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-gray-900 .border-transparent .hover:border-gray-300 .dark:text-gray-200 .dark:hover:border-gray-700 component-part="tab-button" active="false" testid="tab-edit"}
  edit
  :::
  ::::

- :::: {#reject-2}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-gray-900 .border-transparent .hover:border-gray-300 .dark:text-gray-200 .dark:hover:border-gray-700 component-part="tab-button" active="false" testid="tab-reject"}
  reject
  :::
  ::::

- :::: {#respond-2}
  ::: {.flex .text-sm .items-center .gap-1.5 .leading-6 .font-semibold .whitespace-nowrap .pt-3 .pb-2.5 .-mb-px .max-w-max .border-b .text-gray-900 .border-transparent .hover:border-gray-300 .dark:text-gray-200 .dark:hover:border-gray-700 component-part="tab-button" active="false" testid="tab-respond"}
  respond
  :::
  ::::

:::::::::::::::::::::::::::::::::::::::::: {}
::::::::::: {#panel-approve-2-0 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! role="tabpanel" aria-labelledby="approve-2" tabindex="0" component-part="tab-content"}
[Use `approve` to approve the tool call as-is and execute it without
changes.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="16" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_7phjp9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_6hjp9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="16"}
agent.invoke(
    Command(
        # Decisions are provided as a list, one per action under review.
        # The order of decisions must match the order of actions
        # in the interrupt request.
        resume={
            "decisions": [
                {
                    "type": "approve",
                }
            ]
        }
    ),
    config=config,  # Same thread ID to resume the paused conversation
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
:::::::::::

:::::::::::::: {#panel-edit-2-1 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! .hidden role="tabpanel" aria-labelledby="edit-2" tabindex="0" component-part="tab-content"}
[Use `edit` to modify the tool call before execution. Provide the edited
action with the new tool name and arguments.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="24" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_7pijp9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_6ijp9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="24"}
agent.invoke(
    Command(
        # Decisions are provided as a list, one per action under review.
        # The order of decisions must match the order of actions
        # in the interrupt request.
        resume={
            "decisions": [
                {
                    "type": "edit",
                    # Edited action with tool name and args
                    "edited_action": {
                        # Tool name to call.
                        # Will usually be the same as the original action.
                        "name": "new_tool_name",
                        # Arguments to pass to the tool.
                        "args": {"key1": "new_value", "key2": "original_value"},
                    }
                }
            ]
        }
    ),
    config=config,  # Same thread ID to resume the paused conversation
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

::::: {.callout .my-4 .px-5 .py-4 .overflow-hidden .rounded-2xl .flex .gap-3 .border .border-green-200 .bg-green-50 .dark:border-green-900 .dark:bg-green-600/20 .[&_[data-component-part='callout-icon']]:mt-px role="note" aria-label="Tip" callout-type="tip"}
::: {.mt-0.5 .w-4 component-part="callout-icon"}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNC41IHRleHQtZ3JlZW4tODAwIGRhcms6dGV4dC1ncmVlbi0zMDAiPjx1c2UgaHJlZj0iI21pLW1pbnQtMS1DYWxsb3V0VGlwIiAvPjwvc3ZnPg==){.size-4.5
.text-green-800 .dark:text-green-300}
:::

::: {.text-sm .prose .dark:prose-invert .min-w-0 .w-full .[&_kbd]:bg-background-light .dark:[&_kbd]:bg-background-dark .[&_code]:text-current! .[&_kbd]:text-current! .[&_a]:text-current! .[&_a]:border-current .[&_strong]:text-current! .text-green-800 .dark:text-green-300 component-part="callout-content"}
[When **editing** tool arguments, make changes conservatively.
Significant modifications to the original arguments may cause the model
to re-evaluate its approach and potentially execute the tool multiple
times or take unexpected actions.]{data-as="p"}
:::
:::::
::::::::::::::

::::::::::: {#panel-reject-2-2 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! .hidden role="tabpanel" aria-labelledby="reject-2" tabindex="0" component-part="tab-content"}
[Use `reject` to deny the tool call and provide feedback instead of
execution. The tool is not executed.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="19" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_7pjjp9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_6jjp9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="19"}
agent.invoke(
    Command(
        # Decisions are provided as a list, one per action under review.
        # The order of decisions must match the order of actions
        # in the interrupt request.
        resume={
            "decisions": [
                {
                    "type": "reject",
                    # Optional: explain why the action was rejected
                    # and whether the agent should retry a different approach.
                    "message": "User rejected this action. Do not retry this tool call.",
                }
            ]
        }
    ),
    config=config,  # Same thread ID to resume the paused conversation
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

[The `message` is added to the conversation as feedback to help the
agent understand why the action was rejected and what it should do
instead. When you omit `message`, the middleware uses a default
rejection message that tells the model the tool was not executed and not
to retry the same tool call unless the user asks. For side-effecting
tools, provide a domain-specific message that is explicit about whether
the agent should abandon the action, ask a follow-up question, or try a
safer alternative.]{data-as="p"}
:::::::::::

::::::::::: {#panel-respond-2-3 .prose .dark:prose-invert .overflow-x-auto .[&_[data-table-wrapper]]:![--page-padding:0px] .[&_[role=\"listitem\"]]:pl-4 .-ml-4 .pl-4 .[&>:first-child:not(p)]:mt-0 .[&>:first-child:not(p)_img]:mt-0 .[&>:first-child[data-table-wrapper]]:pt-0! .hidden role="tabpanel" aria-labelledby="respond-2" tabindex="0" component-part="tab-content"}
[Use `respond` for "ask user" style tools where the tool's real
implementation is the human's reply. The `message` content is returned
directly as the tool result; the tool itself is not
executed.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="18" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_7pkjp9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_6kjp9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="18"}
agent.invoke(
    Command(
        # Decisions are provided as a list, one per action under review.
        # The order of decisions must match the order of actions
        # in the interrupt request.
        resume={
            "decisions": [
                {
                    "type": "respond",
                    # The human's reply, returned directly as the tool result
                    "message": "Blue.",
                }
            ]
        }
    ),
    config=config,  # Same thread ID to resume the paused conversation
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

[The `message` is returned to the agent as a successful `ToolMessage`.
Use `respond` when the tool is intentionally a placeholder for human
input, for example, an `ask_user` tool that prompts for clarification.
Do not use `respond` to deny a proposed action, because it tells the
model that the tool completed successfully.]{data-as="p"}
:::::::::::
::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::

------------------------------------------------------------------------

### [](#multiple-decisions){.anchor-link aria-label="Navigate to header: Multiple decisions"}[Multiple decisions]{#_R_3t9crmhld74t9_ .cursor-pointer} {#multiple-decisions .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_3t9crmhld74t9_"}

[When multiple actions are under review, provide a decision for each
action in the same order as they appear in the interrupt:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="16" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uc19crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1k19crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="16"}
{
    "decisions": [
        {"type": "approve"},
        {
            "type": "edit",
            "edited_action": {
                "name": "tool_name",
                "args": {"param": "new_value"}
            }
        },
        {
            "type": "reject",
            "message": "This action is not allowed"
        }
    ]
}
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

## [](#streaming-with-human-in-the-loop){.anchor-link aria-label="Navigate to header: Streaming with human-in-the-loop"}[Streaming with human-in-the-loop]{#_R_439crmhld74t9_ .cursor-pointer} {#streaming-with-human-in-the-loop .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_439crmhld74t9_"}

[You can use `stream()` instead of `invoke()` to get real-time updates
while the agent runs and handles interrupts.]{data-as="p"} [Use
`stream_mode=["updates", "messages"]` with `version="v2"` to stream both
agent progress and LLM tokens in the unified v2 format.]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="33" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1uc99crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1k99crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha .has-highlighted style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="33"}
from langchain.messages import AIMessage
from langgraph.types import Command

config = {"configurable": {"thread_id": "some_id"}}

# Stream agent progress and LLM tokens until interrupt
for chunk in agent.stream(
    {"messages": [{"role": "user", "content": "Delete old records from the database"}]},
    config=config,
    stream_mode=["updates", "messages"],
    version="v2",
):
    if chunk["type"] == "messages":
        # LLM token
        token, metadata = chunk["data"]
        if isinstance(token, AIMessage) and token.text:
            print(token.text, end="", flush=True)
    elif chunk["type"] == "updates":
        # Check for interrupt
        if "__interrupt__" in chunk["data"]:
            print(f"\n\nInterrupt: {chunk['data']['__interrupt__']}")

# Resume with streaming after human decision
for chunk in agent.stream(
    Command(resume={"decisions": [{"type": "approve"}]}),
    config=config,
    stream_mode=["updates", "messages"],
    version="v2",
):
    if chunk["type"] == "messages":
        token, metadata = chunk["data"]
        if isinstance(token, AIMessage) and token.text:
            print(token.text, end="", flush=True)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[In [per-call mode](#pause-once-per-tool-call){.link}, each gated tool
call arrives in its own `__interrupt__` update. Collect them, then
resume with a dict keyed by interrupt ID:]{data-as="p"}

:::::::::: {.code-block .mt-5 .mb-8 .not-prose .rounded-2xl .relative .group .min-w-0 .print:print-color-exact .text-gray-950 .dark:text-gray-50 .codeblock-light .border .border-gray-950/10 .dark:border-white/10 .dark:twoslash-dark .bg-transparent .dark:bg-transparent has-floating-buttons="" numberoflines="21" language="python"}
:::: {.absolute .top-3 .right-4 .flex .items-center .gap-1.5 .print:hidden floating-buttons="true"}
::: {#base-ui-_R_1ucd9crmhld74t9_ .code-block-copy-button .z-10 .select-none base-ui-tooltip-trigger=""}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjEuNSIgY2xhc3M9InNpemUtNCBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGdyb3VwLWhvdmVyL2NvcHktYnV0dG9uOnRleHQtZ3JheS01MDAgZGFyazp0ZXh0LXdoaXRlLzQwIGRhcms6Z3JvdXAtaG92ZXIvY29weS1idXR0b246dGV4dC13aGl0ZS82MCI+PHVzZSBocmVmPSIjbWktbWludC0xLUNvcHkiIC8+PC9zdmc+){.size-4
.shrink-0 .text-gray-400 .group-hover/copy-button:text-gray-500
.dark:text-white/40 .dark:group-hover/copy-button:text-white/60}

[]{.sr-only role="status"}
:::
::::

:::::: {.w-0 .min-w-full .max-w-full .h-full .dark:bg-codeblock .text-sm .leading-6 .transition-[height] .duration-300 .ease-in-out .code-block-background .**:ring-0 .**:outline-0 .**:focus:ring-0 .**:focus:outline-0 .rounded-2xl .bg-white role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px;font-variant-ligatures:none;height:auto;background-color:#eff1f5;--shiki-dark-bg:#1e1e2e" component-part="code-block-root"}
::::: {.size-full .rounded-[inherit] .[--scroll-area-fade-size:32px] .py-3.5 .px-4 .focus-visible:outline-1! .focus-visible:-outline-offset-2 .focus-visible:outline-primary .dark:focus-visible:outline-primary-light .overflow-y-hidden! .base-ui-disable-scrollbar data-id="base-ui-_R_1kd9crmhld74t9_-viewport" tabindex="0" style="overflow:scroll" component-part="scroll-area-viewport"}
:::: {.min-w-full! .h-full .children:my-0! .children:shadow-none! .children:bg-transparent! role="presentation" style="min-width:fit-content" component-part="scroll-area-content"}
::: {.font-mono .whitespace-pre .leading-6}
``` {.shiki .shiki-themes .catppuccin-latte .catppuccin-mocha style="background-color:#eff1f5;--shiki-dark-bg:#1e1e2e;color:#4c4f69;--shiki-dark:#cdd6f4" language="python" numberoflines="21"}
interrupts = []
for chunk in agent.stream(
    {"messages": [{"role": "user", "content": "Archive old orders, then delete them."}]},
    config=config,
    stream_mode=["updates", "messages"],
    version="v2",
):
    if chunk["type"] == "updates" and "__interrupt__" in chunk["data"]:
        interrupts.extend(chunk["data"]["__interrupt__"])

decisions = {interrupt.id: {"type": "approve"} for interrupt in interrupts}
for chunk in agent.stream(
    Command(resume=decisions),
    config=config,
    stream_mode=["updates", "messages"],
    version="v2",
):
    if chunk["type"] == "messages":
        token, metadata = chunk["data"]
        if token.text:
            print(token.text, end="", flush=True)
```
:::
::::
:::::
::::::

::: {.code-block-fade-overlay .print:hidden fade-overlay="true" aria-hidden="true" style="--fade-color-light:#eff1f5;--fade-color-dark:#1e1e2e"}
:::
::::::::::

[See the [Streaming](/oss/python/langchain/streaming){.link} guide for
more details on stream modes.]{data-as="p"}

## [](#execution-lifecycle){.anchor-link aria-label="Navigate to header: Execution lifecycle"}[Execution lifecycle]{#_R_4h9crmhld74t9_ .cursor-pointer} {#execution-lifecycle .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_4h9crmhld74t9_"}

[The middleware defines an `after_model` hook that runs after the model
generates a response but before any tool calls are
executed:]{data-as="p"}

1.  The agent invokes the model to generate a response.
2.  The middleware inspects the response for tool calls.
3.  If any calls require human input, the middleware builds a
    [HITLRequest](https://reference.langchain.com/python/langchain/agents/middleware/human_in_the_loop/HITLRequest){.link
    target="_blank" rel="noreferrer"} with `action_requests` and
    `review_configs` and calls
    [interrupt](https://reference.langchain.com/python/langgraph/types/interrupt){.link
    target="_blank" rel="noreferrer"}.
4.  The agent waits for human decisions.
5.  Based on the `HITLResponse` decisions, the middleware executes
    approved or edited calls, synthesizes
    [ToolMessage](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage){.link
    target="_blank" rel="noreferrer"}'s for rejected calls, returns
    human replies directly as
    [ToolMessage](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage){.link
    target="_blank" rel="noreferrer"}'s for `respond` decisions, and
    resumes execution.

[In [per-call mode](#pause-once-per-tool-call){.link}, the `after_model`
hook does nothing. The middleware instead pauses each gated call as it
runs, with one
[interrupt](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} per call, and runs the tool once that
call's decision arrives.]{data-as="p"}

## [](#custom-hitl-logic){.anchor-link aria-label="Navigate to header: Custom HITL logic"}[Custom HITL logic]{#_R_4p9crmhld74t9_ .cursor-pointer} {#custom-hitl-logic .flex .whitespace-pre-wrap .group .font-semibold aria-labelledby="_R_4p9crmhld74t9_"}

[For more specialized workflows, you can build custom HITL logic
directly using the
[interrupt](https://reference.langchain.com/python/langgraph/types/interrupt){.link
target="_blank" rel="noreferrer"} primitive and
[middleware](/oss/python/langchain/middleware){.link}
abstraction.]{data-as="p"} [Review the [execution
lifecycle](#execution-lifecycle){.link} above to understand how to
integrate interrupts into the agent's operation.]{data-as="p"}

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
GitHub](https://github.com/langchain-ai/docs/edit/main/src/oss/langchain/human-in-the-loop.mdx){.link
target="_blank" rel="noreferrer"} or [file an
issue](https://github.com/langchain-ai/docs/issues/new/choose){.link
target="_blank" rel="noreferrer"}.]{data-as="p"}
:::
:::::
:::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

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

[](/oss/python/langchain/mcp/auth){.group .flex .items-center .min-w-0
.focus-visible:outline-2 .focus-visible:outline-offset-2
.focus-visible:outline-primary .dark:focus-visible:outline-primary-light
.border .border-gray-200/70 .dark:border-gray-800/70 .rounded-xl .py-3
.px-4 .hover:border-gray-300 .dark:hover:border-gray-700 .justify-start
.pagination-prev rel="prev" component-part="pagination-prev"}

::::: {.space-y-1 .min-w-0 .max-w-full}
::: {.truncate .font-medium .text-gray-900 .dark:text-gray-200 component-part="pagination-title"}
Authentication
:::

::: {.flex .items-center .text-sm .text-gray-500 .dark:text-gray-400 .group-hover:text-gray-600 .dark:group-hover:text-gray-300 .gap-x-1}
![](data:image/svg+xml;base64,PHN2ZyBhcmlhLWhpZGRlbj0idHJ1ZSIgd2lkdGg9IjE4IiBoZWlnaHQ9IjE4IiBzdHJva2Utd2lkdGg9IjIiIGNsYXNzPSJzaXplLTIuNSBzaHJpbmstMCB0ZXh0LWdyYXktNDAwIGRhcms6dGV4dC1ncmF5LTYwMCBncm91cC1ob3Zlcjp0ZXh0LWdyYXktNTAwIGRhcms6Z3JvdXAtaG92ZXI6dGV4dC1ncmF5LTUwMCIgZGF0YS1jb21wb25lbnQtcGFydD0icGFnaW5hdGlvbi1jaGV2cm9uIj48dXNlIGhyZWY9IiNtaS1taW50LTEtQ2hldnJvbkxlZnQiIC8+PC9zdmc+){.size-2.5
.shrink-0 .text-gray-400 .dark:text-gray-600 .group-hover:text-gray-500
.dark:group-hover:text-gray-500}[Previous]{.font-medium
component-part="pagination-label"}
:::
:::::

[](/oss/python/langchain/multi-agent){.group .flex .items-center
.min-w-0 .focus-visible:outline-2 .focus-visible:outline-offset-2
.focus-visible:outline-primary .dark:focus-visible:outline-primary-light
.border .border-gray-200/70 .dark:border-gray-800/70 .rounded-xl .py-3
.px-4 .hover:border-gray-300 .dark:hover:border-gray-700 .justify-end
.pagination-next rel="next" component-part="pagination-next"}

::::: {.space-y-1 .min-w-0 .max-w-full}
::: {.truncate .font-medium .text-gray-900 .dark:text-gray-200 .text-right component-part="pagination-title"}
Multi-agent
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
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
