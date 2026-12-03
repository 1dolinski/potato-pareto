# Build log

Append-only. One line per build decision: what was chosen and what it beat.
Do not edit or delete past lines.

- 2026-12-03 repo: data files are JSON (`frontier.json`), not YAML — stdlib-only
  validator and CI with no PyYAML dependency; beat YAML on portability.
- 2026-12-03 repo: `frontier.md` is generated from `frontier.json` by
  `scripts/build.py`; beat hand-maintained tables, which drift from the data.
- 2026-12-03 axes: single shared cost formula (log scale, reader's hours+dollars,
  lock-in term) across all curves; beat per-curve scales, which make two curves'
  numbers unreconcilable.
- 2026-12-03 domination: strict win required on at least one axis; exact ties are
  reported as ties, not dominated; beat naive `<=` which hides tied options.
- 2026-12-03 visualization: a single root `index.html` with the curve data
  embedded (generated from `frontier.json`, not fetched); beat a fetch-based
  page, which Chrome blocks over `file://`.
- 2026-12-03 axes: added `quality`/`speed`/`maintenance` scores (authored 0-10) so
  any two metrics can go on the axes, plus a computed `blended`; beat a single
  frozen cost-vs-payoff view.
- 2026-12-03 speed semantics: `speed` = DOMAIN speed (runtime/latency/throughput),
  not dev velocity; the velocity reading collapsed app-performance's frontier to
  one point, which is a broken axis, not a finding.
- 2026-12-03 default axes: picked per curve by Jev (TypeSafe System One) with one
  typed `choice` per curve via `scripts/choose_default_axes.py` (app-performance
  -> speed 0.77, llm-models -> quality 0.76, web-data -> maintenance 0.48, ...);
  beat a hand-picked default. Ran over OpenRouter's decisions route (TypeSafe org
  was out of credits), ~$0.00034 for all nine.
- 2026-12-03 axis orientation: the X axis is a natural number line (cheap left),
  never flipped by metric direction; direction affects only the frontier
  comparison. Caught by rendering cost-on-x and finding cheap on the right.
- 2026-12-03 agent onboarding: added `llms.txt` (contract + metric vocabulary +
  curve index in one fetch) and `CHANGELOG.md` (Keep a Changelog); beat pointing
  agents at the README, which is human-framed and long.
- 2026-12-03 adopter-relative cost: added `ai_setup_hours` + a `cost_ai` axis and a
  "Who's adopting?" toggle; in an AI world the learning half of adoption collapses
  (Rust 60h human -> 8h agent), so the model carries both indices rather than
  assuming a human learner. Ops/money/lock-in deliberately do not collapse.
- 2026-12-03 visual design: restyled the viewer with the Slush sticker-book system
  (pastel paper, black outlines, pill nav, huge display wordmark); dropped the
  dark toggle since the system is light-only. Beat the plain dashboard look, which
  read like a spreadsheet.
- 2026-12-03 chart labels: flip inside near the right/top edges and more plot
  padding, so no point label is clipped; caught by rendering app-performance and
  llm-models and seeing edge labels run under the card.
- 2026-12-03 responsive + /feedback: chart now sizes to its container (re-renders
  on resize, fewer ticks on phones) so it fits a laptop and a phone; added a
  /feedback page for agents (open a PR, deploy on Vercel), a vercel.json, and a
  big "connect your agent" call-out with a copy button.
- 2026-12-03 mobile overflow: grid children got min-width:0 (a table's
  min-width:440px was forcing the whole page wider than the viewport). Note:
  headless Chrome clamps its window to ~500px, so 390px screenshots were the page
  cropped, not real overflow — measured scrollWidth vs innerWidth instead.
- 2026-12-03 header verdict + carousel: added a curve-level `recommendation`
  (build|buy + pick) shown as a header chip, and turned the curve tabs into an
  MRU carousel (localStorage order, active first) so the list scales as curves are
  added. Beat a wrapping pill row, which gets tall and unordered.
- 2026-12-03 deploy: pushed to Vercel (project 413-potato-pareto, alias
  potato-pareto.vercel.app). Had to disable the team's Vercel Authentication
  (ssoProtection) — it defaults to "all_except_custom_domains", which SSO-gated
  the site with a 302 until turned off.
- 2026-12-03 social card: added og:image/twitter:image meta + a 1200x630 og.png
  rendered from scripts/og_template.html by scripts/make_og.sh (headless Chrome);
  kept as a committed asset since the build is stdlib-only and CI has no browser.
- 2026-12-03 header rework: the "Use BUILD Go" chip was cryptic (user feedback),
  so the header now has a "See all categories" button opening an overlay grid of
  every curve + its verdict, and the verdict moved into the curve head as a plain
  sentence ("Recommendation: build — build it yourself: Go ..."). #all deep-links
  the overlay.
