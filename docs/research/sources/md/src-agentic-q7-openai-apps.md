::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#main .@container .relative .z-1 .outline-none role="main" tabindex="-1"}
[OpenAI]{.sr-only aria-live="polite" aria-atomic="true"}

::::::::::::::::::::::::::::::::::::: {.@container .w-full .max-w-container .@md:shaded-container:px-0!}
:::::::::::::::::::::::::::: {.relative .w-full style="--hero-aspect-ratio:16/9;--hero-aspect-ratio-mobile:3/4"}
:::::::::: {.@container .w-full .multi-columns:px-0 .@md:shaded-container:px-0! .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] section-header="true"}
::::::::: {.col-span-full .col-span-full .toc-visible:@md:col-span-8 .toc-visible:@md:col-start-1 .@md:col-span-10 .@md:col-start-2 .@lg:col-span-8 .@lg:col-start-3}
:::::::: {.relative .flex .flex-col .items-center .text-center}
::: {.mb-8 .flex .flex-wrap .gap-4 .justify-center article-hero-copy-region="meta"}
October 6, 2025

[Product](/news/product-releases/){.transition .ease-curve-a
.duration-250 .text-meta .text-primary-60 .hover:text-primary-100}
:::

::: {}
# Introducing apps in ChatGPT and the new Apps SDK {#introducing-apps-in-chatgpt-and-the-new-apps-sdk .text-h1 .toc-collision-target .max-w-250 .text-primary-100 .text-balance .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))] article-hero-copy-region="headline"}
:::

::: {.toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .mt-6 .w-full}
A new generation of apps you can chat with and the tools for developers
to build them.
:::

:::: {.flex .min-h-6 .mt-8 .justify-between article-hero-copy-region="support"}
::: {.flex .flex-row .flex-wrap .items-start .justify-center .gap-5 .items-center}
[Try in
ChatGPT![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMSIgZmlsbD0ibm9uZSIgdmlld2JveD0iMS4yNDMgMC44NDMgOS40ODMgMTAuMzQ1IiBzdHlsZT0iYXNwZWN0LXJhdGlvOjExIC8gMTIiIGFyaWEtaGlkZGVuPSJ0cnVlIiBjbGFzcz0ic2NhbGUtaW5saW5lLTEwMCI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNOC45NDkgMi41MDVhLjQ5Ny40OTcgMCAwIDEgLjU0Ni41NDZMOS41IDMuMVY4YS41LjUgMCAwIDEtMSAwVjQuMjA3bC01LjE0NyA1LjE1YS41LjUgMCAxIDEtLjcwNy0uNzA3TDcuNzk0IDMuNUg0YS41LjUgMCAwIDEgMC0xaDQuOXoiIHN0eWxlPSJmaWxsLW9wYWNpdHk6MSIgLz48L3N2Zz4=){.scale-inline-100}[(opens
in a new window)]{.sr-only}](https://chatgpt.com/){.transition
.duration-short .ease-curve-a .rounded-[2.5rem] .text-nowrap .min-h-8
.flex .items-center .justify-center .gap-[0.3em] .text-cta
.focus:outline .outline-offset-2 .h-[2.5rem] .bg-primary-4
.text-primary-100 .px-5 .hover:bg-primary-12 .disabled:bg-primary-4
.disabled:text-primary-60 .focus:bg-primary-12 .focus:outline-primary-12
target="_blank" rel="noopener"
referrerpolicy="no-referrer-when-downgrade"
analytics="apps-sdk-cta-try-in-chatgpt"}[Start building
apps![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMSIgZmlsbD0ibm9uZSIgdmlld2JveD0iMS4yNDMgMC44NDMgOS40ODMgMTAuMzQ1IiBzdHlsZT0iYXNwZWN0LXJhdGlvOjExIC8gMTIiIGFyaWEtaGlkZGVuPSJ0cnVlIiBjbGFzcz0ic2NhbGUtaW5saW5lLTEwMCI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNOC45NDkgMi41MDVhLjQ5Ny40OTcgMCAwIDEgLjU0Ni41NDZMOS41IDMuMVY4YS41LjUgMCAwIDEtMSAwVjQuMjA3bC01LjE0NyA1LjE1YS41LjUgMCAxIDEtLjcwNy0uNzA3TDcuNzk0IDMuNUg0YS41LjUgMCAwIDEgMC0xaDQuOXoiIHN0eWxlPSJmaWxsLW9wYWNpdHk6MSIgLz48L3N2Zz4=){.scale-inline-100}[(opens
in a new
window)]{.sr-only}](https://developers.openai.com/apps-sdk){.transition
.duration-short .ease-curve-a .rounded-[2.5rem] .text-nowrap .min-h-8
.flex .items-center .justify-center .gap-[0.3em] .text-cta
.focus:outline .outline-offset-2 .h-[2.5rem] .text-primary-100
.hover:text-primary-60 .disabled:text-primary-44 .focus:outline-none
.focus-visible:text-primary-60 .focus-visible:outline-primary-12
target="_blank" rel="noopener"
referrerpolicy="no-referrer-when-downgrade"
analytics="apps-sdk-cta-start-building-apps"}
:::
::::
::::::::
:::::::::
::::::::::

