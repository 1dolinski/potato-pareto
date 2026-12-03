# social-publishing

**Need:** publish and schedule posts across social accounts without a per-seat
tax.

The open-source option **changed this curve**: you no longer have to rent a
scheduler. This is a textbook build-vs-buy where the answer flipped — build was
dominated for years, and now a self-hosted app is on the frontier.

## What the axes mean here

- **x — cost to adopt:** setup (a VPS, per-platform API apps, a database) plus
  lock-in to your own infra.
- **y — payoff:** platform breadth and control, not polish.

## How to read it

See [`frontier.md`](frontier.md). The staircase is *Typefully (cheapest, few
networks) → Buffer (broad, hosted) → Postiz (self-hosted, broad, no per-seat
fee)*. Hootsuite and hand-rolling a scheduler are dominated. The lesson: **the
per-seat SaaS tax, not the scheduling, is the expensive part.**

## Live refresh sources

- Postiz source & releases — <https://github.com/gitroomhq/postiz-app>
- Buffer pricing — <https://buffer.com/pricing>

## Notes

- Self-hosting Postiz means owning N posting APIs and their OAuth quirks — but so
  does building, and Postiz already did that work.
- Coverage differs: Typefully is a couple of networks, Buffer and Postiz are
  many. Payoff reflects breadth.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
