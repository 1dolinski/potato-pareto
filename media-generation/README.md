# media-generation

**Need:** produce images and video for a product without hiring an artist or
running a GPU farm.

Two distinct jobs: **generate** (image/video from a prompt or reference) and
**enhance** (upscale, retouch). The generation frontier is a multi-model platform
vs a per-model API vs self-hosting.

## What the axes mean here

- **x — cost to adopt:** setup plus recurring credits/subscription.
- **y — payoff:** output quality and how much of the production pipeline it
  covers.

## How to read it

See [`frontier.md`](frontier.md). The staircase runs *Midjourney (cheapest
strong images) → Magnific (upscale/enhance) → Replicate (any open model, per
call) → Higgsfield (multi-model video platform)*. Self-hosting (ComfyUI) is
dominated by Replicate on this axis — it only wins at volume, once you'll babysit
GPUs. The lesson: **model churn is fastest in video, so buy the multi-model
platform instead of betting on one model.**

## Live refresh sources

- Higgsfield models — <https://docs.higgsfield.ai/docs/models/video-generation>
- Replicate catalog — <https://replicate.com/explore>
- Magnific API docs — <https://magnific.com/ai/docs/image-upscaler>

## Notes

- Generate and enhance are complementary, not substitutes — pair a generator with
  an upscaler (e.g. Midjourney + Magnific).
- Midjourney's weak programmatic surface makes it a poor fit inside an agent
  pipeline even though its human-facing quality is high.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
