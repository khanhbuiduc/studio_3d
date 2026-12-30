blender -b --factory-startup -noaudio --python-exit-code 1 -P src/build.py --python-expr 'import bpy;bpy.context.scene.render.resolution_percentage=25' -o "$PWD/review/p" -F JPEG -f 21,93,109,130,154,207,252,288,341,428 >review/test.log 2>&1
tail review/test.log
