# llm-models

**Need:** pick the model that gives the most capability per dollar for an agent
workload.

This is the curve behind **"what's the best model at this price?"** — the thing
[Artificial Analysis](https://artificialanalysis.ai/) plots live. Quality per
dollar moves weekly, so this curve does **not** freeze a leaderboard; it caches
the *shape* of the decision and points at the live source.

## What the axes mean here

- **x — cost to adopt:** integration hours plus the recurring per-token spend at
  a realistic volume.
- **y — payoff:** measured capability (intelligence / agentic scores), not vibes.

## How to read it

See [`frontier.md`](frontier.md). The staircase is *local small model → open
weights via API → frontier closed API*: each step right costs more and is
smarter. Self-hosting open weights and fine-tuning a small model are **dominated
on this axis** — they don't beat the cheap API route until volume is high or data
can't leave the building. That's the build-vs-buy lesson: **rent the model, don't
host it, until the numbers say otherwise.**

## Live refresh sources

- Artificial Analysis (intelligence vs price) — <https://artificialanalysis.ai/>
- LMArena — <https://lmarena.ai/>
- OpenRouter model list & prices — <https://openrouter.ai/models>

## Notes

- Re-check the intelligence-vs-price plot before acting on any row; the ordering
  is stable longer than the numbers.
- Routing beats picking: send the easy 80% to a cheap model and escalate per
  call. See [`api-aggregation/`](../api-aggregation/) for the router.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
