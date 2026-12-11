# docs: wrong WCAG large-text and contrast claims in brand and design-system skills

- issue: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/611
- opened: 2026-11-27T05:40:40Z
- state: closed

The `brand` and `design-system` skills contain wrong WCAG contrast claims. They are documentation only; there is no command or prompt that triggers them.

### Where

1. `.claude/skills/brand/references/typography-specifications.md` ("Large text (18px+): 3:1 minimum") and `.claude/skills/design-system/references/states-and-variants.md` ("Large text (18px+) | 3:1"). WCAG defines [large-scale text](https://www.w3.org/TR/WCAG22/#dfn-large-scale) as at least 18pt (24px) regular or 14pt (18.66px) bold. 18px regular text is normal text and needs 4.5:1.
2. `.claude/skills/brand/templates/brand-guidelines-starter.md` says "Text on white background: 7.2:1" and "Primary on white: 4.6:1", and that all interactive elements meet WCAG 2.1 AA. Recomputed on white: #111827 is 17.74:1 and #2563EB is 5.17:1. The template's own colours #10B981 (2.54), #22C55E (2.28), #F59E0B (2.15), #EF4444 (3.76), #3B82F6 (3.68) and #8B5CF6 (4.23) do not reach 4.5:1 as text, and the first three do not reach 3:1 either.
3. `.claude/skills/brand/references/color-palette-management.md` lists an AAA level of 4.5:1 for UI components. [1.4.11 Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast) is AA only (3:1); it has no AAA level.

### Expected behavior

The thresholds and ratios match WCAG, and the starter template does not claim AA for colours that fail it.

### Actual behavior

As listed above. These files are copied into users' brand guidelines, so the numbers propagate.

I will send a PR for this.

