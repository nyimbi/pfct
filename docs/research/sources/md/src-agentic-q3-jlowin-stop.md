::::::::::::::::::::::: {.max-w-6xl .mx-auto .px-8 role="main" astro-cid-pa3ga7zk=""}
::::: {.blog-header .mt-16 .mb-8 astro-cid-pa3ga7zk=""}
:::: {.header .container .max-w-6xl .mx-auto .px-8 .space-y-6 .text-center}
July 10, 2025 [\|]{.text-slate-300 .mx-3} [Jeremiah
Lowin](/about){.hover:text-slate-600 .transition-colors}

# Stop Converting Your REST APIs to MCP {#stop-converting-your-rest-apis-to-mcp .text-5xl .font-bold}

Your auto-generated MCP is bad, and you should feel bad.

::: {.flex .items-center .justify-center .gap-4 .text-xs .font-mono .text-slate-400}
[
![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDUxMiA1MTIiIGNsYXNzPSJ3LTMgaC0zIiBkYXRhLWljb249ImZhNy1yZWd1bGFyOmhlYXJ0Ij4gIDx1c2UgeGxpbms6aHJlZj0iI2FpOmZhNy1yZWd1bGFyOmhlYXJ0IiAvPiAgPC9zdmc+){.w-3
.h-3} 154 ]{.flex .items-center .gap-1} [
![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMS4xM2VtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDU3NiA1MTIiIGNsYXNzPSJ3LTMgaC0zIiBkYXRhLWljb249ImZhNy1zb2xpZDpyZXR3ZWV0Ij4gIDxzeW1ib2wgaWQ9ImFpOmZhNy1zb2xpZDpyZXR3ZWV0Ij48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0xMTguNiA0MS40Yy0xMi41LTEyLjUtMzIuOC0xMi41LTQ1LjMgMGwtNjQgNjRjLTkuMiA5LjItMTEuOSAyMi45LTYuOSAzNC45UzE5LjEgMTYwIDMyIDE2MGgzMnYyMjRjMCA1MyA0MyA5NiA5NiA5NmgxMjhjMTcuNyAwIDMyLTE0LjMgMzItMzJzLTE0LjMtMzItMzItMzJIMTYwYy0xNy43IDAtMzItMTQuMy0zMi0zMlYxNjBoMzJjMTIuOSAwIDI0LjYtNy44IDI5LjYtMTkuOHMyLjItMjUuNy02LjktMzQuOWwtNjQtNjR6bTMzOC44IDQyOS4yYzEyLjUgMTIuNSAzMi44IDEyLjUgNDUuMyAwbDY0LTY0YzkuMi05LjIgMTEuOS0yMi45IDYuOS0zNC45UzU1Ni45IDM1MiA1NDQgMzUyaC0zMlYxMjhjMC01My00My05Ni05Ni05NkgyODhjLTE3LjcgMC0zMiAxNC4zLTMyIDMyczE0LjMgMzIgMzIgMzJoMTI4YzE3LjcgMCAzMiAxNC4zIDMyIDMydjIyNGgtMzJjLTEyLjkgMC0yNC42IDcuOC0yOS42IDE5LjhzLTIuMiAyNS43IDYuOSAzNC45bDY0IDY0eiIgLz48L3N5bWJvbD48dXNlIHhsaW5rOmhyZWY9IiNhaTpmYTctc29saWQ6cmV0d2VldCIgLz4gIDwvc3ZnPg==){.w-3
.h-3} 4 ]{.flex .items-center .gap-1} [
![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDUxMiA1MTIiIGNsYXNzPSJ3LTMgaC0zIiBkYXRhLWljb249ImZhNy1yZWd1bGFyOmNvbW1lbnQiPiAgPHN5bWJvbCBpZD0iYWk6ZmE3LXJlZ3VsYXI6Y29tbWVudCI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNNTEuOSAzODQuOUMxOS4zIDM0NC42IDAgMjk0LjQgMCAyNDBDMCAxMDcuNSAxMTQuNiAwIDI1NiAwczI1NiAxMDcuNSAyNTYgMjQwcy0xMTQuNiAyNDAtMjU2IDI0MGMtMzYuNSAwLTcxLjItNy4yLTEwMi42LTIwTDM3IDUwOS45Yy0zLjcgMS42LTcuNSAyLjEtMTEuNSAyLjFDMTEuNCA1MTIgMCA1MDAuNiAwIDQ4Ni41YzAtNC4zIDEuMS04LjUgMy4xLTEyLjJ6bTM3LjMtMzAuMmMxMi4yIDE1LjEgMTQuMSAzNi4xIDQuOCA1My4yTDc2IDQ0MWw1OC41LTI1LjFjMTEuOC01LjEgMjUuMi01LjIgMzcuMS0uM2MyNS43IDEwLjUgNTQuMiAxNi40IDg0LjMgMTYuNGMxMTcuOCAwIDIwOC04OC44IDIwOC0xOTJTMzczLjggNDggMjU2IDQ4UzQ4IDEzNi44IDQ4IDI0MGMwIDQyLjggMTUuMSA4Mi40IDQxLjIgMTE0LjciIC8+PC9zeW1ib2w+PHVzZSB4bGluazpocmVmPSIjYWk6ZmE3LXJlZ3VsYXI6Y29tbWVudCIgLz4gIDwvc3ZnPg==){.w-3
.h-3} 28 ]{.flex .items-center .gap-1}
:::
::::
:::::

