# web-data

**Need:** turn web pages into clean, structured data an agent can actually use.

Three different jobs hide under "scraping", and they need different tools:
**read a known URL** (Jina Reader), **find the right pages by meaning** (Exa),
**crawl a site into structured output** (Firecrawl).

## What the axes mean here

- **x — cost to adopt:** setup plus per-page/per-month spend.
- **y — payoff:** how much of the fetch → clean → structure job it removes from
  your plate.

## How to read it

See [`frontier.md`](frontier.md). The staircase is *Jina Reader (one page →
markdown, near-free) → Exa (find pages by meaning) → Firecrawl (crawl a whole
site, render JS, emit JSON)*. Playwright, Crawl4AI and a hand-built crawler are
dominated by Firecrawl on this axis. The lesson: **building the crawler is the
cheap part; keeping it alive as sites change is the expensive part.**

## Live refresh sources

- Firecrawl — <https://firecrawl.dev/>
- Exa — <https://exa.ai/>
- Jina Reader — <https://jina.ai/reader/>

## Notes

- Pick by *whether you know the URL*: know it → Jina/Firecrawl; don't → Exa.
- Self-hosting (Crawl4AI) only wins at volume, and adds rendering, retries and
  anti-bot as your problem.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
