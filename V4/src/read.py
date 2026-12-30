from pathlib import Path
import json,hashlib,soundfile as sf
from vieneu import Vieneu
voices={'Kể':'Thiện Minh','Nam':'Hải Đăng','Giao':'Phạm Tuyên','Bố':'Thanh Bình','Bé':'Trúc Ly'}
v=Vieneu(backend='onnx')
rows=[row.strip().split('|') for row in open('story.tsv')]
for i,(start,role,text,_,_) in enumerate(rows):
 if not text:continue
 path=Path('audio')/f'{i:02}.wav'
 key=hashlib.sha256((text+voices[role]).encode()).hexdigest()
 tag=path.with_suffix('.txt')
 if not path.exists() or not tag.exists() or tag.read_text()!=key:
  a=v.infer(text,voice=voices[role])
  sf.write(path,a,v.sample_rate)
  tag.write_text(key)
 print(i,role,sf.info(path).duration,round(float(rows[i+1][0])-float(start),2),flush=True)
