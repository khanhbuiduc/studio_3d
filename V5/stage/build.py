import bpy, random, math, os
from mathutils import Vector
from math import sin, cos, pi
b=bpy; b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene; rng=random.Random(52)
def material(name,rgb,metal=0,glow=0):
 m=b.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.34;p.inputs['Emission Color'].default_value=(*rgb,1);p.inputs['Emission Strength'].default_value=glow
 return m
stone=material('Midnight slate',(.044,.05,.11),.32);gold=material('Brushed bronze',(.72,.34,.09),.75);light=material('Amber inlay',(1,.52,.13),.4,2); pearl=material('Starlight',(.85,.86,1),0,3)
def finish(name,mat):
 o=b.context.object;o.name=name;o.data.materials.append(mat);return o
def disc(name,x,y,z,r,h,m):
 b.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=h,location=(x,y,z));o=finish(name,m);mod=o.modifiers.new('Soft rim','BEVEL');mod.width=min(.06,h/5);mod.segments=3;o.modifiers.new('Normals','WEIGHTED_NORMAL')
def line(name,pts,r,m):
 c=b.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;p=c.splines.new('POLY');p.points.add(len(pts)-1)
 for v,pt in zip(p.points,pts):v.co=(*pt,1)
 o=b.data.objects.new(name,c);s.collection.objects.link(o);c.materials.append(m)
def path(name,fn,r,m,start=0,end=2*pi):
 line(name,[fn(start+(end-start)*i/128) for i in range(129)],r,m)
def gem(name,pt,r,m):
 b.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=pt);finish(name,m)
for i,r in enumerate([10,9.45,8.9]):
 disc('Processional step',0,0,.22*i,r,.24,stone);disc('Gilded nosing',0,0,.22*i+.085,r+.012,.045,gold)
for r in [2.3,5.9,7.4,8.5,8.6]:
 path('Engraved orbit',lambda t:(r*cos(t),r*sin(t),.566),.018,gold)
for j in range(64):
 a=j*pi/32;r=8.05 if j%4==0 else 8.34
 line('Azimuth mark',[(r*cos(a),r*sin(a),.566),(8.52*cos(a),8.52*sin(a),.566)],.019,gold)
for r in [8,8.27]:
 path('Meridian arch',lambda t:(r*cos(t),4.6,.65+1.09*r*sin(t)),.11,gold,0,pi)
for j in range(17):
 a=pi*j/16
 line('Arch joint',[(r*cos(a),4.6,.65+1.09*r*sin(a)) for r in [8,8.27]],.06,light)
for side in [-1,1]:
 for x,y,h in [(8,4.6,1.5),(10.7,2.5,9.6),(11.7,7,9.6),(8.9,-3.8,1.65)]:
  x*=side
  for z,r,d,m in [(.18,.75,.36,stone),(.45,.65,.18,gold),(h/2+.4,.46,h,stone),(h+.34,.62,.19,gold)]:
   disc('Observatory pier',x,y,z,r,d,m)
  gem('Beacon',(x,y,h+.75),.29,light)
  for k in range(8):
   a=k*pi/4;line('Pier flute',[(x+.462*cos(a),y+.462*sin(a),z) for z in [.56,h+.2]],.02,gold)
for tilt,r in [(0,1.62),(.92,1.54),(-.83,1.45)]:
 path('Armillary sphere',lambda t:(r*cos(t),4.5+r*sin(t)*sin(tilt),8.1+r*sin(t)*cos(tilt)),.052,gold)
gem('Solar heart',(0,4.5,8.1),.48,light)
path('Ecliptic',lambda t:(6*cos(t),4.4+1.7*sin(t),6.65+1.1*cos(t)+.48*sin(t)),.027,light)
for j in range(4):
 a=j*pi/2+.38;gem('Planet',(6*cos(a),4.4+1.7*sin(a),6.65+1.1*cos(a)+.48*sin(a)),.14,light)
for j in range(3):
 y=18+9*j;m=material('Distant ridge '+str(j),(.09+.045*j,.064+.025*j,.17+.045*j),0,.55)
 vs=[];fs=[]
 for i in range(121):
  x=i-60;z=1+j*.7+1.25*sin(x*.19+j)+.7*sin(x*.46+j)+rng.uniform(-.28,.28)
  vs.extend([(x,y,-8),(x,y,z)])
  if i:fs.append((2*i-2,2*i,2*i+1,2*i-1))
 mesh=b.data.meshes.new('Ridge');mesh.from_pydata(vs,[],fs);o=b.data.objects.new('Mountain skyline',mesh);s.collection.objects.link(o);mesh.materials.append(m)
# Continuous twilight gradient on the cyclorama
for j in range(180):
 t=j/179;fade=math.exp(-max(0,j-12)/19)
 m=material('Sky band',(.014+.96*fade,.015+.31*fade,.07+.16*fade),0,.9)
 b.ops.mesh.primitive_plane_add(size=2,location=(0, fifty:=50,-6+j*.4),rotation=(pi/2,0,0));o=finish('Twilight',m);o.scale=(100,.201,1)
for j in range(230):gem('Star',(rng.uniform(-48,48),48,rng.uniform(3,34)),rng.uniform(.013,.064),pearl)
def aim(o,pt):o.rotation_euler=(Vector(pt)-o.location).to_track_quat('-Z','Y').to_euler()
for pt,power,color in [((0,-8,14),5200,(1,.79,.58)),((-9,1,9),3600,(.52,.58,1)),((9,6,10),4500,(1,.58,.28))]:
 b.ops.object.light_add(type='AREA',location=pt);o=b.context.object;o.data.energy=power;o.data.color=color;o.data.shape='DISK';o.data.size=9;aim(o,(0,0,2))
b.ops.object.camera_add(location=(0,-23,5.6));s.camera=b.context.object;aim(s.camera,(0,2,4.25));s.camera.data.lens=34
s.world=b.data.worlds.new('Night');s.world.color=(.09,.09,.14)
s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=True;s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.shading.color_type='MATERIAL'
s.render.filepath='//San-khau.png';b.ops.wm.save_as_mainfile(filepath=os.path.abspath('San-khau.blend'),compress=True);b.ops.render.render(write_still=True)
