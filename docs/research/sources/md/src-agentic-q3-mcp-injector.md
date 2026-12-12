:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content}
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#abs-outer}
:::::::::::: leftcolumn
::: subheader
# Computer Science \> Software Engineering
:::

::: header-breadcrumbs-mobile
**arXiv:2610.32555** (cs)
:::

:::::::: {#content-inner}
::::::: {#abs}
::: dateline
\[Submitted on 23 Oct 2026\]
:::

# [Title:]{.descriptor}Tool-Calling LLM Agents Under Realistic MCP Faults: Scale Does Not Purchase Fault Tolerance {#titletool-calling-llm-agents-under-realistic-mcp-faults-scale-does-not-purchase-fault-tolerance .title .mathjax}

::: authors
[Authors:]{.descriptor}[Antonio Ken
Iannillo](https://arxiv.org/search/cs?searchtype=author&query=Iannillo,+A+K){rel="nofollow"},
[Joshua Segun
Owotogbe](https://arxiv.org/search/cs?searchtype=author&query=Owotogbe,+J+S){rel="nofollow"},
[Roberto
Natella](https://arxiv.org/search/cs?searchtype=author&query=Natella,+R){rel="nofollow"},
[Francesco
Avallone](https://arxiv.org/search/cs?searchtype=author&query=Avallone,+F){rel="nofollow"},
[Kristina
Kudryavtseva](https://arxiv.org/search/cs?searchtype=author&query=Kudryavtseva,+K){rel="nofollow"},
[Indika
Kumara](https://arxiv.org/search/cs?searchtype=author&query=Kumara,+I){rel="nofollow"}
:::

::: {#download-button-info hidden=""}
View a PDF of the paper titled Tool-Calling LLM Agents Under Realistic
MCP Faults: Scale Does Not Purchase Fault Tolerance, by Antonio Ken
Iannillo and 5 other authors
:::

[View PDF](/pdf/2610.32555){.mobile-submission-download} [HTML
(experimental)](https://arxiv.org/html/2610.32555v1){.mobile-submission-download}

> [Abstract:]{.descriptor}LLM agents increasingly rely on external tools
> exposed via the Model Context Protocol (MCP), yet current benchmarks
> assume tools respond correctly and on time, leaving agent resilience
> to realistic tool failures untested. We introduce MCP-Injector, a
> drop-in, protocol-aware fault-injection middleware that interposes on
> the MCP tool-call path with controlled persistence (permanent,
> transient, intermittent) and seedable schedules. Its fault model is
> calibrated to the observed incident distribution (failure mode x
> persistence) of the public MCP ecosystem, mined from 57,240 issue and
> pull-request threads across 1,774 open-source MCP repositories. In a
> 1,350-cell experiment crossing two backbone sizes (20B, 120B), three
> agent stacks (custom multi-round plan-and-execute, OpenAI Agents SDK,
> LangChain), and three fault injection conditions, we find that faults
> drawn from this permanent-heavy stress profile cause severe quality
> degradation (task-completion score falls by 60%, from 8.08 to 3.23 out
> of 10), and that scale does not purchase fault tolerance for the two
> gpt-oss backbones we test: the 120B retains no larger share of its
> fault-free score under faults (resilience-ratio model, \$p = 0.96\$),
> and its completion rate under faults is, if anything, lower (91.1% vs.
> 95.6%; difference 4.4 points, 95% CI \$\[-0.2, 9.3\]\$). Agent stacks
> differ in how well they absorb faults, which suggests that
> framework-level error handling matters more than model scale. These
> results demonstrate that capability benchmarks alone can mask
> operational brittleness, motivating protocol-aware fault injection as
> a complementary evaluation dimension for tool-calling agents.

::: metatable
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Comments:                                                           | Accepted at NeurIPS 2026 (poster). 10 pages of main text plus appendices and the NeurIPS checklist. Code and data: [this https URL](https://gitlab.com/uniluxembourg/snt/sedan/papers/mcp-injector){.link-external .link-https rel="external noopener nofollow"} (archived at [this https URL](https://doi.org/10.5281/zenodo.23573765){.link-external .link-https rel="external noopener nofollow"})                                                                                                                                                                                                                                                                                                                                                                           |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Subjects:                                                           | [Software Engineering (cs.SE)]{.primary-subject}; Artificial Intelligence (cs.AI)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| [ACM]{.abbr                                                         | D.2.5; I.2.7                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| title="Association of Computing Machinery Classification"} classes: |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Cite as:                                                            | [[arXiv:2610.32555](https://arxiv.org/abs/2610.32555) \[cs.SE\]]{.arxivid}                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                     | (or [ [arXiv:2610.32555v1](https://arxiv.org/abs/2610.32555v1) \[cs.SE\]]{.arxivid} for this version)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                     | [https://doi.org/10.48550/arXiv.2610.32555](https://doi.org/10.48550/arXiv.2610.32555){#arxiv-doi-link}                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|                                                                     |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|                                                                     | :::: button-and-tooltip                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|                                                                     | ![](data:image/svg+xml;base64,PHN2ZyBoZWlnaHQ9IjE1IiByb2xlPSJwcmVzZW50YXRpb24iIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgdmlld2JveD0iMCAwIDUxMiA1MTIiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTI1NiA4QzExOS4wNDMgOCA4IDExOS4wODMgOCAyNTZjMCAxMzYuOTk3IDExMS4wNDMgMjQ4IDI0OCAyNDhzMjQ4LTExMS4wMDMgMjQ4LTI0OEM1MDQgMTE5LjA4MyAzOTIuOTU3IDggMjU2IDh6bTAgMTEwYzIzLjE5NiAwIDQyIDE4LjgwNCA0MiA0MnMtMTguODA0IDQyLTQyIDQyLTQyLTE4LjgwNC00Mi00MiAxOC44MDQtNDIgNDItNDJ6bTU2IDI1NGMwIDYuNjI3LTUuMzczIDEyLTEyIDEyaC04OGMtNi42MjcgMC0xMi01LjM3My0xMi0xMnYtMjRjMC02LjYyNyA1LjM3My0xMiAxMi0xMmgxMnYtNjRoLTEyYy02LjYyNyAwLTEyLTUuMzczLTEyLTEydi0yNGMwLTYuNjI3IDUuMzczLTEyIDEyLTEyaDY0YzYuNjI3IDAgMTIgNS4zNzMgMTIgMTJ2MTAwaDEyYzYuNjI3IDAgMTIgNS4zNzMgMTIgMTJ2MjR6IiBjbGFzcyAvPjwvc3ZnPg==) |
|                                                                     | [Focus to learn more]{.visually-hidden}                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|                                                                     |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|                                                                     | ::: {#more-info-desc-1 role="tooltip"}                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|                                                                     | []{.left-corner} arXiv-issued DOI via DataCite                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|                                                                     | :::                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|                                                                     | ::::                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
:::
:::::::
::::::::

::: submission-history
## Submission history

From: Antonio Ken Iannillo \[[view
email](/show-email/c7fcf7c4/2610.32555){rel="nofollow"}\]\
**\[v1\]** Fri, 23 Oct 2026 12:35:51 UTC (239 KB)\
:::
::::::::::::

:::::::::::::::::::::: extra-services
:::: full-text
[]{#other} [Full-text links:]{.descriptor}

## Access Paper:

- ::: {#download-button-info hidden=""}
  View a PDF of the paper titled Tool-Calling LLM Agents Under Realistic
  MCP Faults: Scale Does Not Purchase Fault Tolerance, by Antonio Ken
  Iannillo and 5 other authors
  :::

- [View PDF](/pdf/2610.32555){.abs-button .download-pdf
  aria-describedby="download-button-info" accesskey="f"}

- [HTML
  (experimental)](https://arxiv.org/html/2610.32555v1){#latexml-download-link
  .abs-button}

- [TeX Source](/src/2610.32555){.abs-button .download-eprint}

::: abs-license
[view
license](http://arxiv.org/licenses/nonexclusive-distrib/1.0/ "Rights to this article")
:::
::::

::: extra-third-party
### Additional Features

- [Audio Summary](/audio/2610.32555){.abs-button .download-audio}
:::

:::::::: browse
### Current browse context: {#current-browse-context .browse-context-heading}

::: current
cs.SE
:::

::: prevnext
[
[\< prev](/prevnext?id=2610.32555&function=prev&context=cs.SE "previous in cs.SE (accesskey p)"){.abs-button
.prev-url accesskey="p" rel="nofollow"} ]{.arrow} [  \|
 ]{.is-hidden-mobile} [
[next \>](/prevnext?id=2610.32555&function=next&context=cs.SE "next in cs.SE (accesskey n)"){.abs-button
.next-url accesskey="n" rel="nofollow"} ]{.arrow}\
:::

::: list
[new](/list/cs.SE/new){.abs-button .abs-button-grey .abs-button-small
.context-new rel="nofollow"} [ \| ]{.is-hidden-mobile}
[recent](/list/cs.SE/recent){.abs-button .abs-button-grey
.abs-button-small .context-recent rel="nofollow"} [ \|
]{.is-hidden-mobile}[2026-10](/list/cs.SE/2026-10){.abs-button
.abs-button-grey .abs-button-small .context-id rel="nofollow"}
:::

:::: abs-switch-cat
Change to browse by:

::: {.switch .context-change}
[cs](/abs/2610.32555?context=cs){rel="nofollow"}\
[cs.AI](/abs/2610.32555?context=cs.AI){.subclass rel="nofollow"}\
:::
::::
::::::::

:::: extra-ref-cite
### References & Citations

- [SciX](https://scixplorer.org/abs/arXiv:2610.32555){.abs-button
  .abs-button-small .cite-ads}
- [Google
  Scholar](https://scholar.google.com/scholar_lookup?arxiv_id=2610.32555){.abs-button
  .abs-button-small .cite-google-scholar target="_blank" rel="noopener"}
- [Semantic
  Scholar](https://api.semanticscholar.org/arXiv:2610.32555){.abs-button
  .abs-button-small .cite-semantic-scholar target="_blank"
  rel="noopener"}

::: {style="clear:both;"}
:::
::::

::: extra-ref-cite
export BibTeX citation

[Loading\...]{#bib-cite-loading hidden="true"}
:::

::::::: {#bib-cite-modal .bib-modal hidden="true"}
:::::: bib-modal-content
::: bib-modal-title
## BibTeX formatted citation

×
:::

::: {}
:::

::: {}
Data provided by: []{#bib-cite-source-api}
:::
::::::
:::::::

:::: bookmarks
::: {}
### Bookmark
:::

[![BibSonomy](/static/browse/0.3.4/images/icons/social/bibsonomy.png)](http://www.bibsonomy.org/BibtexHandler?requTask=upload&url=https://arxiv.org/abs/2610.32555&description=Tool-Calling%20LLM%20Agents%20Under%20Realistic%20MCP%20Faults:%20Scale%20Does%20Not%20Purchase%20Fault%20Tolerance "Bookmark on BibSonomy"){.abs-button
.abs-button-grey .abs-button-small}
[![Reddit](/static/browse/0.3.4/images/icons/social/reddit.png)](https://reddit.com/submit?url=https://arxiv.org/abs/2610.32555&title=Tool-Calling%20LLM%20Agents%20Under%20Realistic%20MCP%20Faults:%20Scale%20Does%20Not%20Purchase%20Fault%20Tolerance "Bookmark on Reddit"){.abs-button
.abs-button-grey .abs-button-small}
::::
::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#labstabs}
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.labstabs role="tablist" aria-label="arXivLabs tools"}
Bibliographic Tools

:::::::::::::::::::: {#tabpanel-one .tab .labs-display-bib role="tabpanel" aria-labelledby="tab-label-one"}
# Bibliographic and Citation Tools

::::::::::::::: toggle
::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Bibliographic Explorer Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[Bibliographic Explorer]{#label-for-bibex} *([What is the
Explorer?](https://info.arxiv.org/labs/showcase.html#arxiv-bibliographic-explorer))*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Connected Papers Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[Connected Papers]{#label-for-connected-papers} *([What is Connected
Papers?](https://www.connectedpapers.com/about){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Litmaps Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[Litmaps]{#label-for-litmaps} *([What is
Litmaps?](https://www.litmaps.co/){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [scite.ai Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[scite Smart Citations]{#label-for-scite} *([What are Smart
Citations?](https://www.scite.ai/){target="_blank"})*
:::
:::::
:::::::::::::::

::: {.labs-content-placeholder .labs-display style="display: none;"}
:::

::: {#connectedpapers-output style="min-height: 15px"}
:::

::: {#litmaps-open-in style="min-height: 15px"}
:::

::: {#scite-open-in style="min-height: 15px"}
:::
::::::::::::::::::::

Code, Data, Media

:::::::::::::::::::::::::::: {#tabpanel-two .tab role="tabpanel" aria-labelledby="tab-label-two"}
# Code, Data and Media Associated with this Article

::::::::::::::::::::: toggle
::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [alphaXiv Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[alphaXiv]{#label-for-alphaxiv} *([What is
alphaXiv?](https://alphaxiv.org/){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Links to Code Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[CatalyzeX Code Finder for Papers]{#label-for-cx} *([What is
CatalyzeX?](https://www.catalyzex.com){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [DagsHub Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[DagsHub]{#label-for-dagshub} *([What is
DagsHub?](https://dagshub.com/){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [GotitPub Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[Gotit.pub]{#label-for-gotitpub} *([What is
GotitPub?](http://gotit.pub/faq){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Huggingface Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[Hugging Face]{#label-for-huggingface} *([What is
Huggingface?](https://huggingface.co/huggingface){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [ScienceCast Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[ScienceCast]{#label-for-sciencecast} *([What is
ScienceCast?](https://sciencecast.org/welcome){target="_blank"})*
:::
:::::
:::::::::::::::::::::

::: {#alphaxiv-output style="display:none"}
:::

::: {#catalyzex-output style="display:none"}
:::

::: {#dagshub-output style="display:none"}
:::

::: {#gotitpub-output style="display:none"}
:::

::: {#sciencecast-output style="display:none"}
:::

::: {#huggingface-output style="display:none"}
:::
::::::::::::::::::::::::::::

Demos

:::::::::::::::: {#tabpanel-demos .tab role="tabpanel" aria-labelledby="labstabs-demos-label"}
# Demos

:::::::::::: toggle
::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Replicate Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[Replicate]{#label-for-replicate} *([What is
Replicate?](https://replicate.com/docs/arxiv/about){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Spaces Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[Hugging Face Spaces]{#label-for-spaces} *([What is
Spaces?](https://huggingface.co/docs/hub/spaces){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Spaces Toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[TXYZ.AI]{#label-for-txyz} *([What is
TXYZ.AI?](https://txyz.ai){target="_blank"})*
:::
:::::
::::::::::::

::: {#replicate-output}
:::

::: {#spaces-output}
:::

::: {#txyz-output}
:::
::::::::::::::::

Related Papers

::::::::::::::::::: {#tabpanel-four .tab role="tabpanel" aria-labelledby="tab-label-four"}
# Recommenders and Search Tools

::::::::: toggle
::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Link to Influence Flower]{.is-sr-only}
:::

::: {.column .lab-name}
[Influence Flower]{#label-for-influenceflower} *([What are Influence
Flowers?](https://influencemap.cmlab.dev/){target="_blank"})*
:::
:::::

::::: {.columns .is-mobile .lab-row}
::: {.column .lab-switch}
[]{.slider} [Core recommender toggle]{.is-sr-only}
:::

::: {.column .lab-name}
[CORE Recommender]{#label-for-core} *([What is
CORE?](https://core.ac.uk/services/recommender))*
:::
:::::
:::::::::

::: {#influenceflower-output}
:::

:::::::: {#influenceflower-output-graph style="display:none"}
- [Author]{.btn .tab-btn onclick="openTab(event, 'tab-author')"}
- [Venue]{.btn .tab-btn onclick="openTab(event, 'tab-venue')"}
- [Institution]{.btn .tab-btn onclick="openTab(event, 'tab-inst')"}
- [Topic]{.btn .tab-btn onclick="openTab(event, 'tab-topic')"}

::::::: flower-tab-content
::: {#tab-author .tab-flower .active}
![](data:image/svg+xml;base64,PHN2ZyBpZD0iZmxvd2VyLWdyYXBoLWF1dGhvciI+PC9zdmc+){#flower-graph-author}
:::

::: {#tab-venue .tab-flower}
![](data:image/svg+xml;base64,PHN2ZyBpZD0iZmxvd2VyLWdyYXBoLXZlbnVlIj48L3N2Zz4=){#flower-graph-venue}
:::

::: {#tab-inst .tab-flower}
![](data:image/svg+xml;base64,PHN2ZyBpZD0iZmxvd2VyLWdyYXBoLWluc3QiPjwvc3ZnPg==){#flower-graph-inst}
:::

::: {#tab-topic .tab-flower}
![](data:image/svg+xml;base64,PHN2ZyBpZD0iZmxvd2VyLWdyYXBoLXRvcGljIj48L3N2Zz4=){#flower-graph-topic}
:::
:::::::
::::::::

::: {#coreRecommenderOutput}
:::

::: {#iarxivOutput}
:::
:::::::::::::::::::

About arXivLabs

:::::: {#tabpanel-five .tab role="tabpanel" aria-labelledby="tab-label-five"}
::::: columns
::: column
# arXivLabs: experimental projects with community collaborators

arXivLabs is a framework that allows collaborators to develop and share
new arXiv features directly on our website.

Both individuals and organizations that work with arXivLabs have
embraced and accepted our values of openness, community, excellence, and
user data privacy. arXiv is committed to these values and only works
with partners that adhere to them.

Have an idea for a project that will add value for arXiv\'s community?
[**Learn more about
arXivLabs**](https://info.arxiv.org/labs/index.html).
:::

::: {.column .is-narrow .is-full-mobile}
![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHJvbGU9InByZXNlbnRhdGlvbiIgdmlld2JveD0iMCAwIDYzNS41NzIgODExIj48cGF0aCBkPSJNMTc1LjYgNjc2djI3aC0yN3YtMjd6bS01NCAyN3YyN2gyN3YtMjd6bS0yNyAyN3YyN2gyN3YtMjd6bTM5Ni01NHYyN2gtMjd2LTI3em0wIDI3djI3aDI3di0yN3ptMjcgMjd2MjdoMjd2LTI3em0tMjctNDE0aDI3djI3aC0yN3ptMjcgMGgyN3YtMjdoLTI3em0yNy0yN2gyN3YtMjdoLTI3em0tMzk2IDQ1aC0yN3YtMjdoMjd6bS0yNy01NGgtMjd2MjdoMjd6bS0yNy0yN2gtMjd2MjdoMjd6IiAvPjxwYXRoIGQ9Ik05NC42IDczMHYyN2gtMjd2LTI3em00NzcgMHYyN2gtMjd2LTI3em0tMjctNDk1aDI3djI3aC0yN3ptLTQ1MCAxOGgtMjd2LTI3aDI3em00NzcgOWgyN3YyN2gtMjd6bS01NCA0OTVoMjd2MjdoLTI3em0tNDIzIDBoMjd2MjdoLTI3em0tNTQtNTA0aDI3djI3aC0yN3oiIGZpbGw9IiM2NjYiIC8+PHBhdGggZD0iTTY3LjYgNzMwdjI3aC0yN3YtMjd6bTU0IDU0djI3aC0yN3YtMjd6bTAtMTA4djI3aDI3di0yN3ptLTI3IDI3djI3aDI3di0yN3ptLTgxIDB2MjdoMjd2LTI3em01ODUgMjd2MjdoLTI3di0yN3ptLTEwOC01NHYyN2gyN3YtMjd6bTI3IDI3djI3aDI3di0yN3ptODEgMHYyN2gyN3YtMjd6bS01NC00OTVoMjd2MjdoLTI3em0tNTQgMTA4aDI3di0yN2gtMjd6bTI3LTI3aDI3di0yN2gtMjd6bTAtODFoMjd2LTI3aC0yN3ptLTQyMyAxOGgtMjd2LTI3aDI3em01NCA1NGgtMjd2MjdoMjd6bS0yNy0yN2gtMjd2MjdoMjd6bTAtODFoLTI3djI3aDI3em00MjMgNjEydjI3aC0yN3YtMjd6bTgxLTUyMnYyN2gtMjd2LTI3em0tNTg1LTl2MjdoLTI3di0yN3oiIGZpbGw9IiM5OTkiIC8+PHBhdGggZD0iTTk0LjYgNzg0djI3aC0yN3YtMjd6bS0yNy0yN3YyN2gyN3YtMjd6bS0yNy01NHYyN2gyN3YtMjd6bTI3IDB2MjdoMjd2LTI3em0wLTI3djI3aDI3di0yN3ptMjcgMHYyN2gyN3YtMjd6bTAtMjd2MjdoMjd2LTI3em0yNyAwdjI3aDI3di0yN3ptLTEwOCA4MXYyN2gyN3YtMjd6bTU1OCA1NHYyN2gtMjd2LTI3em0tMjctMjd2MjdoMjd2LTI3em0yNy01NHYyN2gyN3YtMjd6bS0yNyAwdjI3aDI3di0yN3ptMC0yN3YyN2gyN3YtMjd6bS0yNyAwdjI3aDI3di0yN3ptMC0yN3YyN2gyN3YtMjd6bS0yNyAwdjI3aDI3di0yN3ptMTA4IDgxdjI3aDI3di0yN3ptMC00OTVoMjd2MjdoLTI3em0tMjcgMjdoMjd2LTI3aC0yN3ptLTU0LTI3aDI3di0yN2gtMjd6bTAgMjdoMjd2LTI3aC0yN3ptLTI3IDBoMjd2LTI3aC0yN3ptMCAyN2gyN3YtMjdoLTI3em0tMjcgMGgyN3YtMjdoLTI3em0wIDI3aDI3di0yN2gtMjd6bTgxLTEwOGgyN3YtMjdoLTI3em0tNTA0IDQ1aC0yN3YtMjdoMjd6bTI3LTI3aC0yN3YyN2gyN3ptNTQtMjdoLTI3djI3aDI3em0wIDI3aC0yN3YyN2gyN3ptMjcgMGgtMjd2MjdoMjd6bTAgMjdoLTI3djI3aDI3em0yNyAwaC0yN3YyN2gyN3ptMCAyN2gtMjd2MjdoMjd6bS04MS0xMDhoLTI3djI3aDI3eiIgZmlsbD0iI2NjYyIgLz48cGF0aCBkPSJNNTk4LjYgNjY1LjFINDEuNUMtNzYuNSA2NjcgMTc2IDI4MC4yIDE3NiAyODAuMmg1M2E0Ni41IDQ2LjUgMCAwMTYyLjgtNTYuMyAyOS4yIDI5LjIgMCAxMTI4LjUgMzUuOWgtMWE0Ni41IDQ2LjUgMCAwMS0xLjUgMjAuM2wxNDIuNS0uMXMyNTUuMyAzODcgMTM4LjMgMzg1LjF6TTI5MSAxODFhMjkuMyAyOS4zIDAgMTAtMjkuMi0yOS4zQTI5LjMgMjkuMyAwIDAwMjkxIDE4MXptNjUuNC02Ni44YTIyLjQgMjIuNCAwIDEwLTIyLjUtMjIuNCAyMi40IDIyLjQgMCAwMDIyLjUgMjIuNHoiIGZpbGw9IiNmYzAiIC8+PHBhdGggZD0iTTI0NS41IDE3MlYxMGgxNTN2MTYyczMyNCA0OTUgMTk4IDQ5NWgtNTU4Yy0xMjYgMCAyMDctNDk1IDIwNy00OTV6bTEyNiA1NGg1Nm0tMTMgNzJoNTZtLTkgNzJoNTZtLTIwIDcyaDU2bS0yMiA3Mmg1Nm0tMjkgNzJoNTZtLTQ1Ny00NWMyMC44IDQxLjcgODcuMyA4MSAxNjAuNyA4MSA3Mi4xIDAgMTQyLjEtMzguMiAxNjMuNC04MSIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjMDAwIiBzdHJva2UtbWl0ZXJsaW1pdD0iMTAiIHN0cm9rZS13aWR0aD0iMjAiIC8+PHBhdGggZD0iTTI3My4zIDQyMS43YzAgMzEtOS44IDU2LjMtMjEuOSA1Ni4zcy0yMS44LTI1LjItMjEuOC01Ni4zIDkuOC01Ni4zIDIxLjgtNTYuMyAyMS45IDI1LjIgMjEuOSA1Ni4zem0xMTQuNC01Ni4zYy0xMiAwLTIxLjggMjUuMi0yMS44IDU2LjNzOS43IDU2LjMgMjEuOCA1Ni4zIDIxLjktMjUuMiAyMS45LTU2LjMtOS44LTU2LjMtMjEuOS01Ni4zek0xNTAuMSA1MjYuNmMtMTguMiA2LjctMjcuNSAyMi45LTIzLjIgMzAuMnMxNC44LTUuNSAzMy0xMi4yIDM3LjQtNC45IDMzLTEyLjItMjQuNS0xMi42LTQyLjgtNS44em0yOTYgNS44Yy00LjIgNy4zIDE0LjkgNS41IDMzLjEgMTIuMnMyOC43IDE5LjUgMzMgMTIuMi01LTIzLjUtMjMuMi0zMC4yLTM4LjUtMS41LTQyLjggNS44eiIgLz48L3N2Zz4=)
:::
:::::
::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::: endorsers
[Which authors of this paper are
endorsers?](/auth/show-endorsers/2610.32555){.endorser-who
rel="nofollow"} \| [Disable
MathJax](javascript:setMathjaxCookie()){#mathjax_toggle} ([What is
MathJax?](https://info.arxiv.org/help/mathjax.html)) []{.help
style="font-style: normal; float: right; margin-top: 0; margin-right: 1em;"}
:::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
