#!/usr/bin/env python3
"""
Validate every Potato Pareto curve and (re)generate its frontier.md.

Stdlib only — no PyYAML, no jsonschema. Runs identically locally and in CI.

    python3 scripts/build.py            # validate + write frontier.md
    python3 scripts/build.py --check    # validate + fail if any .md is stale (CI)

Exit code 0 = ok, 1 = problem (bad data or a stale generated file).
"""
import json
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".github", "schema", "scripts", ".git", "node_modules"}

KINDS = {"language", "tool", "model", "service", "platform", "framework", "method"}
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
YM_RE = re.compile(r"^[0-9]{4}-[0-9]{2}$")
ISO_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}(:[0-9]{2})?(Z|[+-][0-9]{2}:[0-9]{2})?)?$")
URL_RE = re.compile(r"^https?://\S+$")

errors = []
warnings = []


def err(curve, msg):
    errors.append(f"[{curve}] {msg}")


def warn(curve, msg):
    warnings.append(f"[{curve}] {msg}")


# ------------------------------------------------------------------ metrics
# Every curve shares one metric vocabulary, so two curves' numbers mean the same
# thing. `cost` is the cost index (lower is better); the rest are 0-10, higher
# better. The viewer lets you put any two on the axes.
METRIC_META = {
    "cost":        {"label": "cost to adopt", "dir": -1, "hint": "cheaper is better — human adopter"},
    "cost_ai":     {"label": "cost (AI-assisted)", "dir": -1, "hint": "cheaper is better — an agent writes it"},
    "quality":     {"label": "quality",        "dir": 1,  "hint": "ceiling of the result"},
    "speed":       {"label": "speed",          "dir": 1,  "hint": "domain speed — runtime / latency / throughput"},
    "maintenance": {"label": "maintenance",    "dir": 1,  "hint": "low ongoing upkeep (10 = set and forget)"},
    "blended":     {"label": "blended",        "dir": 1,  "hint": "weighted mix of all dimensions"},
    "payoff":      {"label": "payoff",         "dir": 1,  "hint": "overall leverage on the need"},
}
METRICS = list(METRIC_META)

# blended = 0.4*quality + 0.2*speed + 0.2*maintenance + 0.2*cheapness(0-10),
# where cheapness is the cost index normalised within the curve (cheapest -> 10).
BLEND_WEIGHTS = {"quality": 0.4, "speed": 0.2, "maintenance": 0.2, "cheapness": 0.2}

ASPECTS = ("quality", "speed", "maintenance")


# ---------------------------------------------------------------- cost model
def cost_index(cost):
    """Shared axis: x = 2.0*ln(1+h/8) + 1.5*ln(1+usd/50) + 0.5*(lockin-1)."""
    h = float(cost["setup_hours"])
    usd = float(cost["monthly_usd"])
    lockin = int(cost["lockin"])
    return 2.0 * math.log(1 + h / 8.0) + 1.5 * math.log(1 + usd / 50.0) + 0.5 * (lockin - 1)


def cost_index_ai(cost):
    """Same formula on `ai_setup_hours`: cost to adopt when an agent writes it,
    which collapses the learning/typing half but not ops, money or lock-in."""
    h = float(cost["ai_setup_hours"])
    usd = float(cost["monthly_usd"])
    lockin = int(cost["lockin"])
    return 2.0 * math.log(1 + h / 8.0) + 1.5 * math.log(1 + usd / 50.0) + 0.5 * (lockin - 1)


# ---------------------------------------------------------------- validation
def validate_signal(curve, eid, key, sig):
    if not isinstance(sig, dict):
        err(curve, f"{eid}.signals.{key} is not an object")
        return
    for req in ("value", "source", "as_of"):
        if req not in sig:
            err(curve, f"{eid}.signals.{key} missing '{req}'")
    src = sig.get("source", "")
    if src and not URL_RE.match(str(src)):
        err(curve, f"{eid}.signals.{key}.source is not a URL: {src!r}")
    asof = sig.get("as_of", "")
    if asof and not YM_RE.match(str(asof)):
        err(curve, f"{eid}.signals.{key}.as_of must be YYYY-MM: {asof!r}")


