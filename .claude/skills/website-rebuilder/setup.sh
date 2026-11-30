#!/usr/bin/env bash
# Einmal je neuem Rechner / neuer Cloud-Sitzung: Python-Pakete und Chromium für website-rebuilder.
set -euo pipefail
PY=${PYTHON:-python3}
"$PY" --version
if [ -d /opt/pw-browsers ] && command -v node >/dev/null && node -e "require('playwright')" 2>/dev/null; then
  # Cloud-Umgebung: vorinstalliertes Chromium nutzen; Python-Playwright muss zur gleichen Version passen.
  V=$(node -e "console.log(require('playwright/package.json').version)")
  "$PY" -m pip install -q "playwright==$V" pillow
else
  "$PY" -m pip install -q playwright pillow
  "$PY" -m playwright install chromium
fi
"$PY" - <<'EOF'
from playwright.sync_api import sync_playwright
from PIL import Image  # noqa: F401  (prüft, dass Pillow lädt)
with sync_playwright() as p:
    b = p.chromium.launch(); print("OK: Chromium", b.version, "+ Pillow"); b.close()
EOF
