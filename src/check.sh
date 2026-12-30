blender -b --factory-startup --python-exit-code 1 -P src/build.py -o "$PWD/review/p" -F PNG -f 12,117,135,202,315,447 >review/build.log 2>&1
tail review/build.log
