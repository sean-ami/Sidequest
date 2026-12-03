#!/usr/bin/env bash
# bash build.sh <project> probe   -> timing + contact sheet of stills (cheap; run after every scene edit)
# bash build.sh <project> final   -> 1080x1920 film with SFX, burned captions, SRT and a 720p phone copy
set -euo pipefail
HOME_DIR="${FACT_SHORT_HOME:-$HOME/.cache/fact-short}"
S="$HOME_DIR/engine/skills/cinematic-film/scripts"; PY="$HOME_DIR/venv/bin/python -I"
HERE="$(cd "$(dirname "$0")" && pwd)"
P="$(cd "$1" && pwd)"; MODE="${2:-probe}"
cd "$P"
[ -f audio/takes/T01_all.wav ] || { echo "missing audio/takes/T01_all.wav (convert the ElevenLabs mp3: ffmpeg -i vo.mp3 -ar 48000 -ac 1 audio/takes/T01_all.wav)"; exit 1; }
$PY "$S/get_fonts.py" --project "$P" >/dev/null
$PY "$S/prep_assets.py" --project "$P" >/dev/null
$PY "$S/split_takes.py" --project "$P" | tail -n 1
$PY "$S/build_narration.py" --project "$P" --lead 0.15 --tail 0.35 | tail -n 1
if [ "$MODE" = probe ]; then $PY "$HERE/contact.py" "$P"; exit 0; fi
$PY "$S/render.py" --project "$P" --cues >/dev/null
$PY "$S/build_sfx.py" --project "$P" >/dev/null
$PY "$S/mix_soundtrack.py" --project "$P" | tail -n 1
$PY "$S/render.py" --project "$P" --size 1080x1920 --out out/film.mp4 --audio audio/mix.m4a | tail -n 1
$PY "$S/burn_captions.py" --project "$P" --video out/film.mp4 --audio audio/mix.m4a --style highlighter --out out/final.mp4 | tail -n 1
$PY "$S/burn_captions.py" --project "$P" --srt-only --out out/captions.srt | tail -n 1
ffmpeg -v error -y -i out/final.mp4 -vf scale=720:-2 -c:v libx264 -crf 24 -preset fast -c:a aac -b:a 160k out/final_720.mp4
echo "done: $P/out/final.mp4 (upload this), out/final_720.mp4 (phone preview), out/captions.srt"