def validate_entry(curve, e, seen_ids):
    eid = e.get("id", "<no-id>")
    for req in ("id", "name", "kind", "homepage", "open_source", "license",
                "cost", "payoff", "aspects", "signals", "evidence", "verdict"):
        if req not in e:
            err(curve, f"{eid}: missing required field '{req}'")
    if not ID_RE.match(str(eid)):
        err(curve, f"{eid!r}: id must be lowercase-kebab")
    if eid in seen_ids:
        err(curve, f"duplicate id '{eid}'")
    seen_ids.add(eid)
    if e.get("kind") not in KINDS:
        err(curve, f"{eid}: kind {e.get('kind')!r} not in {sorted(KINDS)}")
    if not URL_RE.match(str(e.get("homepage", ""))):
        err(curve, f"{eid}: homepage is not a URL")
    if not isinstance(e.get("open_source"), bool):
        err(curve, f"{eid}: open_source must be a boolean")
    cost = e.get("cost", {})
    if not isinstance(cost, dict) or not {"setup_hours", "ai_setup_hours", "monthly_usd", "lockin"} <= set(cost):
        err(curve, f"{eid}: cost must have setup_hours, ai_setup_hours, monthly_usd, lockin")
    else:
        if not (0 <= float(cost["setup_hours"])):
            err(curve, f"{eid}: setup_hours must be >= 0")
        if not (0 <= float(cost["ai_setup_hours"])):
            err(curve, f"{eid}: ai_setup_hours must be >= 0")
        if not (0 <= float(cost["monthly_usd"])):
            err(curve, f"{eid}: monthly_usd must be >= 0")
        if int(cost["lockin"]) not in (1, 2, 3, 4, 5):
            err(curve, f"{eid}: lockin must be 1..5")
    p = e.get("payoff")
    if not isinstance(p, (int, float)) or not (0 <= p <= 10):
        err(curve, f"{eid}: payoff must be a number 0..10")
    asp = e.get("aspects")
    if not isinstance(asp, dict) or not set(ASPECTS) <= set(asp):
        err(curve, f"{eid}: aspects must have {list(ASPECTS)}")
    else:
        for k in ASPECTS:
            v = asp[k]
            if not isinstance(v, (int, float)) or not (0 <= v <= 10):
                err(curve, f"{eid}.aspects.{k} must be a number 0..10")
    sigs = e.get("signals", {})
    for key in ("adoption", "activity", "changelog"):
        if key not in sigs:
            err(curve, f"{eid}.signals missing '{key}'")
        else:
            validate_signal(curve, eid, key, sigs[key])
    for i, sig in enumerate(sigs.get("evals", []) or []):
        validate_signal(curve, eid, f"evals[{i}]", sig)
    ev = e.get("evidence", [])
    if not isinstance(ev, list) or len(ev) < 1:
        err(curve, f"{eid}: needs at least one evidence URL")
    else:
        for u in ev:
            if not URL_RE.match(str(u)):
                err(curve, f"{eid}: evidence is not a URL: {u!r}")
    if len(str(e.get("verdict", ""))) < 10:
        err(curve, f"{eid}: verdict must be a real sentence")


