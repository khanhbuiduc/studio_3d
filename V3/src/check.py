import json,subprocess as sp,os
from pathlib import Path
probe=Path(os.environ['FF']).with_name('ffprobe')
dur=[15,13,17,18,17,18,12,110]
report={}
for path,seconds in zip([Path(f'parts/{i:02d}.mp4') for i in range(1,8)]+[Path('render/Nguoi-cuoi-cung-ban-om-V3.mp4')],dur):
 data=json.loads(sp.check_output([probe,'-v','error','-show_streams','-of','json',str(path)]))
 v,a=data['streams']
 print(path,v['nb_frames'],v['duration'],a['duration'])
 assert (v['width'],v['height'],int(v['nb_frames']))==(1080,1920,seconds*30)
 assert abs(float(v['duration'])-seconds)<.04 and abs(float(a['duration'])-seconds)<.04
 report[str(path)]={'video':v['duration'],'audio':a['duration'],'frames':v['nb_frames']}
json.dump(report,open('review/verification.json','w'),indent=2)
