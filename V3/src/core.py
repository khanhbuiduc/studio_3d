import bpy as b,random
from math import *
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
r=s.render
r.engine='BLENDER_WORKBENCH'
r.resolution_x,r.resolution_y,r.resolution_percentage=1080,1920,100
r.fps=30
s.frame_end=450
s.display.render_aa='FXAA'
h=s.display.shading
h.light='STUDIO';h.studio_light='paint.sl';h.studiolight_rotate_z=.36
h.color_type='OBJECT'
h.show_cavity=True
h.cavity_type='WORLD'
h.cavity_ridge_factor=.35
h.cavity_valley_factor=1.1
s.display.matcap_ssao_distance=.28
s.view_settings.view_transform='Standard'
r.image_settings.compression=8
r.filepath='//../frames/'
r.image_settings.file_format='JPEG';r.image_settings.quality=98
random.seed(17)
def group(name,p=None,xyz=(0,0,0)):
 o=b.data.objects.new(name,None);s.collection.objects.link(o);o.parent=p;o.location=xyz;o.empty_display_size=.1
 return o
def obj(p,c,pos,d,q=.03,a=0,name='Detail'):
 if q<0:b.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10)
 else:b.ops.mesh.primitive_cube_add()
 o=b.context.object;o.name=name;o.parent=p;o.location=pos;o.rotation_euler.y=a
 for v in o.data.vertices:
  for j in range(3):v.co[j]*=d[j]/2
 if q>0:
  m=o.modifiers.new('Soft edges','BEVEL');m.width=q;m.segments=6;m.harden_normals=True
  for poly in o.data.polygons:poly.use_smooth=True
 else:
  for f in o.data.polygons:f.use_smooth=True
 o.color=[(int(c[j:j+2],16)/255)**2.2 for j in (0,2,4)]+[1]
 mat=b.data.materials.get(c) or b.data.materials.new(c)
 mat.diffuse_color=o.color;mat.roughness=.3 if c in ('79deff','331c28') else .68
 o.data.materials.append(mat)
 return o
cream='fff1ce';gold='ffb735';dark='331c28';red='cc2840';pine='05766e';skin='ffbe86'
