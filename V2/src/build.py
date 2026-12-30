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
room=group('01 • Home')
obj(room,'ffda91',(0,0,6.7),(18,18,.2))
def prop(*a):return obj(room,*a)
for i in range(25):prop(random.choice(['bb6840','ad5838','b96343']),(-.3,i*.52-5,-.07),(9,.52,.14),.012)
prop('ffb66a',(0,7.2,3),(11,.2,7))
for w,z,c in [(3.2,2.22,cream),(2.9,2.16,'6b3027'),(2.68,2.1,'95362d')]:prop(c,(0,6.95+w*.04,z),(w,.2,z*2))
for z in [1.1,3.15]:
 for x in [-.63,.63]:prop('ae4832',(x,6.85,z),(1.1,.11,1.77))
prop(gold,(1,6.7,2),(.24,.26,.24),-1)
for z,height in [(.46,.92),(5.65,2.5)]:prop('ffb672',(-4,1,z),(.2,15,height))
for y in [-4,5]:prop('e39156',(-4,y,2.65),(.2,5,3.5))
prop('193571',(-6,0,3),(.1,25,10))
for i in range(22):
 y=i*.5-5;z=random.uniform(1,2.8)
 prop('344d89',(-5.6,y,z/2),(.4,.49,z))
 for j in range(3):prop(gold,(-5.38,y,z-.25-.44*j),(.05,.14,.2))
for y in [-1.5,.5,2.5]:prop(cream,(-3.85,y,2.65),(.2,.11,3.6))
for z in [.9,2.8,4.4]:prop(cream,(-3.85,.5,z),(.3,4.2,.12))
for side in [-1,1]:
 for j in range(6):prop('223662' if j%2 else '354987',(-3.6,.5+side*(1.84+j*.18),2.45),(.36,.26,4.9),.1)
for i in range(19):
 y=-1.35+i*.2;z=4.24-.5*sin(i*pi/18)
 prop(gold if i%2 else cream,(-3.5,y,z),(.13,)*3,-1)
flakes=[]
for i in range(95):
 d=random.uniform(.025,.095)
 flakes.append(prop('e2f8ff',(random.uniform(-5.2,-4.2),random.uniform(-2,4),random.uniform(0,5)),(d,)*3,-1))
for j,c in enumerate(['7e2533',cream,'ca4141','eb7953']):
 prop(c,(0,-.4,.012+j*.009),(5-j*.35,5-j*.35,.03),-1)
for x in [-2.6,2.6]:
 prop('824235',(x,6,.56),(1.6,1.2,1.12))
 prop(gold,(x,6,1.5),(.1,.1,.8))
 prop(cream,(x,6,2),(.88,.88,.76),.13)
for y in [-3,3.9]:
 prop('cc542d',(-2.7,y,.48),(1.6,2,.9),.18)
 prop('ee7739',(-3.25,y,1.3),(.6,2,1.5),.22)
 prop(gold,(-2.7,y,1.13),(.74,1,.82),.18,.32)

import sys,json,wave,array
sys.path.insert(0,str(root/'src'))
import motion,rig,decor
story=json.loads((root/'story.json').read_text())
shots=story['shots']
decor.decorate(prop,obj,room,cream,gold,red)
with wave.open(str(root/'audio/1.wav')) as stream:
 rate=stream.getframerate()
 samples=array.array('h',stream.readframes(stream.getnframes()))
def speech(t):
 j=int((t-story['voices'][1]['start'])*rate)
 if j<0 or j>=len(samples):return 0
 return min(1,sum(map(abs,samples[j:j+1600]))/2800000)
def actor(m):
 p=group('03 • Mother' if m else '02 • An')
 shirt=red if m else pine
 hair='693028' if m else '492229'
 def piece(*a):return obj(p,*a)
 head=group('Head',p,(0,0,2.18))
 def face(*a):return obj(head,*a)
 piece(shirt,(0,0,1.22),(1,.63,.99),.08)
 piece(cream,(0,0,1.66),(1.04,.7,.18),.08)
 for side in [-1,1]:
  for j in range(5):piece(cream if j%2 else gold,(.186*(j-2),side*.317,1.21),(.134,.03,.134),.01,pi/4)
 face(skin,(0,0,0),(1.15,.98,1.03),.18)
 face(hair,(0,.28,.14),(1.27,.64,1.36 if m else .95),.19)
 face(hair,(0,0,.46),(1.28,1.1,.38),.17)
 if m:face(hair,(0,.39,.76),(.71,.66,.62),-1)
 for j in range(5):
  face(hair,((j-2)*.224,-.44,.42+(.052*j if not m else .045*min(j,4-j))),(.38,.3,.34 if m else .46),.12,.55 if j<3 else -.55)
 parts=[("Head",head,"Spine")];eyes=[];drops=[];brows=[];mouth=[]
 for i in [-1,1]:
  face(hair,(i*.564,0,.12),(.16,.88,.74 if m else .46),.075)
  face('f78871',(i*.347,-.491,-.147),(.19,.028,.084),-1)
  eye=group('Blink',head,(i*.225,-.493,-.02));eyes.append(eye)
  obj(eye,dark,(0,0,0),(.143,.058,.19),-1)
  obj(eye,'ffffff',(-.023,-.029,.036),(.044,.018,.049),-1)
  brows.append(face(dark,(i*.24,-.5,.136),(.171,.032,.041),.018,i*.32))
  if not m:drops.append(face('79deff',(i*.232,-.51,-.15),(.085,.06,.17),-1))
  arm=group('Shoulder',p,(i*.63,0,1.5));side='.L' if i>0 else '.R'
  parts.append(('Arm'+side,arm,'Spine'))
  fore=group('Elbow',arm,(0,0,-.48))
  parts.append(('Elbow'+side,fore,'Arm'+side))
  obj(arm,shirt,(0,0,-.212),(.36,.44,.61),.084)
  obj(fore,shirt,(0,0,-.128),(.364,.445,.39),.07)
  obj(fore,gold,(0,0,-.201),(.37,.45,.048),.014)
  obj(fore,cream,(0,0,-.307),(.38,.46,.14))
  obj(fore,skin,(0,0,-.498),(.35,.42,.33),.096)
  leg=group('Hip',p,(i*.246,0,.82));parts.append(('Leg'+side,leg,'Spine'))
  obj(leg,'253454',(0,0,-.34),(.465,.56,.77),.055)
  obj(leg,cream,(0,-.068,-.773),(.49,.75,.073),.024)
  obj(leg,dark,(0,-.065,-.68),(.48,.74,.24),.06)
 for i in range(9):
  x=(i-4)*.026
  mouth.append(face(dark,(x,-.494,-.247),(.042,.022,.033),-1))
 lip=face('681f2f',(0,-.499,-.249),(.193,.028,.147),-1)
 shadow=prop('993529',(0,0,.062),(1.61,.99,.012),-1)
 return p,rig.skeleton(p,parts),eyes,drops,brows,mouth,lip,shadow
