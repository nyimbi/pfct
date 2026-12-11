# web-features data.json (web-features@3.50.0), Baseline status extract

Conversion: jq over the raw JSON (raw/src-uiux-q4-web-features.json, fetched 2026-12-11 from https://unpkg.com/web-features/data.json, which redirected to web-features@3.50.0). The full JSON is 5 MB; this markdown carries the status object of every feature this note cites, rendered verbatim as JSON by jq, so each quoted passage can be checked against the raw bytes.

## container-queries

```json
{"name":"Container queries (size)","description":"Container size queries with the @container (…) at-rule apply styles to an element based on a dimension of its container, such as width or height.","status":{"baseline":"high","baseline_low_date":"2023-02-14","baseline_high_date":"2025-08-14","support":{"chrome":"105","chrome_android":"105","edge":"105","firefox":"110","firefox_android":"110","safari":"16","safari_ios":"16"}}}
```

## container-style-queries

```json
{"name":"Container style queries","description":"Container style queries with the @container at-rule apply styles to an element based on the values of custom properties of its container.","status":{"baseline":"low","baseline_low_date":"2026-05-19","baseline_high_date":null,"support":{"chrome":"111","chrome_android":"111","edge":"111","firefox":"151","firefox_android":"151","safari":"18","safari_ios":"18"}}}
```

## container-scroll-state-queries

```json
{"name":"Container scroll-state queries","description":"Container scroll-state queries with the @container scroll-state(...) at-rule apply styles to an element based on the sticky positioning, snapped, scrollable, and scrolled state of the container.","status":{"baseline":false,"baseline_low_date":null,"baseline_high_date":null,"support":{"chrome":"144","chrome_android":"144","edge":"144"}}}
```

## has

```json
{"name":":has()","description":"The :has() CSS functional pseudo-class matches an element if any of the selectors passed as parameters would match at least one element.","status":{"baseline":"high","baseline_low_date":"2023-12-19","baseline_high_date":"2026-06-19","support":{"chrome":"105","chrome_android":"105","edge":"105","firefox":"121","firefox_android":"121","safari":"15.4","safari_ios":"15.4"}}}
```

## anchor-positioning

```json
{"name":"Anchor positioning","description":"Anchor positioning places an element based on the position of another element. For example, you can place a tooltip next to the content it references.","status":{"baseline":"low","baseline_low_date":"2026-12-08","baseline_high_date":null,"support":{"chrome":"157","chrome_android":"157","edge":"157","firefox":"162","firefox_android":"162","safari":"27","safari_ios":"27"}}}
```

## view-transitions

```json
{"name":"View transitions","description":"View transitions allow you to create animated visual transitions between different states of a document.","status":{"baseline":"low","baseline_low_date":"2025-10-14","baseline_high_date":null,"support":{"chrome":"111","chrome_android":"111","edge":"111","firefox":"144","firefox_android":"144","safari":"18","safari_ios":"18"}}}
```

## cross-document-view-transitions

```json
{"name":"Cross-document view transitions","description":"The @view-transition CSS rule sets whether a document opts-in to transitions between documents in a multi-page application. Both the old and new document must opt-in for a transition to be triggered.","status":{"baseline":"low","baseline_low_date":"2026-12-08","baseline_high_date":null,"support":{"chrome":"126","chrome_android":"126","edge":"126","firefox":"162","firefox_android":"162","safari":"18.2","safari_ios":"18.2"}}}
```

## view-transition-class

```json
{"name":"view-transition-class","description":"The view-transition-class CSS property sets a name that can be used to apply styles to multiple named view transition pseudo-elements.","status":{"baseline":"low","baseline_low_date":"2025-10-14","baseline_high_date":null,"support":{"chrome":"125","chrome_android":"125","edge":"125","firefox":"144","firefox_android":"144","safari":"18.2","safari_ios":"18.2"}}}
```

## scroll-driven-animations

```json
{"name":"Scroll-driven animations","description":"The animation-timeline, scroll-timeline, and view-timeline CSS properties advance animations based on the user's scroll position.","status":{"baseline":"low","baseline_low_date":"2026-10-27","baseline_high_date":null,"support":{"chrome":"115","chrome_android":"115","edge":"115","firefox":"159","firefox_android":"159","safari":"26","safari_ios":"26"}}}
```

## popover

```json
{"name":"Popover","description":"The popover HTML attribute creates an overlay to display content on top of other page content. Popovers can be shown declaratively using HTML, or using the showPopover() method.","status":{"baseline":"low","baseline_low_date":"2025-01-27","baseline_high_date":null,"support":{"chrome":"116","chrome_android":"116","edge":"116","firefox":"125","firefox_android":"125","safari":"17","safari_ios":"18.3"}}}
```

## popover-hint

```json
{"name":"popover=\"hint\"","description":"The popover=\"hint\" global HTML attribute creates a popover that is subordinate to popovers with a popover=\"auto\" attribute. You can use this to create tooltips that don't dismiss auto popovers.","status":{"baseline":false,"baseline_low_date":null,"baseline_high_date":null,"support":{"chrome":"151","chrome_android":"151","edge":"151","firefox":"153","firefox_android":"153"}}}
```

## interest-invokers

```json
{"name":"Interest invokers","description":"Interest invokers, registered by the interestfor HTML attribute, trigger events and actions on a target element when a user shows interest in the element, through behaviors such as hover, focus, or long-press. Pseudo-elements apply styles to sources and targets of interest.","status":{"baseline":false,"baseline_low_date":null,"baseline_high_date":null,"support":{"chrome":"149","chrome_android":"149","edge":"149"}}}
```

## invoker-commands

```json
{"name":"Invoker commands","description":"The command and commandfor attributes for the <button> HTML element dispatch an action to an element when the button is invoked (by click or keystroke), as a declarative alternative to addEventListener() calls or onclick attribute handlers.","status":{"baseline":"low","baseline_low_date":"2025-12-12","baseline_high_date":null,"support":{"chrome":"135","chrome_android":"135","edge":"135","firefox":"144","firefox_android":"144","safari":"26.2","safari_ios":"26.2"}}}
```

## field-sizing

```json
{"name":"field-sizing","description":"The field-sizing CSS property allows form controls such as <textarea> to be sized based on their content.","status":{"baseline":"low","baseline_low_date":"2026-06-16","baseline_high_date":null,"support":{"chrome":"123","chrome_android":"123","edge":"123","firefox":"152","firefox_android":"152","safari":"26.2","safari_ios":"26.2"}}}
```

## prefers-reduced-motion

```json
{"name":"prefers-reduced-motion media query","description":"The prefers-reduced-motion CSS media query sets styles based on whether the user prefers to minimize the amount of non-essential animations on the device, such as scrolling, panning, zooming, and strobing.","status":{"baseline":"high","baseline_low_date":"2020-01-15","baseline_high_date":"2022-07-15","support":{"chrome":"74","chrome_android":"74","edge":"79","firefox":"63","firefox_android":"64","safari":"10.1","safari_ios":"10.3"}}}
```

## prefers-reduced-transparency

```json
{"name":"prefers-reduced-transparency media query","description":"The prefers-reduced-transparency CSS media query sets styles based on whether the user prefers to reduce the amount of transparent effects on their device, for example to improve contrast and legibility.","status":{"baseline":false,"baseline_low_date":null,"baseline_high_date":null,"support":{"chrome":"119","chrome_android":"119","edge":"119"}}}
```

## starting-style

```json
{"name":"@starting-style","description":"The @starting-style CSS at-rule sets the starting values for properties that are transitioning when the target element's style is first updated.","status":{"baseline":"low","baseline_low_date":"2024-08-06","baseline_high_date":null,"support":{"chrome":"117","chrome_android":"117","edge":"117","firefox":"129","firefox_android":"129","safari":"17.5","safari_ios":"17.5"}}}
```

## light-dark

```json
{"name":"light-dark()","description":"The light-dark() CSS function accepts two colors and uses one depending on the current color scheme.","status":{"baseline":"high","baseline_low_date":"2024-05-13","baseline_high_date":"2026-11-13","support":{"chrome":"123","chrome_android":"123","edge":"123","firefox":"120","firefox_android":"120","safari":"17.5","safari_ios":"17.5"}}}
```

## oklab

```json
{"name":"Oklab and OkLCh","description":"The Oklab color space expresses colors in terms of lightness and how red/green and blue/yellow a color is, aiming to match how humans perceive colors. OkLCh is a variant of Oklab with polar coordinates. These color spaces can be used with the CSS oklab() and oklch() functions.","status":{"baseline":"high","baseline_low_date":"2023-05-09","baseline_high_date":"2025-11-09","support":{"chrome":"111","chrome_android":"111","edge":"111","firefox":"113","firefox_android":"113","safari":"15.4","safari_ios":"15.4"}}}
```

## color-mix

```json
{"name":"color-mix()","description":"The color-mix() function mixes two colors in a given color space and by a given amount. Commonly, lighter or darker variations of a color are created by mixing with white or black.","status":{"baseline":"high","baseline_low_date":"2023-05-09","baseline_high_date":"2025-11-09","support":{"chrome":"111","chrome_android":"111","edge":"111","firefox":"113","firefox_android":"113","safari":"16.2","safari_ios":"16.2"}}}
```

## dialog-closedby

```json
{"name":"<dialog closedby>","description":"The closedby HTML attribute for <dialog> sets which user actions close a dialog. For example, closedby=\"any\" allows the dialog to be closed by clicking outside of it.","status":{"baseline":false,"baseline_low_date":null,"baseline_high_date":null,"support":{"chrome":"134","chrome_android":"134","edge":"134","firefox":"141","firefox_android":"141"}}}
```

## transition-behavior

```json
{"name":"transition-behavior","description":"The transition-behavior: allow-discrete CSS declaration allows transitions for properties whose animation behavior is discrete. Such properties can't be interpolated and swap from their start value to the end value at 50%.","status":{"baseline":"low","baseline_low_date":"2024-08-06","baseline_high_date":null,"support":{"chrome":"117","chrome_android":"117","edge":"117","firefox":"129","firefox_android":"129","safari":"17.4","safari_ios":"17.4"}}}
```

