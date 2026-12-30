#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
source ../config/env.sh
mkdir -p audio review frames render scene
case "${1:-build}" in
 voice) "$PY" src/voice.py; exit;;
 build) bash src/produce.sh;;
 blend) bash src/render.sh;;
 finish) ;;
 *) echo 'Dùng bash run.sh [voice|build|blend|finish]'; exit 2;;
esac
"$PY" src/finish.py
if [ "${1:-build}" = build ]; then blender -b --factory-startup -noaudio scene/Home-V2.blend --python-exit-code 1 -P src/master.py; fi
"$PY" src/grid.py 'review/f*.jpg'
