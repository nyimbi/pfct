# web-features data.json (Baseline status), web-features@3.50.0

- locator-scope: archived extract for src-uiux-q4-web-features
- url: https://unpkg.com/web-features/data.json
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: W3C WebDX Community Group, web-platform-dx/web-features
- sha256: 30a225ca5c16869da09aacee590dbb322c50c75b4d0243e8572a7023254dc265
- raw: docs/research/sources/raw/src-uiux-q4-web-features.json | markdown: docs/research/sources/md/src-uiux-q4-web-features.md

## Passage 1
- locator: "§ anchor-positioning"

> {"name":"Anchor positioning","description":"Anchor positioning places an element based on the position of another element. For example, you can place a tooltip next to the content it references.","status":{"baseline":"low","baseline_low_date":"2026-12-08","baseline_high_date":null,"support":{"chrome":"157","chrome_android":"157","edge":"157","firefox":"162","firefox_android":"162","safari":"27","safari_ios":"27"}}}

## Passage 2
- locator: "§ field-sizing"

> {"name":"field-sizing","description":"The field-sizing CSS property allows form controls such as <textarea> to be sized based on their content.","status":{"baseline":"low","baseline_low_date":"2026-06-16","baseline_high_date":null,"support":{"chrome":"123","chrome_android":"123","edge":"123","firefox":"152","firefox_android":"152","safari":"26.2","safari_ios":"26.2"}}}

## Passage 3
- locator: "§ container-queries"

> {"name":"Container queries (size)","description":"Container size queries with the @container (…) at-rule apply styles to an element based on a dimension of its container, such as width or height.","status":{"baseline":"high","baseline_low_date":"2023-02-14","baseline_high_date":"2025-08-14","support":{"chrome":"105","chrome_android":"105","edge":"105","firefox":"110","firefox_android":"110","safari":"16","safari_ios":"16"}}}

## Passage 4
- locator: "§ scroll-driven-animations"

> {"name":"Scroll-driven animations","description":"The animation-timeline, scroll-timeline, and view-timeline CSS properties advance animations based on the user's scroll position.","status":{"baseline":"low","baseline_low_date":"2026-10-27","baseline_high_date":null,"support":{"chrome":"115","chrome_android":"115","edge":"115","firefox":"159","firefox_android":"159","safari":"26","safari_ios":"26"}}}

## Passage 5
- locator: "§ has"

> {"name":":has()","description":"The :has() CSS functional pseudo-class matches an element if any of the selectors passed as parameters would match at least one element.","status":{"baseline":"high","baseline_low_date":"2023-12-19","baseline_high_date":"2026-06-19","support":{"chrome":"105","chrome_android":"105","edge":"105","firefox":"121","firefox_android":"121","safari":"15.4","safari_ios":"15.4"}}}

## Claim

As of web-features 3.50.0 (fetched 2026-12-11): container size queries, :has(), light-dark(), Oklch and color-mix are Baseline widely available; popover, view transitions, invoker commands, field-sizing, scroll-driven animations and (since 2026-12-08) anchor positioning and cross-document view transitions are newly available; popover=hint, interest invokers, scroll-state queries and prefers-reduced-transparency are not Baseline.

## Stop

Baseline means shipped in the core browser set, not bug-free or supported by assistive technology. Versions are the data's own minimums and may be later than first ship.

## Conversion

jq over the raw JSON: for each cited feature, the name, description and status object rendered as one JSON line (command recorded in the markdown header). The raw JSON is the full 5 MB file.