:::::::::::: {.mt-8 .w-full .@md:mt-12}
::::::::::: {.max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .overflow-hidden}
:::::::::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .toc-collision-target .relative .z-10 .rounded-md .bg-primary-4 .text-primary-100 .backdrop-blur-sm}
:::: {.px-5 .py-4 .@md:px-8 .@md:py-6}
::: {.flex .items-center .gap-3 .pb-4 .@md:pb-5 .border-b .border-primary-12}
![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyMCIgaGVpZ2h0PSIyMCIgZmlsbD0ibm9uZSIgdmlld2JveD0iMCAwIDIwIDIwIiBhcmlhLWhpZGRlbj0idHJ1ZSIgY2xhc3M9InNpemUtMy41IHNocmluay0wIj48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0xNy41NTQgMTAuMDY0Yy40OC4wNi44Mi40OTcuNzYuOTc2YTguMzkgOC4zOSAwIDAgMS04LjMzIDcuMzMyIDguNTUgOC41NSAwIDAgMS01Ljc3Ni0yLjI1djEuMzczYS44NzUuODc1IDAgMSAxLTEuNzUgMHYtMy4yNWMwLS43Ni42MTYtMS4zNzUgMS4zNzUtMS4zNzVoMy4yNWEuODc1Ljg3NSAwIDAgMSAwIDEuNzVINS4xNzFhNi44IDYuOCAwIDAgMCA0LjgxMyAyLjAwMiA2LjY0IDYuNjQgMCAwIDAgNi41OTQtNS43OTljLjA2LS40OC40OTctLjgyLjk3Ni0uNzZtLS44ODctOC40MzhjLjQ4MyAwIC44NzQuMzkyLjg3NC44NzV2My4yNWMwIC43Ni0uNjE1IDEuMzc1LTEuMzc1IDEuMzc1aC0zLjI1YS44NzUuODc1IDAgMCAxIDAtMS43NWgxLjkwNWE2LjggNi44IDAgMCAwLTQuODA1LTEuOTk4IDYuNjQgNi42NCAwIDAgMC02LjU5IDUuNzk2Ljg3NS44NzUgMCAwIDEtMS43MzYtLjIxNyA4LjM5IDguMzkgMCAwIDEgOC4zMjYtNy4zMjljMi4yMSAwIDQuMjU2Ljg1NiA1Ljc3NSAyLjI1NVYyLjVjMC0uNDgzLjM5Mi0uODc1Ljg3NS0uODc1IiBzdHlsZT0iZmlsbC1vcGFjaXR5OjEiIC8+PC9zdmc+){.size-3.5
.shrink-0}

## This page covers the Apps launch. {#this-page-covers-the-apps-launch. .text-p2 .font-medium}
:::
::::

::::::: {.prose .max-w-full .p-6 .@md:p-8 .[&_li_ol]:mt-2 .[&_li_ul]:mt-2 .[&_ol]:mt-0 .[&_p]:mt-0 .[&_ul]:mt-0 .prose-sm .pt-0 .@md:pt-0 .[&_li]:ps-0 .[&_ul]:mx-0 .[&_ul]:list-none .[&_ul]:ps-0}
:::::: {.max-w-container .@container .w-full .flex .min-w-0 .flex-col .[--component-container-gutter:0px] .multi-columns:flex .multi-columns:px-0 .in-data-article-contained:flex .in-data-article-contained:flex-col article-contained=""}
::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
For current plugin and workspace use cases, see:
:::

::: {.my-4 .text-p2 .first:mt-0 .last:mb-0}
[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAxNiAxNiIgYXJpYS1oaWRkZW49InRydWUiIGNsYXNzPSJzaXplLTQgc2hyaW5rLTAiPjx1c2UgaHJlZj0iL2ljb25zL2Ntcy9lNjMxNDU2ZGJmYWI4Yzc0L2Fycm93LWN1cnZlZHBhdGgtcmlnaHQtbWQuc3ZnI3NpemUtMTYiIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgLz48L3N2Zz4=){.size-4
.shrink-0}ChatGPT Work](/chatgpt-work/){.transition .ease-curve-a
.duration-250 .text-primary-100 .hover:text-primary-60
.underline-offset-[0.25rem] .decoration-1 .underline .relative
.inline-flex .items-center .gap-2
analytics="index-introducing-apps-in-chatgpt-callout-1"}
:::

::: {.my-4 .text-p2 .first:mt-0 .last:mb-0}
[![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAxNiAxNiIgYXJpYS1oaWRkZW49InRydWUiIGNsYXNzPSJzaXplLTQgc2hyaW5rLTAiPjx1c2UgaHJlZj0iL2ljb25zL2Ntcy9lNjMxNDU2ZGJmYWI4Yzc0L2Fycm93LWN1cnZlZHBhdGgtcmlnaHQtbWQuc3ZnI3NpemUtMTYiIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgLz48L3N2Zz4=){.size-4
.shrink-0}Business solutions](/business/){.transition .ease-curve-a
.duration-250 .text-primary-100 .hover:text-primary-60
.underline-offset-[0.25rem] .decoration-1 .underline .relative
.inline-flex .items-center .gap-2
analytics="index-introducing-apps-in-chatgpt-callout-2"}
:::
::::::
:::::::
::::::::::
:::::::::::
::::::::::::

