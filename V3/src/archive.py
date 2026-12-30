from pathlib import Path
import zipfile
path=Path('render/V3-studio.zip')
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for pattern in ['README.md','story.txt','Kich-ban.md','src/*.py','src/*.sh','env.sh','check.sh','rebuild.sh','review/decode.log','review/audit.json','review/test-repair.log','audio/*.wav','audio/*.json','scene/*.blend','render/*.jpg','render/*.srt','review/verification.json']:
  for p in Path('.').glob(pattern):z.write(p,'V3/'+str(p))
with zipfile.ZipFile(path) as z:assert z.testzip() is None
