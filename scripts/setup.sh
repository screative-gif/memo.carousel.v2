#!/usr/bin/env bash
# Install script untuk Codex cloud environment (dan mesin lokal).
set -euo pipefail
python3 -m pip install -r requirements.txt
python3 -m playwright install --with-deps chromium || python3 -m playwright install chromium
python3 tools/render.py examples/doorway/slides.json
python3 tools/lint.py examples/doorway/slides.json
