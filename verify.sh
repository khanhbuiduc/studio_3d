#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source config/env.sh
./studio doctor "$@"
"$PY" -m unittest discover -s tests
./studio validate welcome
export PULSE_SERVER=unix:/nonexistent
blender -b --factory-startup -noaudio --disable-autoexec --python-exit-code 1 -P tests/library_blender.py
blender -b --factory-startup -noaudio --disable-autoexec V3/scene/Part-04.blend --python-exit-code 1 --python-expr 'import bpy;bpy.context.scene.render.resolution_percentage=25' -o "$PWD/.work/verify-" -F JPEG -f 752 --python-expr 'import os;os._exit(0)'
"$PY" -c "from PIL import Image; im=Image.open('.work/verify-0752.jpg'); im.load(); assert im.size==(270,480) and any(a!=b for a,b in im.getextrema())"
echo "Studio 3D OK"