- 2026-12-03 icons: the site had no favicon (live /favicon.ico 404'd), so added
  favicon.svg + PNG sizes + apple-touch-icon + site.webmanifest, rendered from
  scripts/icon_template.html by scripts/make_icons.sh (Chrome + sips resize).
- 2026-12-03 new curve home-building: seeded from Cover (@coverbuild). 7 options
  (Cover, Abodu, Boxabl, Plant Prefab, traditional architect+GC, owner-builder,
  build-your-own panel factory). Frontier on cost vs speed = {Abodu, Cover};
  verdict buy. Boxabl's kind had to be 'platform' — 'product' isn't in the enum.
- 2026-12-03 chart label collisions: long labels ran into each other and onto the
  axis ticks. Fixed by trying candidate label offsets (above/below/higher/…),
  keeping each label inside the plot and clear of already-placed ones.
- 2026-12-03 new curve health-screening: seeded from Prenuvo. 6 options (Prenuvo,
  Ezra/Function, SimonMed, Q Bio, guideline-screening, longevity membership).
  Frontier on cost vs quality = {Ezra, SimonMed, Prenuvo, Q Bio}. Deliberately
  records the ACR/RSNA position that WB-MRI screening in the asymptomatic is
  unproven, so the curve is not read as a recommendation to scan.
- 2026-12-03 two more curves: sha256-risk (6 layers; frontier {supply-chain,
  bitcoin-pow}; notes the honest point that SHA-256 is not quantum-broken and the
  real threat is Shor's on RSA/ECC) and elf-on-the-shelf (7 styles; frontier
  {opt-out, quick-props, funny-mischief, elaborate-scene}) — the second is a
  non-technical curve to show the schema generalises beyond software.
- 2026-12-03 connect prompts: the agent prompt was software-only, so split it into
  a General ("anything") variant and a Coding variant, shown as tabs in the
  home-page connect block and on /feedback (copy copies the active one), with both
  also in llms.txt. The general prompt explicitly says "any build-vs-buy call,
  not just software".
- 2026-12-03 freshness: added `added`/`updated` (ISO 8601, seeded from git commit
  times) to every curve; schema + build validate them; the viewer shows a 'new'
  badge on the three freshest curves, prints added/updated in the curve head and on
  overlay cards; build.py now emits curves.json (newest-first index) for agents.
  Chose UTC-offset ISO timestamps over date-only so same-day additions still order.
- 2026-12-03 new curve repo-visualization: 8 tools for seeing a repo's shape
  (history/structure/hotspots/state machines). Frontier on cost vs payoff =
  {github-insights, gource, codecharta, codescene}; verdict = run the free local
  tools (CodeCharta), pay for CodeScene only for org-level hotspots.
- 2026-12-03 repo-visualization expanded 8 → 11 options for 'mindmap?' and
  'by category and activity?': added git-truck (exact category×activity treemap —
  now the recommendation), markmap (the literal mindmap, but it maps an outline you
  feed it, not the code) and gitdiagram (zero-install AI architecture map). New
  frontier = {github-insights, git-truck, codecharta, codescene}; gource fell off
  (dominated by git-truck). Also widened the chart label-spacing test so
  near-adjacent labels separate vertically.
- 2026-12-03 repo-visualization 11 → 13: added deepwiki (hosted AI wiki +
  diagrams, free for public repos, plus a free no-auth MCP server) and
  deepwiki-open (MIT self-host, your keys, nothing leaves the machine) — the one
  build-vs-buy pair in the curve. Frontier unchanged.
- 2026-12-03 new curve business-logic ("what can this system do, not the code"):
  8 options in three families — AI-derived (swimm, orion-gordian, unvibecode,
  coding-agent-skill), docs-as-code authored (eventcatalog, context-mapper), and
  observed from behaviour (pm4py process mining). Frontier = {coding-agent-skill,
  pm4py, swimm-system-intelligence}. Kept as its own curve rather than folding into
  repo-visualization because the OUTPUT differs: business rules you hand to an
- 2026-12-03 repo-visualization 13 → 15: added codeflow (~5.6k stars, MIT — paste a
  URL for folder/layer/churn/blast modes plus a health grade) and githubocto's
  repo-visualizer (the original folder-tree SVG Action, now archived). Left
  GitHubTree (~200), VS Code Repo Stats (~5) and ProjectMind (~5, v0.12) as links
  under a new 'Not scored' heading rather than scoring projects too small to rank.
  Frontier unchanged (github-insights, git-truck, codecharta, codescene).
