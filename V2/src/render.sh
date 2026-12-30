set -eu
blender -b --factory-startup -noaudio scene/Studio-V2.blend -o "$PWD/frames/" -F JPEG -a >review/render.log 2>&1
