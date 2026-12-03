#!/usr/bin/env bash
# One-time setup: pinned cinematic-skill engine + this skill's vertical/caption patch + Python venv.
# Usage: bash setup.sh            (installs into $FACT_SHORT_HOME, default ~/.cache/fact-short)
set -euo pipefail
HOME_DIR="${FACT_SHORT_HOME:-$HOME/.cache/fact-short}"
PIN=bf435561c6203f90f971300efe952b68b5ec3417
HERE="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$HOME_DIR"
if [ ! -d "$HOME_DIR/engine/.git" ]; then
  git clone https://github.com/Moh4696/cinematic-skill.git "$HOME_DIR/engine"
fi
cd "$HOME_DIR/engine"
git fetch -q origin "$PIN" 2>/dev/null || true
git checkout -q "$PIN"
git checkout -q -- .                       # drop any earlier patch, then re-apply
git apply "$HERE/patches/cinematic-skill-vertical.patch"
python3 -m venv "$HOME_DIR/venv"
"$HOME_DIR/venv/bin/pip" install -q skia-python numpy pillow scipy
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing: install it (apt install ffmpeg / brew install ffmpeg / winget install ffmpeg)"; exit 1; }
"$HOME_DIR/venv/bin/python" -I "$HOME_DIR/engine/skills/cinematic-film/scripts/check_setup.py" || {
  echo "If skia-python fails with libEGL/libGL on Linux: apt-get install -y libegl1 libgl1"; exit 1; }
echo "ready: $HOME_DIR"
