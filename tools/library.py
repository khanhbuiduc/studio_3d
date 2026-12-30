"""Extract standalone, editable Blender collections without linking to V3."""
from pathlib import Path
import bpy as b,json,sys,os
from mathutils import Matrix

root=Path(__file__).resolve().parents[1]
library=root/'assets'
cast={'an':(3,'An',30),'mother':(3,'Mẹ',33),'nam':(2,'Nam',16),'courier':(2,'Pizza',16),'doctor':(5,'Bác sĩ',70),'memory':(7,'Mẹ • ký ức',103)}
stages={'city':(1,1),'beach':(1,12),'door':(2,17),'class':(2,22),'bath':(2,25),'home':(7,99),'shop':(3,33),'calendar':(3,41),'kitchen':(4,52),'park':(4,55),'rain':(4,58),'bedroom':(4,61),'ward':(5,67),'corridor':(5,70)}
index={}
def extract(key,n,name,sec,category):
    source=root/f'V3/scene/Part-{n:02d}.blend'
    b.ops.wm.open_mainfile(filepath=str(source),load_ui=False,use_scripts=False)
    scene=b.context.scene
    scene.frame_set(sec*15+1)
    top=scene.objects[name]
    objects=[top,*top.children_recursive]
    collection=b.data.collections.new('Studio · '+key)
    for o in objects:
        o.animation_data_clear()
        collection.objects.link(o)
        if o.type=='ARMATURE':
            for bone in o.pose.bones:bone.matrix_basis=Matrix.Identity(4)
        if o.parent and o.parent.name.startswith('Head') and o.type=='MESH':
            x,y,z=o.location
            if abs(z+.249)<.06 and abs(x)<.12 and abs(y+.494)<.0001:
                o['face_part']='mouth'
            if abs(z-.136)<.001 and abs(y+.5)<.001:
                o['face_part']='brow'
        if o.name.startswith('Blink'):o.scale.z=1
        if o.type=='MESH' and o.data.materials and o.data.materials[0].name=='79deff':o.scale=(0,)*3
    top.location=(0,0,.01 if category=='characters' else 0)
    top.rotation_euler=(0,0,0)
    top['studio_id']=key
    collection.asset_mark()
    collection.asset_data.description=f'Studio 3D • {name}'
    path=library/category/(key+'.blend')
    b.data.libraries.write(str(path),{collection},fake_user=True,compress=True)
    index[key]=dict(path=str(path.relative_to(library)),title=name,collection=collection.name,objects=len(objects),category=category)
for key,args in cast.items():extract(key,*args,'characters')
for key,(n,sec) in stages.items():extract(key,n,key,sec,'environments')
(library/'library.json').write_text(json.dumps(index,indent=2,ensure_ascii=False)+'\n')
print('Collections:',len(index),flush=True)
os._exit(0)