def validate_curve(curve, data):
    for req in ("schema_version", "need", "refresh_sources", "last_verified", "entries"):
        if req not in data:
            err(curve, f"missing required top-level field '{req}'")
    if data.get("schema_version") != 1:
        err(curve, "schema_version must be 1")
    if not YM_RE.match(str(data.get("last_verified", ""))):
        err(curve, "last_verified must be YYYY-MM")
    for k in ("added", "updated"):
        v = data.get(k)
        if v is not None and not ISO_RE.match(str(v)):
            err(curve, f"{k} must be an ISO 8601 date or date-time")
    da = data.get("default_axes")
    if da is not None:
        if not isinstance(da, dict) or da.get("x") not in METRICS or da.get("y") not in METRICS:
            err(curve, f"default_axes must be {{x,y}} from {METRICS}")
    rs = data.get("refresh_sources", [])
    if not isinstance(rs, list) or not rs:
        err(curve, "refresh_sources must be a non-empty list")
    else:
        for u in rs:
            if not URL_RE.match(str(u)):
                err(curve, f"refresh source is not a URL: {u!r}")
    entries = data.get("entries", [])
    if not isinstance(entries, list) or len(entries) < 2:
        err(curve, "need at least 2 entries")
    seen = set()
    for e in entries:
        if isinstance(e, dict):
            validate_entry(curve, e, seen)
    ids = {e["id"] for e in entries if isinstance(e, dict)}
    rec = data.get("recommendation")
    if rec is not None:
        if not isinstance(rec, dict) or rec.get("mode") not in ("build", "buy"):
            err(curve, "recommendation.mode must be 'build' or 'buy'")
        elif rec.get("pick") not in ids:
            err(curve, f"recommendation.pick {rec.get('pick')!r} is not an entry id")


# ------------------------------------------------------------- the frontier
def analyse(entries):
    """Return (frontier_ids, ties, dominators) computed on (cost, payoff).

    A dominates B iff A is <= B on cost AND >= B on payoff AND strictly better
    on at least one axis. Exact ties (identical cost & payoff) are NOT domination.
    """
    pts = []
    for e in entries:
        pts.append((e["id"], cost_index(e["cost"]), float(e["payoff"])))

    frontier_ids = []
    dominators = {}
    for a in pts:
        doms = []
        for b in pts:
            if a[0] == b[0]:
                continue
            cheaper_or_eq = b[1] <= a[1]
            higher_or_eq = b[2] >= a[2]
            strict = (b[1] < a[1]) or (b[2] > a[2])
            if cheaper_or_eq and higher_or_eq and strict:
                doms.append(b)
        if not doms:
            frontier_ids.append(a[0])
        dominators[a[0]] = doms

    # exact ties: identical (cost, payoff) to another point
    ties = {}
    for a in pts:
        ts = [b[0] for b in pts if b[0] != a[0]
              and abs(b[1] - a[1]) < 1e-9 and abs(b[2] - a[2]) < 1e-9]
        if ts:
            ties[a[0]] = ts
    return pts, frontier_ids, dominators, ties


def fmt(x):
    return f"{x:.2f}"