::::::::: {.relative .z-0 .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .mt-12 .@md:mt-16 article-hero-media="true"}
:::::::: {.col-span-full .toc-collision-target .col-span-full .toc-visible:@md:col-span-8 .toc-visible:@md:col-start-1 .@md:col-span-10 .@md:col-start-2}
::::::: {.col-span-full .overflow-hidden}
:::::: {.w-full .mx-auto .transition-opacity .duration-medium .ease-curve-c .max-w-container-desktop .relative .min-h-0}
::::: {.relative .min-h-0 .w-full style="aspect-ratio:16/9"}
:::: {.@container .w-full}
::: {.relative .w-full .toc-collision-target .rounded-md .bg-background video-container="true" style="aspect-ratio:16/9"}
:::
::::
:::::
::::::
:::::::
::::::::
:::::::::
::::::::::::::::::::::::::::

::: {}
:::

::::::::: {.max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px]}
:::::::: {.@container .col-span-full .w-full .min-w-0 .md:col-span-10 .md:col-start-3 show-toc="true"}
::::::: {.toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .@md:w-full .article-actions-spacing .pt-20 .w-full}
:::::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .flex .w-full .flex-wrap .items-start .justify-between .gap-x-6 .gap-y-3 .border-t .border-t-primary-4 .pt-3 article-hero-actions="true" article-hero-copy-region="support"}
::::: {.flex .gap-4 .ms-auto}
:::: relative
::: {.flex .items-center .gap-1 type="button" aria-haspopup="dialog" aria-expanded="false" state="closed"}
![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIxNyIgZmlsbD0ibm9uZSIgdmlld2JveD0iMCAwIDIwIDIwIj48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik00LjUyIDcuNjJhLjg3NS44NzUgMCAwIDEgMS4yNDQgMS4yMzJMNC42NyA5Ljk1N2wtLjAwMy4wMDNjLTEuMzg0IDEuMzg1LTEuNDIxIDMuNjU4LjE0NyA1LjIyNyAxLjU2OCAxLjU2OCAzLjg0MiAxLjUzMSA1LjIyNy4xNDdsLjAwMi0uMDAyIDEuMTA3LTEuMDk1YS44NzUuODc1IDAgMCAxIDEuMjMxIDEuMjQzbC0xLjEwNiAxLjA5NmMtMi4xMDUgMi4xLTUuNDg1IDIuMDYyLTcuNjk4LS4xNTJzLTIuMjUxLTUuNTkyLS4xNS03LjY5N3oiIHN0eWxlPSJmaWxsLW9wYWNpdHk6MSIgLz48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik0xMS44ODEgNi44ODFBLjg3Ni44NzYgMCAwIDEgMTMuMTIgOC4xMmwtNSA1YS44NzYuODc2IDAgMCAxLTEuMjQtMS4yNHoiIHN0eWxlPSJmaWxsLW9wYWNpdHk6MSIgLz48cGF0aCBmaWxsPSJjdXJyZW50Q29sb3IiIGQ9Ik04LjcyNiAzLjQyNWMyLjEwNS0yLjEgNS40ODUtMi4wNjMgNy42OTguMTVzMi4yNTIgNS41OTQuMTUgNy42OTlMMTUuNDggMTIuMzhhLjg3NS44NzUgMCAwIDEtMS4yNDQtMS4yMzFsMS4wOTUtMS4xMDcuMDAzLS4wMDJjMS4zODQtMS4zODUgMS40MjEtMy42NTktLjE0Ny01LjIyN3MtMy44NDItMS41My01LjIyNy0uMTQ3bC0uMDAzLjAwMy0xLjEwNiAxLjA5NWEuODc2Ljg3NiAwIDAgMS0xLjIzLTEuMjQ0eiIgc3R5bGU9ImZpbGwtb3BhY2l0eToxIiAvPjwvc3ZnPg==)Share
:::
::::
:::::
::::::
:::::::
::::::::
:::::::::
:::::::::::::::::::::::::::::::::::::

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px]}
:::::: {.relative .border-b .border-primary-4 .bg-secondary-100}
::::: {.force-show-scrollbars .relative .mx-auto .w-full .overflow-auto .xl:max-w-container-desktop}
[How to use apps in ChatGPT]{.truncate .pe-5 .text-xs .leading-tight
.text-primary-100}

![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMCIgZmlsbD0ibm9uZSIgdmlld2JveD0iMi4yMTkgLTAuNTc4IDExLjU2MyAxOC41IiBhcmlhLWhpZGRlbj0idHJ1ZSIgY2xhc3M9InRleHQtcHJpbWFyeS0xMDAgdHJhbnNpdGlvbiBkdXJhdGlvbi0yMDAgZWFzZS1jdXJ2ZS1kIiBzdHlsZT0iYXNwZWN0LXJhdGlvOjEwIC8gMTY7dHJhbnNmb3JtOnJvdGF0ZSgwZGVnKSI+PHBhdGggZmlsbD0iY3VycmVudENvbG9yIiBkPSJNMTIuNDcgNS43MmEuNzUuNzUgMCAxIDEgMS4wNiAxLjA2bC00Ljc2NCA0Ljc2NWExLjA4MyAxLjA4MyAwIDAgMS0xLjUzMiAwTDIuNDcgNi43OGEuNzUuNzUgMCAxIDEgMS4wNi0xLjA2TDggMTAuMTl6IiBzdHlsZT0iZmlsbC1vcGFjaXR5OjEiIC8+PC9zdmc+){.text-primary-100
.transition .duration-200 .ease-curve-d}

