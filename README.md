# Potato Pareto

An open-source cache of **Pareto frontiers** for the decisions builders and
agents make over and over:

> **when to build vs buy — and which option wins at a given cost.**

Agents need to know when to build versus buy, and there is no use re-deriving
it every session. This repo is the cache: one folder per **need**, each holding
the non-dominated set of options for that need, with the evidence that put them
there.

---

## 🤖 For agents: start with [`llms.txt`](llms.txt)

**If you are an agent with no prior context, read [`llms.txt`](llms.txt) before
this README.** One fetch and you can use this repo as a cache — it carries the
cache contract, the shared metric vocabulary and the frontier rule, and the
per-curve index with each curve's default axes.

```bash
# the agent quick-start (read this first)
curl -s https://raw.githubusercontent.com/1dolinski/potato-pareto/main/llms.txt

# any curve's data, the source of truth (substitute the curve name)
curl -s https://raw.githubusercontent.com/1dolinski/potato-pareto/main/llm-models/frontier.json

# the schema the data validates against
curl -s https://raw.githubusercontent.com/1dolinski/potato-pareto/main/schema/frontier.schema.json
```

Raw base: `https://raw.githubusercontent.com/1dolinski/potato-pareto/main/`.
(`llm.txt` also exists and points at `llms.txt`, for anyone who types it.)

**Two copy-paste prompts** live in [`llms.txt`](llms.txt) (and on the home page and
`/feedback`): a **general** one for any build-vs-buy call — software or not — and a
**coding** one scoped to the engineering curves.

Found a wrong row or a missing curve? **[`/feedback`](feedback/index.html)** has
the pull-request instructions and how to deploy on Vercel.

---

## Why this exists

The same questions get re-researched, badly and expensively, by every agent and
every team:

- *Should I rewrite this service in Rust for the performance win?*
- *Which model is best per dollar **today**?*
- *Is there an open-source tool that schedules and posts to social media?*
- *Do I build my own API aggregator, or buy one?*

Each of these is a frontier: a set of options scored on **cost** and **payoff**,
where most options are simply dominated by another and can be skipped. The
frontier is stable enough to cache. Re-deriving it from scratch every time is
wasted work and wasted tokens.

The rule this whole repo serves:

> **Know when to build vs buy. Don't look it up again.**

---

## The two axes

Every option in every curve is scored on the same two axes, so numbers are
comparable across folders.

- **x — cost to adopt** (left is cheap). Paid in *your* hours and money, not the
  vendor's, on a log scale so the fortieth hour is easier to find than the fourth:

  ```
  x = 2.0*ln(1 + setup_hours/8) + 1.5*ln(1 + monthly_usd/50) + 0.5*(lockin - 1)
  ```

  **Cost is adopter-relative — and AI moves it.** `setup_hours` is what a *human*
  pays to learn the thing. In an AI world that half collapses: an agent writes
  Rust about as readily as Python, so the borrow checker costs iterations, not
  careers. Every option also carries `ai_setup_hours`, and the viewer has a
  **"Who's adopting?"** toggle (`cost` vs `cost (AI-assisted)`) — same formula, so
  Rust stops costing ~30× Python and the "rewrite it in Rust" frontier flattens a
  lot. Ops, money and lock-in do *not* collapse: self-hosting GPUs is expensive
  whoever writes the code.

  where `setup_hours` is realistic time to productive use, `monthly_usd` is
  recurring cost, and `lockin` (1–5) is how hard it is to walk away
  (1 = swap in an afternoon, 5 = rewriting your data model).

- **y — payoff** (up is better), 0–10: leverage on the need. How much it moves
  the needle, not how much you like it.

The **frontier** is the non-dominated set: everything else is beaten by
something that is cheaper-or-equal *and* higher-payoff, with a strict win on at
least one axis. Every option that is **not** on the frontier names **what beats
it and by how much** — that sentence is the reason to read the curve.

### Signals — what "evidence" means here

An option earns its place on a curve through four kinds of evidence, all of
which must cite a source and an `as_of` date:

| Signal | Question it answers | Typical source |
|---|---|---|
| **Downloads / adoption** | is anyone actually using it? | package registries, GitHub stars, npm/PyPI/crates, vendor disclosed usage |
| **Updates** | is it alive, or abandoned? | release page, last-commit date, cadence |
| **Changelog** | is it improving in a direction I care about? | CHANGELOG, release notes |
| **Evals** | does it *win*, measurably? | independent benchmarks, head-to-head evals, leaderboards |

Cost and license are mandatory too: an option with great eval numbers and a
license you can't ship is not on your frontier.

### Live sources worth re-verifying against

Signals go stale. Each curve names its authoritative **refresh source**; when
in doubt, re-check there before trusting a row:

- Models at a price → <https://artificialanalysis.ai/>
- Browser/agent evals → <https://www.swebench.com/>, <https://lmarena.ai/>
- Web-data APIs → <https://firecrawl.dev/>, <https://exa.ai/>

---

## The curves

