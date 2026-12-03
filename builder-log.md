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
