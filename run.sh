#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source config/env.sh
mkdir -p frames review scene render audio
case "${1:-build}" in
  voice) "$PY" src/voice.py;exit;;
  build) bash src/render.sh;;
  finish) ;;
  *) echo 'bash run.sh [build|voice|finish]';exit 2;;
esac
"$PY" src/finish.py
