# Contributing to Potato Pareto

This repo is a **cache of decisions**, so the bar is evidence, not opinion. A
wrong row quietly poisons every agent that reads it. The rules below are strict
on purpose.

## The one rule that matters

> **Every claim must point at a source URL and carry an `as_of` date.**

If you can't cite it, don't add it. "Feels faster", "everyone is doing it",
and "I read somewhere" are not sources.

## What you may change

1. **Add or move a row** inside a `frontier.json` — with evidence.
2. **Add a new curve** (a new folder) when a *need* has no existing home. Needs
   are stable categories ("make a service fast"), not products ("Rust") or
   vendors ("OpenRouter").
3. **Update a row's signals** when the world moved (a new release, a new
   benchmark) — always refresh `as_of`.

## What you may NOT change by hand

- `frontier.md` — **generated**. Edit `frontier.json` and run `python3 scripts/build.py`.
- `index.html` — **generated** from every curve. Same rule.
- Another curve's scoring vocabulary. Cost and payoff use the shared axes in the
  root README; do not invent a private scale.
- A row's position without evidence. Moving a row off the frontier requires a
  source showing the dominator is genuinely cheaper-and-higher.

## Editing a curve

```bash
# 1. edit <curve>/frontier.json  (the source of truth)
# 2. rebuild + validate everything
python3 scripts/build.py
# 3. commit both the .json and the regenerated .md
```

`scripts/build.py` is stdlib-only and does the following, failing loudly:

- validates every curve against `schema/frontier.schema.json`;
- rejects duplicate entry ids, missing sources, missing `as_of`, bad URLs,
  out-of-range `payoff`/`lockin`;
- recomputes the **non-dominated set** on (cost, payoff) and regenerates
  `frontier.md`.

If it exits non-zero, your PR will too.

## Row requirements

Each entry in a curve's `entries` array **must** have:

| Field | Rule |
|---|---|
| `id` | unique in the file, lowercase-kebab |
| `name` | the thing's real name |
| `kind` | one of `language`, `tool`, `model`, `service`, `platform`, `framework`, `method` |
| `homepage` | a real URL |
| `open_source` | boolean |
| `license` | SPDX id or a short description, or `"proprietary"` |
| `cost` | `{setup_hours, ai_setup_hours, monthly_usd, lockin}` — realistic; human hours AND agent-assisted hours (AI collapses learning, not ops or lock-in) |
| `payoff` | 0–10 integer or decimal — overall leverage, used as the canonical value axis |
| `aspects.quality`, `aspects.speed`, `aspects.maintenance` | 0–10, **higher is better**. These are the switchable axes. `speed` is *domain* speed (runtime / latency / throughput), not dev velocity. |
| `signals` | see below |
| `evidence` | ≥1 URL you actually read |
| `verdict` | one sentence: why it sits where it does |

`signals` must include `adoption`, `activity`, and `changelog`, plus optionally
`evals`. Each signal is `{"value": <number|string>, "source": <url>, "as_of": "YYYY-MM"}`.
Use `null` for `value` when you know the source but not the number, and say so in
`verdict` — an honest blank beats a guess.

## Axes

Each curve carries a `default_axes` object — `{"x": "cost", "y": "<metric>"}`, the
pair the viewer opens on. `x` is always `cost`; `y` is one of `quality`, `speed`,
`maintenance`, `blended`, `payoff`. It is chosen by **Jev** (TypeSafe System One)
via `scripts/choose_default_axes.py`, which records the model and confidence in the
file:

```bash
TYPESAFE_API_KEY=... python3 scripts/choose_default_axes.py   # needs credits,
# or OPENROUTER_API_KEY for the OpenRouter decisions route (works when TypeSafe
# org is spent). Re-run only when a curve's need changes.
```

Reviewers: the default is a judgment, not a law — the viewer lets anyone switch
axes, so a debatable default is fine; a *wrong* one (metric not in the enum) fails
the build.

## The verdict

Each curve carries a `recommendation` — `{"mode": "build"|"buy", "pick": "<entry id>", "why": "..."}`
— the build-vs-buy call shown in the viewer header. `pick` must be an entry id in
the same curve (the build fails otherwise). It answers "what should I use here,
and is that a build or a buy".

## Honesty rules

- **Do not fabricate numbers.** If you can't verify a download count, benchmark,
  or release date, write a qualitative `value` and cite the page.
- **Numbers are snapshots.** They have an `as_of`; the *ordering* is the claim,
  not the digits. Say so if you're estimating.
- **Cost is the reader's, instrumented, not the vendor's marketing.** A "5 minute
  setup" that eats a weekend is a 12-hour row.
- **One row per real option.** No near-duplicates to pad a frontier.

## The build log

Every change appends exactly one line to `builder-log.md` at the repo root:

```
- 2026-12-03 llm-models: added DeepSeek V3 as frontier — beats self-hosting on cost, source <url>
```

What you chose and what it beat. Append-only; never rewrite history.

## The changelog

Human-facing changes also go under `[Unreleased]` in `CHANGELOG.md` (Keep a
Changelog format). The builder log is *why* (per decision); the changelog is
*what changed* (per release). Update both when you add or move rows or curves.

## Review

PRs need one approval and a green **validate** check. Reviewers check the
*sources*, not the opinions: does the citation say what the row claims, and does
the `as_of` still hold?
