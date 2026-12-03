# Repo visualization — seeing a GitHub repo's shape

The need this curve answers: **understand a repo's shape — its state machines, how it
changes over time, and where the features and bugs live — without reading every line.**

Four different pictures get called "visualize the repo", and no single tool does all four:

| Question | Tool |
|---|---|
| **How does it change over time?** | Gource (animated history), GitHub Insights |
| **How is it structured / how big and complex?** | CodeCharta, dependency-cruiser |
| **Where are the bugs, and who owns them?** | CodeScene (hotspots, change coupling, bus-factor) |
| **What are its state machines?** | XState / Stately — *only if the code models a statechart* |

## Axes

- **x = cost to adopt** — your setup hours plus money to first insight.
- **y = payoff** — how much of the picture you actually get.

Switch axes in the [viewer](../index.html#repo-visualization).

## Options

| Tool | Cost | Payoff |
|---|---|---|
| GitHub Insights (built-in) | ~0 | 5 |
| **Gource** | ~1 h | 6 |
| dependency-cruiser | ~1 h | 7.5 |
| **CodeCharta** | ~2 h (Node 22 + Java 22) | 8.5 |
| **CodeScene** | €18–27/author/mo | 9 |
| XState / Stately viz | ~0.5 h | 6 |
| Structurizr | ~3 h | 6.5 |
| Sourcegraph | $16k/yr floor | 8 |

Frontier = **{GitHub Insights, Gource, CodeCharta, CodeScene}**.

## Verdict

**Build** (run the free local tools). Start with **CodeCharta** — metrics + git history +
dependencies in one local run, nothing uploaded — and **Gource** for the history story.
Add **CodeScene** only when you need the org-level view (hotspots, change coupling,
bus-factor) and will pay per active author; it's free for open source.

Two honest caveats: **state machines** only appear if the code already models a
statechart (XState/Stately) — for most repos you want a call/flow graph instead, which is a
different tool. And **Structurizr/Sourcegraph are dominated here**: authored diagrams drift
from the code, and cross-repo search is overkill for one repo.

## Refresh

`frontier.json → refresh_sources`: gource, CodeCharta, CodeScene pricing, dependency-cruiser,
Stately, Sourcegraph.
