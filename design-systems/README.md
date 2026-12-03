# design-systems

**Need:** ship a coherent, good-looking UI without designing one from scratch.

Design is where reinvention is most expensive and least rewarded. **Refero
Styles** ([styles.refero.design](https://styles.refero.design/)) is the trick
everyone should steal here: don't invent a style, borrow one that already works.

## What the axes mean here

- **x — cost to adopt:** setup time and lock-in (a library you depend on vs
  components you own).
- **y — payoff:** how much of the visual + component system it hands you.

## How to read it

See [`frontier.md`](frontier.md). The staircase is *Refero Styles (steal the
taste, near-free) → Tailwind (the token layer) → shadcn/ui (accessible components
you own outright)*. Figma UI kits and designing from scratch are dominated for a
solo builder. The lesson: **borrowing beats building here almost without
exception.**

## Live refresh sources

- Refero Styles — <https://styles.refero.design/>
- shadcn/ui — <https://ui.shadcn.com/>
- Tailwind CSS — <https://tailwindcss.com/>

## Notes

- The three frontier picks are complementary: pick a reference style, wire the
  token system, then copy in components.
- Figma only earns its cost when a human designer will own the system.
- shadcn is on the frontier because the components land *in your repo* — no
  library lock-in.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