def render(curve, data):
    entries = data["entries"]
    pts, frontier_ids, dominators, ties = analyse(entries)
    by_id = {e["id"]: e for e in entries}
    pos = {p[0]: (p[1], p[2]) for p in pts}

    # frontier sorted by cost (the staircase runs left→right)
    front = sorted(frontier_ids, key=lambda i: pos[i][0])

    L = []
    L.append(f"# Frontier — {data['need']}")
    L.append("")
    L.append("<!-- GENERATED by scripts/build.py — do not edit by hand. "
             "Edit frontier.json and run `python3 scripts/build.py`. -->")
    L.append("")
    L.append(f"_Last verified: {data['last_verified']} · "
             f"{len(entries)} options · {len(front)} on the frontier._")
    L.append("")
    da = data.get("default_axes") or {}
    if da:
        by = f" (chosen by Jev)" if da.get("chosen_by") else ""
        L.append(f"_Default view on the [site](../index.html): **cost vs "
                 f"{da.get('y', 'payoff')}**{by}. Axes are switchable there._")
        L.append("")
    rec = data.get("recommendation") or {}
    if rec:
        L.append(f"**Verdict: {rec.get('mode', '').upper()}** — use "
                 f"`{rec.get('pick', '')}`. {rec.get('why', '')}")
        L.append("")
    meta = []
    if data.get("added"):
        meta.append(f"added {str(data['added'])[:10]}")
    if data.get("updated"):
        meta.append(f"updated {str(data['updated'])[:10]}")
    if meta:
        L.append("_" + " · ".join(meta) + "_")
        L.append("")
    L.append("Axes: **x = cost to adopt** (lower is better, left of a row is cheaper), "
             "**y = payoff** (higher is better). The frontier is the non-dominated set.")
    L.append("")
    L.append("## On the frontier")
    L.append("")
    L.append("| # | Option | cost (x) | payoff (y) | kind | build vs buy |")
    L.append("|---|--------|---------:|-----------:|------|--------------|")
    for n, i in enumerate(front, 1):
        e = by_id[i]
        L.append(f"| {n} | [{e['name']}]({e['homepage']}) | {fmt(pos[i][0])} | "
                 f"{e['payoff']:g} | {e['kind']} | {e['verdict']} |")
    L.append("")
    L.append("## Dominated (skippable) — and what beats each one")
    L.append("")
    if all(not dominators[i] for i in by_id):
        L.append("_Nothing is dominated: every option earns its place._")
        L.append("")
    else:
        L.append("| Option | cost (x) | payoff (y) | beaten by | by how much |")
        L.append("|--------|---------:|-----------:|-----------|-------------|")
        for i in sorted(by_id, key=lambda k: pos[k][0]):
            if not dominators[i] or i in frontier_ids:
                continue
            b = min(dominators[i], key=lambda p: (p[1], -p[2]))
            dc = pos[i][0] - b[1]
            dy = b[2] - pos[i][1]
            if i in ties:
                L.append(f"| {by_id[i]['name']} | {fmt(pos[i][0])} | {by_id[i]['payoff']:g} | "
                         f"_ties with_ {', '.join(by_id[t]['name'] for t in ties[i])} | equal — either order works |")
            else:
                L.append(f"| {by_id[i]['name']} | {fmt(pos[i][0])} | {by_id[i]['payoff']:g} | "
                         f"{b[0]} | cheaper by {fmt(dc)}, worth {dy:g} more |")
        L.append("")
    L.append("## Evidence")
    L.append("")
    for i in sorted(by_id, key=lambda k: (-pos[k][1], pos[k][0])):
        e = by_id[i]
        badge = "**frontier**" if i in frontier_ids else "dominated"
        L.append(f"### {e['name']} — {badge}")
        L.append("")
        L.append(f"- kind: `{e['kind']}` · open source: `{str(e['open_source']).lower()}` · "
                 f"license: `{e['license']}`")
        c = e["cost"]
        L.append(f"- cost: {c['setup_hours']:g}h setup, ${c['monthly_usd']:g}/mo, "
                 f"lock-in {c['lockin']}/5 → x = {fmt(pos[i][0])}")
        L.append(f"- payoff: {e['payoff']:g}/10")
        s = e["signals"]
        L.append(f"- adoption: {s['adoption']['value']} "
                 f"([{s['adoption']['source']}]({s['adoption']['source']}), {s['adoption']['as_of']})")
        L.append(f"- updates: {s['activity']['value']} "
                 f"([source]({s['activity']['source']}), {s['activity']['as_of']})")
        L.append(f"- changelog: {s['changelog']['value']} "
                 f"([source]({s['changelog']['source']}), {s['changelog']['as_of']})")
        for ev in s.get("evals") or []:
            L.append(f"- eval: {ev['value']} ([source]({ev['source']}), {ev['as_of']})")
        L.append(f"- verdict: {e['verdict']}")
        L.append("- evidence: " + ", ".join(f"[{n+1}]({u})" for n, u in enumerate(e["evidence"])))
        L.append("")
    L.append("---")
    L.append("")
    L.append("Refresh sources: " + ", ".join(data["refresh_sources"]))
    L.append("")
    return "\n".join(L)


