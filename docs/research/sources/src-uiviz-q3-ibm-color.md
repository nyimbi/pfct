# IBM Design Language: Color (contrast ratios and color families)

- locator-scope: archived extract for src-uiviz-q3-ibm-color
- url: https://www.ibm.com/design/language/color/
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 51bdb8f834ced7b4cbb0e71fdd40c09038e9deef679a8f27e154383bffb4d008
- raw: docs/research/sources/raw/src-uiviz-q3-ibm-color.html | markdown: docs/research/sources/md/src-uiviz-q3-ibm-color.md

## Passage 1
- locator: "Contrast ratios"

> The Web Content Acessibility Guidelines (WCAG) set specific ratios that achieve the minimum required contrast for legibility. Generally speaking, small text is any size below 24px and requires a 4.5:1 contrast ratio. Large text is anything above 24px and requires a 3:1 contrast ratio. Graphical elements, such as charts in data visualization, also require a 3:1 contrast ratio. The IBM palette is comprised of twelve color grades—Black, White and ten values for each hue. When determining contrast ratios, it’s useful to assess how many color grades or “steps” are between the foreground and background colors. Steps imply the distance between any two colors when arranged sequentially. For example, a color grade of 60 is five steps away from a color grade of 10.

## Passage 2
- locator: "Combinations to avoid"

> When fewer colors are required, you may further subdivide any of the 4-color families into 1-color, 2-color or 3-color families. See the possible combinations below. ### 4-color ### 3-color ### 2-color ### 1-color ### Combinations to avoid The following color combinations have been eliminated from the color families and should be avoided unless required for specific applications, such as data visualization. ## Gradients Use combinations within any of the acceptable 2-color families when blending gradients. Values between 30 and 60 are used to create vibrant gradients that work well against both dark and light backgrounds. For more contrast or subtlety, blend between darker or lighter colors. Do not blend between colors that are more than two steps away from each other.

## Claim

Graphical elements in data visualization require 3:1 contrast under WCAG, and certain color combinations are eliminated from acceptable families unless a data-visualization application requires them.

## Stop

A vendor design-language specification; its contrast numbers derive from WCAG, which is archived separately as src-wcag22.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
