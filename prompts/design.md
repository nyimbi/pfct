# Design brief

Use this when the product has a screen, before building any of it, and again whenever the reviewer says ours does not yet look or feel better than its benchmark.

## The bar

An interface a design lead would be proud to ship: one with a point of view, whose every detail looks decided. Avoiding mistakes is the floor, not the goal. Generated-looking defaults fall below it: purple gradients, card grids of icons, centred hero text over a stock illustration, rounded everything, emoji as decoration.

## 1. Understand the people and the moment

Who uses it, for how long, under what pressure, on what device, in what light? A screen for a supervisor glancing between machines is not a screen for an analyst at a desk for eight hours. Write down what the user feels when they open it and what they need to feel when they close it.

## 2. Study, then archive

Look at the benchmarks, then at the best interfaces you know outside this domain that solve a similar problem of attention: an instrument panel, a newspaper, a trading terminal, a well-set book, a transit map. Save the ones you learn from under `docs/research/design/` with a line each on what it does that you want. Do not copy any one; take principles.

## 3. Decide the direction

Write it in `docs/pfct/aim.md`, briefly:

- **Feeling.** Three or four words for how it should feel, and the three it must never feel like.
- **System.** The type (faces, scale, figures), the colour (what colour is allowed to mean), the space (base unit and rhythm), the motion (when anything moves, and how fast). One token source in code, so every screen inherits the decision.
- **Signature.** The one detail people will remember and show a colleague. It should come from the domain, not from decoration.

## 4. Build every screen to it

Design the states before the happy path: empty, loading, error, partial, overflowing. Lay out at the narrowest and widest widths. Then spend the time most builds skip on the last ten percent: alignment, optical spacing, copy, focus order, transitions. If a design-craft skill is available (for example `impeccable` for critique and polish, `ai-design-check` for the mechanical floor), use it as a second pair of eyes, never as the definition of good.

## 5. Look at it

Render each screen and look at it, as a picture, before calling it done. Compare it with the references you archived. If it does not hold up beside them, it is not done.
