# decision-models

**Need:** make a repeatable judgment call (score, classify, route, extract)
instead of a raw LLM prompt.

When your code needs a **number** — a probability, a label, a rubric score — a
decision model returns a typed, calibrated answer with no parsing. **Jev**
(TypeSafe's System One model) is the reference: send state + typed questions, get
typed answers your code branches on.

## What the axes mean here

- **x — cost to adopt:** setup plus per-call spend.
- **y — payoff:** how directly the answer is usable by code (typed, calibrated,
  versioned) rather than prose you hope to parse.

## How to read it

See [`frontier.md`](frontier.md). The staircase is *raw LLM-as-judge (cheapest to
try, worst to keep) → Decider models (typed answers through a key you may
already hold) → Jev (the strongest typed-decision primitive)*. DSPy is dominated
on this axis: flexible, but you own the metric, tuning and calibration. The
lesson: **the build-vs-buy is really 'raw prompt vs typed primitive' — the raw
judge is the cheap thing you'll regret.**

## Live refresh sources

- Jev / TypeSafe docs — <https://docs.typesafe.ai/introduction>
- Decider models on OpenRouter — <https://openrouter.ai/docs/guides/community/decisions>
- DSPy — <https://dspy.ai/>

## Notes

- Typed answers carry probabilities and confidence; a raw judge returns neither,
  so you can't threshold, cache or escalate honestly.
- A decision model with no escape hatch (`none` / `unknown`) will label things
  that fit nothing — give every `choice` an escape.
- Judgments are cacheable facts; cache them, keyed by a prompt version.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
