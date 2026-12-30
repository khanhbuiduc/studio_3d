import os,sys,json,random,subprocess as sp
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
from math import *
from pathlib import Path
from functools import lru_cache
from time import sleep
FF=os.environ['FF']
cut=[0,15,28,45,63,80,98,110]
cues=json.load(open('audio/cues.json'))
W,H=1080,1920
gold='#ffda6a'
@lru_cache(None)
def font(px):
 return ImageFont.truetype(str(Path(__file__).resolve().parents[2]/'assets/fonts/Lato-Heavy.ttf'),px)
def txt(d,p,msg,px,col='white',edge=0):
 d.text(p,msg,anchor='mm',font=font(px),stroke_fill='#241730',stroke_width=edge,fill=col)
def grade(peak,base):
 return [min(255,int((i/255)**.94*k+v)) for k,v in zip(peak,base) for i in range(256)]
warm=grade([262,254,245],[2,3,8])
cold=grade([230,244,256],[5,6,14])
night=grade([240,241,252],[4,4,10])
mask=Image.radial_gradient('L').resize((W,H)).point(lambda v:255-v*.144).convert('RGB')
def load(path):
 for i in range(600):
  try:
   with open(path,'rb') as file:
    file.seek(-2,2)
    if file.read()==b'\xff\xd9':
     im=Image.open(path);im.load();return im
  except (FileNotFoundError,OSError):pass
  sleep(1)
 raise ValueError(path)
def base(f):
 t=f/15
 im=load(f'frames/{f+1:04d}.jpg')
 if t>=101:
  plate=load(f'clean/{f+1:04d}.jpg')
  alpha=min(.66,(t-101)*.84)
  glow=ImageChops.difference(im,plate).convert('L').resize((108,192)).point(lambda v:min(160,v*3)).filter(ImageFilter.GaussianBlur(4))
  im=Image.blend(plate,im,alpha)
  im=ImageChops.screen(im,Image.merge('RGB',(glow,glow.point(lambda v:v*.68),glow.point(lambda v:v*.21))).resize(im.size).point(lambda v:v*alpha))
 im=ImageChops.multiply(im.point(cold if 63<=t<101 else night if t<6 or t>=105 else warm),mask)
 if 40<=t<45 or 73<=t<76:
  d=ImageDraw.Draw(im)
  txt(d,(540,552),'THÁNG 12',99)
  txt(d,(540,949),'31',424,'#742239')
  txt(d,(540,1252),'GIAO THỪA',81,'#b62939')
 if 21<=t<24:txt(ImageDraw.Draw(im),(540,684),'2 + 3 = ?',71,'#fff7d5')
 return im
def effects(im,t):
 d=ImageDraw.Draw(im)
 if 40<=t<45 or 73<=t<76:
  d.arc((216,701,864,1194),-82,-82+min(359,418*(t-40)),fill='#ed3829',width=16)
 if t<11 or t>=105 or 57<=t<60:
  rnd=random.Random(17)
  for j in range(106):
   speed=rnd.uniform(87,305);x=rnd.uniform(0,W);y=rnd.uniform(0,H)
   if 57<=t<60:
    y=(y+speed*8*t)%H;d.line((x,y,x-9,y+57),'#c5d9f3',3)
   else:
    x+=40*sin(t*1.7+j);y=(y+speed*t)%H
    sz=rnd.randrange(2,8);d.ellipse((x-sz,y-sz,x+sz,y+sz),'#fff6e8')
 if t<5.86 or t>=105:
  for i,at in enumerate([.26,1.55,3.72,105.03,106.18,107.65,108.39]):
   v=t-at
   if not 0<v<1.62:continue
   x=[194,862,538,208,866,604,215][i];y=[375,517,235,416,507,275,330][i]
   rnd=random.Random(i)
   for k in range(46):
    a=k*pi/23;radius=rnd.uniform(121,292)*(1-exp(-2.6*v))
    X=x+radius*cos(a);Y=y+radius*sin(a)+94*v*v
    c=['#ffcb6a','#fca4b3','#fef2c4','#7adbff'][i%4]
    d.line((X,Y,X-cos(a)*21*(1-v/2),Y-sin(a)*21*(1-v/2)-9*v),c,max(1,int(7-4*v)))
 for onset in [6.44,18.65,48.44,90.72,101.52]:
  u=t-onset
  if 0<=u<2.36:
   fade=min(1,5*u,(2.36-u)*1.4)
   if onset>90 and onset<91:fade*=.76+.23*sin(u*27)
   y=1094-108*u
   rad=419+35*sin(u*3)
   overlay=Image.new('RGB',(540,960))
   od=ImageDraw.Draw(overlay)
   od.arc(((540-rad)/2,(y-87)/2,(540+rad)/2,(y+87)/2),-14,194,fill='#ffad35',width=11)
   for j in range(47):
    a=j*2.4+u*2;rr=rad*(.51+.57*sin(j*13))
    X=270+rr*.5*cos(a);Y=y*.5+(j*62-u*225)%389-264
    b=2+2*sin(11*u+j)
    od.ellipse((X-b,Y-b,X+b,Y+b),'#ffca50')
   halo=overlay.filter(ImageFilter.GaussianBlur(10))
   layer=ImageChops.add(overlay,halo,scale=.59).point(lambda p:p*fade)
   im=ImageChops.screen(im,layer.resize(im.size))
   d=ImageDraw.Draw(im)
 for a,b,words in cues:
  if a<=t<b:
   count=len(words);index=min(count-1,int(count*(t-a)/(b-a)))
   px=86
   while d.textlength(' '.join(words),font=font(px))>929:px-=3
   x=(W-d.textlength(' '.join(words),font=font(px)))/2
   for j,w in enumerate(words):
    d.text((x,1410),w,font=font(px),anchor='ls',fill=gold if j==index else 'white',stroke_width=9,stroke_fill='#251827')
    x+=d.textlength(w+' ',font=font(px))
   break
 if 96.66<=t<98:
  im=im.point(lambda p:p*max(.16,1-(t-96.66)*.83))
 if t>=108.57:
  im=im.point(lambda p:p*(1-min(.92,(t-108.57)*2)))
  d=ImageDraw.Draw(im)
  txt(d,(540,866),'Có những cái ôm',77,'#fff7df',3)
  txt(d,(540,979),'kéo dài hơn cả một đời người.',62,gold,3)
 return im
def encode(n):
 a,b=cut[n-1:n+1]
 proc=sp.Popen([FF,'-y','-v','error','-f','image2pipe','-vcodec','mjpeg','-r','30','-i','-','-i',f'audio/part{n}.wav','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'parts/{n:02d}.mp4'],stdin=sp.PIPE)
 for f in range(a*15,b*15):
  bg=base(f)
  for j in range(2):
   im=effects(bg.copy(),(2*f+j)/30)
   if j==0 and f%15==8:im.resize((270,480)).save(f'review/post{f//15:03d}.jpg',quality=94)
   im.save(proc.stdin,format='JPEG',quality=96,subsampling=0)
 proc.stdin.close()
 if proc.wait():raise RuntimeError(n)
 print('Encoded',n,flush=True)
if __name__=='__main__':
 for arg in sys.argv[1:]:encode(int(arg))