# ------------------------------------------------------------- static site
# One self-contained page (data embedded, so file:// works) that tabs through
# every curve and draws its frontier. Generated from the same frontier.json.
TEMPLATE_PATH = os.path.join(ROOT, "scripts", "site_template.html")
FEEDBACK_TEMPLATE_PATH = os.path.join(ROOT, "scripts", "feedback_template.html")

CURVE_TITLES = {
    "app-performance": "App performance",
    "llm-models": "LLM models",
    "social-publishing": "Social publishing",
    "api-aggregation": "API aggregation",
    "web-data": "Web data",
    "media-generation": "Media generation",
    "design-systems": "Design systems",
    "memory-context": "Memory & context",
    "decision-models": "Decision models",
    "home-building": "Home building",
    "health-screening": "Health screening",
    "sha256-risk": "SHA-256 risk",
    "elf-on-the-shelf": "Elf on the Shelf",
    "repo-visualization": "Repo visualization",
    "business-logic": "Business logic",
}


def site_payload(parsed):
    curves = []
    for curve in sorted(parsed):
        data = parsed[curve]
        entries = data["entries"]
        pts, frontier_ids, dominators, ties = analyse(entries)
        pos = {p[0]: (p[1], p[2]) for p in pts}
        xs = [pos[e["id"]][0] for e in entries]
        xmin, xmax = min(xs), max(xs)

        def cheapness(x):
            return 10.0 if xmax <= xmin else 10.0 * (1 - (x - xmin) / (xmax - xmin))

        def metrics_for(e):
            i = e["id"]
            a = e["aspects"]
            blended = (BLEND_WEIGHTS["quality"] * a["quality"]
                       + BLEND_WEIGHTS["speed"] * a["speed"]
                       + BLEND_WEIGHTS["maintenance"] * a["maintenance"]
                       + BLEND_WEIGHTS["cheapness"] * cheapness(pos[i][0]))
            return {"cost": round(pos[i][0], 3), "cost_ai": round(cost_index_ai(e["cost"]), 3),
                    "quality": a["quality"], "speed": a["speed"], "maintenance": a["maintenance"],
                    "payoff": e["payoff"], "blended": round(blended, 2)}

        items = []
        for e in entries:
            i = e["id"]
            doms = sorted(dominators.get(i, []), key=lambda p: (p[1], -p[2]))
            items.append({
                "id": i,
                "name": e["name"],
                "kind": e["kind"],
                "homepage": e["homepage"],
                "open_source": e["open_source"],
                "license": e["license"],
                "verdict": e["verdict"],
                "cost": e["cost"],
                "x": round(pos[i][0], 3),
                "payoff": e["payoff"],
                "metrics": metrics_for(e),
                "signals": e["signals"],
                "evidence": e["evidence"],
                "dominators": [{"id": b[0], "dc": round(pos[i][0] - b[1], 3),
                                "dy": round(b[2] - pos[i][1], 3)} for b in doms],
                "ties": ties.get(i, []),
            })
        curves.append({
            "id": curve,
            "title": CURVE_TITLES.get(curve, curve.replace("-", " ").title()),
            "need": data["need"],
            "notes": data.get("notes", ""),
            "refresh_sources": data["refresh_sources"],
            "last_verified": data["last_verified"],
            "added": data.get("added"),
            "updated": data.get("updated"),
            "default_axes": data.get("default_axes", {"x": "cost", "y": "payoff"}),
            "recommendation": data.get("recommendation"),
            "items": items,
        })
    return {"metrics": METRIC_META, "blend_weights": BLEND_WEIGHTS, "curves": curves}


def render_site(parsed):
    with open(TEMPLATE_PATH) as f:
        tpl = f.read()
    payload = json.dumps(site_payload(parsed), ensure_ascii=False)
    return tpl.replace("/*__DATA__*/null", payload)


