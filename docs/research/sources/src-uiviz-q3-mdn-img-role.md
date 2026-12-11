# ARIA: img role (MDN Web Docs)

- locator-scope: archived extract for src-uiviz-q3-mdn-img-role
- url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles/img_role
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 030559f7b75bc874e559eec38a9bd19453ccf1188e844f4a597f805359f46a22
- raw: docs/research/sources/raw/src-uiviz-q3-mdn-img-role.html | markdown: docs/research/sources/md/src-uiviz-q3-mdn-img-role.md

## Passage 1
- locator: "Description"

> ``` <div role="img" aria-label="Description of the overall image"> <img src="graphic1.png" alt="" /> <img src="graphic2.png" alt="" /> </div> ``` ## Description Any set of content that should be consumed as a single image (which could include images, video, audio, code snippets, emojis, or other content) can be identified using `role="img"` . You shouldn't count on the alt text of individual images for conveying context to assistive technologies; most screen readers will consider the element with `role="img"` set on it to be like a black box, and not access the individual elements inside it. Therefore, provide a comprehensive overall descriptive alt text for image, either in the surrounding text, or by using an `aria-label` attribute, with `alt` attributes for search engines or sighted users to be written to the page should an image fail: ``` <div role="img" aria-label="Description of the overall image"> <img src="graphic1.png" alt="alternative text" /> <img src="graphic2.png" alt="in case the images don't load" /> </div> ``` If you wish to add a caption or label to your image that is visible on the page, you can do using: `aria-labelledby` when the text is a concise label.`aria-describedby` when the text is a longer description.

## Passage 2
- locator: "Description"

> You shouldn't count on the alt text of individual images for conveying context to assistive technologies; most screen readers will consider the element with `role="img"` set on it to be like a black box, and not access the individual elements inside it. Therefore, provide a comprehensive overall descriptive alt text for image, either in the surrounding text, or by using an `aria-label` attribute, with `alt` attributes for search engines or sighted users to be written to the page should an image fail: ``` <div role="img" aria-label="Description of the overall image"> <img src="graphic1.png" alt="alternative text" /> <img src="graphic2.png" alt="in case the images don't load" /> </div> ``` If you wish to add a caption or label to your image that is visible on the page, you can do using: `aria-labelledby` when the text is a concise label.`aria-describedby` when the text is a longer description.

## Claim

Screen readers treat a role=img element as a black box and do not access its descendants, so a chart needs a comprehensive overall text alternative.

## Stop

Reference documentation for one ARIA role; it does not survey chart-specific authoring practice beyond the black-box semantics.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