:::: {.grid .overflow-hidden .invisible .origin-top .grid-rows-[0fr] .transition-[grid] .duration-short .ease-primary .motion-reduce:transition-none aria-hidden="true"}
::: {.max-h-[calc(100dvh-var(--header-h))] .min-h-0 .overflow-y-auto .overscroll-none}
- ::: {.relative .text-xs .leading-tight .ms-6}
  [How to use apps in ChatGPT](#how-to-use-apps-in-chatgpt){.transition
  .ease-curve-a .duration-250 .block .w-full .transition-colors
  .focus-visible:outline .focus-visible:outline-primary-100
  .cursor-pointer .py-2.5 .pe-6 .text-primary-100 aria-current="true"}
  :::

- ::: {.relative .text-xs .leading-tight .ms-6}
  [Apps available today](#apps-available-today){.transition
  .ease-curve-a .duration-250 .block .w-full .transition-colors
  .focus-visible:outline .focus-visible:outline-primary-100
  .cursor-pointer .py-2.5 .pe-6 .text-primary-60 .hover:text-primary-100
  aria-current="false"}
  :::

- ::: {.relative .text-xs .leading-tight .ms-6}
  [Apps coming soon](#apps-coming-soon){.transition .ease-curve-a
  .duration-250 .block .w-full .transition-colors .focus-visible:outline
  .focus-visible:outline-primary-100 .cursor-pointer .py-2.5 .pe-6
  .text-primary-60 .hover:text-primary-100 aria-current="false"}
  :::

- ::: {.relative .text-xs .leading-tight .ms-6}
  [How to build with the Apps
  SDK](#how-to-build-with-the-apps-sdk){.transition .ease-curve-a
  .duration-250 .block .w-full .transition-colors .focus-visible:outline
  .focus-visible:outline-primary-100 .cursor-pointer .py-2.5 .pe-6
  .text-primary-60 .hover:text-primary-100 aria-current="false"}
  :::

- ::: {.relative .text-xs .leading-tight .ms-6}
  [Safety and privacy](#safety-and-privacy){.transition .ease-curve-a
  .duration-250 .block .w-full .transition-colors .focus-visible:outline
  .focus-visible:outline-primary-100 .cursor-pointer .py-2.5 .pe-6
  .text-primary-60 .hover:text-primary-100 aria-current="false"}
  :::

- ::: {.relative .text-xs .leading-tight .ms-6}
  [What's next](#whats-next){.transition .ease-curve-a .duration-250
  .block .w-full .transition-colors .focus-visible:outline
  .focus-visible:outline-primary-100 .cursor-pointer .py-2.5 .pe-6
  .text-primary-60 .hover:text-primary-100 aria-current="false"}
  :::
:::
::::
:::::
::::::

::: {.pointer-events-none .z-10 .hidden .self-stretch .md:col-span-2 .md:col-start-1 .md:row-start-1 .md:-ms-6 .md:@md:block}
- ::: {.relative .text-xs .leading-tight}
  [How to use apps in ChatGPT](#how-to-use-apps-in-chatgpt){.transition
  .ease-curve-a .duration-250 .block .w-full .transition-colors
  .focus-visible:outline .focus-visible:outline-primary-100 .py-2
  .text-primary-100 aria-current="true"}
  :::

- ::: {.relative .text-xs .leading-tight}
  [Apps available today](#apps-available-today){.transition
  .ease-curve-a .duration-250 .block .w-full .transition-colors
  .focus-visible:outline .focus-visible:outline-primary-100 .py-2
  .text-primary-60 .hover:text-primary-100 aria-current="false"}
  :::

- ::: {.relative .text-xs .leading-tight}
  [Apps coming soon](#apps-coming-soon){.transition .ease-curve-a
  .duration-250 .block .w-full .transition-colors .focus-visible:outline
  .focus-visible:outline-primary-100 .py-2 .text-primary-60
  .hover:text-primary-100 aria-current="false"}
  :::

- ::: {.relative .text-xs .leading-tight}
  [How to build with the Apps
  SDK](#how-to-build-with-the-apps-sdk){.transition .ease-curve-a
  .duration-250 .block .w-full .transition-colors .focus-visible:outline
  .focus-visible:outline-primary-100 .py-2 .text-primary-60
  .hover:text-primary-100 aria-current="false"}
  :::

- ::: {.relative .text-xs .leading-tight}
  [Safety and privacy](#safety-and-privacy){.transition .ease-curve-a
  .duration-250 .block .w-full .transition-colors .focus-visible:outline
  .focus-visible:outline-primary-100 .py-2 .text-primary-60
  .hover:text-primary-100 aria-current="false"}
  :::

- ::: {.relative .text-xs .leading-tight}
  [What's next](#whats-next){.transition .ease-curve-a .duration-250
  .block .w-full .transition-colors .focus-visible:outline
  .focus-visible:outline-primary-100 .py-2 .text-primary-60
  .hover:text-primary-100 aria-current="false"}
  :::
