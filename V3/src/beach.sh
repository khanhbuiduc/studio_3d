set -eu
bash src/build.sh 1
PULSE_SERVER=unix:/nonexistent blender -b --factory-startup -noaudio scene/Part-01.blend -o "$PWD/frames/" -F JPEG -s 166 -e 225 -a --python-expr 'import os;os._exit(0)' >review/beach.log 2>&1