| Folder | Need | Build vs buy in one line |
|---|---|---|
| [`app-performance/`](app-performance/) | make a small service fast | don't rewrite in Rust until the profile says the language is the bottleneck |
| [`llm-models/`](llm-models/) | best model per dollar | route to a paid frontier model, don't self-host, until volume justifies it |
| [`social-publishing/`](social-publishing/) | post + schedule to social | self-host Postiz; don't build a scheduler and don't pay Buffer per seat |
| [`api-aggregation/`](api-aggregation/) | one API for many providers | buy the aggregator (OpenRouter, treg); building your own key-router is a tax |
| [`web-data/`](web-data/) | turn the web into clean data | buy the scraper (Firecrawl/Exa); self-built crawlers rot in months |
| [`media-generation/`](media-generation/) | produce images & video | buy the multi-model platform (Higgsfield/Replicate); don't run GPUs until volume says so |
| [`design-systems/`](design-systems/) | don't design from zero | adopt a reference style (Refero); stop reinventing tokens and components |
| [`memory-context/`](memory-context/) | give an agent durable memory | use a context box (ICM/gbrain); don't hand-roll a vector store |
| [`decision-models/`](decision-models/) | make a judgment call | use a typed decision model (Jev/Decider); don't LLM-judge with a raw prompt |

---

## Repository layout

```
potato-pareto/
├── README.md              ← you are here
├── index.html             ← browser: tab every curve, any two metrics on the axes
├── curves.json            ← machine-readable index of curves, newest first (added/updated)
├── og.png                 ← 1200×630 social card (og:image / twitter:image)
├── favicon.svg · favicon-32.png · apple-touch-icon.png · icon-192.png · icon-512.png
│                          ← tab + app icons (scripts/make_icons.sh)
├── site.webmanifest       ← PWA manifest (name, theme, icons)
├── feedback/index.html    ← /feedback: agent instructions (open a PR, deploy)
├── llms.txt               ← agent quick-start (contract, metrics, curve index)
├── CHANGELOG.md           ← what changed per release
├── CONTRIBUTING.md        ← the rules (read before any PR)
├── vercel.json            ← clean URLs + text/plain headers for llms.txt
├── schema/
│   └── frontier.schema.json   the shape every curve must validate against
├── scripts/
│   ├── build.py           validate + render every curve (stdlib only)
│   ├── site_template.html the page shell the visualizer is built from
│   ├── feedback_template.html the /feedback page shell
│   └── choose_default_axes.py  ask Jev for each curve's default value axis
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/validate.yml  CI: rebuild, fail if a curve is stale
└── <curve>/               one folder per pareto curve
    ├── README.md          what the need is, the axes, the live refresh source
    ├── frontier.json      THE DATA — source of truth, hand-edited
    └── frontier.md        GENERATED table — do not hand-edit
```

**`frontier.json` is the only thing you edit.** The table in `frontier.md` and
the "what beats it" list are **computed** from it by `scripts/build.py`, so the
data and the rendered curve can never disagree. CI runs the build and fails the
PR if anything is stale.

---

## Visualize it

Open [`index.html`](index.html) in a browser — no server, no build step. It tabs
through every curve and draws the frontier; click any point (or row) to see the
evidence behind it.

- **Put any two metrics on the axes.** Every option is scored on six — `cost to
  adopt`, `quality`, `speed` (domain speed: runtime / latency / throughput),
  `maintenance` (low ongoing upkeep), `blended` (a weighted mix), and `payoff`.
  Change the X/Y selects and the frontier is **recomputed for that pair** — a
  different pair is a different frontier (that's the point).
- **Filter without lying.** "Open source only" hides points but the frontier is
  still computed over *everything*, and the caption says so, so a hidden dominator
  still counts.
- **The default axis pair for each curve is chosen by [Jev](https://docs.typesafe.ai/)**
  — TypeSafe's decision model — one typed `choice` per curve:
  `scripts/choose_default_axes.py`. The chosen axis and its confidence show in the
  page header.
- **Header shows the verdict.** Each curve carries a `recommendation` (`build` or
  `buy` plus the pick) surfaced as a chip in the header — e.g. *Use **BUY**
  Firecrawl*. It's the "what should I use, build or buy" answer for the curve.
- **Categories are a carousel, most-recent first.** The curve pills scroll
  horizontally (so the list can grow without wrapping) and reorder by what you
  opened last (stored in `localStorage`); the active curve sits first.
- **Deep-link a view:** `index.html#llm-models?x=quality&y=maintenance`.
- **Live:** <https://potato-pareto.vercel.app> (deployed from this repo; `/feedback`
  and `/llms.txt` work there).
- Works straight from disk (data embedded, so `file://` needs no fetch);
  **← / →** switch curves. Styled with the [Slush](https://styles.refero.design/)
  sticker-book system (pastel paper, black outlines, pill shapes).

Like `frontier.md`, it is **generated** from the curves by `scripts/build.py` —
edit a `frontier.json`, run the build, and the page updates. CI fails if it's
stale. (Optionally serve it as-is on GitHub Pages.)

---

## Use it as a cache

Point an agent at a curve folder and it has the whole decision in ~1k tokens of
JSON instead of a fresh research session. The contract is deliberately small:

```
need → curve folder → frontier.json → non-dominated set → build vs buy verdict
```

**Agents: start at [`llms.txt`](llms.txt)** — one fetch gets the contract, the
metric vocabulary and frontier rule, and the per-curve index with each curve's
default axes.

If you change a frontier, append one line to `builder-log.md` saying what you
chose and what it beat, and note it under `[Unreleased]` in `CHANGELOG.md`. That
pair is the paper trail of the cache.

---

## Contributing

Strict by design — an unverifiable claim is worse than no row. Read
[`CONTRIBUTING.md`](CONTRIBUTING.md). In short: **cite sources, set `as_of`,
add or move rows only with evidence, and never hand-edit a generated file.**

## License

MIT — see [`LICENSE`](LICENSE).
