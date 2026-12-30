import zipfile
from pathlib import Path
with zipfile.ZipFile('V4-preproduction.zip','w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
 for pat in ['src/*.*','render/*.wav','render/*.m4a','render/*.csv','render/*.mp4','render/*.srt','render/*.html','audio/*.txt','audio/*.wav','*.md','*.blend','*.sh','story.tsv']:
  for p in Path('.').glob(pat):z.write(p,'V4/'+str(p))
with zipfile.ZipFile('V4-preproduction.zip') as z:assert z.testzip()==None
