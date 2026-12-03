# app-performance

**Need:** make a small service or CLI fast enough that raw speed stops being the
bottleneck.

This is the **"should I rewrite it in Rust?"** curve. Almost everyone is
rewriting hot paths in Rust right now for a real, large performance win — the
question this curve answers is *whether that is the right move for you*, and
*what to do instead if it isn't*.

## What the axes mean here

- **x — cost to adopt:** hours to productive use in the language, plus lock-in
  (rewriting a data model, losing a library ecosystem).
- **y — payoff:** throughput, latency and memory headroom for the workload.

## How to read it

See the computed table in [`frontier.md`](frontier.md). The staircase runs
Python → Node → Go → Rust: each step right costs more and pays more. C++ and Zig
are dominated by Rust (same speed class, higher real cost). The rule the data
encodes: **the language is rarely the bottleneck; keep the cheap option until a
profiler proves otherwise.**

## Live refresh sources

- Language benchmark game — <https://benchmarksgame-team.pages.debian.net/benchmarksgame/>
- TechEmpower web framework benchmarks — <https://www.techempower.com/benchmarks/>

## Notes

- Payoff is about the *workload*, not the language's reputation. A Rust rewrite
  of an I/O-bound service buys nothing.
- "Cost" includes the ecosystem you give up. Moving to Zig may be cheap in hours
  and expensive in available libraries.

Data: [`frontier.json`](frontier.json). Table: [`frontier.md`](frontier.md).
