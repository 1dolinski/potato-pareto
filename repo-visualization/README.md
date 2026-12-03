# Repo visualization — seeing a GitHub repo's shape

The need this curve answers: **understand a repo's shape — its state machines, how it
changes over time, and where the features and bugs live — without reading every line.**

Five different pictures get called "visualize the repo", and no single tool does all five:

| Question | Tool |
|---|---|
| **How does it change over time?** | Gource (animated history), GitHub Insights |
| **What's here, by category and activity?** | **Git Truck** (treemap: colour = file type/author, size = commits), CodeCharta, VS Code Repo Stats |
| **How is it structured / how big and complex?** | CodeCharta, dependency-cruiser |
| **Where are the bugs, and who owns them?** | CodeScene (hotspots, change coupling, bus-factor) |
| **What are its state machines?** | XState / Stately — *only if the code models a statechart* |

**Mindmap:** no repo tool renders one natively — a mindmap is an outline, not a graph
derived from code. **markmap** is the tool that produces a real interactive mindmap
(Markdown → foldable branches); feed it a generated `tree` output or a docs TOC. For a
code-derived *map* instead, **GitDiagram** (AI architecture diagram, zero install) and
**ProjectMind** (16 diagram kinds incl. package tree, activity heatmap, timeline river) are
the closest. If you want a *written* artifact rather than a picture, **DeepWiki** generates a
wiki with architecture diagrams for any public repo (swap `github.com` → `deepwiki.com`);
**DeepWiki-Open** is the same thing self-hosted under MIT — the build-vs-buy pair.

## Axes

- **x = cost to adopt** — your setup hours plus money to first insight.
- **y = payoff** — how much of the picture you actually get.

Switch axes in the [viewer](../index.html#repo-visualization).

## Options

| Tool | Cost | Payoff |
|---|---|---|
| GitHub Insights (built-in) | ~0 | 5 |
| Repo Visualizer (GitHub Next) | ~0.25 h (Action, archived) | 5 |
| **Git Truck** | ~0.5 h (`npx -y git-truck`) | 8 |
| markmap | ~0.5 h | 5.5 |
| Gource | ~1 h | 6 |
| **CodeCharta** | ~2 h (Node 22 + Java 22) | 8.5 |
| **CodeScene** | €18–27/author/mo | 9 |
| GitDiagram | ~0 (URL swap) | 7.5 |
| DeepWiki | ~0 (URL swap) | 8 |
| DeepWiki-Open | ~2 h (self-host) | 8 |
| CodeFlow | ~0 (paste URL) | 7.5 |
| dependency-cruiser | ~1 h | 7.5 |
| XState / Stately viz | ~0.5 h | 6 |
| Structurizr | ~3 h | 6.5 |
| Sourcegraph | $16k/yr floor | 8 |

Frontier = **{GitHub Insights, Git Truck, CodeCharta, CodeScene}**.

## Verdict

**Build** (run the free local tools). Start with **Git Truck** — one `npx` command gives the
category × activity view (colour by file type or author, size by commits, over a time range).
**CodeCharta** goes deeper (metrics + dependencies + domain view) at the cost of Node 22 +
Java 22. Add **CodeScene** only for the org-level view (hotspots, change coupling,
bus-factor) and pay per active author; it's free for open source.

Honest caveats: **state machines** only appear if the code already models a statechart
(XState/Stately) — for most repos you want a call/flow graph instead. **Gource is dominated
here** by Git Truck: same job (history/activity), less insight and no time-range filter — it
still wins for a *story* you show someone. **Structurizr** (authored diagrams drift from the
code), **markmap** (renders your outline, not the code) and **Sourcegraph** (cross-repo
search is overkill for one repo) are dominated.

**DeepWiki** (hosted, free for public repos) and **DeepWiki-Open** (MIT, self-hosted) are the
one build-vs-buy pair here: identical output — an AI-written wiki with diagrams — differing
only in who runs it. Both are dominated on cost vs payoff by the local tools, but pick
DeepWiki-Open if the code must stay on your own machines.

## Not scored

Three more tools in this space are real but too small or frozen to rank: **GitHubTree**
(~200 stars, structure tree), **VS Code Repo Stats** (~5 stars, in-editor treemap + churn)
and **ProjectMind** (~5 stars, v0.12 — AI-guided tours and 16 diagram kinds including
activity heatmap and timeline river). Worth a look; not yet worth a verdict.

## Refresh

`frontier.json → refresh_sources`: gource, CodeCharta, CodeScene pricing, dependency-cruiser,
Stately, Sourcegraph.
