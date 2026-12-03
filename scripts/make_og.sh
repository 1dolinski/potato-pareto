#!/usr/bin/env bash
# Render the 1200x630 social card (og.png) from scripts/og_template.html.
# Needs Google Chrome locally; run from the repo root:
#   bash scripts/make_og.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=1200,630 --screenshot="$ROOT/og.png" "file://$ROOT/scripts/og_template.html"
echo "wrote $ROOT/og.png"
