import json
import numpy as np,soundfile as sf,subprocess as sp,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from pathlib import Path
from time import sleep
sr=48000
track=np.zeros(sr*15)
rng=np.random.default_rng(3)
def tone(start,note,amp,dur=2,step=False):
 i=round(start*sr)
 t=np.arange(min(len(track)-i,int(dur*sr)))/sr
 w=2*np.pi*440*2**((note-69)/12)*t
 a=np.sin(w)+.27*np.sin(2.003*w)+.13*np.sin(3.004*w)
 if step:a=np.sin(w*(1.2-2*t))+.24*rng.normal(size=t.size)
 track[i:i+len(t)]+=amp*a*np.minimum(t*170,1)*np.exp(-5*t/dur)
for j,chord in enumerate([(50,57,66,69),(45,52,64,69),(47,54,62,66),(43,50,59,62),(50,57,66,69),(43,50,62,67),(45,52,61,64),(50,57,62,66)]):
 for k,index in enumerate([0,1,2,3,2,1]):
  tone(j*1.875+k*.3125,chord[index],.049,2.4)
 for k,index in enumerate([3,2]):
  tone(j*1.875+k*.9375,chord[index]+12,.028,2.6)
for k in range(19):tone(.01+k*.25,39+k%2,.075,.15,True)
captions=[]
for j,cue in enumerate(json.load(open('story.json'))['voices']):
 start,words=cue['start'],cue['text']
 a,hz=sf.read('audio/%d.wav'%j)
 assert hz==sr
 a=a.squeeze()*.69/max(abs(a))
 i=int(start*sr)
 for delay,g in [(0,1),(4330,.08),(8900,.04)]:track[i+delay:i+delay+len(a)]+=a*g
 n=sum(len(w.split()) for w in words);p=0
 for w in words:
  end=p+len(w.split())
  captions.append((start+len(a)/sr*p/n,start+len(a)/sr*end/n+(.29 if end==n else 0),w))
  p=end
track[-sr:]*=np.linspace(1,0,sr)
sf.write('audio/mix.wav',track,sr)
ff=os.environ.get('FFMPEG',str(Path.home()/'Documents/OpenChatCut/node_modules/@remotion/compositor-linux-x64-gnu/ffmpeg'))
proc=sp.Popen([ff,'-y','-v','error','-f','image2pipe','-vcodec','mjpeg','-r','30','-i','-','-i','audio/mix.wav','-c:v','libx264','-threads','3','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','render/Ve-kip-don-Tet-V2.mp4'],stdin=sp.PIPE)
font=ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-Heavy.ttf',86)
Y,X=np.mgrid[-1:1:192j,-1:1:108j]
mask=Image.fromarray(np.uint8(255-17*X**2-16*Y**2)).resize((1080,1920)).convert('RGB')
grade=[min(255,int((i/255)**.94*peak+base)) for peak,base in [(260,1),(256,2),(253,6)] for i in range(256)]
for f in range(1,451):
 path=Path('frames/%04d.jpg'%f)
 for attempt in range(600):
  try:
   if not path.exists():sleep(.35);continue
   with path.open('rb') as fh:
    fh.seek(-2,2)
    if fh.read()!=bytes([255,217]):sleep(.2);continue
   im=Image.open(path).convert('RGB')
   assert im.size==(1080,1920)
   break
  except (OSError,ValueError,SyntaxError):sleep(1)
 else:raise RuntimeError(path)
 im=ImageChops.multiply(im.point(grade),mask)
 glow=im.resize((72,128)).point([max(0,(i-160)*.83) for i in range(256)]*3).filter(ImageFilter.GaussianBlur(3))
 im=ImageChops.screen(im,glow.resize(im.size))
 t=(f-1)/30
 for a,b,w in captions:
  if a<=t<b:
   draw=ImageDraw.Draw(im)
   words=w.split()
   n=min(len(words)-1,int((t-a)/(b-a)*len(words)))
   x=(1080-draw.textlength(w,font=font))/2
   for k,word in enumerate(words):
    draw.text((x,1372),word,font=font,anchor='ls',stroke_width=9,stroke_fill='#251622',fill='#ffdc68' if k==n else 'white')
    x+=draw.textlength(word+' ',font=font)
 if f>435:im=Image.blend(Image.new('RGB',im.size,'#130f21'),im,(450-f)/15)
 if f in (33,87,109,131,173,195,252,285,335,419):im.save('review/f%04d.jpg'%f,quality=95)
 im.save(proc.stdin,format='JPEG',quality=97,subsampling=0)
proc.stdin.close()
assert proc.wait()==0
