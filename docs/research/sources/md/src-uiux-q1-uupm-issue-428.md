# --design-system returns a light palette for a dark style, plus a contradictory anti-pattern

- issue: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/428
- opened: 2026-07-21T13:33:52Z
- state: closed

## Summary

For a dark-mode query, `--design-system` returns three mutually contradictory pieces of advice in a single output: a **dark** style, a **light** palette, and an anti-pattern telling you not to use dark mode.

## Reproduction

Run against `main` (commit `5c0946f`), from `src/ui-ux-pro-max/`:

```bash
python3 scripts/search.py "SaaS invoicing fintech B2B professional dark mode" --design-system -f markdown
```

Relevant lines of the output:

```
### Style
- **Name:** Modern Dark (Cinema Mobile)
- **Mode Support:** Light ✓ Light mode only as exception | Dark ✓ Dark Mode Primary

### Colors
| Background | `#F8FAFC` | `--color-background` |
| Foreground | `#020617` | `--color-foreground` |

### Avoid (Anti-patterns)
- Dark mode by default
```

## Expected

When the resolved style is `Dark Mode Primary`, the palette should be its dark ramp — `Background` should be a dark surface, not `#F8FAFC`. And the generic "Dark mode by default" anti-pattern should be suppressed when the query explicitly asks for dark mode, or when the selected style is dark-primary.

## Actual

Style, palette and anti-patterns appear to be resolved independently, so they can disagree. Following the output literally produces near-invisible text: `Foreground #020617` on `Background #F8FAFC` is a light theme, while every effect and style keyword describes a dark one.

## Impact

The palette is the part users copy verbatim into CSS variables. An agent that trusts the output ships a light theme with dark-theme styling instructions attached; one that notices the conflict has to rebuild the dark ramp by hand and re-verify contrast, which is exactly the work the design system is supposed to remove.

## Suggestion

Filter palette candidates by the resolved style's mode support before ranking them, and gate mode-related anti-patterns on the resolved mode and the query keywords.

## Related — a merged fix that is not yet on npm

While tracing this I noticed #411 ("docs: sync --domain and --stack lists with search.py --help", merged 2026-07-13) landed **after** the `v2.11.0` tag:

```
git merge-base --is-ancestor 0468898 v2.11.0  →  false
```

I confirmed the published tarball still ships the pre-#411 text: `ui-ux-pro-max-cli@2.11.0` documents only `react-native` and `javafx` under `Available Stacks`, while `main` correctly lists all 22. So anyone installing today gets a skill that hides 20 of its 22 stack guides — I only found `html-tailwind.csv` by listing `data/stacks/` directly. A patch release would fix that for all users.
