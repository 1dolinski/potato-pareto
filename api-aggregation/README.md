# api-aggregation

**Need:** reach many providers through one API, key and bill instead of
integrating each one.

The through-line of the modern stack: **OpenRouter** (one key, hundreds of LLMs),
**treg** (one credential, 4,300+ tool/data endpoints), **APINow** (publish and
meter your own API per call). The answer to "should we integrate every vendor?"
is almost always **no — buy the router.**

## What the axes mean here

- **x — cost to adopt:** integration hours plus per-call/per-month spend.
- **y — payoff:** how much of the "many providers, one credential" need it covers.

## Why domain tools are not in this folder

Firecrawl, Exa, Higgsfield and Magnific are excellent aggregators *for their
domain*, but a web-scraper and an LLM router are not comparable on one cost axis.
Putting them on this curve would produce a false frontier. They live in
[`web-data/`](../web-data/) and [`media-generation/`](../media-generation/); this
curve holds only **generic multi-provider routers**.

## How to read it

See [`frontier.md`](frontier.md). The staircase is *OpenRouter (LLMs) → treg (the
long tail of APIs)*. Building your own router is dominated: you inherit the whole
provider-quirk long tail and the credential-injection surface. **Don't build a
key-router; the quirk-handling *is* the product.**

## Live refresh sources

- OpenRouter models — <https://openrouter.ai/models>
- treg catalog — <https://treg.to/catalog>

## Notes

- APINow is on this curve but solves the **mirror-image** need — monetising your
  *own* API with no keys (x402, per call). That deserves its own curve, not this
  axis; it loses here honestly.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