:::

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {.max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .multi-columns:flex .multi-columns:px-0 .in-data-article-contained:flex .in-data-article-contained:flex-col .col-span-full .min-w-0 .md:row-start-1 toc-content=""}
::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
***Update on November 13, 2025****: Apps are now available in preview to
ChatGPT Business, Enterprise and Edu customers.*
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Today we're introducing a new generation of apps you can chat with,
right inside ChatGPT. Developers can start building them today with the
new Apps SDK, available in preview.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Apps in ChatGPT fit naturally into conversation. You can discover them
when ChatGPT suggests one at the right time, or by calling them by name.
Apps respond to natural language and include interactive interfaces you
can use right in the chat.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
For ChatGPT users, apps meet you in the chat and adapt to your context
to help you create, learn, and do more. For developers, building with
the Apps SDK makes it possible to reach over 800 million ChatGPT users
at just the right time.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Apps will be available today to all logged-in ChatGPT users outside of
the European Economic Area, Switzerland, and the United Kingdom ****on
Free, Go, Plus and Pro plans. Our pilot partners--Booking.com, Canva,
Coursera, Figma, Expedia, Spotify and Zillow are also available today in
markets where their services are offered starting in English. More pilot
partners will launch later this year and we expect to bring apps to EU
users soon.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Developers can start building and testing apps today with the new Apps
SDK preview, which we're releasing as an open standard built on the
[[Model Context Protocol]{.underline}⁠[(opens in a new
window)]{.sr-only}](https://modelcontextprotocol.io/docs/getting-started/intro){.transition
.ease-curve-a .duration-250 .text-primary-100 .hover:text-primary-60
.underline-offset-[0.25rem] .decoration-1 .underline .relative
target="_blank" rel="noopener noreferrer"} (MCP). To start building,
visit our [documentation⁠[(opens in a new
window)]{.sr-only}](https://developers.openai.com/apps-sdk){.transition
.ease-curve-a .duration-250 .text-primary-100 .hover:text-primary-60
.underline-offset-[0.25rem] .decoration-1 .underline .relative
target="_blank" rel="noopener"
referrerpolicy="no-referrer-when-downgrade"} for guidelines and example
apps, and then test your apps using Developer Mode in ChatGPT.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Later this year, we'll begin accepting app submissions for review and
publication and will share more details on how developers can monetize
their apps.
:::

