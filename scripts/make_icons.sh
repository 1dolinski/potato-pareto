#!/usr/bin/env bash
# Render the app-icon PNGs from scripts/icon_template.html (needs Chrome + sips on macOS).
#   bash scripts/make_icons.sh
# Produces: apple-touch-icon.png (180), icon-192.png, icon-512.png, favicon-32.png
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
TMP="$(mktemp -d)"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=512,512 --screenshot="$TMP/base.png" "file://$ROOT/scripts/icon_template.html"
sips -z 180 180 "$TMP/base.png" --out "$ROOT/apple-touch-icon.png" >/dev/null
sips -z 192 192 "$TMP/base.png" --out "$ROOT/icon-192.png"        >/dev/null
sips -z  32  32 "$TMP/base.png" --out "$ROOT/favicon-32.png"      >/dev/null
cp "$TMP/base.png" "$ROOT/icon-512.png"
rm -rf "$TMP"
echo "wrote apple-touch-icon.png, icon-192.png, icon-512.png, favicon-32.png"