:::: {.my-16 .flex .justify-center astro-cid-pa3ga7zk=""}
::: {.hero-media astro-cid-rhl547ol=""}
Your browser does not support the video tag.
:::
::::

::::::::::::::::: {.flex .justify-center astro-cid-pa3ga7zk=""}
::::: {.max-w-none .prose .prose-base .prose-slate .-- .Text .prose-h1:font-bold .prose-h1:text-3xl .-- .Images .prose-img:rounded-xl .-- .Italics .prose-em:bg-orange-100/60 .prose-em:px-0.5 .prose-em:rounded-sm .-- .Bold .prose-strong:bg-cyan-100/60 .prose-strong:px-0.5 .prose-strong:rounded-sm .--- .Links .prose-a:decoration-1 .prose-a:decoration-lightblue-600 .prose-a:font-bold .prose-a:underline .prose-a:underline-offset-4 .hover:prose-a:decoration-2 .--- .Code .prose-code:text-sm .prose-code:font-light .--- .Inline .Code .prose-code-inline:text-orange-600 .prose-code-inline:bg-orange-50 .prose-code-inline:ring-orange-400/20 .prose-code-inline:rounded-md .prose-code-inline:text-sm .prose-code-inline:px-2 .prose-code-inline:py-1 .prose-code-inline:ring-1 .prose-code-inline:ring-inset .--- .Blockquote .prose-blockquote:text-lg .prose-blockquote:font-light .prose-blockquote:text-gray-500 .prose-blockquote:border-l-4 .prose-blockquote:border-lightblue-400/70 .prose-blockquote:pl-4 .prose-blockquote:ml-4 .prose-blockquote:mt-4 astro-cid-apjhz64k=""}
FastMCP's [OpenAPI
converter](https://gofastmcp.com/integrations/openapi) has become the
most popular tool for auto-generating MCP servers from REST APIs. I'm
excited about that, because I built the feature to feel like magic: a
single line of code to expose your entire REST API to an LLM. It's the
ultimate shortcut, and for quick prototypes, it's amazing.

But now I need you to stop using it so much.

I've come to realize that it can paper over a fundamental problem: *an
API built for a human will poison your AI agent.* In practice, LLMs
achieve significantly better performance with well-designed, tailored
MCP servers than with auto-converted ones. The reason goes right to the
core of how agents and humans interact with software, and how we design
technical products for each consumer.

A good REST API is generous. It is a model of discoverability and
atomicity. It offers hundreds of single-serving endpoints, flexible
parameters, and endless options because programmatic iteration is cheap.
Human developers are brilliant at doing discovery once and subseqeuently
ignoring what's irrelevant, and their code can chain together atomic
calls --- `get_user()`, then `get_orders(user_id)`, then
`get_order_details(order_id)` --- with quick network hops to achieve
complex outcomes. For them, more choice is good. We use properties like
idempotency, pagination, and caching to make our APIs more efficient in
the face of relatively deterministic access patterns.

But when you hand this interface to an agent, you're not empowering it;
you're drowning it.

Agentic iteration is brutally expensive. First, there's the **literal
cost of context**. An LLM must process the name, description, and
parameters of every single tool you provide, every single time it
reasons. For an agent, many programmatic choices imply a bloated
context, and every extra endpoint is a tax paid in tokens and latency on
every interaction. Second, **atomicity is an agent anti-pattern**. Each
tool call an LLM makes is an expensive round trip involving a full
reasoning cycle. Forcing an agent to chain multiple atomic calls is
slow, error-prone, and burns through tokens.

Moreover, **context pollution is the silent killer of contemporary
agentic workflows.** Many users do not realize that their toolkits ---
including MCP servers --- may inject thousands more tokens than even
their custom system prompts. Your agent stops being a helpful assistant
and becomes an obsessive API librarian, endlessly debating the nuances
of your endpoints instead of achieving its actual behavioral goal. More
tool calls reinforce that behavior, and your agent gets slower, dumber,
and more expensive with every interaction.

So when I see the community's enthusiasm for auto-generating MCP servers
from massive OpenAPI specs, it makes me think:

![I\'ve got a bad feeling about
this](/_vercel/image?url=_astro%2Fbad-feeling.TffNxw9B.webp&w=640&q=100&dpl=dpl_AaYopXEtdPNvpADeSEggRQfovmBe){.shadow-lg
.mx-auto loading="lazy" decoding="async" fetchpriority="auto"
inputtedwidth="540" width="540" height="225"}

An API that is "sophisticated" for a human is one with rich, composable,
atomic parts. An API that is "sophisticated" for an agent is one that is
ruthlessly curated and minimalist.

We see the practical consequences of this mismatch in FastMCP's GitHub
repo almost daily. "The LLM timed out trying to decide between
create_invoice and generate_invoice." "My agent hallucinated a
get_all_users_with_blue_eyes endpoint because the 50 other user-related
tools made it seem plausible." "How do I prevent the LLM from trying to
call the DELETE /everything endpoint I forgot was in my spec?" These are
the predictable results of a flawed premise and the belief that context
should be stuffed, not pruned.

The truth is, it's far easier to build a clean, curated MCP server than
it is to debug an LLM that's lost in the labyrinth of an auto-generated
REST API. As [Maxime Beauchemin recently put
it](https://www.linkedin.com/feed/update/urn:li:activity:7343322701446397953/?commentUrn=urn%3Ali%3Acomment%3A%28activity%3A7343322701446397953%2C7343333026455539713%29):

> \[We must\] not only enumerate but also qualify each service, as it's
> trivial for anyone to write a quick REST-API wrapper and call it done,
> where in reality we're discovering that considerations around API
> design for LLMs are significantly different from the ones we've been
> using for REST forever.

FastMCP's OpenAPI converter **is** a valuable tool for bootstrapping.
But we have to be disciplined. We can't let this convenient shortcut
ultimately create more problems than it solves.

So, what's the right way forward? The goal isn't to abandon our existing
APIs, but to treat them as a source of truth to be carefully translated,
not a finished product to be carelessly wrapped.

1.  **Bootstrap, Don't Deploy.** Use the `FastMCP.from_openapi()`
    feature for what it's truly good for: bootstrapping. Use it to
    quickly explore what's possible, to see your tools through an
    agent's eyes, or to run a quick internal demo. But do not ship it to
    production.

2.  **Curate Aggressively.** The act of curation is now a core part of
    building for agents. Instead of exposing the raw tool, use a
    transformation to craft a new, LLM-friendly version. FastMCP's
    `Tool.from_tool()` was built for exactly this. Take that messy
    `generic_search(q, lim, fq, …)` tool and transform it into a clean
    `find_products(keyword: str)`. Rename cryptic arguments. Hide
    irrelevant parameters with default values. This is where the real
    work lies.

3.  **Start with the Agent Story.** For your most critical workflows,
    build a new, minimal MCP server from scratch. Don't start with your
    API spec. Start with the [agent
    story](/blog/as-an-agent-the-new-user-story): *"As an agent, given
    `{context}`, I use `{tools}` to achieve `{outcome}`."* Then, build
    *only* the tools required to fulfill that story.

The promise of AI agents isn't just to make our existing software
"chatty." It's an opportunity to design cleaner, more intentional,
machine-first interfaces. **Stop converting your REST APIs. Start
curating them.**

:::: {.subscription-card .border-t .mt-12 .-mb-4 astro-cid-pa3ga7zk=""}
::: {.w-full .max-auto}
## Subscribe {#subscribe .pb-2 .text-lg .font-medium}
:::
::::
:::::

::::::::::::: {.section .text-sm .text-slate-600 .border-t .border-slate-200 .mt-12 .pt-12}
## Comments {#comments-label .text-lg .font-medium .mt-0 .mb-4}

Join the conversation by posting on social media.

:::::::::::: {#comments-container .space-y-4 .mt-6}
::::::: {.bluesky-comment .mb-3 timestamp="1752221566937" likes="1" astro-cid-pmgd764u=""}
:::::: {.rounded-lg .p-4 .ring-1 .transition-all .bg-slate-50/40 .ring-slate-100 .hover:ring-slate-200 astro-cid-pmgd764u=""}
::: {.flex .items-center .gap-2 .mb-2 .text-sm astro-cid-pmgd764u=""}
![Gus\'s
avatar](https://cdn.bsky.app/img/avatar/plain/did:plc:yhcfu6e6iilwwfc4wdxpvbew/bafkreicfi4gzmgftavad7ce6wfbynfbgtebke47eya5ibvjivq6pbyt56a){.w-6
.h-6 .rounded-full astro-cid-pmgd764u=""}
[Gus](https://bsky.app/profile/gusthema.bsky.social){.font-semibold
.text-slate-700 .hover:text-lightblue-600 .hover:underline
target="_blank" rel="noopener noreferrer" astro-cid-pmgd764u=""}
[•]{.text-slate-400 astro-cid-pmgd764u=""} Jul 11, 2025
[•]{.text-slate-400 astro-cid-pmgd764u=""}
[BSky](https://bsky.app/profile/did:plc:yhcfu6e6iilwwfc4wdxpvbew/post/3ltofk2ldb227){.text-xs
.font-semibold .text-lightblue-500 .hover:underline target="_blank"
rel="noopener noreferrer" astro-cid-pmgd764u=""}
:::

::: {.prose .prose-sm .max-w-none .text-slate-700 .comment-content astro-cid-pmgd764u=""}
great article, thanks for sharing!
:::

::: {.flex .gap-4 .mt-3 .text-xs .text-slate-400 astro-cid-pmgd764u=""}
[
![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMWVtIiBoZWlnaHQ9IjFlbSIgdmlld2JveD0iMCAwIDUxMiA1MTIiIGNsYXNzPSJ3LTMgaC0zIiBkYXRhLWFzdHJvLWNpZC1wbWdkNzY0dT0idHJ1ZSIgZGF0YS1pY29uPSJmYTctcmVndWxhcjpoZWFydCI+ICA8c3ltYm9sIGlkPSJhaTpmYTctcmVndWxhcjpoZWFydCI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNMzc4LjkgODBjLTI3LjMgMC01MyAxMy4xLTY5IDM1LjJsLTM0LjQgNDcuNmMtNC41IDYuMi0xMS43IDkuOS0xOS40IDkuOXMtMTQuOS0zLjctMTkuNC05LjlsLTM0LjQtNDcuNmMtMTYtMjIuMS00MS43LTM1LjItNjktMzUuMmMtNDcgMC04NS4xIDM4LjEtODUuMSA4NS4xYzAgNDkuOSAzMiA5OC40IDY4LjEgMTQyLjNjNDEuMSA1MCA5MS40IDk0IDEyNS45IDEyMC4zYzMuMiAyLjQgNy45IDQuMiAxNCA0LjJzMTAuOC0xLjggMTQtNC4yYzM0LjUtMjYuMyA4NC44LTcwLjQgMTI1LjktMTIwLjNjMzYuMi00My45IDY4LjEtOTIuNCA2OC4xLTE0Mi4zYzAtNDctMzguMS04NS4xLTg1LjEtODUuMXpNMjcxIDg3LjFDMjk2IDUyLjUgMzM2LjIgMzIgMzc4LjkgMzJDNDUyLjQgMzIgNTEyIDkxLjYgNTEyIDE2NS4xYzAgNjguNi00Mi45IDEyOC45LTc5LjEgMTcyLjhjLTQ0LjEgNTMuNi05Ny4zIDEwMC4xLTEzMy44IDEyNy45Yy0xMi4zIDkuNC0yNy41IDE0LjEtNDMuMSAxNC4xcy0zMC44LTQuNy00My4xLTE0LjFDMTc2LjQgNDM4IDEyMy4yIDM5MS41IDc5LjEgMzM4QzQyLjkgMjk0LjEgMCAyMzMuNyAwIDE2NS4xQzAgOTEuNiA1OS42IDMyIDEzMy4xIDMyQzE3NS44IDMyIDIxNiA1Mi41IDI0MSA4Ny4xbDE1IDIwLjd6IiAvPjwvc3ltYm9sPjx1c2UgeGxpbms6aHJlZj0iI2FpOmZhNy1yZWd1bGFyOmhlYXJ0IiAvPiAgPC9zdmc+){.w-3
.h-3} [1]{.likes-count astro-cid-pmgd764u=""} ]{.flex .items-center
.gap-1 astro-cid-pmgd764u=""}
:::
::::::
:::::::

:::::: {.bluesky-comment .mb-3 timestamp="1769709554957" likes="0" astro-cid-pmgd764u=""}
::::: {.rounded-lg .p-4 .ring-1 .transition-all .bg-slate-50/40 .ring-slate-100 .hover:ring-slate-200 astro-cid-pmgd764u=""}
::: {.flex .items-center .gap-2 .mb-2 .text-sm astro-cid-pmgd764u=""}
![Tanishq\'s
avatar](https://cdn.bsky.app/img/avatar/plain/did:plc:h3jxkxuatewtari4lunpfqru/bafkreifunedslqptqjdcxrbpjry2aueeqpl3bvbxbmeiairkdj72xiefcm){.w-6
.h-6 .rounded-full astro-cid-pmgd764u=""}
[Tanishq](https://bsky.app/profile/tanishq.life){.font-semibold
.text-slate-700 .hover:text-lightblue-600 .hover:underline
target="_blank" rel="noopener noreferrer" astro-cid-pmgd764u=""}
[•]{.text-slate-400 astro-cid-pmgd764u=""} Jan 29 [•]{.text-slate-400
astro-cid-pmgd764u=""}
[BSky](https://bsky.app/profile/did:plc:h3jxkxuatewtari4lunpfqru/post/3mdleiouvr22h){.text-xs
.font-semibold .text-lightblue-500 .hover:underline target="_blank"
rel="noopener noreferrer" astro-cid-pmgd764u=""}
:::

::: {.prose .prose-sm .max-w-none .text-slate-700 .comment-content astro-cid-pmgd764u=""}
Was thinking of using the existing fastAPI API, but after reading this,
I'll write a separate version for mcp.
:::
:::::
::::::
::::::::::::
:::::::::::::
:::::::::::::::::
:::::::::::::::::::::::
