cam=b.data.cameras.new('Portrait');camera=b.data.objects.new('Camera',cam);s.collection.objects.link(camera);s.camera=camera
cam.lens=36
def key(o,*props):
 for prop in props:o.keyframe_insert(data_path=prop,frame=f)
def ease(t):
 u=min(1,max(0,t));return u*u*(3-2*u)
def point(o,xyz,rot=(0,0,0),size=1):
 o.location=xyz;o.rotation_euler=rot;o.scale=(size,)*3
 key(o,'location','rotation_euler','scale')
def view(x,y,z,X=0,Y=0,Z=1.52):
 pos=(x,y,z)
 camera.location=pos;camera.rotation_euler=(Vector((X,Y,Z))-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 key(camera,'location','rotation_euler')
def pose(k,x,y,z=0,face=0,mode='idle',mood=1,cry=0,tilt=0,scale=None,pitch=0,look=0,shut=False):
 p,bones,eyes,drops,brows,mouth,lip=actors[k]
 adult=k in 'MGDP'
 stride=sin(4*pi*t) if mode=='run' else 0
 h=mode=='hug'
 point(p,(x,y,z+.01+.051*stride**2),(pitch,0,face),scale or (1.12 if adult else 1))
 head=bones['Head']
 head.rotation_euler=(tilt+.035*sin(4*t),.043*sin(3*t)+(.12 if h else 0),look+.025*cos(3*t))
 key(head,'rotation_euler')
 for i,side in enumerate([-1,1]):
  suffix='.L' if i else '.R'
  arm,fore,leg=[bones[j+suffix] for j in ('Arm','Elbow','Leg')]
  swing=-.12+side*stride*.66+.06*sin(3*t)
  spread=.11;curl=-.2;wrap=0
  if h:swing=-1.27 if adult else -1.45;spread=.23;curl=-.3;wrap=.79
  if mode=='reach':swing=-1.52;spread=.53
  if mode=='cheer':swing=-2.43+.21*sin(t*7);spread=0
  if mode in ['hold','ride','stir','read','sit']:swing=-1.12;curl=-.55;wrap=.42
  if mode=='stir' and i:swing+=.22*sin(t*9);spread=.12+.17*sin(7*t)
  if mode=='brush' and i:swing=-1.37+.11*sin(17*t);curl=-1.32;wrap=.71
  if mode=='wave' and i:swing=-2.6;spread=.4+.23*sin(9*t)
  if mode=='wipe' and i:swing=-1.82;curl=-1.08;wrap=.83
  arm.rotation_euler=(swing,-side*spread,side*1.17 if mode=='cheer' else 0)
  fore.rotation_euler=(curl,side*wrap,0)
  leg.rotation_euler.x= -1.5 if mode in ['sit','ride'] else -side*stride*.68
  if mode=='ride':leg.rotation_euler.x+=side*.32*sin(t*8)
  for joint in (arm,leg,fore):key(joint,'rotation_euler')
  blink=max(0,1-abs((t+.62*adult)%3.15-1.64)*10)
  eyes[i].scale.z=.07 if shut else 1-.94*blink
  brows[i].rotation_euler.y=side*(.17-.14*mood+.032*sin(3*t))
  key(brows[i],'rotation_euler');key(eyes[i],'scale')
 talk=.52+.45*sin(t*21) if k=='A' and 90<t<92 else 0
 lip.scale=(.01+talk,1,.01+talk);key(lip,'scale')
 for j,d in enumerate(mouth):
  d.location.z=-.249+.047*mood*((j-4)/4)**2*(1-talk)
  key(d,'location')
 for j,d in enumerate(drops):
  v=(t*.79+j*.27)%1
  d.location.z=-.11-.32*v;d.scale=(cry*sin(pi*v)**.5,)*3
  key(d,'location','scale')
def hug(a,b,u,level=0):
 pose(a,.34,.014+(1-u)*1.34,level,-.83, 'hug' if u>.56 else 'run',-1 if level else 1,1 if level else 0,look=.29)
 pose(b,-.34,-.68,level,2.34,'hug' if u>.55 else 'reach',1,tilt=.1,look=-.24,shut=u>.9)
def box(c,x,y,z,w,d,h,q=.035):return prop(c,(x,y,z),(w,d,h),q)
def disk(c,x,y,z,w,d,h):return box(c,x,y,z,w,d,h,-1)
def lantern(x,y,z):
 box('8d2536',x,y,z+.71,.036,.04,1.44)
 disk('ed3033',x,y,z,.72,.71,.88)
 for sign in [-1,1]:box(gold,x,y,z+sign*.424,.35,.35,.115)
 box(gold,x,y,z-.62,.075,.075,.39)
 for k in range(4):prop('ffcc53',(x,y,z),(.73,.024,.89),-1).rotation_euler.z=k*pi/4
def window(x,y,z):
 box(cream,x,y,z,3.72,.18,3.83)
 box('20376b',x,y-.12,z,3.5,.09,3.6)
 for j in range(7):
  h=random.uniform(.63,1.65)
  box('415691',x-1.48+.49*j,y-.19,z-1.8+h/2,.48,.08,h)
  for l in range(2):box(gold,x-1.48+.49*j,y-.25,z-1.57+l*.31,.12,.03,.13)
 for i in range(20):disk('fff9db',x+random.uniform(-1.62,1.62),y-.23,z+random.uniform(0,1.68),.059,.04,.059)
 box(cream,x,y-.29,z,.081,.12,3.6);box(cream,x,y-.29,z,3.6,.12,.081)
 for side in [-1,1]:
  for j in range(3):box('273765',x+side*(1.83+.24*j),y-.25,z,.35,.38,4.16,.11)
def clock(x,y,z,size=1):
 disk('8e4a25',x,y,z,2.2*size,.26,2.2*size)
 disk(cream,x,y-.13,z,2*size,.16,2*size)
 for j in range(12):
  a=j*pi/6
  prop(dark,(x+size*.83*sin(a),y-.23,z+size*.83*cos(a)),(.052*size,.04,.15*size),.008,a)
 box(dark,x,y-.26,z+.265*size,.082*size,.042,.56*size)
 hand=group('Seconds',room,(x,y-.31,z))
 obj(hand,red,(0,0,.36*size),(.038*size,.037,.79*size))
 disk(gold,x,y-.35,z,.14,.1,.14)
 return hand
actors={k:actor(k) for k in ['NP','NP','AM','AM','AMD','AM','AG'][N-1]}
sets={}
def stage(name,wall='ffb879',floor='bc704c'):
 global room
 room=group(name);sets[name]=room
 box(floor,0,0,-.1,38,36,.2)
 box(wall,0,4,5,38,.2,22)
 return room
def home():
 stage('home');window(0,3.79,2.63)
 for side in [-1,1]:lantern(side*1.53,3.12,3.86)
 for j,c in enumerate(['932339',cream,'d7553f']):disk(c,0,0,.005+j*.006,5.7-j*.46,4.2-j*.37,.01)
 for x in [-2.9,2.9]:
  box('ac5139',x,1.41,.57,1.7,1.25,1.14)
  box(gold,x,1.41,1.51,.12,.12,.83)
  box(cream,x,1.41,2.1,.97,.87,.83,.13)
def city():
 stage('city','112253','bccfed')
 for i in [-1,1]:
  for j in range(4):
   x=i*(1.96+1.24*j);z=random.uniform(2.3,4.94)
   box('384277',x,3.3,z/2,1.17,.91,z)
   for h in range(4):
    for k in [-1,1]:box(random.choice([gold,cream,'1c2947']),x+k*.21,2.8,z-.32-.55*h,.22,.07,.29)
  box(dark,i*1.78,.95,1.33,.11,.11,2.66)
  box(gold,i*1.78,.95,2.79,.39,.4,.51)
  box(dark,i*1.78,.95,3.09,.52,.53,.11)
 box('425581',0,3.38,2.52,2.03,.98,5.04)
 for i in range(8):box('9db0e6',0,3.38,5.03+.156*i,2.35-i*.275,1.3-i*.14,.16)
 return clock(0,2.81,3.88,.86)
if N==1:
 hand=city()
 stage('beach','7edaff','ffcd87')
 box('229eca',0,3.77,.93,32,.2,1.86)
 disk('fff197',1.41,3.5,3.94,1.21,.22,1.21)
 for i in [-1,1]:
  box(cream,i*1.94,1.93,1.42,.085,.085,2.85)
  disk(red,i*1.94,1.93,2.9,2.88,2.24,.79)
if N==2:
 stage('door');box('ae4236',0,3.48,2.15,3.6,.22,4.3)
 for i in [-1,1]:lantern(i*1.46,3.1,3.42)
 pizza=group('Delivery',room)
 obj(pizza,cream,(0,0,0),(1.51,1.26,.19))
 obj(pizza,red,(0,0,.112),(1.52,1.28,.06))
 obj(pizza,gold,(0,0,.155),(1.13,.92,.06),-1)
 for j in range(6):obj(pizza,red,(.33*sin(j),.3*cos(j),.191),(.165,.165,.05),-1)
 stage('class','fde393');box('95492e',0,3.6,2.92,5.8,.25,2.83);box('126459',0,3.38,2.92,5.48,.18,2.54)
 for x in [-.88,.88]:
  box('e09242',x,-.71,1.35,1.66,1,.18)
  for i in [-1,1]:box('65322a',x+.61*i,-.72,.68,.11,.24,1.36)
  box(cream,x,-.75,1.48,.78,.55,.089)
  box('d93b35',x,.55,.75,1.33,.31,1.5)
 stage('bath','74d4d7','4a8993')
 for i in range(-7,8):box('b4f2ec',i*.69,3.84,3,.027,.03,6)
 for i in range(8):box('b4f2ec',0,3.84,i*.69,11,.03,.027)
 box(cream,0,-.95,.58,4,1,1.16)
 brushes=[]
 for x in [-.88,.88]:
  disk('7ebbc8',x,-.98,1.17,1.52,.81,.17)
  brush=group('Brush',room);brushes.append(brush)
  obj(brush,pine,(.37,0,0),(.81,.1,.096));obj(brush,cream,(0,0,.02),(.32,.12,.17))
  for j in range(6):obj(brush,'ffffff',(.15*cos(j),-.075,.09*sin(j)),(.16,.13,.14),-1)
def calendar():
 stage('calendar','d56b3b')
 box('9a452b',0,.12,2.5,3.74,.34,4.15)
 box(cream,0,-.1,2.5,3.56,.23,3.95)
 box(red,0,-.26,4,3.56,.12,.91)
 for x in [-1.23,1.23]:box(dark,x,-.28,4.47,.18,.16,.54)
def table():
 box('9a4432',0,-.89,.59,4.24,1.32,1.18)
 box('ee9b53',0,-.89,1.22,4.4,1.46,.15)
 for x in [-1.28,0,1.28]:
  disk(cream,x,-.92,1.32,1.02,.82,.14)
  for j in range(5):disk([red,gold,pine][j%3],x+.23*cos(j*1.3),-.93+.19*sin(j*1.3),1.43,.23,.23,.19)
def bed():
 box('416182',.24,.04,.43,3.93,1.85,.67)
 box('ecf8ff',.24,.04,.84,3.97,1.94,.34,.15)
 box('c4ecfc',1.29,.05,1.09,1.4,1.61,.23,.1)
 box('4c9bbf',-.58,.03,1.4,2.25,1.93,.91,.19)
 box('a9e1f4',.4,.03,1.54,.32,1.98,.81,.1)
def book(x,y,z):
 for i in [-1,1]:
  prop(red,(x+i*.32,y,z),(.73,.12,.89),.043,i*.13)
  prop(cream,(x+i*.32,y-.064,z),(.59,.06,.75),.023,i*.13)
  for j in range(4):box('b87548',x+i*.32,y-.112,z+.22-j*.14,.44,.031,.037)
if N==3:
 home();table()
 stage('shop','68b8b9')
 for z in [1.13,2.18,3.23]:
  box('984527',0,2.81,z,7,.9,.16)
  for i in range(11):
   x=i*.54-2.7
   box([red,cream,pine,gold][(i+int(z))%4],x,2.64,z+.44,.43,.49,.74)
   box(cream,x,2.37,z+.41,.29,.03,.26)
 box('ee8536',0,-.88,.67,5,1.04,1.34);box('3a586c',1,-.86,1.77,1.08,.58,.82)
 box('88f4ef',1,-1.18,1.82,.82,.06,.41)
 calendar()
if N==4:
 home();hand=clock(0,2.73,2.87,1.27)
 stage('kitchen','f0a26b')
 for i in [-1,0,1]:
  box('47a8a2',i*1.56,3.42,2.9,1.51,.81,1.9)
  box(gold,i*1.56+.46,2.98,2.63,.09,.09,.38)
 table()
 box('416078',0,-.78,1.68,1.46,.92,.65,.14);box(cream,0,-.78,1.99,1.53,.98,.11)
 stage('park','85ddff','69b871')
 for i in [-1,1]:
  for j in range(3):
   x=i*(1.64+j*1.44);box('964622',x,2.71,1.37,.37,.36,2.74)
   disk(['f49029','ef5937','508c44'][j],x,2.71,3.01,2.31,2,2.46)
 box('dcb885',0,0,0,18,2.62,.03)
 bike=group('Xe đạp',room)
 for i in [-1,1]:
  for j in range(26):
   a=j*pi/13
   obj(bike,dark,(i*.88+.54*sin(a),0,.59+.54*cos(a)),(.16,.135,.12),.047,a)
  obj(bike,cream,(i*.88,0,.59),(.86,.1,.036))
  obj(bike,cream,(i*.88,0,.59),(.036,.1,.86))
  obj(bike,red,(i*.51,0,.87),(.98,.16,.13),.04,-i*.6)
 obj(bike,red,(.85,0,1.29),(.14,.16,1.49),.04,-.12)
 obj(bike,dark,(.76,0,2.02),(.29,.77,.14))
 obj(bike,dark,(-.23,0,1.31),(.66,.51,.14))
 stage('rain','6a86bb','4d8098')
 for i in range(8):disk('9dcff1',random.uniform(-3,3),random.uniform(-2,2),.01,1.34,.61,.025)
 stage('bedroom','99544a');window(0,3.7,2.72);bed();book(-.52,-.52,1.98)
def hospital():
 stage('ward','8bbdce','749dab');window(-1.33,3.77,2.84)
 bed()
 for w,h in [(.81,.24),(.24,.81)]:box(red,1.37,3.65,3.31,w,.21,h)
 box('e3eef1',2.52,.84,1.48,.11,.12,2.96)
 box('5a7691',2.52,.84,2.84,1.53,.41,.97)
 box('132e46',2.52,.58,2.84,1.42,.12,.86)
 for j in range(17):
  prop('77ffbc',(1.94+j*.07,.5,2.85+(.22*sin((j-7)*1.4) if 5<j<11 else 0)),(.08,.03,.065),.016)
def resting():
 pose('M',-1.16,0,1.63,scale=1.07,shut=True,mood=-.36)
 actors['M'][0].rotation_euler.y=pi/2;key(actors['M'][0],'rotation_euler')
if N==5:
 home()
 cup=group('Tea',room)
 obj(cup,cream,(0,0,0),(.36,.36,.45),.08)
 obj(cup,gold,(0,0,.16),(.37,.37,.052))
 hospital();calendar()
 stage('corridor','9ed3d7','6797a7')
 for x in [-1.57,1.57]:
  box(cream,x,3.63,1.96,2.71,.35,3.92)
  box('3e718c',x,3.36,1.92,2.52,.18,3.79)
  box('adf3fb',x,3.22,2.67,1.72,.09,1.16)
if N==6:
 hospital();hand=clock(-.02,2.94,3,1.1)
if N==7:
 home();city()
 scarf=group('Khăn của mẹ')
 obj(scarf,'dd2536',(0,0,0),(1.06,.28,.41),.095)
 for j in [-1,1]:
  obj(scarf,cream,(j*.35,0,0),(.084,.31,.42))
  obj(scarf,red,(j*.47,0,-.29),(.23,.27,.67),.056,j*.15)
