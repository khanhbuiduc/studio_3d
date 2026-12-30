"""Check the V3 media tree. Repair mode renders only missing or damaged images."""
import json,os,subprocess as sp,sys,shutil,datetime as dt
from pathlib import Path
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
import soundfile as sf
root=Path(__file__).resolve().parents[1]
os.chdir(root)
ff=Path(os.environ['FF'])
probe=ff.with_name('ffprobe')
cuts=[0,15,28,45,63,80,98,110]
def media(path,secs,width):
 meta=sp.run([probe,'-v','error','-show_streams','-of','json',str(path)],capture_output=True,text=True)
 if meta.returncode:return 'Không đọc được MP4'
 try:
  streams=json.loads(meta.stdout)['streams']
  v=next(t for t in streams if t['codec_type']=='video')
  a=next(t for t in streams if t['codec_type']=='audio')
  if (v['width'],v['height'])!=(width,width*16//9):return 'Sai độ phân giải'
  if int(v['nb_frames'])!=secs*30 or v['avg_frame_rate']!='30/1':return 'Sai số khung hoặc tốc độ'
  if any(abs(float(t['duration'])-secs)>.034 for t in [v,a]):return 'Sai độ dài hình hoặc tiếng'
  if '--decode' in sys.argv:
   test=sp.run([ff,'-nostdin','-v','error','-xerror','-threads','4','-i',str(path),'-vf','scale=36:64','-c:v','libx264','-preset','ultrafast','-threads','1','-c:a','pcm_s16le','-f','null','-'],capture_output=True)
   if test.returncode:return test.stderr.decode(errors='replace')[:200]
 except (KeyError,ValueError,StopIteration):return 'Thiếu siêu dữ liệu'
 return None
def frame_error(path):
 try:
  with open(path,'rb') as f:
   f.seek(-2,2)
   if f.read()!=b'\xff\xd9':return True
  with Image.open(path) as im:
   if im.size!=(1080,1920) or im.format!='JPEG':return True
   if '--pixels' in sys.argv:im.load()
 except (OSError,ValueError,SyntaxError):return True
 return False
def scan(folder,n,start,end):
 paths=[Path(folder)/f'{i:04d}.jpg' for i in range(start,end+1)]
 with ThreadPoolExecutor(max_workers=3) as pool:
  bad=[i for i,e in enumerate(pool.map(frame_error,paths),start) if e]
 if bad and '--repair-frames' in sys.argv:
  scene='Clean' if folder=='clean' else f'Part-{n:02d}'
  if not Path(f'scene/{scene}.blend').is_file():raise RuntimeError('Thiếu cảnh '+scene)
  batch=Path('review')/('repair-'+dt.datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
  batch.mkdir(parents=True)
  spans=[]
  for i in bad:
   if not spans or i>spans[-1][-1]+1:spans.append([i])
   else:spans[-1].append(i)
  frames=','.join(str(s[0]) if len(s)==1 else f'{s[0]}..{s[-1]}' for s in spans)
  with (batch/'render.log').open('w') as log:
   sp.run(['blender','-b','--factory-startup','-noaudio',f'scene/{scene}.blend','-o',str(batch.resolve())+'/','-F','JPEG','-f',frames,'--python-expr','import os;os._exit(0)'],env=dict(os.environ,PULSE_SERVER='unix:/nonexistent'),stdout=log,stderr=log,check=True)
  for i in bad:
   target=paths[i-start];new=batch/target.name
   if frame_error(new):raise RuntimeError('Ảnh thay thế không hợp lệ '+str(new))
   target.parent.mkdir(exist_ok=True)
   if target.exists():shutil.copy2(target,batch/('old-'+target.name))
   new.replace(target)
  print('Đã sửa',len(bad),'ảnh. Xuất lại phần',n,'để cập nhật video.')
  return []
 return bad
def audit():
 result={'images':{},'issues':{},'checked':[]}
 def check(path,error):
  result['checked'].append(str(path))
  if error:result['issues'][str(path)]=error
 for i,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
  name=Path(f'parts/{i:02d}.mp4')
  check(name,media(name,b-a,1080))
  scene=Path(f'scene/Part-{i:02d}.blend')
  check(scene,None if scene.is_file() and scene.stat().st_size>1024 else 'Thiếu cảnh')
  if '--outputs-only' not in sys.argv:
   bad=scan('frames',i,a*15+1,b*15)
   result['images'][str(i)]=(b-a)*15-len(bad)
   if bad:result['issues'][f'frames-{i}']=bad
 if '--outputs-only' not in sys.argv:
  bad=scan('clean',7,1516,1650)
  result['images']['clean']=135-len(bad)
  if bad:result['issues']['clean']=bad
 for name,width in [('Nguoi-cuoi-cung-ban-om-V3',1080),('V3-mobile',720)]:
  path=Path('render')/(name+'.mp4')
  check(path,media(path,110,width))
 for path,secs in [('audio/score.wav',110)]+[(f'audio/part{i+1}.wav',b-a) for i,(a,b) in enumerate(zip(cuts,cuts[1:]))]:
  try:
   h=sf.info(path)
   ok=h.channels==2 and h.samplerate==48000 and h.frames==secs*48000
  except (RuntimeError,OSError):ok=False
  check(path,None if ok else 'Sai đường tiếng')
 report=Path('review/audit.json')
 report.parent.mkdir(exist_ok=True)
 report.write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print('Số tệp chính đã kiểm tra',len(result['checked']))
 print('Số ảnh hợp lệ',sum(result['images'].values()))
 print('Lỗi',json.dumps(result['issues'],ensure_ascii=False)[:700])
 return int(bool(result['issues']))
if __name__=='__main__':sys.exit(audit())
