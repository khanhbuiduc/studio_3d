"""Aurelia / millinery, articulated parts and celestial embroidery."""
import bpy,struct,random
from math import *
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
random.seed(12)
out=open('../.work/v5/mesh','wb')
colors='fff3da fbb584 fffff6 301826 7b261e d4501f ff8433 ffc564 201d32 44405a fbb749 fff4a5 d96142 f89885 89ebed 88331c'.split()
mats=[]
for c in colors:
 m=bpy.data.materials.new(c);m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(c)]+[1];mats.append(m)
part=0
def grid(name,col,n,k,f):
 vs=[tuple(f(i/n,j/k)) for i in range(n+1) for j in range(k+1)]
 fs=[(q,q+k+1,q+k+2,q+1) for i in range(n) for j in range(k) for q in [i*(k+1)+j]]
 me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);me.update()
 ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob);me.materials.append(mats[col])
 for p in me.polygons:p.use_smooth=True
 out.write(struct.pack('4i',part,col,n,k))
 for v in vs:out.write(struct.pack('3f',*v))
def orb(c,p,r,n=16):
 x,y,z=p;a,b,d=r
 grid('Jewel',c,n,n//2,lambda u,v:(x+a*cos(tau*u)*sin(pi*v),y+b*sin(tau*u)*sin(pi*v),z+d*cos(pi*v)))
def tube(c,fn,w,n=18,k=7,depth=1):
 def f(t,u):
  p=Vector(fn(t));a=(Vector(fn(t+.00001))-Vector(fn(t-.00001))).normalized()
  b=a.cross(Vector((0,1,.0001))).normalized();d=a.cross(b)
  return p+(b*cos(tau*u)+depth*d*sin(tau*u))*(w(t) if callable(w) else w)
 grid('Filigree',c,n,k,f)
def ring(c,z,r,w,y=0):
 tube(c,lambda t:(r*sin(t*tau),y-r*cos(t*tau),z),w,64)
def star(x,y,z,r):
 for a in range(8):
  tube(11 if a%2==0 else 10,lambda t:(x+r*sin(pi*a/4)*t,y,z+r*cos(pi*a/4)*t),lambda t:r*.105*sin(pi*t),6,5)
 orb(14,(x,y-.03,z),(r*.17,)*3)
def skirt(t,a,e=0):
 r=.466+1.35*t**.83+.078*t*sin(20*a)+e
 return r*sin(a),-r*cos(a),4.03-3.4*t+.058*t*sin(10*a)
part=1
for a,b,c in [(0,.28,2),(.28,.52,8),(.52,.94,0),(.94,.95,10),(.95,.97,0),(.97,.98,10),(.98,1,0)]:
 grid('Plisse',c,180,round((b-a)*100),lambda u,v:skirt(a+(b-a)*v,tau*u,0))
for s in [-1,1]:
 for a,b,c in [(.18,1.2,8),(.02,.18,5),(.17,.19,10),(1.19,1.21,10)]:
  grid('Sash',c,28,24,lambda u,v:skirt(.01+.89*v,s*(a+(b-a)*u+.06*v),(.052 if c!=10 else .055)+.014*(c==10)))
 for j in range(6):
  a=s*(.3+j*.15)
  star(*skirt(.82+.04*cos(6*a),a,.065),.093)
 for j in range(2):
  tube(10,lambda t:skirt(.1+.06*j+.14*sin(t*pi),s*(.08+t*1.37),.069),.011,60)
  for i in range(12):
   t=i/12;orb(11,skirt(.1+.06*j+.14*sin(t*pi),s*(.08+t*1.37),.07),(.023,)*3,8)
part=0
for s in [-1,1]:
 x=.36*s
 orb(8,(x,0,.73),(.16,.17,.72));orb(8,(x,-.13,.155),(.197,.375,.15))
 orb(10,(x,-.135,.068),(.2,.38,.042));star(x,-.31,.26,.105)
orb(1,(0,0,5.57),(.24,.23,.52))
for za,zb,ra,rb,c in [(4,4.52,.49,.43,8),(4.48,5.19,.438,.734,0),(5.19,5.55,.74,.24,2),(5.55,5.67,.27,.27,8)]:
 grid('Bodice',c,72,12,lambda u,v:((ra+(rb-ra)*v)*sin(tau*u),-(ra+(rb-ra)*v)*.747*cos(tau*u),za+(zb-za)*v))
for z,r in [(4.04,.5),(4.44,.45),(5.61,.28)]:
 tube(10,lambda t:(r*sin(t*tau),-.76*r*cos(t*tau),z),.022,48)
for i in range(4):orb(10,(0,-.37,4.12+i*.09),(.032,)*3)
for s in [-1,1]:
 tube(8,lambda t:(s*(.12+.13*t),-.58,5.42-.8*t),lambda t:.12-.07*t)
 for i in range(6):
  t=i/6;orb(2,(s*(.21+.38*t),-.53+.235*t,5.29+.07*t),(.11,.078,.135))
 part=4 if s==1 else 5
 def arm(t):return s*(.65+.62*t),-.16*t,5.24-1.7*t
 tube(0,arm,lambda t:.139+.17*sin(pi*t)**.65+.035*sin(5*pi*t),40,20)
 orb(2,arm(.1),(.315,.31,.345))
 for t in [.17,.86,.95]:
  orb(10,arm(t),(.31 if t<.2 else .213,.328 if t<.2 else .21,.052))
 orb(1,arm(1.08),(.12,.094,.2))
 for j in range(4):
  x,y,z=arm(1.12);orb(1,(x+.055*j-.08,y-.005*j,z-.13+.025*abs(j-1)),(.03,.046,.13))
 orb(1,(x-.1*s,y-.045,z+.01),(.062,.064,.138))
 part=0
star(0,-.63,5.38,.307);star(0,-.52,4.02,.21)
part=2
# sculpted jaw and curved eyelids
def jaw(z):return 1-.28*max(0,6.5-z)
def face(x,z):return -.781*sqrt(max(.001,1-((z-6.63)/.999)**2-(x/(.888*jaw(z)))**2))
grid('Porcelain',0,120,90,lambda u,v:(.888*jaw(6.63+cos(pi*v))*sin(pi*v)*sin(tau*u),-.781*sin(pi*v)*cos(tau*u),6.63+cos(pi*v)))
for s in [-1,1]:
 orb(1,(s*.815,0,6.34),(.115,.105,.21))
 tube(10,lambda t:(s*.84,-.11,6.3-.49*t),.012)
 star(s*.84,-.15,5.87,.145)
 def line(t,h):return s*(.144+.51*t),6.414+.068*t+h*sin(pi*max(0,min(1,t)))**.72
 def eye(t,h,d):
  x,z=line(t,h);return x,face(x,z)-d,z
 tube(4,lambda t:eye(t,.084,.021)[:1]+(face(s*(.144+.51*t),line(t,.084)[1]+.258)-.021,line(t,.084)[1]+.258),lambda t:.027*sin(pi*t)**.5)
 part=3
 grid('Sclera',2,36,12,lambda t,v:eye(t,-.119+.292*v,.014))
 for c,r,z,d,x in [(3,.141,6.46,.024,.386),(4,.124,6.46,.029,.386),(6,.107,6.44,.034,.386),(7,.082,6.418,.04,.386),(3,.069,6.489,.045,.386),(2,.037,6.541,.052,.33),(2,.016,6.407,.052,.458),(11,.022,6.369,.052,.372)]:
  grid('Iris',c,36,5,lambda u,v:(s*(X:=x+r*v*cos(tau*u)),face(X,Z:=z+r*v*sin(tau*u))-d,Z))
 for j in range(17):
  a=pi*(1.12+j*.046);x=.386+.097*cos(a);z=6.461+.097*sin(a)
  orb(11,(s*x,face(x,z)-.045,z),(.004,.004,.009),8)
 tube(3,lambda t:eye(t,.171,.043),lambda t:.009+.028*sin(t*2.34),36)
 tube(3,lambda t:eye(t,-.119,.026),lambda t:.008*sin(pi*t),32)
 for j in range(3):
  x,y,z=eye(.82+j*.06,.17,.042)
  tube(3,lambda t:(x+s*.119*t,y+.092*t,z+(.073-.014*j)*t),lambda t:.029*(1-t),8)
 part=2
tube(12,lambda t:((x:=(t-.5)*.269),face(x,z:=6.004+.031*(2*t-1)**2)-.014,z),lambda t:.012*sin(pi*t)**.4)
orb(1,(0,face(0,6.185),6.185),(.021,.015,.022))
grid('Crown',5,72,32,lambda u,v:(.976*sin(tau*u)*sin(a:=v*(2.14-.96*cos(tau*u))),-.87*cos(tau*u)*sin(a),6.63+1.09*cos(a)))
for s in [-1,1]:
 for j in range(14):
  a=j*.222
  part=6
  def lock(t):
   return (s*((.82+.89*t)*cos(a*.63)+(.06+.18*t)*sin(7*t+j)),.03+.86*sin(a)+.14*sin(5*t+j),7.05-(3.8+.46*sin(j*4))*t)
  tube([4,5,15,5,6][j%5],lock,lambda t:.227*(1-t**4),40,10,.68)
  tube(6,lambda t:Vector(lock(t))+Vector((.051*s,-.139*(1-t**4),0)),lambda t:.017*(1-t),36)
 part=2
 for j in range(6):
  def fringe(t):
   a=.18+(.996+.108*j)*t
   b=.08+.195*j+t*(.39-.045*j)+.096*sin(5*t)
   return (s*1.008*sin(a)*sin(b),-.946*sin(a)*cos(b),6.63+1.122*cos(a)-.057*t)
  tube([6,5,6,5,5,6][j],fringe,lambda t:.017+.166*sin(pi*t)**.6,36,12,.58)
  tube(7,lambda t:Vector(fringe(t))+Vector((0,-.109,0)),lambda t:.012*sin(pi*t),32)
 for j in range(2):
  tube(5+j,lambda t:(s*(.86+.123*sin(7*t+j)+.15*t),-.39-.25*sin(3*t),7.02-(1.83+.34*j)*t),lambda t:.126*(1-t**3),44,10,.66)
star(.85,-.674,6.982,.322)
for j in range(9):
 a=(j-4)*.33;star(1.207*sin(a),.27,6.64+1.339*cos(a),.082+.038*(j%2==0))
tube(10,lambda t:(1.21*sin(4*t-2),.29,6.64+1.34*cos(4*t-2)),.016,80)
out.close()
bpy.ops.wm.save_as_mainfile(filepath=__import__('os').path.abspath('character/Aurelia.blend'),compress=True)