boy,mom=actor(False),actor(True)
cam=b.data.cameras.new('Portrait');camera=b.data.objects.new('Camera',cam);s.collection.objects.link(camera);s.camera=camera
cam.lens=36
def key(o,*props):
 for prop in props:o.keyframe_insert(data_path=prop,frame=f)
def ease(t):
 u=min(1,max(0,t));return u*u*(3-2*u)
for j,shot in enumerate(shots):
 s.timeline_markers.new(shot['title'],frame=shot['frame'])
 shot['end']=shots[j+1]['frame'] if j+1<len(shots) else 451
for f in range(1,451):
 t=(f-1)/30
 shot=next(x for x in shots if x['frame']<=f<x['end'])
 u=(f-shot['frame'])/(shot['end']-shot['frame'])
 stride,y=motion.run(t)
 hug=motion.embrace(t);wavelet=motion.hold(t);smile=motion.relief(t)
 for m,(p,bones,eyes,drops,brows,mouth,lip,shadow) in enumerate([boy,mom]):
  if m:
   p.location=(-.44+wavelet,-1.19+.23*hug,.054);p.rotation_euler.z=pi
   p.scale=(1.13,)*3
  else:
   p.location=(.34*hug+wavelet,y,.01+.044*ease((2.1-y)*4)+.032*stride**2)
  shadow.location=(p.location.x,p.location.y,.056 if m else .006+.05*ease((2.1-y)*4))
  key(shadow,'location')
  head=bones['Head']
  head.rotation_euler=(.1+.07*hug if m else -.12+.17*hug+.03*sin(6*t),(.1 if m else -.12)*hug+wavelet,(.29 if m else .25)*hug)
  key(p,'location');key(head,'rotation_euler')
  for i,side in enumerate([-1,1]):
   suffix='.L' if i else '.R'
   arm,fore,leg=[bones[k+suffix] for k in ('Arm','Elbow','Leg')]
   reach=motion.welcome(t) if m else hug
   arm.rotation_euler=(-.22-1.04*reach if m else -1.36*hug+side*stride*.62,-side*(.1+.24*reach),side*(.44*reach-.42*hug))
   arm.location.x=(.04 if m and not i else 0)*hug
   fore.rotation_euler=(-.28-.16*reach-wavelet,side*.76*hug,0)
   leg.rotation_euler.x=0 if m else -side*stride*.69
   for joint in (arm,leg,fore):key(joint,'rotation_euler')
   key(arm,'location')
   shut=max(0,1-abs((t+.6*m)%3.25-1.6)*9)
   if m:shut=max(shut,ease((t-8.56)*3)*(1-ease((t-10)*3)))
   else:shut=max(shut,ease((t-6.77)*4)*(1-ease((t-7.77)*4)),ease((t-13.42)*3))
   eyes[i].scale.z=1-.93*shut
   brows[i].rotation_euler.y=side*(.24-.18*(smile if not m else hug)+.035*sin(3*t))
   key(brows[i],'rotation_euler');key(eyes[i],'scale')
  talk=0 if m else speech(t)
  lip.scale=(.01+.99*talk,1,.01+talk)
  key(lip,'scale')
  for k,d in enumerate(mouth):
   d.location.z=-.249+(.045 if m else -.039+.09*smile)*((k-4)/4)**2*(1-talk)
   key(d,'location')
  for j,d in enumerate(drops):
   v=(t*.73+j*.31)%1
   d.location.z=-.11-.32*v;d.scale=(ease((t-5.67)*2)*(1-smile)*sin(pi*v)**.5,)*3
   key(d,'location','scale')
 for i,o in enumerate(flakes):
  o.location.z=(i*3.812-t*(.44+i%5*.09))%5
  key(o,'location')
 pos,target=motion.camera(shot['camera'],u,y)
 camera.location=pos;camera.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 key(camera,'location','rotation_euler')
s.frame_set(1)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA'
  area.spaces.active.overlay.show_overlays=False
  area.spaces.active.shading.color_type='MATERIAL'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'scene/Home-V2.blend'))