# ---------------------------------------------------------------------- main
def main():
    check = "--check" in sys.argv[1:]
    curves = []
    for name in sorted(os.listdir(ROOT)):
        d = os.path.join(ROOT, name)
        if not os.path.isdir(d) or name in SKIP_DIRS or name.startswith("."):
            continue
        fj = os.path.join(d, "frontier.json")
        rm = os.path.join(d, "README.md")
        if os.path.exists(fj):
            curves.append(name)
            if not os.path.exists(rm):
                warn(name, "curve has no README.md")
    if not curves:
        print("no curves found")
        return 1

    stale = []
    parsed = {}
    for curve in curves:
        fj = os.path.join(ROOT, curve, "frontier.json")
        try:
            with open(fj) as f:
                data = json.load(f)
        except json.JSONDecodeError as ex:
            err(curve, f"frontier.json is not valid JSON: {ex}")
            continue
        validate_curve(curve, data)
        if errors:
            continue
        parsed[curve] = data
        out = render(curve, data)
        target = os.path.join(ROOT, curve, "frontier.md")
        old = None
        if os.path.exists(target):
            with open(target) as f:
                old = f.read()
        if check:
            if old != out:
                stale.append(curve)
        else:
            with open(target, "w") as f:
                f.write(out)
            pos, front, doms, ties = analyse(data["entries"])
            print(f"  {curve:20} {len(data['entries'])} options, "
                  f"{len(front)} on frontier, {len(doms) - len(front)} dominated, "
                  f"{len(ties)} tied")

    if not errors and parsed:
        site = render_site(parsed)
        target = os.path.join(ROOT, "index.html")
        old = None
        if os.path.exists(target):
            with open(target) as f:
                old = f.read()
        if check:
            if old != site:
                stale.append("index.html")
        else:
            with open(target, "w") as f:
                f.write(site)
            print(f"  {'index.html':20} {len(parsed)} curves, "
                  f"{sum(len(c['items']) for c in site_payload(parsed)['curves'])} options")

    # machine-readable index, newest first — so agents and the site can see what's new
    if not errors and parsed:
        idx = []
        for name, data in parsed.items():
            pos, front, doms, ties = analyse(data["entries"])
            idx.append({
                "id": name,
                "title": CURVE_TITLES.get(name, name.replace("-", " ").title()),
                "need": data["need"],
                "added": data.get("added"),
                "updated": data.get("updated"),
                "last_verified": data["last_verified"],
                "options": len(data["entries"]),
                "on_frontier": len(front),
            })
        idx.sort(key=lambda c: (c.get("added") or "", c["id"]), reverse=True)
        out = json.dumps({"count": len(idx), "curves": idx}, ensure_ascii=False, indent=2) + "\n"
        target = os.path.join(ROOT, "curves.json")
        old = None
        if os.path.exists(target):
            with open(target) as f:
                old = f.read()
        if check:
            if old != out:
                stale.append("curves.json")
        else:
            with open(target, "w") as f:
                f.write(out)
            print(f"  {'curves.json':20} {len(idx)} curves, newest first")

    # the static feedback page for agents (PR + deploy instructions)
    if not errors and os.path.exists(FEEDBACK_TEMPLATE_PATH):
        with open(FEEDBACK_TEMPLATE_PATH) as f:
            fb = f.read()
        fbt = os.path.join(ROOT, "feedback", "index.html")
        os.makedirs(os.path.dirname(fbt), exist_ok=True)
        old = None
        if os.path.exists(fbt):
            with open(fbt) as f:
                old = f.read()
        if check:
            if old != fb:
                stale.append("feedback/index.html")
        else:
            with open(fbt, "w") as f:
                f.write(fb)
            print(f"  {'feedback/index.html':20} agent feedback + deploy page")

    for w in warnings:
        print("WARN " + w)
    for e in errors:
        print("ERROR " + e)
    if stale:
        for c in stale:
            print(f"ERROR [{c}] generated file is stale — run: python3 scripts/build.py")
    if errors or stale:
        print(f"\nFAILED: {len(errors)} error(s), {len(stale)} stale file(s)")
        return 1
    print(f"\nOK: {len(curves)} curve(s) valid."
          + (" (check mode — all generated files current)" if check else " Generated frontier.md"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
