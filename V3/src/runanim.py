def select(name):
 for k,o in sets.items():
  o.location.y=0 if name==k else 80
  key(o,'location')
for f in range(s.frame_start,s.frame_end+1):
 t=(f-1)/15
 for k,a in actors.items():
  a[0].location=(0,80,0);key(a[0],'location')
 if N==1:
  select('city' if t<11 else 'beach')
  hand.rotation_euler.y=min(0,t-6)*.11;key(hand,'rotation_euler')
  if t<3:view(.44*sin(t),-4.38+t*.89,3.5,0,2.7,3.93)
  elif t<6:
   for i,k in enumerate('NP'):pose(k,(2*i-1)*(1.6-.29*(t-3)),2.29-(t-3)*.78,mode='run')
   view(0,-7+t*.25,1.5,0,0,2.03)
  elif t<11:
   hug('N','P',ease(t-6));view(4.55-.19*(t-6),-4.33+.22*(t-6),2.33,0,-.3,1.76)
  else:
   for i,k in enumerate('NP'):pose(k,(2*i-1)*.88,0,.21*abs(sin(t*4)),mode='cheer')
   view(.6*sin(t),-7.53+.26*(t-11),1.41,0,0,1.84)
 if N==2:
  if t<21:
   select('door');u=ease((t-17.74)/1.05)
   if t<18:
    pose('N',-.89,0,face=.53,mode='wave');pose('P',.89,0,face=-.51,mode='hold')
    view(-.41,-7.4+.52*(t-15),2.75,0,0,1.77)
   else:
    hug('N','P',u);view(4.7,-4.52+.54*(t-18),2.71,0,-.4,1.81)
   point(pizza,(.45-1.82*u,-1,1.52+sin(u*pi)*1.47-1.31*u),(.21,2*pi*u,0))
  elif t<24:
   select('class')
   for i,k in enumerate('NP'):pose(k,(2*i-1)*.88,0,.21,mode='sit' if i==0 else 'wave',mood=2*i-1)
   view(.62*sin(t),-6.67+.35*(t-21),2.61,0,0,2.1)
  else:
   select('bath')
   for i,k in enumerate('NP'):
    x=(2*i-1)*.88;pose(k,x,0,mode='brush',mood=2*i-1)
    point(brushes[i],(x+.117*sin(t*17),-.62,1.96+.22*i),(0,.11*sin(t*14),0))
   view(0,-6.59+.24*(t-24),2.38,0,0,1.97)
 if N==3:
  if t<32:
   select('home');pose('A',0,.44,face=2.96 if t<30 else -.52,mood=-1,tilt=-.16)
   if t<30:view(1.13,-4.45+.33*(t-28),2.7,0,.54,2.23)
   else:view(-1.8,-2.92,2.18,0,.44,2.12)
  elif t<36:
   select('shop');pose('M',-.29,0,mode='stir',mood=-.42,tilt=.15)
   view(1.17*sin(t),-5.94+.57*(t-32),2.66,-.15,0,2.11)
  elif t<40:
   select('home');pose('A',0,.1,mode='sit',mood=-1,tilt=.57,shut=True)
   view(1.44*cos(t*.5),-5.61+.62*(t-36),2.84,0,0,1.91)
  else:select('calendar');view(0,-7.75,2.46,0,0,2.46)
 if N==4:
  if t<48:
   select('home');view(0,-3.29+.41*(t-45),2.87,0,2.73,2.87)
   hand.rotation_euler.y=(t-48)*.107;key(hand,'rotation_euler')
  elif t<51:
   select('home');hug('A','M',ease((t-48)*1.64));view(4.36,-4.73+.74*(t-48),2.34,0,-.32,1.67)
  elif t<54:
   select('kitchen');pose('A',-.854,0,face=.38,mode='stir');pose('M',.86,0,face=-.38,mode='stir')
   view(.57*sin(t),-7.31+.45*(t-51),2.93,0,0,1.98)
  elif t<57:
   select('park');x=(t-55.5)*.59;point(bike,(x,-.35,0))
   pose('A',x-.21,-.15,.64,pi/2,'ride',scale=.84)
   pose('M',x-1.16,.61,face=1.1,mode='run')
   view(x+2.06,-7.32,1.34,x-.21,0,1.66)
  elif t<60:
   select('rain')
   for i,k in enumerate('AM'):pose(k,(2*i-1)*.92,0,.43*abs(sin((t+.2*i)*5)),mode='cheer',shut=True)
   view(.41*sin(t),-7.7+.39*(t-57),1.62,0,0,1.92)
  else:
   select('bedroom')
   pose('M',-1.12,.46,.52,.45,'read',tilt=.35)
   pose('A',-.86,0,1.62,pitch=0,scale=.84,shut=True)
   actors['A'][0].rotation_euler.y=pi/2;key(actors['A'][0],'rotation_euler')
   view(1.33,-7.18+.66*(t-60),2.95,0,0,2.01)
 if N==5:
  if t<66:
   select('home');u=ease((t-64.2)/.8)
   pose('M',0,0,mode='wipe',mood=-1,tilt=.41+.15*sin((t-63)*12),shut=True)
   point(cup,(-.68,-.45,1.48-u*1.29+.11*abs(sin(t*12))*u),(0,u*4.65,0))
   view(.41,-4.44+1.62*u,2.32-1.33*u,-.53*u,0,2.14-1.73*u)
  elif t<69:
   select('ward');resting()
   pose('A',-.77,-1.37,face=2.36,mode='hold',mood=-1)
   view(3.95,-5.21+.51*(t-66),3.87,.54,0,1.64)
  elif t<73:
   select('corridor')
   pose('D',.82,0,face=-.66,tilt=.32,mood=-.69)
   pose('A',-.86,0,face=.77,tilt=-.18,mood=-1,cry=ease(t-70))
   view(-.33,-7.04+.61*(t-69),2.36,0,0,1.9)
  elif t<76:select('calendar');view(0,-7.75,2.46,0,0,2.46)
  else:
   select('corridor');u=ease((t-76.81)*1.61)
   pose('A',0,0,mode='wipe' if t<77.5 else 'idle',tilt=.28-.53*u,mood=-1+1.52*u,cry=1-u)
   view(.54,-3.5+.22*(t-76),2.32,0,0,2.15)
 if N==6:
  select('ward');resting()
  hand.rotation_euler.y=min(0,t-90)*.105;key(hand,'rotation_euler')
  if t<84:
   pose('A',.14,-1.12,face=-.57,mode='hold',tilt=-.33,mood=.46)
   view(-2.01,-5.65+.37*(t-80),2.03,.15,-.92,2.19)
  elif t<87:
   pose('A',.52,-1.26,face=2.46,mode='reach',tilt=.19)
   view(4.95,-4.31+.47*(t-84),3.31,.71,-.55,1.7)
  elif t<90:
   view(0,-2.49+.41*(t-87),3,0,2.94,3)
  else:
   u=ease((t-90)*1.08);v=ease((t-94.31)*.63)
   pose('A',.56+.31*u,-1.41+.59*u,.31*u,2.68,'hug',1-v*2,v,tilt=.37,scale=.92,shut=t<94)
   view(4.62-.23*(t-90),-3.34,3.27,1.02,-.52,1.9)
 if N==7:
  if t<104.92:
   select('home')
   u=ease((t-101.24)/1.3)
   pose('A',0,0,face=-.18*u,mode='hold',mood=-1+1.72*u,cry=1-.73*u,tilt=.28-.54*u,look=-.43*u)
   point(scarf,(0,-.7,1.22+.13*u))
   if t>=101 and not clean:pose('G',-.74,.72,face=.62,mode='hug',tilt=.25)
   view(.59-.64*u,-4.17-.94*u,2.38,-.23*u,0,1.91+.24*u)
  else:
   select('city');v=ease((t-105)/5)
   pose('A',.63,0,face=pi+.07,tilt=-.28)
   point(scarf,(.63,-.35,1.56))
   if not clean:pose('G',-.75,0,face=pi-.22,mode='wave',tilt=-.26)
   view(.25,-6.93-1.6*v,1.48,0,0,2.57+.53*v)
