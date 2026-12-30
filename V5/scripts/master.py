"""Conform edited video directly, replacing segmented AAC with uninterrupted score."""
import json,subprocess as sp
from pathlib import Path
import numpy as np,soundfile as sf
from PIL import Image
cache=Path('../.work/v5')
def check(path,n):
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))
 v,a=info['streams']
 assert (v['codec_name'],v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==('h264',1920,1080,'30/1',n),path
 assert a['codec_name']=='aac' and a['channels']==2 and abs(float(a['duration'])-n/30)<.03,path
 print(path,n)
files=sorted(Path('segments').glob('0?-*.mp4'))
assert len(files)==8
for f,s in zip(files,[5,8,8,7,8,7,6,11]):check(f,s*30)
y,r=sf.read('audio/Orbit.flac')
assert r==48000 and y.shape==(r*60,2) and np.max(abs(y))<1
print('dBFS peak, RMS',20*np.log10([np.max(abs(y)),np.mean(y*y)**.5]))
ls=cache/'list.txt';ls.write_text(''.join("file '../../V5/"+str(f)+"'\n" for f in files))
out='final/Aurelia-Born-From-Code.mp4'
def run(*args):sp.run(['ffmpeg','-y','-v','error','-xerror',*args],check=True)
run('-f','concat','-safe','0','-i',ls,'-i','audio/Orbit.flac','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out)
check(out,1800)
sheet=Image.new('RGB',(960,1080))
for j,t in enumerate([.45,4.96,5.04,12.96,13.04,20.96,21.04,27.96,28.04,35.96,36.04,42.96,43.04,48.96,49.04,51,55,58]):
 p=cache/'still.jpg'
 run('-ss',str(t),'-i',out,'-frames:v','1','-vf','scale=320:180',p)
 sheet.paste(Image.open(p),(j%3*320,j//3*180))
sheet.save('final/contact.jpg',quality=94)
run('-ss','56.25','-i',out,'-frames:v','1','-q:v','2','final/cover.jpg')
