# memory-context

**Need:** give an agent durable, shareable memory of a project instead of
starting cold every session.

Two shapes of memory: a **facts store you point many agents at** (ICM, GBrain)
versus a **memory library you wire into one app** (mem0, Letta).

## What the axes mean here

- **x — cost to adopt:** setup plus recurring cost, and lock-in (hosted box vs
  files you own).
- **y — payoff:** how much of "the agent remembers and shares context" it gives
  you.

## How to read it

See [`frontier.md`](frontier.md). The staircase is *GBrain (self-owned, local,
cheap) → ICM (composable context boxes shared across agents)*. mem0, Letta and a
hand-built vector store are dominated on this axis — they're either narrow (one
app) or push retrieval maintenance onto you. The lesson: **a raw vector store is
the build-your-own trap; retrieval quality and freshness become a second product
you maintain.**

## Live refresh sources

- ICM — <https://useicm.com/>
- GBrain — <https://github.com/garrytan/gbrain>
- mem0 — <https://mem0.ai/>

## Notes

- **ICM / GBrain** are for *shared* memory across agents; **mem0 / Letta** are for
  memory *inside one app*. Pick the shape first, then the tool.
- GBrain's appeal is ownership: local-first, plain files, no account.
- A memory layer is a cache of facts — the same reason this whole repo exists.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
