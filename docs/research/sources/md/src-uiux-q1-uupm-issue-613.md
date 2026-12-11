# `--design-system` returns a landing-page pattern and Glassmorphism for a dense internal admin dashboard (`--density 8` is ignored for style/pattern)

- issue: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/613
- opened: 2026-11-27T18:32:36Z
- state: closed

### What happens

```
python3 src/ui-ux-pro-max/scripts/search.py "logistics operations admin dashboard" --design-system --density 8
```

returns (on `main` `11ca2b3`, same as on `026b6e1` in October):

- **Pattern:** `Real-Time / Operations Landing` — a conversion block ("Offer a demo or sandbox…") and sections starting with "1. Hero (product + live preview or status)"
- **Style:** `Glassmorphism` — "Backdrop blur (10-20px), subtle border (1px solid rgba white 0.2)"
- Dials: `Density: 8/10 — Dense / Dashboard`

Colors, typography (Fira Code / Fira Sans) and the spacing scale are a good fit. The pattern and style are not.

### Why it is a problem

The query describes an internal, data-dense back-office application (tables, filters, calendars), not a marketing page:

1. A *landing* pattern with a hero and a trial CTA does not apply to an app screen. There is nothing to convert.
2. Glassmorphism (blur, translucent layers) on dense tables works against the skill's own guidance on contrast and purposeful blur.
3. The density dial is set to 8 and labelled "Dense / Dashboard", but it only changes the spacing scale. It does not influence the style or pattern choice, so the output contradicts its own dial.

### Expected

For queries signalling an internal tool (`admin`, `back-office`, `operations`, `dispatch`, `CRM`, `ERP`, `dashboard`) or `--density >= 7`:

- return an app-shell pattern (sidebar/top navigation, tables, filters, detail panels) instead of a landing pattern;
- prefer flat / minimal / data-dense styles and exclude blur-heavy ones;
- if the dial and the matched style still conflict, say so in the output rather than silently ignoring the dial.

### Suggested direction

- Let the density dial (and app/dashboard query terms) act as a constraint in style selection, not only on spacing.
- Separate "landing" patterns from "application" patterns so a dashboard query cannot resolve to a landing structure.

Happy to test a fix against the query above.

