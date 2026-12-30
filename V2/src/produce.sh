set -eu
blender -b --factory-startup -noaudio --python-exit-code 1 -P src/build.py -o "$PWD/frames/" -F JPEG -a >review/render.log 2>&1
