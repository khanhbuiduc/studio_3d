from PIL import Image,ImageDraw,ImageFont,ImageFilter
from math import *
import numpy as np,ctypes as C,sys,random,os,subprocess
work='../.work/v5/'
lib=C.CDLL(work+'view.so');lib.init()
def draw(a,t,yaw,scale,z,cx=1280,x=0,pitch=0,scan=10,mode=0,blink=0,rig=0,wave=0):
 lib.render(C.c_void_p(a.ctypes.data),*[C.c_float(i) for i in (t,yaw,scale,z,cx,x,pitch,scan)],C.c_int(mode),*[C.c_float(i) for i in (blink,rig,wave)])
 return Image.fromarray(a)
if sys.argv[1]=='look':
 img=Image.new('RGB',(1050,540))
 for i,(y,s,z) in enumerate([(0,125,4),(.58,125,4),(0,430,6.6)]):
  a=np.full((1080,1920,3),27,np.uint8)
  w=500 if i<2 else 1100
  img.paste(draw(a,0,y,s,z,960).crop((960-w//2,0,960+w//2,1080)).resize((w//2,540)),(250*i,0))
 img.save(work+'look.jpg',quality=95);quit()
from functools import lru_cache
def ease(q):
 q=max(0,min(1,q));return q*q*(3-2*q)
def font(n,kind=0):return ImageFont.truetype(['../assets/fonts/Lato-Heavy.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'][kind],n)
font=lru_cache(None)(font)
gold='#ffd58b'
rng=random.Random(15)
stars=[(rng.random()*1920,rng.random()*1080,rng.random()*3) for i in range(385)]
def flare(d,x,y,r,c):
 d.polygon([(x-r,y),(x-r*.18,y-r*.17),(x,y-r*1.56),(x+r*.18,y-r*.17),(x+r,y),(x+r*.18,y+r*.17),(x,y+r*1.56),(x-r*.18,y+r*.17)],fill=c)
def sky(end):
 y,x=np.mgrid[0:540,0:960]/540
 a=np.exp(-((x-(.89 if end else 1.22))**2*2.5+(y-.47)**2*3))[:,:,None]
 b=np.array([9,10,23])+a*([155,65,64] if end else [34,32,56])
 if end:b+=np.exp(-((y-.61)*6)**2)[:,:,None]*[95,77,37]
 im=Image.fromarray(np.uint8(b));d=ImageDraw.Draw(im)
 if end:
  for j,c in enumerate(['#87434d','#542f47','#2b213b']):
   d.polygon([(x,290+35*j+sum(k*sin(x/k+j) for k in [63,24,9,4])) for x in range(961)]+[(960,540),(0,540)],c)
  d.rectangle((0,405,960,540),'#1c192f')
 return im.resize((1920,1080))
bg=[sky(0),sky(1)]
cuts=[0,5,13,21,28,36,43,49,60]
names=['Genesis','Silhouette','Porcelain','Copper','Filigree','Awakening','Kinetics','Aurelia']
code=['''def lattice(mesh):
    for v in mesh.vertices:
        x, y, z = v.co
        if z <= scan:
            emit(x, y, z)
    return mesh''','''def skirt(t, a):
    r = .466 + 1.35*t**.83
    r += .078*t*sin(20*a)
    x = r*sin(a)
    y = -r*cos(a)
    z = 4.03 - 3.4*t
    return x, y, z''','''def porcelain(normal):
    key = dot(normal, sun)
    shade = ramp(key)
    silk = mix(ink, ivory, uv)
    rim = (1-normal.z)**3
    return silk*shade + rim''','''def lock(t):
    a = 7*t + phase
    curl = sin(a)*(.06+.18*t)
    x = (.82+.89*t)*cos(b)
    z = 7.05 - length*t
    return x+curl, y, z''','''def star(x, y, z, r):
    for i in range(8):
        a = pi*i/4
        dx = r*sin(a)
        dz = r*cos(a)
        ray(dx, dz)
    jewel(x, y, z)''','''def iris(u, v):
    a = tau*u
    x = .386 + r*v*cos(a)
    z = 6.46 + r*v*sin(a)
    y = face(x, z) - depth
    return x, y, z''','''def wind(t, z):
    d = sat((6.8-z)/3.8)
    phase = 2.4*t + 1.43*z
    x = d*gust*sin(phase)
    y = d*.12*cos(2*t+z)
    return x, y''']
def frame(t):
 i=sum(t>=k for k in cuts[1:-1]);u=t-cuts[i];q=u/(cuts[i+1]-cuts[i]);e=ease(q)
 end=ease((t-48.5)/1.7)
 im=bg[0].copy() if not end else Image.blend(*bg,end) if end<1 else bg[1].copy()
 d=ImageDraw.Draw(im)
 cx=1300-340*ease((t-47)/2)+227*ease((t-53)/4)
 for x,y,r in stars:
  y=(y-t*(5+r*7))%1080;b=int((70+42*sin(t*2+x))*r*.63)
  if b>95 and x%6<1:flare(d,x,y,r*2,(b,b,int(.8*b)))
  else:d.ellipse((x,y,x+r,y+r),(b,b,int(.85*b)))
 for R in [480,493,715,719]:
  d.ellipse((cx-R,540-R,cx+R,540+R),outline='#a87556' if end else '#53425a',width=2)
 for j in range(120):
  a=j*pi/60+t*.07
  r=452 if j%5==0 else 471
  d.line((cx+480*cos(a),540+480*sin(a),cx+r*cos(a),540+r*sin(a)),fill='#a87556' if end else '#6c5052',width=2)
  if j%10==0:flare(d,cx+493*cos(a),540+493*sin(a),9,gold)
 yaw=0;x=0;pitch=0;scan=10;mode=i+1 if i<6 else 0;wave=0;rig=0
 if i==0:
  scan=.27+8.1*q;z=.52+3.5*ease(q*1.14);s=123+472*(1-ease(q*1.45));yaw=-.61+.91*e
 elif i==1:
  s=198+55*sin(pi*q);z=2.35+.34*sin(q*tau);yaw=.3-1.06*e;scan=.42+4*q
 elif i==2:
  z=1.04+3.29*e;s=376-184*e;yaw=-.74+.95*e;scan=-.1+7.77*q
 elif i==3:
  s=212+129*e;z=5.39+1.05*e;yaw=1.07-1.23*e;scan=2.1+6.3*q
 elif i==4:
  if q<.46:s=541;z=1.19+.21*q;yaw=-.64+1.6*q;scan=.49+3.7*q
  else:s=512-103*q;z=3.36+2*ease((q-.46)/.54);yaw=.62-q*.79;scan=2.16+7.8*(q-.46)
 elif i==5:
  s=404+1031*sin(pi*q)**2;z=6.44+.11*e;x=.376*sin(pi*q)**2;yaw=.107*cos(q*pi);scan=5.99+1.31*q
 elif i==6:
  s=121;z=4;yaw=-.21+1.09*sin(q*pi);wave=sin(pi*q);rig=ease(q*4)*ease((.79-q)*5)
 else:
  s=119+247*ease((q-.24)*1.65);z=4+2.43*ease((q-.24)*1.65);yaw=-.79*sin(pi*q*1.4)*(1-e);wave=.94*sin(pi*q);pitch=.36*(1-ease(q*3.3))
 if s<212:
  y=540+s*z*cos(pitch);r=s*3.2
  for h in [.77,.99,1,1.4,2.3,3.4]:
   v=r*h*(.17+pitch)
   d.ellipse((cx-r*h,y-v,cx+r*h,y+v),outline='#c18754',width=2)
  for j in range(72):
   a=j*pi/36+t*.18
   d.line([(cx+h*r*cos(a),y+h*r*(.17+pitch)*sin(a)) for h in [.81 if j%3 else .77,.97]],'#ab8058',2)
 blink=max(ease(1-abs(t-T)/.145) for T in [23.6,27,36.5,41.83,46,52.8,57.4])
 im=draw(np.array(im),t,yaw,s,z,cx,x,pitch,scan,mode,blink,rig,wave)
 d=ImageDraw.Draw(im)
 if mode:
  h=540+(z-scan)*s
  for j in range(46):
   xx=cx+sin(j*252+t)*min(525,s*1.18);yy=h+53*sin(j*71+4*t)
   flare(d,xx,yy,1.6+1.6*sin(j+t*4),gold)
 if rig>.15:
  for side in [-1,1]:
   pts=[(cx+side*X*s*cos(yaw),540+(4-Z)*s) for X,Z in [(0,6.48),(0,5.31),(.64,5.21),(1.23,4.49),(1.9,3.94)]]
   d.line(pts,'#91fbff',2)
   for a,b in pts:d.ellipse((a-6,b-6,a+6,b+6),outline='#adffff',width=2)
 if t<48:
  a=ease((48-t)*1.4)
  panel=Image.new('RGB',(788,1080),'#080b16');pd=ImageDraw.Draw(panel)
  pd.text((92,151),'S T U D I O   /   3 D     +     A U R E L I A',gold,font(19))
  pd.text((87,212),names[i],'#fff1dd',font(62,2))
  pd.line((92,324,599,324),'#524333',2)
  pd.text((92,362),f'0{i+1}    /    '+names[i].lower()+'.py',gold,font(24,1))
  lines=code[i].splitlines();k=q*len(lines)*1.21
  for j,l in enumerate(lines):
   if j>k:break
   yy=433+42*j
   if j==int(k):pd.rectangle((75,yy-4,617,yy+33),'#302334')
   pd.text((91,yy),f'{j+1:02}', '#77778d',font(21,1))
   pd.text((147,yy),l[:int((k-j)*len(l))],['#edb4fc','#b2e6e9','#fce5bf'][j%3],font(25,1))
  for j in range(3):
   pd.line([(92+b,810+27*sin(.024*b+t*2+j*.8)) for b in range(251)],['#755041','#ee9967',gold][j],2)
  for j,c in enumerate(['#9c3d27','#ee8145',gold,'#fff0dc']):
   xx=406+j*55;pd.ellipse((xx,797,xx+24,821),c)
  if i == 0:
   pd.text((92,870),'ngày 1 học làm video 3D.','#fff1dd',font(38))
  pd.text((92,931),'B O R N   F R O M   C O D E','#b0a7b3',font(18))
  mask=Image.fromarray(np.tile(np.uint8(255*a*np.clip((788-np.arange(788))/185,0,1)),(1080,1)))
  im.paste(panel,(0,0),mask)
 if t>=54:
  d=ImageDraw.Draw(im,'RGBA');a=int(ease((t-54)/1.2)*255)
  d.text((88,465),'Aurelia',(255,240,212,a),font(146,2))
  d.text((103,661),'B O R N   F R O M   C O D E',(255,220,153,a),font(30))
  d.text((106,425),'S T U D I O   3 D     /     V',(255,223,199,a),font(22))
 if t>59.4:im=Image.blend(im,Image.new('RGB',im.size,'#070914'),ease((t-59.4)/.6))
 return im
def render(j):
 t=j/30
 if sys.argv[1]=='test':t=[1,15,24,37.8,55][j//60]+t%2
 import io
 data=io.BytesIO();frame(t).save(data,'JPEG',quality=97,subsampling=0);return data.getvalue()
if __name__=='__main__':
 import multiprocessing as mp
 arg=sys.argv[1]
 if arg=='check':
  for t in sys.argv[2:]:frame(float(t)).resize((640,360)).save(work+t+'.jpg',quality=92)
  quit()
 i=0 if arg=='test' else int(arg)-1
 start=cuts[i];duration=10 if arg=='test' else cuts[i+1]-start
 path='previews/Aurelia-10s.mp4' if arg=='test' else f'segments/{i+1:02}-{names[i]}.mp4'
 cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-r','30','-i','-','-ss',str(start),'-t',str(duration),'-i','audio/Orbit.flac','-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',path]
 with mp.get_context('fork').Pool(4) as pool:
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for n in range(start*30,(start+duration)*30,30):
   for data in pool.imap(render,range(n,n+30)):proc.stdin.write(data)
   print(path,n,flush=True)
  proc.stdin.close();assert proc.wait()==0
