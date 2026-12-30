set -eu
PULSE_SERVER=unix:/nonexistent blender -b --factory-startup -noaudio --python-exit-code 1 -P src/build.py -o "$PWD/frames/" -F PNG -a --python-expr 'import os;os._exit(0)' >review/render.log 2>&1
