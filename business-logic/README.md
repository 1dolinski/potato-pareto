# Business logic — what a system *does*, not how it's coded

The need this curve answers: **see a system's business rules, workflows and capabilities in
plain language**, rather than its files, imports and classes.

This is a different output from [repo-visualization](../repo-visualization/frontier.json).
That curve draws a picture of the code; this one produces **business rules you can hand to an
analyst**. The three families differ in where the truth comes from:

| Family | How you get the rules | Who |
|---|---|---|
| **Derived** (AI reads the code) | strong draft, verify it | Swimm, Orion Gordian, UnvibeCode, your own agent |
| **Authored** (docs-as-code) | you model the domain and keep it true | EventCatalog, ContextMapper |
| **Observed** (behaviour) | the process the system *actually* ran | PM4Py (process mining) |

Only **observed** is ground truth. **Derived** is a fast draft. **Authored** is a commitment.

## Axes

- **x = cost to first usable rules** — setup hours plus money.
- **y = payoff** — how much *trustworthy* business logic you end up with.

Switch axes in the [viewer](../index.html#business-logic).

## Options

| Tool | Cost | Payoff |
|---|---|---|
| **Coding agent + reverse-engineering skill** | ~0.5 h + model tokens | 7.5 |
| UnvibeCode | ~1 h | 7.5 |
| **PM4Py** (needs event logs) | ~4 h | 8 |
| Context Mapper | ~3 h | 6 |
| EventCatalog | ~4 h | 7 |
| jQAssistant | ~6 h (Java + Cypher) | 7.5 |
| **Swimm System Intelligence** | enterprise, price on request | 9 |
| Orion OI Gordian | enterprise engagement | 9 |

Frontier = **{coding-agent-skill, PM4Py, Swimm System Intelligence}**.

## Verdict

**Build.** Start with the coding agent you already have: "extract the business logic from
<feature>" returns a structured doc with a `file:line` reference for every rule — cheapest,
fastest, on the frontier. Treat it as a **strong first draft**, then ground it: **PM4Py**
reads your event logs and reports the process the system *actually* ran, including the paths
nobody documented.

Buy **Swimm** (plain-English rules catalogue, expert-verified, each rule traced to file and
lines) when the rules must be audit-grade — that is the one thing you cannot self-host. **Orion
Gordian** is for full legacy-modernisation packages (requirements + API specs + test plans) at
millions-of-lines scale; dominated by Swimm on setup cost.

**EventCatalog** and **Context Mapper** are the docs-as-code options: you model domains,
systems and flows yourself and the model becomes the value. Dominated here because they are
authored, not derived — they are how you *record* business logic, not how you *recover* it.

## Refresh

`frontier.json → refresh_sources`: Swimm, UnvibeCode, PM4Py, EventCatalog, ContextMapper,
jQAssistant.
