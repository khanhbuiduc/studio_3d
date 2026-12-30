#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
source env.sh
mkdir -p render audio boards
if [ "${1:-review}" = voice ];then "$PY" src/read.py;fi
"$PY" src/prepare.py
"$FF" -v error -y -i render/Doc-thu-V4.wav -f mp4 -c:a aac -b:a 128k render/Doc-thu-V4.m4a
"$PY" src/review.py
if command -v node >/dev/null && node -e "process.exit(typeof [].findLastIndex==='function'?0:1)"; then node src/test-player.js; fi
PULSE_SERVER=unix:/nonexistent blender -b --factory-startup -noaudio --python-exit-code 1 -P src/timeline.py
"$PY" src/cards.py