::::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-16}
:::: {#how-to-use-apps-in-chatgpt .max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .toc-content-heading .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
::: {.full-grid-content:@md:col-span-full .full-grid-content:@md:col-start-1 .max-w-none .col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4}
## How to use apps in ChatGPT  {#how-to-use-apps-in-chatgpt .text-h3 .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
:::
::::
:::::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
When you start a message to ChatGPT with the name of an available app,
like "Spotify, make a playlist for my party this Friday," ChatGPT can
automatically surface the app in your chat and use relevant context to
help. The first time you use an app, ChatGPT will prompt you to connect
so you know what data may be shared with the app.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
ChatGPT can also suggest apps when they're relevant to the conversation.
For example, if you're talking about buying a new home, ChatGPT can
surface the Zillow app as a suggestion so you can browse listings that
match your budget on an interactive map right inside ChatGPT.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
The magic of this new generation of apps in ChatGPT is how they blend
familiar interactive elements--like maps, playlists and
presentations--with new ways of interacting through conversation. You
can start with an outline and ask Canva to transform it into a slide
deck, or take a course with Coursera and ask ChatGPT to elaborate on
something in the video as you watch.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
As more developers build with the Apps SDK, the list of what's possible
will keep growing. Because these apps appear naturally in your chats,
you'll find them when they're most likely to be useful.
:::

::::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-16}
:::: {#apps-available-today .max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .toc-content-heading .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
::: {.full-grid-content:@md:col-span-full .full-grid-content:@md:col-start-1 .max-w-none .col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4}
## Apps available today {#apps-available-today .text-h3 .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
:::
::::
:::::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
We worked with a small group of early partners to launch the first set
of apps, available in ChatGPT today. Their feedback helped shape the
Apps SDK preview available to developers now.
:::

::::::::::::: {.group .col-span-full .not-first:mt-16 .not-last:mb-16}
:::::::::::: {.flex .flex-col .gap-8}
:::::::: {.@container .w-full}
::::::: {.max-w-container .@container .w-full ._39j3JG_container}
:::::: _39j3JG_region
::::: {.relative .min-w-fit .R7Wy8a_track}
:::: {.toc-collision-target .mx-auto .w-max}
::: {.relative .flex .items-center .gap-2 .rounded-full .border .border-primary-12 .p-1}
Booking.com

Canva

Coursera

Expedia

Figma

Spotify

Zillow
:::
::::
:::::
::::::
:::::::
::::::::

::::: {}
:::: {.relative .min-w-0 aria-busy="false"}
::: {.flow-root .min-w-0}
:::
::::
:::::
::::::::::::
:::::::::::::

::::::::::::: {.group .col-span-full .not-first:mt-16 .not-last:mb-16}
:::::::::::: {.flex .flex-col .gap-8}
:::::::: {.@container .w-full}
::::::: {.max-w-container .@container .w-full ._39j3JG_container}
:::::: _39j3JG_region
::::: {.relative .min-w-fit .R7Wy8a_track}
:::: {.toc-collision-target .mx-auto .w-max}
::: {.relative .flex .items-center .gap-2 .rounded-full .border .border-primary-12 .p-1}
Zillow

Spotify
:::
::::
:::::
::::::
:::::::
::::::::

::::: {}
:::: {.relative .min-w-0 aria-busy="false"}
::: {.flow-root .min-w-0}
:::
::::
:::::
::::::::::::
:::::::::::::

::::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-16}
:::: {#apps-coming-soon .max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .toc-content-heading .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
::: {.full-grid-content:@md:col-span-full .full-grid-content:@md:col-start-1 .max-w-none .col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4}
## Apps coming soon {#apps-coming-soon .text-h3 .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
:::
::::
:::::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
We're also excited to welcome 11 more partners and their apps later this
year.
:::

:::::::::: {.group .col-span-full .not-first:mt-16 .not-last:mb-16}
::::::::: {.toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .@container .w-full .multi-columns:flex .multi-columns:px-0 .max-w-container}
:::::::: {.col-span-full .multi-columns:w-full .col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4}
::::::: {.grid .size-full .grid-cols-1 .gap-3 .@md:grid-cols-1 .max-w-container .p-0}
:::::: {.flex .flex-col .w-full .mx-auto .transition-opacity .duration-medium .ease-curve-c .max-w-container-desktop .relative .min-h-0}
::::: {.relative .min-h-0 .w-full}
:::: size-full
::: {.group .relative .overflow-hidden .rounded-md .aspect-auto .size-full .bg-surface-loading}
![Image showing a horizontal lineup of brand logos on a white
background, including AllTrails, Peloton, OpenTable, Target, theFork,
Uber, and others, representing companies with upcoming app
integrations.](https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=3840&q=90&fm=webp){.mx-auto
nosnippet="true" loading="lazy" width="2280" height="798"
decoding="async" nimg="1" style="color:transparent"
sizes="(min-width: 1728px) 1728px, 100vw"
srcset="https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=640&q=90&fm=webp 640w, https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=750&q=90&fm=webp 750w, https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=828&q=90&fm=webp 828w, https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=1080&q=90&fm=webp 1080w, https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=1200&q=90&fm=webp 1200w, https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=1920&q=90&fm=webp 1920w, https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=2048&q=90&fm=webp 2048w, https://images.ctfassets.net/kftzwdyauwt9/5S5EXkN2l8xcXFsCZepKDn/113d980416b9c7dc135046387aff146c/apps-coming-soon_desktop__2_.png?w=3840&q=90&fm=webp 3840w"}
:::
::::
:::::
::::::
:::::::
::::::::
:::::::::
::::::::::

::::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-16}
:::: {#how-to-build-with-the-apps-sdk .max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .toc-content-heading .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
::: {.full-grid-content:@md:col-span-full .full-grid-content:@md:col-start-1 .max-w-none .col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4}
## How to build with the Apps SDK {#how-to-build-with-the-apps-sdk .text-h3 .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
:::
::::
:::::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Apps in ChatGPT are powered by the Apps SDK, available in preview for
developers starting today. The Apps SDK builds on the Model Context
Protocol (MCP), the open standard that lets ChatGPT connect to external
tools and data. It extends MCP so developers can design both the logic
and interface of their apps. We've made the Apps SDK open source so that
apps built with it can run anywhere that adopts this standard.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Developers can use their own code to define the app's interface and chat
logic, and connect directly with their backend so their existing
customers can log in or access premium features.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
We've published documentation including design guidelines and an
open-source repo of examples to help developers design experiences that
blend interaction and conversation.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Our goal with today's preview is to get these tools into developers'
hands, gather feedback, and build this new generation of apps together.
More reusable components and faster dev tooling are coming soon.
:::

::::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-16}
:::: {#safety-and-privacy .max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .toc-content-heading .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
::: {.full-grid-content:@md:col-span-full .full-grid-content:@md:col-start-1 .max-w-none .col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4}
## Safety and privacy {#safety-and-privacy .text-h3 .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
:::
::::
:::::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Our policies require that every app in ChatGPT must follow OpenAI's
usage policies, be appropriate for all audiences, and comply with
partner rules for any third-party integrations. These standards are
designed to help ensure a safe and positive experience for everyone.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Developers must also include clear privacy policies, collect only the
minimum data they need, and be transparent about permissions. The first
time a user connects an app, ChatGPT prompts them to connect so they
understand what data may be shared with developers. Later this year, we
will provide even more granular controls to decide what specific data
categories each app can use to personalize results.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
So developers know what to expect, we've also published a draft of our
[developer guidelines⁠[(opens in a new
window)]{.sr-only}](http://developers.openai.com/apps-sdk/app-developer-guidelines){.transition
.ease-curve-a .duration-250 .text-primary-100 .hover:text-primary-60
.underline-offset-[0.25rem] .decoration-1 .underline .relative
target="_blank" rel="noopener"
referrerpolicy="no-referrer-when-downgrade"} outlining the criteria apps
must meet to be available in ChatGPT.
:::

::::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-16}
:::: {#whats-next .max-w-container .@container .w-full .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px] .toc-content-heading .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
::: {.full-grid-content:@md:col-span-full .full-grid-content:@md:col-start-1 .max-w-none .col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4}
## What's next {#whats-next .text-h3 .scroll-mt-[calc(var(--page-top-space,var(--header-h))+var(--toc-button-h)+var(--anchor-scroll-clearance))]}
:::
::::
:::::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
Later this year, we'll launch apps to ChatGPT Business, Enterprise and
Edu. We'll also open submissions so developers can publish their apps in
ChatGPT, and launch a dedicated directory where users can browse and
search for them. Apps that meet the standards provided in our developer
guidelines will be eligible to be listed, and those that meet higher
design and functionality standards may be featured more
prominently---both in the directory and in conversations.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
We'll also share details on monetization soon, including support for the
new [[Agentic Commerce
Protocol]{.underline}⁠](https://openai.com/index/buy-it-in-chatgpt/){.transition
.ease-curve-a .duration-250 .text-primary-100 .hover:text-primary-60
.underline-offset-[0.25rem] .decoration-1 .underline .relative}, an open
standard that enables instant checkout in ChatGPT.
:::

::: {.col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4 .max-w-none .min-w-0 .in-[:where(li)]:contents .not-first:mt-6}
This is just the start of apps in ChatGPT, bringing new utility to users
and new opportunities for developers.
:::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

:::::::: {#citations .section .max-w-container .@container .w-full .scroll-mt-anchor-offset testid="citations"}
::::::: {.rounded-md .bg-primary-4 .py-8 .md:py-16 .toc-visible:md:grid-cols-10 .grid .grid-cols-12 .gap-x-(--grid-gap) .[--grid-gap:8px] .md:[--grid-gap:16px] .lg:[--grid-gap:24px]}
:::::: {.flex .flex-col .gap-8 .px-5 .@md:px-0 .col-span-full .toc-visible:@md:col-start-2 .@md:col-span-6 .@md:col-start-4}
::: {.section .w-full}
- [2025](/news/?tags=2025){.transition .ease-curve-a .duration-250
  .block .rounded-xl .bg-primary-4 .px-3 .py-2! .text-nav
  .hover:bg-primary-12}
- [DevDay](/news/?tags=devday){.transition .ease-curve-a .duration-250
  .block .rounded-xl .bg-primary-4 .px-3 .py-2! .text-nav
  .hover:bg-primary-12}
:::

:::: {testid="author-list"}
## Author {#author .mb-3 .text-p2 .text-primary-60}

::: text-p2
OpenAI
:::
::::
::::::
:::::::
::::::::

::::::::::::::::::::::::::::: {.@container .w-full}
:::: {.max-w-container .mb-8 .flex .items-baseline .justify-between}
::: {}
## Keep reading {#keep-reading .text-h4 .text-primary-100}
:::

[View all](/news/){.transition .duration-short .ease-curve-a
.rounded-[2.5rem] .text-nowrap .min-h-8 .flex .items-center
.justify-center .gap-[0.3em] .text-cta .focus:outline .outline-offset-2
.h-[2.5rem] .min-h-0 .text-primary-100 .hover:text-primary-60
.disabled:text-primary-44 .focus:outline-none
.focus-visible:outline-primary-44 .px-0 .!rounded}
::::

:::::::::::::::::::::::::: {.@lg:max-w-container .flex .w-auto}
::::::::::::::::::::::::: {.w-full .toc-collision-target .no-scrollbar .snap-x .snap-mandatory .overflow-x-auto .overflow-y-hidden}
:::::::::::::::::::::::: {.@md:gap-6 .flex .min-w-4xl .px-6 .pe-6 .@md:min-w-[unset] .@md:px-8 .@lg:px-0 .grid .flex-none .grid-cols-3}
::::::: {.relative .mb-8 .@md:mb-0 .snap-start .ps-6 .@md:ps-0 .min-w-[calc(100%/3)] .ps-0 .last:me-0}
:::::: {.group .relative}
::: {.bg-surface-loading .relative .overflow-hidden .rounded-md .[&_img]:translate-0 .[&_video]:translate-0 .[&_img]:scale-100 .[&_img]:transition-transform .[&_img]:duration-300 .[&_video]:transition-transform .[&_video]:duration-200 .**:data-media-overlay-text:scale-100 .**:data-media-overlay-text:transition-transform .**:data-media-overlay-text:duration-300 .group-hover:[&_img]:scale-102.5 .group-hover:[&_video]:scale-102.5 .group-hover:**:data-media-overlay-text:scale-102.5 style="aspect-ratio:1/1"}
![An arc of blue and white stars between "GPT‑6.3" and "Astra" on a dark
blue
sky.](https://cdn.openai.com/mdx-assets/53ee3208-92f2-4220-bf6a-045fcc4ed950/543c4999-b995-4433-b898-1bb3a7b877c7.8d3a3e29.jpg){.object-cover
.object-center nosnippet="true" loading="lazy" decoding="async"
nimg="fill"
style="position:absolute;height:100%;width:100%;left:0;top:0;right:0;bottom:0;color:transparent"}
:::

[](/index/introducing-gpt-6-3-astra/){#mdx-53ee3208-92f2-4220-bf6a-045fcc4ed950
.transition .ease-curve-a .duration-250 .block .w-full .pt-4
.transition-[opacity,background] .duration-medium .ease-curve-d
.after:absolute .after:inset-0 .after:content-['']
aria-label="Introducing GPT‑6.3 Astra - Product - Dec 11, 2026"}

:::: {.relative .w-full .text-primary-100}
::: {.mb-4 .text-h5 .@md:pe-8}
Introducing GPT‑6.3 Astra
:::

Product[Dec 11, 2026]{.flex .flex-wrap .gap-x-3 .gap-y-2}
::::
::::::
:::::::

::::::::::::: {.relative .mb-8 .@md:mb-0 .snap-start .ps-6 .@md:ps-0 .min-w-[calc(100%/3)] .ps-0 .last:me-0}
:::::::::::: {.group .relative}
::: {.absolute .inset-s-0 .top-0 .w-full .rounded-md .bg-primary-12 style="aspect-ratio:1/1"}
:::

:::::::: {.rounded-md .[&_img]:translate-0 .[&_video]:translate-0 .[&_img]:scale-100 .[&_img]:transition-transform .[&_img]:duration-300 .[&_video]:transition-transform .[&_video]:duration-200 .**:data-media-overlay-text:scale-100 .**:data-media-overlay-text:transition-transform .**:data-media-overlay-text:duration-300 .group-hover:[&_img]:scale-102.5 .group-hover:[&_video]:scale-102.5 .group-hover:**:data-media-overlay-text:scale-102.5 .w-full .mx-auto .transition-opacity .duration-medium .ease-curve-c .max-w-container-desktop .relative .min-h-0 .overflow-hidden}
::::::: {.relative .min-h-0 .w-full style="aspect-ratio:1/1"}
:::::: {.@container .w-full}
::::: {.relative .w-full .toc-collision-target .rounded-none .bg-background video-container="true" style="aspect-ratio:1/1"}
:::: {}
::: {.group .relative .flex .size-full .overflow-hidden .outline-none .rounded-none .bg-background .aspect-(--video-aspect-ratio-mobile) .md:aspect-(--video-aspect-ratio) .lg:aspect-(--video-aspect-ratio) dir="ltr" tabindex="0" style="--video-aspect-ratio:1/1;--video-aspect-ratio-mobile:1/1"}
![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdib3g9IjAgMCAxNiAxNiI+PHVzZSBocmVmPSIvaWNvbnMvY21zL2U2MzE0NTZkYmZhYjhjNzQvcGxheS1zbS1maWxsLnN2ZyNzaXplLTE2IiB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIC8+PC9zdmc+)
:::
::::
:::::
::::::
:::::::
::::::::

[](/index/bringing-dots-to-more-people-in-chatgpt/){#3SVDskh5ZknbaVyZWI9NvL
.transition .ease-curve-a .duration-250 .block .w-full .pt-4
.transition-[opacity,background] .duration-medium .ease-curve-d
.after:absolute .after:inset-0 .after:content-['']
aria-label="Bringing dots to more people in ChatGPT - Product - Dec 2, 2026"}

:::: {.relative .w-full .text-primary-100}
::: {.mb-4 .text-h5 .@md:pe-8}
Bringing dots to more people in ChatGPT
:::

Product[Dec 2, 2026]{.flex .flex-wrap .gap-x-3 .gap-y-2}
::::
::::::::::::
:::::::::::::

::::::: {.relative .mb-8 .@md:mb-0 .snap-start .ps-6 .@md:ps-0 .min-w-[calc(100%/3)] .ps-0 .last:me-0}
:::::: {.group .relative}
::: {.bg-surface-loading .relative .overflow-hidden .rounded-md .[&_img]:translate-0 .[&_video]:translate-0 .[&_img]:scale-100 .[&_img]:transition-transform .[&_img]:duration-300 .[&_video]:transition-transform .[&_video]:duration-200 .**:data-media-overlay-text:scale-100 .**:data-media-overlay-text:transition-transform .**:data-media-overlay-text:duration-300 .group-hover:[&_img]:scale-102.5 .group-hover:[&_video]:scale-102.5 .group-hover:**:data-media-overlay-text:scale-102.5 style="aspect-ratio:1/1"}
![Gold and blue-white stars trace arcs across a dark
sky.](https://cdn.openai.com/mdx-assets/e193aefe-5e58-431c-8cd2-adadac0c1496/a8298611-fe6e-4853-90e1-7ec5b3bbdf5f.6a518def.png){.object-cover
.object-center nosnippet="true" loading="lazy" decoding="async"
nimg="fill"
style="position:absolute;height:100%;width:100%;left:0;top:0;right:0;bottom:0;color:transparent"}
:::

[](/index/introducing-gpt-6-2-astra-sol/){#mdx-e193aefe-5e58-431c-8cd2-adadac0c1496
.transition .ease-curve-a .duration-250 .block .w-full .pt-4
.transition-[opacity,background] .duration-medium .ease-curve-d
.after:absolute .after:inset-0 .after:content-['']
aria-label="Introducing GPT-6.2 Astra and Sol - Product - Nov 17, 2026"}

:::: {.relative .w-full .text-primary-100}
::: {.mb-4 .text-h5 .@md:pe-8}
Introducing GPT-6.2 Astra and Sol
:::

Product[Nov 17, 2026]{.flex .flex-wrap .gap-x-3 .gap-y-2}
::::
::::::
:::::::
::::::::::::::::::::::::
:::::::::::::::::::::::::
::::::::::::::::::::::::::
:::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
