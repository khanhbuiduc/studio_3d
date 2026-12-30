set -eu
for n in "$@"; do
 bash src/build.sh "$n"
 PULSE_SERVER=unix:/nonexistent blender -b --factory-startup -noaudio "scene/Part-0$n.blend" -o "$PWD/frames/" -F JPEG -a --python-expr 'import os;os._exit(0)' >review/render$n.log 2>&1
done
