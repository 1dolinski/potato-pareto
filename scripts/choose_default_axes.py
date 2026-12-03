#!/usr/bin/env python3
"""
Ask Jev (TypeSafe System One) which single dimension each curve should put on
its value axis by default, and write it into the curve as `default_axes`.

Cost is on the other axis always; Jev chooses the "good up" axis.
Tries TypeSafe direct (TYPESAFE_API_KEY) then OpenRouter's Decisions route
(OPENROUTER_API_KEY), so a spent TypeSafe org still works.

    python3 scripts/choose_default_axes.py            # live
    python3 scripts/choose_default_axes.py --dry-run  # print only

Stdlib only. One paid call per curve (a few hundred input tokens, ~$0.00002 each).
"""
import json
import os
import sys
import urllib.request
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRECT = "https://api.typesafe.ai/v1/systemone"
OPENROUTER = "https://openrouter.ai/api/alpha/decisions"
SKIP = {".github", "schema", "scripts", "node_modules", ".git"}

# The "good up" value-axis candidates. Cost is deliberately NOT here: it is
# always the x axis (left = cheap). Descriptions are neutral on purpose: naming
# one "the canonical axis" makes the model pick it regardless of the need.
OPTIONS = {
    "quality": "The ceiling of the result: how good the output is when the option works at all.",
    "speed": "Time to value: how fast you get results, covering both implementation velocity and runtime/latency.",
    "maintenance": "Low ongoing upkeep: how little effort keeps it working over months. High = set and forget.",
    "blended": "A single weighted mix of quality, speed, maintenance and cheapness into one overall score.",
    "none_of_these": "None of these dimensions captures the value a buyer should optimise for here.",
}

PROMPT = (
    "You are picking the value axis for a Pareto front about the NEED below. "
    "The other axis is always cost-to-adopt (left = cheaper). Choose the SINGLE "
    "dimension a buyer should optimise for, so the Pareto set answers 'what is "
    "worth adopting here'. Weigh the need and the options' real characteristics "
    "and pick the one that matters MOST when the cost axis is already accounted "
    "for. Use none_of_these only if the options share no meaningful dimension."
)


def _openrouter_key():
    k = os.environ.get("OPENROUTER_API_KEY")
    if k:
        return k
    env = os.path.expanduser("~/.hermes/.env")
    if os.path.exists(env):
        for line in open(env):
            if line.startswith("OPENROUTER_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def _post(url, key, body):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def call_jev(state):
    q = {"axis": {"type": "choice", "instructions": PROMPT, "criteria": OPTIONS}}
    errors = []
    tk = os.environ.get("TYPESAFE_API_KEY")
    if tk:
        try:
            return _post(DIRECT, tk, {"model": "jev-latest", "state": state, "questions": q})
        except urllib.error.HTTPError as ex:
            errors.append(f"typesafe {ex.code}: {ex.read().decode()[:120]}")
    ok = _openrouter_key()
    if ok:
        try:
            return _post(OPENROUTER, ok, {"model": "~typesafe/jev-latest", "state": state, "questions": q})
        except urllib.error.HTTPError as ex:
            errors.append(f"openrouter {ex.code}: {ex.read().decode()[:160]}")
    raise RuntimeError("all Jev transports failed -> " + "; ".join(errors))


def main():
    dry = "--dry-run" in sys.argv[1:]
    curves = sorted(d for d in os.listdir(ROOT)
                    if os.path.isdir(os.path.join(ROOT, d)) and d not in SKIP
                    and os.path.exists(os.path.join(ROOT, d, "frontier.json")))
    total_in = total_out = 0
    total_cost = 0.0
    model = "?"
    for curve in curves:
        path = os.path.join(ROOT, curve, "frontier.json")
        with open(path) as f:
            data = json.load(f)
        state = {
            "need": data["need"],
            "notes": data.get("notes", ""),
            "options": [
                {"name": e["name"], "kind": e["kind"], "payoff": e["payoff"],
                 "quality": e["aspects"]["quality"], "speed": e["aspects"]["speed"],
                 "maintenance": e["aspects"]["maintenance"],
                 "cost_index": round(e["cost"]["setup_hours"] / 8.0, 2)}
                for e in data["entries"]
            ],
        }
        if dry:
            print(f"[dry] {curve}: would ask Jev for the value axis")
            continue
        resp = call_jev(state)
        ans = resp["answers"]["axis"]
        choice = ans["choice"]
        y = "payoff" if choice == "none_of_these" else choice
        conf = ans.get("probabilities", {}).get(choice)
        data["default_axes"] = {
            "x": "cost", "y": y,
            "chosen_by": resp.get("model", "jev"),
            "confidence": round(conf, 3) if conf is not None else None,
            "note": ("Jev said none_of_these; fell back to the canonical payoff axis."
                     if choice == "none_of_these" else
                     "Chosen by Jev from a choice over the value-axis candidates."),
        }
        with open(path, "w") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        u = resp.get("usage", {})
        total_in += u.get("input_tokens", 0)
        total_out += u.get("output_tokens", 0)
        total_cost += float(u.get("cost", 0) or 0)
        model = resp.get("model", model)
        probs = {k: round(v, 2) for k, v in sorted(ans.get("probabilities", {}).items(), key=lambda kv: -kv[1])}
        print(f"  {curve:20} y={y:12} conf={conf}  {probs}")
    if not dry:
        print(f"\ntokens: {total_in} in / {total_out} out over {len(curves)} calls · "
              f"model {model} · total cost ${total_cost:.5f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
