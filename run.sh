#!/bin/bash
# run.sh - start the game on a Mac (or Linux).
# Usage, in Terminal inside this folder:
#   bash run.sh               -> runs starter.py
#   bash run.sh check_work.py -> runs another file
# First time: makes a .venv and installs pygame-ce (needs internet).
cd "$(dirname "$0")" || exit 1
VENV="$PWD/.venv"
PY="$VENV/bin/python"
SCRIPT="${1:-starter.py}"
export PYTHONIOENCODING=utf-8

if ! "$PY" -c "import pygame" >/dev/null 2>&1; then
    echo "[setup] Making .venv and installing pygame-ce (first time only)..."
    rm -rf "$VENV"
    if command -v python3.12 >/dev/null 2>&1; then BASE=python3.12
    elif command -v python3 >/dev/null 2>&1; then BASE=python3
    else echo "[error] Python not found. Install Python 3.12 from python.org"; exit 1; fi
    "$BASE" -m venv "$VENV" || { echo "[error] Could not make .venv"; exit 1; }
    "$PY" -m pip install --disable-pip-version-check -q -r requirements.txt || { echo "[error] pip install failed. Check the internet."; exit 1; }
    echo "[setup] Done."
fi

"$PY" "$SCRIPT"
