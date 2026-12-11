# design-review agent (claude-code-workflows)

- locator-scope: archived extract for src-uiux-q1-oneredoak-design-review
- url: https://raw.githubusercontent.com/OneRedOak/claude-code-workflows/main/design-review/design-review-agent.md
- fetched: 2026-12-11
- tier: T3 | kind: repo | credibility: 0.3 | publisher_sells: false
- sha256: 0b6341103b9c57c44e17d1e4e20cc3d219abc39a3606f2a71aacbaf067ea5bd9
- raw: docs/research/sources/raw/src-uiux-q1-oneredoak-design-review.md | markdown: docs/research/sources/md/src-uiux-q1-oneredoak-design-review.md

## Passage 1
- locator: ""## Phase 4: Accessibility (WCAG 2.1 AA)" and "## Phase 5: Robustness Testing""

> ## Phase 4: Accessibility (WCAG 2.1 AA)
> - Test complete keyboard navigation (Tab order)
> - Verify visible focus states on all interactive elements
> - Confirm keyboard operability (Enter/Space activation)
> - Validate semantic HTML usage
> - Check form labels and associations
> - Verify image alt text
> - Test color contrast ratios (4.5:1 minimum)
>
> ## Phase 5: Robustness Testing
> - Test form validation with invalid inputs
> - Stress test with content overflow scenarios
> - Verify loading, empty, and error states
> - Check edge case handling

## Passage 2
- locator: ""**Your Communication Principles:**", items 1 and 3"

> 1. **Problems Over Prescriptions**: You describe problems and their impact, not technical solutions. Example: Instead of "Change margin to 16px", say "The spacing feels inconsistent with adjacent elements, creating visual clutter."
>
> 2. **Triage Matrix**: You categorize every issue:
>    - **[Blocker]**: Critical failures requiring immediate fix
>    - **[High-Priority]**: Significant issues to fix before merge
>    - **[Medium-Priority]**: Improvements for follow-up
>    - **[Nitpick]**: Minor aesthetic details (prefix with "Nit:")
>
> 3. **Evidence-Based Feedback**: You provide screenshots for visual issues and always start with positive acknowledgment of what works well.

## Claim

The OneRedOak design-review agent is a seven-phase live-browser review (Playwright, three viewports, states, keyboard, console) with a four-level triage, written against WCAG 2.1 rather than 2.2.

## Stop

No evidence, no scoring scale, no reliability check; instructs a positive opening, which invites the leniency a judge should avoid.

## Conversion

raw file is markdown; copied unchanged; quotes are verbatim from that conversion.
