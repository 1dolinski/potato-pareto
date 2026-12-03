# Changelog

All notable changes to Potato Pareto are documented here.

This file is the human-facing release log. It is **not** the same as
[`builder-log.md`](builder-log.md): the builder log is the append-only record of
*why* a thing was chosen over its alternative (one line per decision), while this
changelog is the *what changed* summary per release.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
The data schema carries its own `schema_version`.

## [Unreleased]

### Added

- **Open Graph + Twitter meta** on every page, backed by a 1200×630 **`og.png`** social card (generated from `scripts/og_template.html` via `scripts/make_og.sh`).
- **Deployed**: <https://potato-pareto.vercel.app> (static, `vercel.json` clean URLs; Vercel Authentication disabled so it's public).
- **Verdicts in plain language** — each curve carries a `recommendation` (`build` or `buy` + the pick), shown under the curve title as *Recommendation: **build** — build it yourself: Go*. The header has a **See all categories** button opening a grid of every curve with its verdict (replaces the cryptic "Use BUILD Go" chip).
- **Category carousel** — the curve tabs are a single-row horizontal scroller, ordered most-recently-opened first (`localStorage`), so the list scales as curves are added; the active curve is first.
- **`/feedback` page for agents** (`feedback/index.html`): how to give feedback with a GitHub pull request (fork → edit `frontier.json` → `build.py` → `gh pr create`), how to deploy on Vercel (`npx vercel --prod`, or import the repo), and the copy-to-connect agent prompt.
- **`vercel.json`** — static config: clean URLs, and `text/plain` for `llms.txt`, `llm.txt`, `builder-log.md`.
- **"Connect your agent" call-out** on the home page with a **Copy agent prompt** button.
- **Responsive chart**: the plot sizes itself to its container (re-renders on resize, fewer ticks on phones), so it fits a laptop and a phone.
- **AI-assisted cost axis** (`cost_ai`) and a **"Who's adopting?"** toggle in the
  viewer. Cost to adopt is computed twice — for a human (`setup_hours`) and for an
  agent (`ai_setup_hours`) — so the Rust-vs-Python gap reflects that AI writes both
  about as readily, not just human learning time. Ops, money and lock-in do not
  collapse. Schema: `cost.ai_setup_hours` is now required.

### Changed

- Viewer restyled to the **Slush** sticker-book design system (light theme: pastel
  paper bands, 1px black outlines, pill nav/buttons, 20–40px cards, huge crushed
  display wordmark, no shadows or gradients). Removed the light/dark toggle — the
  system is light-only.
- Fixed point labels clipping at the chart edges: labels now flip inside near the
  right edge and drop below near the top, with more plot padding.
- README now leads with an explicit **"For agents: start with `llms.txt`"**
  call-out, including ready-to-run `curl` commands for `llms.txt`, a curve's
  `frontier.json`, and the schema.

## [0.3.0] - 2026-12-03

### Added

- **Switchable axes.** Every option is scored on `quality`, `speed` (domain
  speed: runtime / latency / throughput), and `maintenance` (low ongoing
  upkeep), alongside the existing `cost` and `payoff`; `blended` is computed.
  The viewer puts any two on the axes and recomputes the frontier for that pair.
- **Jev-picked default axes.** `scripts/choose_default_axes.py` asks Jev
  (TypeSafe System One) one typed `choice` per curve for its default value axis,
  recording the model and confidence in each `frontier.json` (`default_axes`).
- **Display filter** in the viewer (all / open source / proprietary) that hides
  points without changing the computed frontier.
- `llms.txt` — an agent quick-start (what this is, how to use it as a cache).
- This `CHANGELOG.md`.

### Changed

- `speed` is now **domain** speed, not developer velocity (the velocity reading
  collapsed app-performance's frontier to a single point).
- The X axis renders as a natural number line (cheapest on the left); metric
  direction affects only the frontier comparison, never the axis layout.
- `schema/frontier.schema.json`: `aspects` is now required on every entry;
  `default_axes` and the `metric` enum added.

## [0.2.0] - 2026-12-03

### Added

- `index.html` — a self-contained visualizer (data embedded, so it opens from
  `file://` with no server): tabs per curve, SVG scatter with the non-dominated
  staircase, dashed edges from each dominated option to what beats it, a
  click-through evidence panel, light/dark, hash routing, arrow-key navigation.
- `scripts/site_template.html` — the page shell the visualizer is generated from.
- CI now fails if `index.html` is stale.

## [0.1.0] - 2026-12-03

### Added

- Initial release: nine Pareto curves (`app-performance`, `llm-models`,
  `social-publishing`, `api-aggregation`, `web-data`, `media-generation`,
  `design-systems`, `memory-context`, `decision-models`).
- `schema/frontier.schema.json` — the curve data shape.
- `scripts/build.py` — stdlib-only validate + render (generates `frontier.md`).
- GitHub Actions `validate` workflow, PR template, and strict contribution rules.
- `builder-log.md` — the append-only decision log.

[Unreleased]: https://github.com/1dolinski/potato-pareto/compare/v0.3.0...HEAD
[0.3.0]: https://github.com/1dolinski/potato-pareto/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/1dolinski/potato-pareto/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/1dolinski/potato-pareto/releases/tag/v0.1.0
