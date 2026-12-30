set -eu
mkdir -p clean
if [ ! -s scene/Clean.blend ]; then bash src/build.sh 7 clean; fi
a=1516
while [ -s "clean/$a.jpg" ] && [ "$a" -le 1650 ]; do a=$((a+1)); done
if [ "$a" -le 1650 ]; then
 PULSE_SERVER=unix:/nonexistent blender -b --factory-startup -noaudio scene/Clean.blend -o "$PWD/clean/" -F JPEG -s "$a" -e 1650 -a --python-expr 'import os;os._exit(0)' >review/clean.log 2>&1
fi
