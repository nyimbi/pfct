::::::::::::::::::::::::::::::::::::::::::::::::: {#main-content role="main"}
:::::::::::::::::::::::::::::::::::::::::::::::: {}
[]{hidden=""}

:::::: {.f4L05W_Bar placement="row" chapter-bar="true"}
::::: {.otSNYa_Accordion orientation="vertical" data-hidden="true"}
:::: {.otSNYa_Item orientation="vertical" data-hidden="" index="-1" closed=""}
### [[01]{.tOQyXa_caption-1--mono .otSNYa_TriggerNumber component="Caption"}[[What is a tool?]{.t8BUuq_content style="transform:none"}]{.t8BUuq_container .otSNYa_labelText style="overflow-x:hidden;--fade-width:48px"}]{.tOQyXa_caption-1 .otSNYa_TriggerLabel component="Caption"} {#what-is-a-tool .otSNYa_Header orientation="vertical" data-hidden="" index="-1" closed=""}

::: {.otSNYa_TriggerIcon style="width:20px;height:20px;display:flex;align-items:center;justify-content:center;flex-shrink:0"}
![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAiIGhlaWdodD0iMjAiIHZpZXdib3g9IjAgMCAyMCAyMCIgZmlsbD0iY3VycmVudENvbG9yIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIGFyaWEtaGlkZGVuPSJ0cnVlIj48cGF0aCBkPSJNMTQuMTI4IDcuMTY0ODJDMTQuMzEyNiA2Ljk1OTgzIDE0LjYyOTggNi45NDMzNiAxNC44MzUgNy4xMjc3MUMxNS4wNDAyIDcuMzEyNDIgMTUuMDU2NyA3LjYyOTUyIDE0Ljg3MjEgNy44MzQ3N0wxMC4zNzIgMTIuODM1TDEwLjI5MzkgMTIuOTA1M0MxMC4yMDkzIDEyLjk2NjcgMTAuMTA2MyAxMyA5Ljk5OTk1IDEzQzkuODU4MzMgMTIuOTk5OSA5LjcyMjY0IDEyLjk0MDIgOS42Mjc4OCAxMi44MzVMNS4xMjc3OCA3LjgzNDc3TDUuMDY4MiA3Ljc1MjczQzQuOTUwNzIgNy41NTIyNSA0Ljk4NTQ0IDcuMjg5MjYgNS4xNjQ4OSA3LjEyNzcxQzUuMzQ0NDUgNi45NjYxNyA1LjYwOTY5IDYuOTU5MzkgNS43OTY3NCA3LjA5NzQ0TDUuODcxOTMgNy4xNjQ4Mkw5Ljk5OTk1IDExLjc1MTlMMTQuMTI4IDcuMTY0ODJaIiAvPjwvc3ZnPg==)
:::
::::
:::::
::::::

::::::: {.header .VYxBBq_Header style="visibility:hidden"}
::: VYxBBq_Content
# Writing effective tools for agents --- with agents {#writing-effective-tools-for-agents-with-agents .VYxBBq_Title}
:::

:::: VYxBBq_TableOfContentsContainer
::: {.f4L05W_List .VYxBBq_TableOfContents}
- [[01]{.F4VsqW_Number}[What is a tool?]{.F4VsqW_Text}](#what-is-a-tool)
- [[02]{.F4VsqW_Number}[How to write
  tools]{.F4VsqW_Text}](#how-to-write-tools)
- [[03]{.F4VsqW_Number}[Principles for writing effective
  tools]{.F4VsqW_Text}](#principles-for-writing-effective-tools)
- [[04]{.F4VsqW_Number}[Looking ahead]{.F4VsqW_Text}](#looking-ahead)
:::
::::

::: VYxBBq_MetalistContainer

Published
: Sep 11, 2025

Team
: [Engineering](/engineering){.wN10Da_link}

Topics

: - [Tool use](/search?topic=tool-use){.wN10Da_link rel="nofollow"}
  - [Agents](/search?topic=agents){.wN10Da_link rel="nofollow"}
  - [Model Context
    Protocol](/search?topic=model-context-protocol){.wN10Da_link
    rel="nofollow"}
  - [Claude Code](/search?topic=claude-code){.wN10Da_link
    rel="nofollow"}
  - [Context
    engineering](/search?topic=context-engineering){.wN10Da_link
    rel="nofollow"}
  - [Measurement and
    mitigation](/search?topic=measurement-and-mitigation){.wN10Da_link
    rel="nofollow"}

  See more\...
:::
:::::::

:::::::::::::::::::::::::::: EaEYjq_ContentWrapper
:::::::: EaEYjq_ConstellationPanelSlot
::::::: {.aside style="visibility:hidden"}
:::::: yApI1G_panel
:::: yApI1G_diagram
::: _74-EFW_container
![](data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMjgwIDEwNSIgY2xhc3M9Il83NC1FRldfc3ZnIiBwcmVzZXJ2ZWFzcGVjdHJhdGlvPSJ4TWlkWU1pZCBtZWV0Ij48ZGVmcz48Y2xpcHBhdGggaWQ9Il9SXzJqbmlucGZpdjlrY25uYl8iPjxjaXJjbGUgY3g9IjAiIGN5PSIwIiByPSIxMC43MzMxMjYyOTE5OTg5OSI+PC9jaXJjbGU+PC9jbGlwcGF0aD48L2RlZnM+PGxpbmUgeDE9IjE4OS41ODQ0MjI1MzY0MzE5IiB5MT0iNjMuMDg4NDY3NTk0NzU1MDYiIHgyPSIyMzkuODM5NjMwNzk2OTAxNDIiIHkyPSI3My43NTQxMTk2MjMwNzY5NSIgY2xhc3M9Il83NC1FRldfZWRnZSI+PC9saW5lPjxsaW5lIHgxPSI5OC44MzExNTU3NzU3NjM3MyIgeTE9IjQzLjgyMzg4Mzg3MzQwMDg3NCIgeDI9Ijk2Ljk4MTgxMjM0NjIwMDE0IiB5Mj0iMzYuMDQwNTcyOTUzMjYzNDciIGNsYXNzPSJfNzQtRUZXX2VkZ2UiPjwvbGluZT48bGluZSB4MT0iMTIwLjA0NzUxMTI2NDQzODA0IiB5MT0iNjAuNDU2NzU1NTY0Mzk0NTgiIHgyPSIxNjAuNDM5NjA4OTY2MjE5NDIiIHkyPSI2MC4xNDM4OTcwNzExOTgyIiBjbGFzcz0iXzc0LUVGV19lZGdlIj48L2xpbmU+PGxpbmUgeDE9Ijg1LjYxNjkwNzU4MzUzNzc0IiB5MT0iNjEuNjkwMDY0OTA0NzUxNDI0IiB4Mj0iNDAuNDUxMzMwODgwMjM1NDc0IiB5Mj0iNjQuNTc4NDYwNzU2NTQ4NzEiIGNsYXNzPSJfNzQtRUZXX2VkZ2UiPjwvbGluZT48ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMDIuODE0OTAxODg1NjMyMTgsIDYwLjU5MDIzMTM4MDQ3ODcpIj48ZyBzdHlsZT0idHJhbnNmb3JtOm5vbmU7dHJhbnNmb3JtLW9yaWdpbjo1MCUgNTAlO3RyYW5zZm9ybS1ib3g6ZmlsbC1ib3giPjxjaXJjbGUgY3g9IjAiIGN5PSIwIiByPSIxMC43MzMxMjYyOTE5OTg5OSIgY2xhc3M9Il83NC1FRldfbm9kZUJnIj48L2NpcmNsZT48aW1hZ2UgaHJlZj0iaHR0cHM6Ly9hc3NldHMuY2xhdWRlLmNvbS8xMDVkOWJiYzc3NDQxNTNlYjQ1NDczZTgwYjQ5MThhNjMxYzQxMTFjLnBuZyIgeD0iLTEwLjczMzEyNjI5MTk5ODk5IiB5PSItMTAuNzMzMTI2MjkxOTk4OTkiIHdpZHRoPSIyMS40NjYyNTI1ODM5OTc5OCIgaGVpZ2h0PSIyMS40NjYyNTI1ODM5OTc5OCIgY2xpcC1wYXRoPSJ1cmwoI19SXzJqbmlucGZpdjlrY25uYl8pIiBwcmVzZXJ2ZWFzcGVjdHJhdGlvPSJ4TWlkWU1pZCBzbGljZSI+PC9pbWFnZT48L2c+PGNpcmNsZSBjeD0iMCIgY3k9IjAiIHI9IjEyLjczMzEyNjI5MTk5ODk5IiBjbGFzcz0iXzc0LUVGV19ub2RlLWN1cnJlbnQiPjwvY2lyY2xlPjwvZz48ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSg5My41NzU5ODYwNTgwNzAzMSwgMjEuNzA2NTEwMTA4NzI4NTgpIj48ZyBzdHlsZT0idHJhbnNmb3JtOm5vbmU7dHJhbnNmb3JtLW9yaWdpbjo1MCUgNTAlO3RyYW5zZm9ybS1ib3g6ZmlsbC1ib3giPjxjaXJjbGUgY3g9IjAiIGN5PSIwIiByPSIxMC43MzMxMjYyOTE5OTg5OSIgY2xhc3M9Il83NC1FRldfbm9kZUJnIj48L2NpcmNsZT48aW1hZ2UgaHJlZj0iaHR0cHM6Ly9hc3NldHMuY2xhdWRlLmNvbS9kZGEyYTIxZjkwMzBhNzYxYzYwNTdjMTA2ZjE5NWFlMzc3MDE0YmRiLmpwZz93PTEyOCZhbXA7cT03MCZhbXA7Zm09d2VicCZhbXA7Zml0PW1heCIgeD0iLTEwLjczMzEyNjI5MTk5ODk5IiB5PSItMTAuNzMzMTI2MjkxOTk4OTkiIHdpZHRoPSIyMS40NjYyNTI1ODM5OTc5OCIgaGVpZ2h0PSIyMS40NjYyNTI1ODM5OTc5OCIgY2xpcC1wYXRoPSJ1cmwoI19SXzJqbmlucGZpdjlrY25uYl8pIiBwcmVzZXJ2ZWFzcGVjdHJhdGlvPSJ4TWlkWU1pZCBzbGljZSI+PC9pbWFnZT48L2c+PC9nPjxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDE3NS4xNzIyOTMzMzMzMzMzMywgNjAuMDI5Nzg0NTE3MTU2OTcpIj48ZyBzdHlsZT0idHJhbnNmb3JtOm5vbmU7dHJhbnNmb3JtLW9yaWdpbjo1MCUgNTAlO3RyYW5zZm9ybS1ib3g6ZmlsbC1ib3giPjxjaXJjbGUgY3g9IjAiIGN5PSIwIiByPSIxMC43MzMxMjYyOTE5OTg5OSIgY2xhc3M9Il83NC1FRldfbm9kZUJnIj48L2NpcmNsZT48aW1hZ2UgaHJlZj0iaHR0cHM6Ly9hc3NldHMuY2xhdWRlLmNvbS8wNWRlOGY5NjlhZTE2OWRiMDg4NWMxZmI5NDgxZDgzOTM1MzdkNGNmLmpwZz93PTEyOCZhbXA7cT03MCZhbXA7Zm09d2VicCZhbXA7Zml0PW1heCIgeD0iLTEwLjczMzEyNjI5MTk5ODk5IiB5PSItMTAuNzMzMTI2MjkxOTk4OTkiIHdpZHRoPSIyMS40NjYyNTI1ODM5OTc5OCIgaGVpZ2h0PSIyMS40NjYyNTI1ODM5OTc5OCIgY2xpcC1wYXRoPSJ1cmwoI19SXzJqbmlucGZpdjlrY25uYl8pIiBwcmVzZXJ2ZWFzcGVjdHJhdGlvPSJ4TWlkWU1pZCBzbGljZSI+PC9pbWFnZT48L2c+PC9nPjxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI1Ljc0ODI0MDAwMDAwMDAwNiwgNjUuNTE4NzQyMDQ2MTI1NzIpIj48ZyBzdHlsZT0idHJhbnNmb3JtOm5vbmU7dHJhbnNmb3JtLW9yaWdpbjo1MCUgNTAlO3RyYW5zZm9ybS1ib3g6ZmlsbC1ib3giPjxjaXJjbGUgY3g9IjAiIGN5PSIwIiByPSIxMC43MzMxMjYyOTE5OTg5OSIgY2xhc3M9Il83NC1FRldfbm9kZUJnIj48L2NpcmNsZT48aW1hZ2UgaHJlZj0iaHR0cHM6Ly9hc3NldHMuY2xhdWRlLmNvbS9hOWZhNTJiZDg1ZmE4M2E0MTFlZDU0ZDc4ZDljMWU5NDIwMzg3NjI2LmpwZz93PTEyOCZhbXA7cT03MCZhbXA7Zm09d2VicCZhbXA7Zml0PW1heCIgeD0iLTEwLjczMzEyNjI5MTk5ODk5IiB5PSItMTAuNzMzMTI2MjkxOTk4OTkiIHdpZHRoPSIyMS40NjYyNTI1ODM5OTc5OCIgaGVpZ2h0PSIyMS40NjYyNTI1ODM5OTc5OCIgY2xpcC1wYXRoPSJ1cmwoI19SXzJqbmlucGZpdjlrY25uYl8pIiBwcmVzZXJ2ZWFzcGVjdHJhdGlvPSJ4TWlkWU1pZCBzbGljZSI+PC9pbWFnZT48L2c+PC9nPjxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI1NC4yNTE3NiwgNzYuODEyODAyNzAwNjc1MDQpIj48ZyBzdHlsZT0idHJhbnNmb3JtOm5vbmU7dHJhbnNmb3JtLW9yaWdpbjo1MCUgNTAlO3RyYW5zZm9ybS1ib3g6ZmlsbC1ib3giPjxjaXJjbGUgY3g9IjAiIGN5PSIwIiByPSIxMC43MzMxMjYyOTE5OTg5OSIgY2xhc3M9Il83NC1FRldfbm9kZUJnIj48L2NpcmNsZT48aW1hZ2UgaHJlZj0iaHR0cHM6Ly9hc3NldHMuY2xhdWRlLmNvbS8xODYzNmUyZjE4OTgyZTMxNjZhNjEzYjNmMDI4ZTI3YjE5NmJmZTJmLnBuZyIgeD0iLTEwLjczMzEyNjI5MTk5ODk5IiB5PSItMTAuNzMzMTI2MjkxOTk4OTkiIHdpZHRoPSIyMS40NjYyNTI1ODM5OTc5OCIgaGVpZ2h0PSIyMS40NjYyNTI1ODM5OTc5OCIgY2xpcC1wYXRoPSJ1cmwoI19SXzJqbmlucGZpdjlrY25uYl8pIiBwcmVzZXJ2ZWFzcGVjdHJhdGlvPSJ4TWlkWU1pZCBzbGljZSI+PC9pbWFnZT48L2c+PC9nPjxjaXJjbGUgY3g9IjEwMi44MTQ5MDE4ODU2MzIxOCIgY3k9IjYwLjU5MDIzMTM4MDQ3ODciIHI9IjE2LjczMzEyNjI5MTk5ODk5MiIgZmlsbD0idHJhbnNwYXJlbnQiIGNsYXNzPSJfNzQtRUZXX25vZGVIaXQiPjwvY2lyY2xlPjxhIGFyaWEtbGFiZWw9IkRlbXlzdGlmeWluZyBldmFscyBmb3IgQUkgYWdlbnRzIiBocmVmPSIvcmVzZWFyY2gvZGVteXN0aWZ5aW5nLWV2YWxzLWZvci1haS1hZ2VudHMiPjxjaXJjbGUgY3g9IjkzLjU3NTk4NjA1ODA3MDMxIiBjeT0iMjEuNzA2NTEwMTA4NzI4NTgiIHI9IjE2LjczMzEyNjI5MTk5ODk5MiIgZmlsbD0idHJhbnNwYXJlbnQiIGNsYXNzPSJfNzQtRUZXX25vZGVIaXQiPjwvY2lyY2xlPjwvYT48YSBhcmlhLWxhYmVsPSJDb2RlIGV4ZWN1dGlvbiB3aXRoIE1DUDogQnVpbGRpbmcgbW9yZSBlZmZpY2llbnQgYWdlbnRzIiBocmVmPSIvcmVzZWFyY2gvY29kZS1leGVjdXRpb24td2l0aC1tY3AiPjxjaXJjbGUgY3g9IjE3NS4xNzIyOTMzMzMzMzMzMyIgY3k9IjYwLjAyOTc4NDUxNzE1Njk3IiByPSIxNi43MzMxMjYyOTE5OTg5OTIiIGZpbGw9InRyYW5zcGFyZW50IiBjbGFzcz0iXzc0LUVGV19ub2RlSGl0Ij48L2NpcmNsZT48L2E+PGEgYXJpYS1sYWJlbD0iRXF1aXBwaW5nIGFnZW50cyBmb3IgdGhlIHJlYWwgd29ybGQgd2l0aCBBZ2VudCBTa2lsbHMiIGhyZWY9Ii9yZXNlYXJjaC9lcXVpcHBpbmctYWdlbnRzLWZvci10aGUtcmVhbC13b3JsZC13aXRoLWFnZW50LXNraWxscyI+PGNpcmNsZSBjeD0iMjUuNzQ4MjQwMDAwMDAwMDA2IiBjeT0iNjUuNTE4NzQyMDQ2MTI1NzIiIHI9IjE2LjczMzEyNjI5MTk5ODk5MiIgZmlsbD0idHJhbnNwYXJlbnQiIGNsYXNzPSJfNzQtRUZXX25vZGVIaXQiPjwvY2lyY2xlPjwvYT48YSBhcmlhLWxhYmVsPSJDbGF1ZGUgQ29kZTogQmVzdCBwcmFjdGljZXMgZm9yIGFnZW50aWMgY29kaW5nIiBocmVmPSIvcmVzZWFyY2gvY2xhdWRlLWNvZGUtYmVzdC1wcmFjdGljZXMiPjxjaXJjbGUgY3g9IjI1NC4yNTE3NiIgY3k9Ijc2LjgxMjgwMjcwMDY3NTA0IiByPSIxNi43MzMxMjYyOTE5OTg5OTIiIGZpbGw9InRyYW5zcGFyZW50IiBjbGFzcz0iXzc0LUVGV19ub2RlSGl0Ij48L2NpcmNsZT48L2E+PC9zdmc+){._74-EFW_svg}
:::
::::

::: {.tOQyXa_headline-6 .yApI1G_headline component="Headline"}
Related articles
:::

- :::::: {.yApI1G_card ._8J1zJG_card}
  :::: {.header ._8J1zJG_cardHeader}
  ::: _8J1zJG_eyebrowsWrapper
  Engineering

  Jan 9, 2026
  :::
  ::::

  ::: {._8J1zJG_text lines="3" style="--text-lines:3"}
  [Demystifying evals for AI
  agents](/research/demystifying-evals-for-ai-agents){._8J1zJG_link}
  :::
  ::::::

[View
more[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAiIGhlaWdodD0iMjAiIHZpZXdib3g9IjAgMCAyMCAyMCIgZmlsbD0iY3VycmVudENvbG9yIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHN0eWxlPSJmbGV4LXNocmluazowIiBhcmlhLWhpZGRlbj0idHJ1ZSI+PHBhdGggZD0iTTExLjE0NjUgNC42NDY0OEMxMS4zNDE3IDQuNDUxMjcgMTEuNjU4MiA0LjQ1MTM2IDExLjg1MzUgNC42NDY0OEwxNi44NTM1IDkuNjQ2NDlMMTYuOTE2IDkuNzIyNjdDMTYuOTcwMyA5LjgwNDE4IDE3IDkuOTAwNjEgMTcgMTBDMTcgMTAuMTMyNiAxNi45NDczIDEwLjI1OTggMTYuODUzNSAxMC4zNTM1TDExLjg1MzUgMTUuMzUzNUMxMS42NTgzIDE1LjU0ODYgMTEuMzQxNyAxNS41NDg3IDExLjE0NjUgMTUuMzUzNUMxMC45NTEzIDE1LjE1ODMgMTAuOTUxNCAxNC44NDE4IDExLjE0NjUgMTQuNjQ2NUwxNS4yOTMgMTAuNUgzLjVDMy4yMjM5IDEwLjUgMy4wMDAwNiAxMC4yNzYxIDMgMTBDMyA5LjcyMzg3IDMuMjIzODYgOS41MDAwMSAzLjUgOS41MDAwMUgxNS4yOTNMMTEuMTQ2NSA1LjM1MzUyQzEwLjk1MTQgNS4xNTgyNiAxMC45NTEzIDQuODQxNyAxMS4xNDY1IDQuNjQ2NDhaIiAvPjwvc3ZnPg==)]{.f9ZZrG_icon}](/search?topic=tool-use){.f9ZZrG_button
.f9ZZrG_corner-small .f9ZZrG_variant-tertiary .f9ZZrG_size-small
.f9ZZrG_icon-format-trailing .yApI1G_cta component="AnchorButton"
variant="tertiary" rel="nofollow"}
::::::
:::::::
::::::::

::::::::::::::::::::: {.PA4F1q_body article-body="true" theme="ivory"}
The [Model Context Protocol
(MCP)](https://modelcontextprotocol.io/docs/getting-started/intro){#base-ui-_R_fg2rninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"}
can empower LLM agents with potentially hundreds of tools to solve
real-world tasks. But how do we make those tools maximally effective?

In this post, we describe our most effective techniques for improving
performance in a variety of agentic AI systems^1^.

We begin by covering how you can:

- Build and test prototypes of your tools
- Create and run comprehensive evaluations of your tools with agents
- Collaborate with agents like Claude Code to automatically increase the
  performance of your tools

We conclude with key principles for writing high-quality tools we've
identified along the way:

- Choosing the right tools to implement (and not to implement)
- Namespacing tools to define clear boundaries in functionality
- Returning meaningful context from tools back to agents
- Optimizing tool responses for token efficiency
- Prompt-engineering tool descriptions and specs

::: {.PA4F1q_media-column data-type="image"}
<figure class="Duq99q_e-imageWithCaption">
<img
src="https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max"
style="color:transparent" loading="lazy" decoding="async" data-nimg="1"
sizes="(min-width: 1920px) 872px, (min-width: 1280px) 46vw, (min-width: 768px) 62vw, calc(100vw - 64px)"
srcset="https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=384&amp;q=70&amp;fm=webp&amp;fit=max 384w, https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=640&amp;q=70&amp;fm=webp&amp;fit=max 640w, https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=828&amp;q=70&amp;fm=webp&amp;fit=max 828w, https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=1080&amp;q=70&amp;fm=webp&amp;fit=max 1080w, https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=1440&amp;q=70&amp;fm=webp&amp;fit=max 1440w, https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=1920&amp;q=70&amp;fm=webp&amp;fit=max 1920w, https://assets.claude.com/50174ea4fc501866625b411b73d490f84059560c.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max 2560w"
width="1920" height="1080"
alt="This is an image depicting how an engineer might use Claude Code to evaluate the efficacy of agentic tools." />
<figcaption><div class="tOQyXa_caption-1 -LJkNq_text"
data-component="Caption">
Building an evaluation allows you to systematically measure the
performance of your tools. You can use Claude Code to automatically
optimize your tools against this evaluation.
</div></figcaption>
</figure>
:::

## What is a tool? {#what-is-a-tool .tOQyXa_headline-4 .PA4F1q_reading-column .post-heading component="Headline"}

In computing, deterministic systems produce the same output every time
given identical inputs, while *non-deterministic* systems---like
agents---can generate varied responses even with the same starting
conditions.

When we traditionally write software, we're establishing a contract
between deterministic systems. For instance, a function call like
`getWeather(“NYC”)`{.nsPAba_code} will always fetch the weather in New
York City in the exact same manner every time it is called.

Tools are a new kind of software which reflects a contract between
deterministic systems and non-deterministic agents. When a user asks
\"Should I bring an umbrella today?," an agent might call the weather
tool, answer from general knowledge, or even ask a clarifying question
about location first. Occasionally, an agent might hallucinate or even
fail to grasp how to use a tool.

This means fundamentally rethinking our approach when writing software
for agents: instead of writing tools and [MCP
servers](https://modelcontextprotocol.io/){#base-ui-_R_fgorninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"}
the way we'd write functions and APIs for other developers or systems,
we need to design them for agents.

Our goal is to increase the surface area over which agents can be
effective in solving a wide range of tasks by using tools to pursue a
variety of successful strategies. Fortunately, in our experience, the
tools that are most "ergonomic" for agents also end up being
surprisingly intuitive to grasp as humans.

## How to write tools {#how-to-write-tools .tOQyXa_headline-4 .PA4F1q_reading-column .post-heading component="Headline"}

In this section, we describe how you can collaborate with agents both to
write and to improve the tools you give them. Start by standing up a
quick prototype of your tools and testing them locally. Next, run a
comprehensive evaluation to measure subsequent changes. Working
alongside agents, you can repeat the process of evaluating and improving
your tools until your agents achieve strong performance on real-world
tasks.

### Building a prototype {#building-a-prototype .tOQyXa_headline-5 .PA4F1q_reading-column .post-section component="Headline"}

It can be difficult to anticipate which tools agents will find ergonomic
and which tools they won't without getting hands-on yourself. Start by
standing up a quick prototype of your tools. If you're using [Claude
Code](https://www.anthropic.com/claude-code) to write your tools
(potentially in one-shot), it helps to give Claude documentation for any
software libraries, APIs, or SDKs (including potentially the [MCP
SDK](https://modelcontextprotocol.io/docs/sdk){#base-ui-_R_1t12rninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"})
your tools will rely on. LLM-friendly documentation can commonly be
found in flat `llms.txt`{.nsPAba_code} files on official documentation
sites (here's our
[API's](https://docs.anthropic.com/llms.txt){target="_blank"
rel="noopener noreferrer"}).

Wrapping your tools in a [local MCP
server](https://modelcontextprotocol.io/docs/develop/connect-local-servers){#base-ui-_R_uh4rninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"} or
[Desktop
extension](https://www.anthropic.com/engineering/desktop-extensions)
(DXT) will allow you to connect and test your tools in Claude Code or
the Claude Desktop app.

To connect your local MCP server to Claude Code, run
`claude mcp add <name> <command> [args...]`{.nsPAba_code}.

To connect your local MCP server or DXT to the Claude Desktop app,
navigate to `Settings > Developer`{.nsPAba_code} or
`Settings > Extensions`{.nsPAba_code}, respectively.

Tools can also be passed directly into [Anthropic
API](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview){#base-ui-_R_fharninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"}
calls for programmatic testing.

Test the tools yourself to identify any rough edges. Collect feedback
from your users to build an intuition around the use-cases and prompts
you expect your tools to enable.

### Running an evaluation {#running-an-evaluation .tOQyXa_headline-5 .PA4F1q_reading-column .post-section component="Headline"}

Next, you need to measure how well Claude uses your tools by running an
evaluation. Start by generating lots of evaluation tasks, grounded in
real world uses. We recommend collaborating with an agent to help
analyze your results and determine how to improve your tools. See this
process end-to-end in our [tool evaluation
cookbook](https://platform.claude.com/cookbook/tool-evaluation-tool-evaluation){#base-ui-_R_fhgrninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"}.

::: {.PA4F1q_media-column data-type="image"}
<figure class="Duq99q_e-imageWithCaption">
<img
src="https://assets.claude.com/3a39cc76d1215b134f7e9784c56d8513dd47ee21.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max"
style="color:transparent" loading="lazy" decoding="async" data-nimg="1"
sizes="(min-width: 1920px) 872px, (min-width: 1280px) 46vw, (min-width: 768px) 62vw, calc(100vw - 64px)"
srcset="https://assets.claude.com/3a39cc76d1215b134f7e9784c56d8513dd47ee21.png?w=384&amp;q=70&amp;fm=webp&amp;fit=max 384w, https://assets.claude.com/3a39cc76d1215b134f7e9784c56d8513dd47ee21.png?w=640&amp;q=70&amp;fm=webp&amp;fit=max 640w, https://assets.claude.com/3a39cc76d1215b134f7e9784c56d8513dd47ee21.png?w=828&amp;q=70&amp;fm=webp&amp;fit=max 828w, https://assets.claude.com/3a39cc76d1215b134f7e9784c56d8513dd47ee21.png?w=1080&amp;q=70&amp;fm=webp&amp;fit=max 1080w, https://assets.claude.com/3a39cc76d1215b134f7e9784c56d8513dd47ee21.png?w=1440&amp;q=70&amp;fm=webp&amp;fit=max 1440w, https://assets.claude.com/3a39cc76d1215b134f7e9784c56d8513dd47ee21.png?w=1920&amp;q=70&amp;fm=webp&amp;fit=max 1920w, https://assets.claude.com/3a39cc76d1215b134f7e9784c56d8513dd47ee21.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max 2560w"
width="1920" height="1080"
alt="This graph measures the test set accuracy of human-written vs. Claude-optimized Slack MCP servers." />
<figcaption><div class="tOQyXa_caption-1 -LJkNq_text"
data-component="Caption">
Held-out test set performance of our internal Slack tools
</div></figcaption>
</figure>
:::

#### Generating evaluation tasks {#generating-evaluation-tasks .tOQyXa_headline-6 .PA4F1q_reading-column .post-subsection component="Headline"}

With your early prototype, Claude Code can quickly explore your tools
and create dozens of prompt and response pairs. Prompts should be
inspired by real-world uses and be based on realistic data sources and
services (for example, internal knowledge bases and microservices). We
recommend you avoid overly simplistic or superficial "sandbox"
environments that don't stress-test your tools with sufficient
complexity. Strong evaluation tasks might require multiple tool
calls---potentially dozens.

Here are some examples of strong tasks:

- Schedule a meeting with Jane next week to discuss our latest Acme Corp
  project. Attach the notes from our last project planning meeting and
  reserve a conference room.
- Customer ID 9182 reported that they were charged three times for a
  single purchase attempt. Find all relevant log entries and determine
  if any other customers were affected by the same issue.
- Customer Sarah Chen just submitted a cancellation request. Prepare a
  retention offer. Determine: (1) why they\'re leaving, (2) what
  retention offer would be most compelling, and (3) any risk factors we
  should be aware of before making an offer.

And here are some weaker tasks:

- Schedule a meeting with jane@acme.corp next week.
- Search the payment logs for `purchase_complete`{.nsPAba_code} and
  `customer_id=9182`{.nsPAba_code}.
- Find the cancellation request by Customer ID 45892.

Each evaluation prompt should be paired with a verifiable response or
outcome. Your verifier can be as simple as an exact string comparison
between ground truth and sampled responses, or as advanced as enlisting
Claude to judge the response. Avoid overly strict verifiers that reject
correct responses due to spurious differences like formatting,
punctuation, or valid alternative phrasings.

For each prompt-response pair, you can optionally also specify the tools
you expect an agent to call in solving the task, to measure whether or
not agents are successful in grasping each tool's purpose during
evaluation. However, because there might be multiple valid paths to
solving tasks correctly, try to avoid overspecifying or overfitting to
strategies.

#### Running the evaluation {#running-the-evaluation .tOQyXa_headline-6 .PA4F1q_reading-column .post-subsection component="Headline"}

We recommend running your evaluation programmatically with direct LLM
API calls. Use simple agentic loops (`while`{.nsPAba_code}-loops
wrapping alternating LLM API and tool calls): one loop for each
evaluation task. Each evaluation agent should be given a single task
prompt and your tools.

In your evaluation agents' system prompts, we recommend instructing
agents to output not just structured response blocks (for verification),
but also reasoning and feedback blocks. Instructing agents to output
these *before* tool call and response blocks may increase LLMs'
effective intelligence by triggering chain-of-thought (CoT) behaviors.

If you're running your evaluation with Claude, you can turn on
[interleaved
thinking](https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking#interleaved-thinking){#base-ui-_R_fiarninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"}
for similar functionality "off-the-shelf". This will help you probe why
agents do or don't call certain tools and highlight specific areas of
improvement in tool descriptions and specs.

As well as top-level accuracy, we recommend collecting other metrics
like the total runtime of individual tool calls and tasks, the total
number of tool calls, the total token consumption, and tool errors.
Tracking tool calls can help reveal common workflows that agents pursue
and offer some opportunities for tools to consolidate.

::: {.PA4F1q_media-column data-type="image"}
<figure class="Duq99q_e-imageWithCaption">
<img
src="https://assets.claude.com/4d7c32b695b79f433893434ea1536c5d1851f5bd.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max"
style="color:transparent" loading="lazy" decoding="async" data-nimg="1"
sizes="(min-width: 1920px) 872px, (min-width: 1280px) 46vw, (min-width: 768px) 62vw, calc(100vw - 64px)"
srcset="https://assets.claude.com/4d7c32b695b79f433893434ea1536c5d1851f5bd.png?w=384&amp;q=70&amp;fm=webp&amp;fit=max 384w, https://assets.claude.com/4d7c32b695b79f433893434ea1536c5d1851f5bd.png?w=640&amp;q=70&amp;fm=webp&amp;fit=max 640w, https://assets.claude.com/4d7c32b695b79f433893434ea1536c5d1851f5bd.png?w=828&amp;q=70&amp;fm=webp&amp;fit=max 828w, https://assets.claude.com/4d7c32b695b79f433893434ea1536c5d1851f5bd.png?w=1080&amp;q=70&amp;fm=webp&amp;fit=max 1080w, https://assets.claude.com/4d7c32b695b79f433893434ea1536c5d1851f5bd.png?w=1440&amp;q=70&amp;fm=webp&amp;fit=max 1440w, https://assets.claude.com/4d7c32b695b79f433893434ea1536c5d1851f5bd.png?w=1920&amp;q=70&amp;fm=webp&amp;fit=max 1920w, https://assets.claude.com/4d7c32b695b79f433893434ea1536c5d1851f5bd.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max 2560w"
width="1920" height="1080"
alt="This graph measures the test set accuracy of human-written vs. Claude-optimized Asana MCP servers." />
<figcaption><div class="tOQyXa_caption-1 -LJkNq_text"
data-component="Caption">
Held-out test set performance of our internal Asana tools
</div></figcaption>
</figure>
:::

#### Analyzing results {#analyzing-results .tOQyXa_headline-6 .PA4F1q_reading-column .post-subsection component="Headline"}

Agents are your helpful partners in spotting issues and providing
feedback on everything from contradictory tool descriptions to
inefficient tool implementations and confusing tool schemas. However,
keep in mind that what agents omit in their feedback and responses can
often be more important than what they include. LLMs don't always [say
what they
mean](https://www.anthropic.com/research/tracing-thoughts-language-model).

Observe where your agents get stumped or confused. Read through your
evaluation agents' reasoning and feedback (or CoT) to identify rough
edges. Review the raw transcripts (including tool calls and tool
responses) to catch any behavior not explicitly described in the agent's
CoT. Read between the lines; remember that your evaluation agents don't
necessarily know the correct answers and strategies.

Analyze your tool calling metrics. Lots of redundant tool calls might
suggest some rightsizing of pagination or token limit parameters is
warranted; lots of tool errors for invalid parameters might suggest
tools could use clearer descriptions or better examples. When we
launched Claude's [web search
tool](https://www.anthropic.com/news/web-search), we identified that
Claude was needlessly appending `2025`{.nsPAba_code} to the tool's
`query`{.nsPAba_code} parameter, biasing search results and degrading
performance (we steered Claude in the right direction by improving the
tool description).

### Collaborating with agents {#collaborating-with-agents .tOQyXa_headline-5 .PA4F1q_reading-column .post-section component="Headline"}

You can even let agents analyze your results and improve your tools for
you. Simply concatenate the transcripts from your evaluation agents and
paste them into Claude Code. Claude is an expert at analyzing
transcripts and refactoring lots of tools all at once---for example, to
ensure tool implementations and descriptions remain self-consistent when
new changes are made.

In fact, most of the advice in this post came from repeatedly optimizing
our internal tool implementations with Claude Code. Our evaluations were
created on top of our internal workspace, mirroring the complexity of
our internal workflows, including real projects, documents, and
messages.

We relied on held-out test sets to ensure we did not overfit to our
"training" evaluations. These test sets revealed that we could extract
additional performance improvements even beyond what we achieved with
\"expert\" tool implementations---whether those tools were manually
written by our researchers or generated by Claude itself.

In the next section, we'll share some of what we learned from this
process.

## Principles for writing effective tools {#principles-for-writing-effective-tools .tOQyXa_headline-4 .PA4F1q_reading-column .post-heading component="Headline"}

In this section, we distill our learnings into a few guiding principles
for writing effective tools.

### Choosing the right tools for agents {#choosing-the-right-tools-for-agents .tOQyXa_headline-5 .PA4F1q_reading-column .post-section component="Headline"}

More tools don't always lead to better outcomes. A common error we've
observed is tools that merely wrap existing software functionality or
API endpoints---whether or not the tools are appropriate for agents.
This is because agents have distinct "affordances" to traditional
software---that is, they have different ways of perceiving the potential
actions they can take with those tools

LLM agents have limited \"context\" (that is, there are limits to how
much information they can process at once), whereas computer memory is
cheap and abundant. Consider the task of searching for a contact in an
address book. Traditional software programs can efficiently store and
process a list of contacts one at a time, checking each one before
moving on.

However, if an LLM agent uses a tool that returns ALL contacts and then
has to read through each one token-by-token, it\'s wasting its limited
context space on irrelevant information (imagine searching for a contact
in your address book by reading each page from top-to-bottom---that is,
via brute-force search). The better and more natural approach (for
agents and humans alike) is to skip to the relevant page first (perhaps
finding it alphabetically).

We recommend building a few thoughtful tools targeting specific
high-impact workflows, which match your evaluation tasks and scaling up
from there. In the address book case, you might choose to implement a
`search_contacts`{.nsPAba_code} or `message_contact`{.nsPAba_code} tool
instead of a `list_contacts`{.nsPAba_code} tool.

Tools can consolidate functionality, handling potentially *multiple*
discrete operations (or API calls) under the hood. For example, tools
can enrich tool responses with related metadata or handle frequently
chained, multi-step tasks in a single tool call.

Here are some examples:

- Instead of implementing a `list_users`{.nsPAba_code},
  `list_events`{.nsPAba_code}, and `create_event`{.nsPAba_code} tools,
  consider implementing a `schedule_event`{.nsPAba_code} tool which
  finds availability and schedules an event.
- Instead of implementing a `read_logs`{.nsPAba_code} tool, consider
  implementing a `search_logs`{.nsPAba_code} tool which only returns
  relevant log lines and some surrounding context.
- Instead of implementing `get_customer_by_id`{.nsPAba_code},
  `list_transactions`{.nsPAba_code}, and `list_notes`{.nsPAba_code}
  tools, implement a `get_customer_context`{.nsPAba_code} tool which
  compiles all of a customer's recent & relevant information all at
  once.

Make sure each tool you build has a clear, distinct purpose. Tools
should enable agents to subdivide and solve tasks in much the same way
that a human would, given access to the same underlying resources, and
simultaneously reduce the context that would have otherwise been
consumed by intermediate outputs.

Too many tools or overlapping tools can also distract agents from
pursuing efficient strategies. Careful, selective planning of the tools
you build (or don't build) can really pay off.

### Namespacing your tools {#namespacing-your-tools .tOQyXa_headline-5 .PA4F1q_reading-column .post-section component="Headline"}

Your AI agents will potentially gain access to dozens of MCP servers and
hundreds of different tools--including those by other developers. When
tools overlap in function or have a vague purpose, agents can get
confused about which ones to use.

Namespacing (grouping related tools under common prefixes) can help
delineate boundaries between lots of tools; MCP clients sometimes do
this by default. For example, namespacing tools by service (e.g.,
`asana_search`{.nsPAba_code}, `jira_search`{.nsPAba_code}) and by
resource (e.g., `asana_projects_search`{.nsPAba_code},
`asana_users_search`{.nsPAba_code}), can help agents select the right
tools at the right time.

We have found selecting between prefix- and suffix-based namespacing to
have non-trivial effects on our tool-use evaluations. Effects vary by
LLM and we encourage you to choose a naming scheme according to your own
evaluations.

Agents might call the wrong tools, call the right tools with the wrong
parameters, call too few tools, or process tool responses incorrectly.
By selectively implementing tools whose names reflect natural
subdivisions of tasks, you simultaneously reduce the number of tools and
tool descriptions loaded into the agent's context and offload agentic
computation from the agent's context back into the tool calls
themselves. This reduces an agent's overall risk of making mistakes.

### Returning meaningful context from your tools {#returning-meaningful-context-from-your-tools .tOQyXa_headline-5 .PA4F1q_reading-column .post-section component="Headline"}

In the same vein, tool implementations should take care to return only
high signal information back to agents. They should prioritize
contextual relevance over flexibility, and eschew low-level technical
identifiers (for example: `uuid`{.nsPAba_code},
`256px_image_url`{.nsPAba_code}, `mime_type`{.nsPAba_code}). Fields like
`name`{.nsPAba_code}, `image_url`{.nsPAba_code}, and
`file_type`{.nsPAba_code} are much more likely to directly inform
agents' downstream actions and responses.

Agents also tend to grapple with natural language names, terms, or
identifiers significantly more successfully than they do with cryptic
identifiers. We've found that merely resolving arbitrary alphanumeric
UUIDs to more semantically meaningful and interpretable language (or
even a 0-indexed ID scheme) significantly improves Claude's precision in
retrieval tasks by reducing hallucinations.

In some instances, agents may require the flexibility to interact with
both natural language and technical identifiers outputs, if only to
trigger downstream tool calls (for example,
`search_user(name=’jane’)`{.nsPAba_code} →
`send_message(id=12345)`{.nsPAba_code}). You can enable both by exposing
a simple `response_format`{.nsPAba_code} enum parameter in your tool,
allowing your agent to control whether tools return
`“concise”`{.nsPAba_code} or `“detailed”`{.nsPAba_code} responses
(images below).

You can add more formats for even greater flexibility, similar to
GraphQL where you can choose exactly which pieces of information you
want to receive. Here is an example ResponseFormat enum to control tool
response verbosity:

:::::::::::: {.PA4F1q_media-column data-type="codeBlock"}
::::::::::: PbWBnq_container
:::::::::: PbWBnq_code-container
::::: PbWBnq_header
::: PbWBnq_filename
:::

::: PbWBnq_actions
![](data:image/svg+xml;base64,PHN2ZyBjbGFzcz0ibHFiZEhHX2ljb24iIHdpZHRoPSIxMiIgaGVpZ2h0PSIxMiIgdmlld2JveD0iMCAwIDEyIDEyIj48cGF0aCBkPSJNOS41IDJIMC41QzAuMzY3MzkyIDIgMC4yNDAyMTUgMi4wNTI2OCAwLjE0NjQ0NyAyLjE0NjQ1QzAuMDUyNjc4NSAyLjI0MDIxIDAgMi4zNjczOSAwIDIuNVYxMS41QzAgMTEuNjMyNiAwLjA1MjY3ODUgMTEuNzU5OCAwLjE0NjQ0NyAxMS44NTM2QzAuMjQwMjE1IDExLjk0NzMgMC4zNjczOTIgMTIgMC41IDEySDkuNUM5LjYzMjYxIDEyIDkuNzU5NzkgMTEuOTQ3MyA5Ljg1MzU1IDExLjg1MzZDOS45NDczMiAxMS43NTk4IDEwIDExLjYzMjYgMTAgMTEuNVYyLjVDMTAgMi4zNjczOSA5Ljk0NzMyIDIuMjQwMjEgOS44NTM1NSAyLjE0NjQ1QzkuNzU5NzkgMi4wNTI2OCA5LjYzMjYxIDIgOS41IDJaTTkgMTFIMVYzSDlWMTFaTTEyIDAuNVY5LjVDMTIgOS42MzI2MSAxMS45NDczIDkuNzU5NzkgMTEuODUzNiA5Ljg1MzU1QzExLjc1OTggOS45NDczMiAxMS42MzI2IDEwIDExLjUgMTBDMTEuMzY3NCAxMCAxMS4yNDAyIDkuOTQ3MzIgMTEuMTQ2NCA5Ljg1MzU1QzExLjA1MjcgOS43NTk3OSAxMSA5LjYzMjYxIDExIDkuNVYxSDIuNUMyLjM2NzM5IDEgMi4yNDAyMSAwLjk0NzMyMSAyLjE0NjQ1IDAuODUzNTUzQzIuMDUyNjggMC43NTk3ODUgMiAwLjYzMjYwOCAyIDAuNUMyIDAuMzY3MzkyIDIuMDUyNjggMC4yNDAyMTUgMi4xNDY0NSAwLjE0NjQ0N0MyLjI0MDIxIDAuMDUyNjc4NSAyLjM2NzM5IDAgMi41IDBIMTEuNUMxMS42MzI2IDAgMTEuNzU5OCAwLjA1MjY3ODUgMTEuODUzNiAwLjE0NjQ0N0MxMS45NDczIDAuMjQwMjE1IDEyIDAuMzY3MzkyIDEyIDAuNVoiIGZpbGw9ImN1cnJlbnRDb2xvciIgLz48L3N2Zz4=){.lqbdHG_icon}Copy
:::
:::::

:::::: {.PbWBnq_ScrollArea role="presentation" style="position:relative;--scroll-area-corner-height:0px;--scroll-area-corner-width:0px"}
::::: {.PbWBnq_Viewport .base-ui-disable-scrollbar role="presentation" data-id="base-ui-_R_2cerninpfiv9kcnnb_-viewport" tabindex="-1" style="overflow:scroll"}
:::: {.PbWBnq_Content role="presentation" style="min-width:fit-content"}
::: {}
``` {.PbWBnq_code .text-caption-1-mono style="display:block;overflow-x:auto;background:transparent;color:#4d4d4c;padding:var(--spacing-24);margin:0"}
enum ResponseFormat {
   DETAILED = "detailed",
   CONCISE = "concise"
}
```
:::
::::
:::::
::::::
::::::::::
:::::::::::
::::::::::::

Here's an example of a detailed tool response (206 tokens):

::: {.PA4F1q_media-column data-type="image"}
<figure class="Duq99q_e-imageWithCaption">
<img
src="https://assets.claude.com/539db7ca7a096880267718e85cc47b4fe399237b.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max"
style="color:transparent" loading="lazy" decoding="async" data-nimg="1"
sizes="(min-width: 1920px) 872px, (min-width: 1280px) 46vw, (min-width: 768px) 62vw, calc(100vw - 64px)"
srcset="https://assets.claude.com/539db7ca7a096880267718e85cc47b4fe399237b.png?w=384&amp;q=70&amp;fm=webp&amp;fit=max 384w, https://assets.claude.com/539db7ca7a096880267718e85cc47b4fe399237b.png?w=640&amp;q=70&amp;fm=webp&amp;fit=max 640w, https://assets.claude.com/539db7ca7a096880267718e85cc47b4fe399237b.png?w=828&amp;q=70&amp;fm=webp&amp;fit=max 828w, https://assets.claude.com/539db7ca7a096880267718e85cc47b4fe399237b.png?w=1080&amp;q=70&amp;fm=webp&amp;fit=max 1080w, https://assets.claude.com/539db7ca7a096880267718e85cc47b4fe399237b.png?w=1440&amp;q=70&amp;fm=webp&amp;fit=max 1440w, https://assets.claude.com/539db7ca7a096880267718e85cc47b4fe399237b.png?w=1920&amp;q=70&amp;fm=webp&amp;fit=max 1920w, https://assets.claude.com/539db7ca7a096880267718e85cc47b4fe399237b.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max 2560w"
width="1920" height="1006"
alt="This code snippet depicts an example of a detailed tool response." />
</figure>
:::

Here's an example of a concise tool response (72 tokens):

::: {.PA4F1q_media-column data-type="image"}
<figure class="Duq99q_e-imageWithCaption">
<img
src="https://assets.claude.com/d4f649a66482efb5a80cf14ea85e84974ede1c49.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max"
style="color:transparent" loading="lazy" decoding="async" data-nimg="1"
sizes="(min-width: 1920px) 872px, (min-width: 1280px) 46vw, (min-width: 768px) 62vw, calc(100vw - 64px)"
srcset="https://assets.claude.com/d4f649a66482efb5a80cf14ea85e84974ede1c49.png?w=384&amp;q=70&amp;fm=webp&amp;fit=max 384w, https://assets.claude.com/d4f649a66482efb5a80cf14ea85e84974ede1c49.png?w=640&amp;q=70&amp;fm=webp&amp;fit=max 640w, https://assets.claude.com/d4f649a66482efb5a80cf14ea85e84974ede1c49.png?w=828&amp;q=70&amp;fm=webp&amp;fit=max 828w, https://assets.claude.com/d4f649a66482efb5a80cf14ea85e84974ede1c49.png?w=1080&amp;q=70&amp;fm=webp&amp;fit=max 1080w, https://assets.claude.com/d4f649a66482efb5a80cf14ea85e84974ede1c49.png?w=1440&amp;q=70&amp;fm=webp&amp;fit=max 1440w, https://assets.claude.com/d4f649a66482efb5a80cf14ea85e84974ede1c49.png?w=1920&amp;q=70&amp;fm=webp&amp;fit=max 1920w, https://assets.claude.com/d4f649a66482efb5a80cf14ea85e84974ede1c49.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max 2560w"
width="1920" height="725"
alt="This code snippet depicts a concise tool response." />
<figcaption><div class="tOQyXa_caption-1 -LJkNq_text"
data-component="Caption">
Slack threads and thread replies are identified by unique
<code>thread_ts</code> which are required to fetch thread replies.
<code>thread_ts</code> and other IDs (<code>channel_id</code>,
<code>user_id</code>) can be retrieved from a <code>“detailed”</code>
tool response to enable further tool calls that require these.
<code>“concise”</code> tool responses return only thread content and
exclude IDs. In this example, we use ~⅓ of the tokens with
<code>“concise”</code> tool responses.
</div></figcaption>
</figure>
:::

Even your tool response structure---for example XML, JSON, or
Markdown---can have an impact on evaluation performance: there is no
one-size-fits-all solution. This is because LLMs are trained on
next-token prediction and tend to perform better with formats that match
their training data. The optimal response structure will vary widely by
task and agent. We encourage you to select the best response structure
based on your own evaluation.

### Optimizing tool responses for token efficiency {#optimizing-tool-responses-for-token-efficiency .tOQyXa_headline-5 .PA4F1q_reading-column .post-section component="Headline"}

Optimizing the quality of context is important. But so is optimizing the
*quantity* of context returned back to agents in tool responses.

We suggest implementing some combination of pagination, range selection,
filtering, and/or truncation with sensible default parameter values for
any tool responses that could use up lots of context. For Claude Code,
we restrict tool responses to 25,000 tokens by default. We expect the
effective context length of agents to grow over time, but the need for
context-efficient tools to remain.

If you choose to truncate responses, be sure to steer agents with
helpful instructions. You can directly encourage agents to pursue more
token-efficient strategies, like making many small and targeted searches
instead of a single, broad search for a knowledge retrieval task.
Similarly, if a tool call raises an error (for example, during input
validation), you can prompt-engineer your error responses to clearly
communicate specific and actionable improvements, rather than opaque
error codes or tracebacks.

Here's an example of a truncated tool response:

::: {.PA4F1q_media-column data-type="image"}
<figure class="Duq99q_e-imageWithCaption">
<img
src="https://assets.claude.com/ab8215ec703f716da62dbab2da54367a99435667.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max"
style="color:transparent" loading="lazy" decoding="async" data-nimg="1"
sizes="(min-width: 1920px) 872px, (min-width: 1280px) 46vw, (min-width: 768px) 62vw, calc(100vw - 64px)"
srcset="https://assets.claude.com/ab8215ec703f716da62dbab2da54367a99435667.png?w=384&amp;q=70&amp;fm=webp&amp;fit=max 384w, https://assets.claude.com/ab8215ec703f716da62dbab2da54367a99435667.png?w=640&amp;q=70&amp;fm=webp&amp;fit=max 640w, https://assets.claude.com/ab8215ec703f716da62dbab2da54367a99435667.png?w=828&amp;q=70&amp;fm=webp&amp;fit=max 828w, https://assets.claude.com/ab8215ec703f716da62dbab2da54367a99435667.png?w=1080&amp;q=70&amp;fm=webp&amp;fit=max 1080w, https://assets.claude.com/ab8215ec703f716da62dbab2da54367a99435667.png?w=1440&amp;q=70&amp;fm=webp&amp;fit=max 1440w, https://assets.claude.com/ab8215ec703f716da62dbab2da54367a99435667.png?w=1920&amp;q=70&amp;fm=webp&amp;fit=max 1920w, https://assets.claude.com/ab8215ec703f716da62dbab2da54367a99435667.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max 2560w"
width="1920" height="1162"
alt="This image depicts an example of a truncated tool response." />
</figure>
:::

Here's an example of an unhelpful error response:

::: {.PA4F1q_media-column data-type="image"}
<figure class="Duq99q_e-imageWithCaption">
<img
src="https://assets.claude.com/2445187904704fec8c50af0b950e310ba743fac2.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max"
style="color:transparent" loading="lazy" decoding="async" data-nimg="1"
sizes="(min-width: 1920px) 872px, (min-width: 1280px) 46vw, (min-width: 768px) 62vw, calc(100vw - 64px)"
srcset="https://assets.claude.com/2445187904704fec8c50af0b950e310ba743fac2.png?w=384&amp;q=70&amp;fm=webp&amp;fit=max 384w, https://assets.claude.com/2445187904704fec8c50af0b950e310ba743fac2.png?w=640&amp;q=70&amp;fm=webp&amp;fit=max 640w, https://assets.claude.com/2445187904704fec8c50af0b950e310ba743fac2.png?w=828&amp;q=70&amp;fm=webp&amp;fit=max 828w, https://assets.claude.com/2445187904704fec8c50af0b950e310ba743fac2.png?w=1080&amp;q=70&amp;fm=webp&amp;fit=max 1080w, https://assets.claude.com/2445187904704fec8c50af0b950e310ba743fac2.png?w=1440&amp;q=70&amp;fm=webp&amp;fit=max 1440w, https://assets.claude.com/2445187904704fec8c50af0b950e310ba743fac2.png?w=1920&amp;q=70&amp;fm=webp&amp;fit=max 1920w, https://assets.claude.com/2445187904704fec8c50af0b950e310ba743fac2.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max 2560w"
width="1920" height="733"
alt="This image depicts an example of an unhelpful tool response." />
</figure>
:::

Here's an example of a helpful error response:

::: {.PA4F1q_media-column data-type="image"}
<figure class="Duq99q_e-imageWithCaption">
<img
src="https://assets.claude.com/810661bd44a35fb273806ae95160040155978c3e.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max"
style="color:transparent" loading="lazy" decoding="async" data-nimg="1"
sizes="(min-width: 1920px) 872px, (min-width: 1280px) 46vw, (min-width: 768px) 62vw, calc(100vw - 64px)"
srcset="https://assets.claude.com/810661bd44a35fb273806ae95160040155978c3e.png?w=384&amp;q=70&amp;fm=webp&amp;fit=max 384w, https://assets.claude.com/810661bd44a35fb273806ae95160040155978c3e.png?w=640&amp;q=70&amp;fm=webp&amp;fit=max 640w, https://assets.claude.com/810661bd44a35fb273806ae95160040155978c3e.png?w=828&amp;q=70&amp;fm=webp&amp;fit=max 828w, https://assets.claude.com/810661bd44a35fb273806ae95160040155978c3e.png?w=1080&amp;q=70&amp;fm=webp&amp;fit=max 1080w, https://assets.claude.com/810661bd44a35fb273806ae95160040155978c3e.png?w=1440&amp;q=70&amp;fm=webp&amp;fit=max 1440w, https://assets.claude.com/810661bd44a35fb273806ae95160040155978c3e.png?w=1920&amp;q=70&amp;fm=webp&amp;fit=max 1920w, https://assets.claude.com/810661bd44a35fb273806ae95160040155978c3e.png?w=2560&amp;q=70&amp;fm=webp&amp;fit=max 2560w"
width="1920" height="850"
alt="This image depicts an example of a helpful error response." />
<figcaption><div class="tOQyXa_caption-1 -LJkNq_text"
data-component="Caption">
Tool truncation and error responses can steer agents towards more
token-efficient tool-use behaviors (using filters or pagination) or give
examples of correctly formatted tool inputs.
</div></figcaption>
</figure>
:::

### Prompt-engineering your tool descriptions {#prompt-engineering-your-tool-descriptions .tOQyXa_headline-5 .PA4F1q_reading-column .post-section component="Headline"}

We now come to one of the most effective methods for improving tools:
prompt-engineering your tool descriptions and specs. Because these are
loaded into your agents' context, they can collectively steer agents
toward effective tool-calling behaviors.

When writing tool descriptions and specs, think of how you would
describe your tool to a new hire on your team. Consider the context that
you might implicitly bring---specialized query formats, definitions of
niche terminology, relationships between underlying resources---and make
it explicit. Avoid ambiguity by clearly describing (and enforcing with
strict data models) expected inputs and outputs. In particular, input
parameters should be unambiguously named: instead of a parameter named
`user`{.nsPAba_code}, try a parameter named `user_id`{.nsPAba_code}.

With your evaluation you can measure the impact of your prompt
engineering with greater confidence. Even small refinements to tool
descriptions can yield dramatic improvements. Claude Sonnet 3.5 achieved
state-of-the-art performance on the [SWE-bench
Verified](https://www.anthropic.com/engineering/swe-bench-sonnet)
evaluation after we made precise refinements to tool descriptions,
dramatically reducing error rates and improving task completion.

You can find other best practices for tool definitions in our [Developer
Guide](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use#best-practices-for-tool-definitions){#base-ui-_R_ulmrninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"}.
If you're building tools for Claude, we also recommend reading about how
tools are dynamically loaded into Claude's [system
prompt](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use#tool-use-system-prompt){#base-ui-_R_v5mrninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"}.
Lastly, if you're writing tools for an MCP server, [tool
annotations](https://modelcontextprotocol.io/specification/2025-06-18/server/tools){#base-ui-_R_vlmrninpfiv9kcnnb_
base-ui-tooltip-trigger="" target="_blank" rel="noopener noreferrer"}
help disclose which tools require open-world access or make destructive
changes.

## Looking ahead {#looking-ahead .tOQyXa_headline-4 .PA4F1q_reading-column .post-heading component="Headline"}

To build effective tools for agents, we need to re-orient our software
development practices from predictable, deterministic patterns to
non-deterministic ones.

Through the iterative, evaluation-driven process we've described in this
post, we\'ve identified consistent patterns in what makes tools
successful: Effective tools are intentionally and clearly defined, use
agent context judiciously, can be combined together in diverse
workflows, and enable agents to intuitively solve real-world tasks.

In the future, we expect the specific mechanisms through which agents
interact with the world to evolve---from updates to the MCP protocol to
upgrades to the underlying LLMs themselves. With a systematic,
evaluation-driven approach to improving tools for agents, we can ensure
that as agents become more capable, the tools they use will evolve
alongside them.
:::::::::::::::::::::
::::::::::::::::::::::::::::

:::::::::::: {.section .UxquqW_Section .theme-slate}
::::::::::: {.Bo9kyq_container component="CSSGrid.Container"}
:::::::::: {.Bo9kyq_standard .Bo9kyq_flow-row .UxquqW_Grid component="CSSGrid.Standard"}
:::: {.Bo9kyq_m-full .Bo9kyq_t-span-10 .Bo9kyq_t-start-2 .Bo9kyq_d-span-5 .Bo9kyq_d-start-1 component="CSSGrid.Item"}
::: {style="visibility:hidden"}
## Acknowledgments {#acknowledgments .tOQyXa_headline-3 .text-subheadline-2 component="Headline"}
:::
::::

::::::: {.Bo9kyq_m-full .Bo9kyq_t-span-10 .Bo9kyq_t-start-2 .Bo9kyq_d-span-7 .Bo9kyq_d-start-6 component="CSSGrid.Item"}
:::::: {.UxquqW_Content style="visibility:hidden"}
::::: UxquqW_Block
:::: UxquqW_BlockContent
::: {.RMuY0W_root .RMuY0W_secondary .YQKUZG_wrapper component="RichTextWrapper"}
Written by Ken A with valuable contributions from colleagues across
Research (Barry Zhang, Zachary Witten, Daniel Jiang, Matt Bell, Maggie
Vo), MCP (Theodora Chu, John Welsh, David Soria Parra, Adam Jones),
Product Engineering (Santiago Seira), Marketing (Molly Vorwerck), Design
(Drew Roper), and Applied AI (Christian Ryan, Alexander Bricken).

^1^Beyond training the underlying LLMs themselves.
:::
::::
:::::
::::::
:::::::
::::::::::
:::::::::::
::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::
