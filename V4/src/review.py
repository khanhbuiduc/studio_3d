import csv,json,base64
from pathlib import Path
d=Path('render')
table=list(csv.reader((d/'Canh-quay.csv').open(encoding='utf-8-sig')))[1:]
shots=[dict(part=int(r[0]),id=int(r[1]),at=float(r[4]),end=float(r[5]),role=r[6],line=r[7],act=r[10],sound=r[11]) for r in table]
assert shots[0]['at']==0 and all(a['end']==b['at'] for a,b in zip(shots,shots[1:]))
source=Path('src/player.html').read_text()
(d/'Duyet-kich-ban.html').write_text(source.replace('@@DATA@@',json.dumps(shots,ensure_ascii=False)).replace('@@AUDIO@@',base64.b64encode((d/'Doc-thu-V4.m4a').read_bytes()).decode()))
