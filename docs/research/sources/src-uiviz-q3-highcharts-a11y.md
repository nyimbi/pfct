# Highcharts accessibility module documentation

- locator-scope: archived extract for src-uiviz-q3-highcharts-a11y
- url: https://www.highcharts.com/docs/accessibility/accessibility-module
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 9967114d422f294e4d6dec6ed12fdbfe0b130e959a09f35bbb67fed329381a7b
- raw: docs/research/sources/raw/src-uiviz-q3-highcharts-a11y.html | markdown: docs/research/sources/md/src-uiviz-q3-highcharts-a11y.md

## Passage 1
- locator: "Linked description"

> By simply providing meaningful titles and names, you can create a chart that is accessible to a wide range of users. For more complex charts or specific accessibility needs, you can further customize the options within the Accessibility module. ### Linked description: The Accessibility module is highly configurable, but the most important option we will always recommend to provide, is a text description of your chart. This is essential for SEO, accessibility for users with disabilities, and to help ensure your readers understand what the chart is about. The description should concisely explain what can be learned from the chart. For screen reader users, this enables fast access to the main takeaway of the chart, and also helps them decide if they should invest more time in exploring the chart further.

## Passage 2
- locator: "What happens if I do not include the module?"

> <script src="https://code.highcharts.com/modules/exporting.js"></script><script src="https://code.highcharts.com/modules/export-data.js"></script><script src="https://code.highcharts.com/modules/accessibility.js"></script> Example of a line chart with the Accessibility module: ### What happens if I do not include the module? While the demo will be visually identical, it will provide a different experience for users that rely on assistive technology. A chart with the Accessibility module enabled has additional features that make it more accessible. These features include text description of the chart, keyboard navigation, and support for ARIA roles and attributes on chart elements. This means that assistive technology can interpret the chart, which provides the user with a detailed understanding of its content. You are also able to navigate the chart with a keyboard.

## Claim

A chart accessibility module adds text descriptions, keyboard navigation, and ARIA semantics that a bare chart image lacks; the linked text description is the single most important option.

## Stop

Vendor documentation for one library's module; features described are product-specific, though the underlying needs (description, keyboard, semantics) generalize.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
