import bpy as b
import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine/blender'))
from library import append,animate,POSES,INDEX
b.ops.wm.read_factory_settings(use_empty=True)
for key,item in INDEX.items():
    obj=append(key)
    if item['category']=='characters':
        for i,name in enumerate(POSES):
            animate(obj,name,i+1,i*.14,(0,0,0),0)
        assert obj.animation_data.action is not None
assert all(not o.library and not (o.data and o.data.library) for o in b.context.scene.objects)
assert all(not c.library for c in b.data.collections)
assert all(not m.library for m in b.data.materials)
print('Checked',len(INDEX),'collections,',len(POSES),'motions on all rigs',flush=True)
os._exit(0)
