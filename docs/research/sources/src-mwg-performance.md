# Modern Web Guidance: Performance (INP, LCP, task slicing)

- locator-scope: archived extract for src-mwg-performance
- url: https://github.com/GoogleChrome/modern-web-guidance/blob/main/guides/performance/performance.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 0dde03667a73cb67e56994b7737d33af90ffabb57b594d35a99da2fba2cca273
- raw: docs/research/sources/raw/src-mwg-performance.md | markdown: docs/research/sources/md/src-mwg-performance.md

## Passage 1
- locator: "Interaction to Next Paint: 50ms rule"

> ### Code Examples **HTML: LCP Image Optimization** ```html <!-- Standard LCP Image --> <img src="/images/hero.webp" alt="Hero Product" fetchpriority="high" width="1200" height="600" > <!-- Preloading a CSS-based LCP background --> <link rel="preload" as="image" href="/images/bg-hero.webp" fetchpriority="high" type="image/webp"> <!-- Demoting an offscreen non-LCP carousel image --> <img src="/images/carousel-2.webp" fetchpriority="low" loading="lazy" alt="Slide 2"> ``` ## Interaction to Next Paint (INP) & Main Thread Unblocking INP measures the latency of all interactive events across the page's lifecycle. Poor INP is caused by long-running JavaScript tasks blocking the main thread. ### DOs * **DO break up long tasks**: Any JavaScript execution exceeding 50ms should be split. Yield to the main thread frequently so the browser can process pending user inputs. * **DO use `scheduler.yield()` with a fallback**: Utilize the modern `scheduler.yield()` API to place task continuations at the *front* of the queue, falling back to `setTimeout` wrapped in a Promise for unsupported browsers. * **DO debounce or throttle rapid event listeners**: Limit the execution frequency of handlers attached to `scroll`, `resize`, or rapid `input` events.

## Passage 2
- locator: "DON'Ts (layout thrashing)"

> ### DON'Ts * **DON'T rely solely on `setTimeout(..., 0)` for continuous yielding**: Standard `setTimeout` places continuations at the *back* of the task queue, potentially causing long delays if other tasks are pending. Use `scheduler.yield()` where available. * **DON'T cause layout thrashing**: Avoid interleaving DOM reads (`offsetHeight`, `getBoundingClientRect`) and writes (`style.height`) within the same loop. Batch DOM reads, then batch DOM writes. * **DON'T block the thread with recurring timers**: Avoid heavy polling with `setInterval` that starves the main thread. ### Code Examples **JS: `scheduler.yield` Polyfill and Usage** ```javascript // Polyfill for yielding to main thread async function yieldToMain() { if ('scheduler' in window && 'yield' in scheduler) { return await scheduler.yield(); } return new Promise(resolve => setTimeout(resolve, 0)); } // Processing a large array without blocking user input async function processLargeList(items) { for (let i = 0; i < items.length; i++) { processItem(items[i]); // Yield every 50 iterations to allow rendering/interaction if (i % 50 === 0) { await yieldToMain(); } } } ``` ### Main Thread Task Slicing Heuristic **The 50ms Rule for INP**: - **< 50ms**: Execute synchronously.

## Claim

Long tasks over 50ms must be sliced and yielded (scheduler.yield with setTimeout fallback), and DOM reads/writes must not be interleaved (layout thrashing).

## Stop

Guide covers performance mechanics for web apps; thresholds for LCP/CLS/INP budgets live in the Web Vitals guide (src-uiux-q4-cwv), not here.

## Conversion

Source is a markdown guide file in the GoogleChrome/modern-web-guidance repository (skill version 2026_11_26-0b45137d retrieved 2026-12-12); raw and stored markdown are the same bytes, quotes verbatim, whitespace collapsed.
