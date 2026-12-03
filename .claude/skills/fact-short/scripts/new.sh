#!/usr/bin/env bash
# Start a Short from a template: bash new.sh <name> [timeline|wombat|cleopatra|sharks|mammoth]
set -euo pipefail
HOME_DIR="${FACT_SHORT_HOME:-$HOME/.cache/fact-short}"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
NAME="$1"; TPL="${2:-timeline}"; [ "$TPL" = timeline ] && TPL=sharks
P="$HOME_DIR/projects/$NAME"
[ -e "$P" ] && { echo "exists: $P"; exit 1; }
cd "$HOME_DIR/projects" 2>/dev/null || { mkdir -p "$HOME_DIR/projects"; cd "$HOME_DIR/projects"; }
"$HOME_DIR/venv/bin/python" -I "$HOME_DIR/engine/skills/cinematic-film/scripts/new_project.py" "$NAME" >/dev/null
cp "$HERE/templates/$TPL/scene.py" "$HERE/templates/$TPL/script.json" "$P/"
mkdir -p "$P/audio/takes"
echo "$P"
