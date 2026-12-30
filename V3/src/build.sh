set -eu
cat src/{core,setup,body,access,common,runanim,save}.py >src/movie.py
PULSE_SERVER=unix:/nonexistent blender -b --factory-startup -noaudio --python-exit-code 1 -P src/movie.py -- "$@" >review/build$1.log 2>&1
