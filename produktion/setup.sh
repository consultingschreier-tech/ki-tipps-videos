#!/bin/bash
# Einmal pro Sitzung ausfuehren
set -e; cd "$(dirname "$0")"
npm i --silent --no-fund --no-audit @fontsource/instrument-serif@6
python3 -c "import faster_whisper" 2>/dev/null || pip install -q --break-system-packages faster-whisper
python3 -c "import playwright,numpy" 2>/dev/null || pip install -q --break-system-packages playwright numpy
python3 - <<'P' || playwright install chromium
from playwright.sync_api import sync_playwright
with sync_playwright() as p:p.chromium.launch().close()
P
fc-list | grep -qi "Inter Display" || (apt-get update -qq && apt-get install -y -qq fonts-inter) || echo "WARNUNG: Schrift Inter Display fehlt"
command -v montage >/dev/null || echo "WARNUNG: ImageMagick fehlt"; echo "Setup ok"
