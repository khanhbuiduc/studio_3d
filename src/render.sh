set -eu
blender -b --factory-startup --python-exit-code 1 -P src/build.py -o "$PWD/frames/" -F PNG -a >review/render.log 2>&1
