import bpy as b,random
from math import *
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
r=s.render
r.engine='BLENDER_WORKBENCH'
r.resolution_x,r.resolution_y,r.resolution_percentage=576,1024,100
r.fps=30
s.frame_end=450
s.display.render_aa='FXAA'
h=s.display.shading
h.light='STUDIO'
h.color_type='OBJECT'
h.show_cavity=True
h.cavity_type='WORLD'
h.cavity_ridge_factor=.35
h.cavity_valley_factor=1.1
s.display.matcap_ssao_distance=.28
s.view_settings.view_transform='Standard'
r.image_settings.compression=8
r.filepath='//../frames/'
r.image_settings.file_format='PNG'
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
 arms=[];legs=[];eyes=[];drops=[]
 for i in [-1,1]:
  face(hair,(i*.564,0,.12),(.16,.88,.74 if m else .46),.075)
  face('f78871',(i*.347,-.491,-.147),(.19,.028,.084),-1)
  eye=group('Blink',head,(i*.225,-.493,-.02));eyes.append(eye)
  obj(eye,dark,(0,0,0),(.119,.048,.169),-1)
  obj(eye,'ffffff',(-.019,-.025,.032),(.044,.018,.049),-1)
  face(dark,(i*.24,-.5,.121),(.184,.032,.045),.018,i*.32)
  if not m:drops.append(face('79deff',(i*.232,-.51,-.15),(.085,.06,.17),-1))
  arm=group('Shoulder',p,(i*.63,0,1.5));arms.append(arm)
  obj(arm,shirt,(0,0,-.26),(.36,.5,.82),.07)
  obj(arm,cream,(0,0,-.64),(.38,.51,.14))
  obj(arm,skin,(0,0,-.855),(.35,.44,.33),.07)
  leg=group('Hip',p,(i*.246,0,.82));legs.append(leg)
  obj(leg,'253454',(0,0,-.34),(.465,.56,.77),.055)
  obj(leg,dark,(0,-.065,-.68),(.48,.74,.24),.06)
 for i in range(7):
  x=(i-3)*.032
  face(dark,(x,-.495,-.254+(1 if m else -1)*4*x*x),(.046,.028,.035),-1)
 return p,head,arms,legs,eyes,drops
boy,mom=actor(False),actor(True)
cam=b.data.cameras.new('Portrait');camera=b.data.objects.new('Camera',cam);s.collection.objects.link(camera);s.camera=camera
cam.lens=36
def key(o,*props):
 for prop in props:o.keyframe_insert(data_path=prop,frame=f)
def ease(t):
 u=min(1,max(0,t));return u*u*(3-2*u)
for f in range(1,451):
 t=(f-1)/30
 hug=ease((t-4.2)/1.15);run=1-ease((t-3.8)/1.12);stride=sin(t*12.56)*run
 y=max(0,5.75-1.2*t)
 for m,(p,head,arms,legs,eyes,drops) in enumerate([boy,mom]):
  if m:
   p.location=(-.48,-1.14+.17*hug,.065);p.rotation_euler.z=pi
   p.scale=(1.13,)*3
  else:
   p.location=(.33*hug,y,.065+.103*stride**2)
  head.rotation_euler=(.16 if m else -.12+.18*hug+.04*sin(6*t),(.11+.035*sin(4*t) if m else -.15+.04*sin(4*t))*hug,.04*sin(t*2) if m else .18*hug)
  key(p,'location');key(head,'rotation_euler')
  for i in range(2):
   side=2*i-1
   arms[i].rotation_euler=(-1.34*(.24+.76*ease((t-3)/1.8)) if m else -1.42*hug+side*stride*.68,-side*(.12+.19*hug),side*.18*(1-hug))
   legs[i].rotation_euler.x=0 if m else -side*stride*.74
   eyes[i].scale.z=1-.95*max(0,1-abs((t+.6*m)%3.25-1.6)*9)-.0
   if m and 6<t<9:eyes[i].scale.z=.1
   if m:arms[i].location.x=side*.63+.42*hug*(1 if i==0 else 0)
   key(arms[i],'location')
   key(arms[i],'rotation_euler');key(legs[i],'rotation_euler');key(eyes[i],'scale')
  for j,d in enumerate(drops):
   u=(t*.85+j*.33)%1
   d.location.z=-.115-.30*u;d.scale=(ease((t-5.7)*2)*sin(pi*u)**.5,)*3
   key(d,'location','scale')
 for i,o in enumerate(flakes):
  o.location.z=(i*3.812-t*(.44+i%5*.09))%5
  key(o,'location')
 if t<4:
  pos=(.62+2.5*ease(t/4),y-4.45,1.7);target=(0,y,1.57)
 elif t<9.5:
  pos=(6.25-.25*(t-4),-.7,2.12);target=(0,-.44,1.67)
 else:
  u=ease((t-9.5)/5.5);pos=(3.54-u*1.15,-3.5+.79*u,2.85);target=(.28,-.48,2.21)
 camera.location=pos;camera.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 key(camera,'location','rotation_euler')
for frame,title in [(1,'Homecoming'),(121,'Embrace'),(286,'Tears')]:s.timeline_markers.new(title,frame=frame)
s.frame_set(1)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'scene/Home.blend'))
