"""Validate, scaffold or render a self-contained Studio project."""
import argparse,json,math,os,re,shutil,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from engine.editing.compose import compose,mix
ASSETS=ROOT/'assets'
INDEX=json.loads((ASSETS/'library.json').read_text())
POSES=json.loads((ASSETS/'animations/poses.json').read_text())

def require(ok,msg):
    if not ok:raise ValueError(msg)
def vec(v):
    return isinstance(v,list) and len(v)==3 and all(type(n) in (int,float) and math.isfinite(n) for n in v)
def validate(plan):
    require(plan.get('fps') in (15,30),'fps phải là 15 hoặc 30')
    require(plan.get('width') in (270,540,720,1080),'Chiều rộng không hỗ trợ')
    require(plan.get('shots'),'Chưa có cảnh')
    if plan.get('music'):require(plan['music'] in {p.stem for p in (ASSETS/'music').glob('*.wav')},'Nhạc không tồn tại')
    effects={p.stem for p in (ASSETS/'sfx').glob('*.wav')}
    for i,s in enumerate(plan['shots'],1):
        require(type(s.get('frames')) is int and s['frames']>0,f'Cảnh {i}: số khung sai')
        require(INDEX.get(s.get('set'),{}).get('category')=='environments',f'Cảnh {i}: sai bối cảnh')
        require(vec(s.get('camera')) and vec(s.get('target')) and vec(s.get('to',s['camera'])) and s['camera']!=s['target'],f'Cảnh {i}: camera không hợp lệ')
        if s.get('voice'):require(s.get('text','').strip(),f'Cảnh {i}: thiếu thoại')
        for a in s['actors']:
            require(INDEX.get(a.get('id'),{}).get('category')=='characters',f'Cảnh {i}: sai nhân vật')
            require(-1<=a.get('mood',0)<=1,'mood phải từ -1 đến 1')
            require(a.get('motion') in POSES and vec(a.get('at')) and vec(a.get('to',a['at'])),f'Cảnh {i}: kiểm tra vị trí và động tác')
        for sec,name in s.get('effects',[]):
            require(name in effects and 0<=sec<s['frames']/plan['fps'],f'Cảnh {i}: hiệu ứng sai')
    return sum(x['frames'] for x in plan['shots'])/plan['fps']

def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['new','validate','render','scene'])
    p.add_argument('name')
    p.add_argument('--no-voice',action='store_true')
    args=p.parse_args()
    require(re.fullmatch('[a-zA-Z0-9_-]+',args.name),'Dùng chữ, số, _ và - cho tên dự án')
    project=ROOT/'projects'/args.name
    require(project.resolve().is_relative_to(ROOT/'projects'),'Thư mục nằm ngoài projects')
    story=project/'story.json'
    if args.action=='new':
        project.mkdir(exist_ok=False)
        shutil.copyfile(ROOT/'projects/welcome/story.json',story)
        print(story);return
    plan=json.loads(story.read_text())
    print('Thời lượng:',validate(plan),'s',flush=True)
    if args.action=='validate':return
    dest=Path(tempfile.mkdtemp(prefix=args.name+'-',dir=ROOT/'.work'))
    print('Thư mục:',dest,flush=True)
    for i,s in enumerate(plan['shots']):
        if args.no_voice:s.pop('voice',None)
        if s.get('voice'):
            from engine.tts.speak import speak
            speak(s['text'],s['voice'],dest/f'{i}.wav')
    mix(plan,dest)
    inp=dest/'story.json'
    inp.write_text(json.dumps(plan,ensure_ascii=False,indent=2))
    def blender(*cmd):
        with (dest/'blender.log').open('a') as f:
            result=subprocess.run(['blender','-b','--factory-startup','-noaudio','--disable-autoexec','--python-exit-code','1',*cmd],stdout=f,stderr=f,env=dict(os.environ,PULSE_SERVER='unix:/nonexistent'))
        if result.returncode:raise RuntimeError((dest/'blender.log').read_text()[-1200:])
    blender('-P',str(ROOT/'engine/rendering/shot.py'),'--',str(inp),str(dest))
    if args.action=='scene':return
    (dest/'frames').mkdir()
    blender(str(dest/'scene.blend'),'-o',str(dest/'frames')+'/', '-F','JPEG','-a','--python-expr','import os;os._exit(0)')
    compose(plan,dest)
if __name__=='__main__':main()
