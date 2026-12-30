import csv,os,subprocess as sp
from PIL import Image
from io import BytesIO
from pathlib import Path
rows=list(csv.reader(open('render/Canh-quay.csv',encoding='utf-8-sig')))[1:]
out=Image.new('RGB',(6*180,5*320))
p=sp.Popen([os.environ['FF'],'-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-r','30','-i','-','-i','render/Doc-thu-V4.m4a','-c:a','copy','-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-crf','17','-preset','veryfast','-movflags','+faststart','render/Doc-thu-V4.mp4'],stdin=sp.PIPE)
for j,row in enumerate(rows):
 im=Image.open(f'boards/{j+1:02d}.png').convert('RGB').resize((720,1280),Image.Resampling.LANCZOS)
 out.paste(im.resize((180,320)),(j%6*180,j//6*320))
 buf=BytesIO();im.save(buf,format='JPEG',quality=96,subsampling=0)
 for i in range(int(row[3])-int(row[2])+1):p.stdin.write(buf.getvalue())
out.save('boards/check.jpg',quality=92)
p.stdin.close()
assert p.wait()==0
