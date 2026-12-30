import os,subprocess as sp,json
from pathlib import Path
import numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2]
ASSETS=ROOT/'assets'
SR=48000

def read(path):
    a,sr=sf.read(path,dtype='float32')
    if sr!=SR or a.ndim!=1:raise ValueError(f'Expected mono 48 kHz: {path}')
    return a

def mix(plan,dest):
    per=SR//plan['fps']
    result=np.zeros(sum(s['frames'] for s in plan['shots'])*per,dtype='float32')
    if plan.get('music'):
        result+=np.resize(read(ASSETS/'music'/(plan['music']+'.wav')),result.size)*.105
    cursor=0
    for i,shot in enumerate(plan['shots']):
        span=shot['frames']*per
        for offset,name in shot.get('effects',[]):
            start=cursor+round(offset*SR)
            a=read(ASSETS/'sfx'/(name+'.wav'))[:len(result)-start]
            result[start:start+len(a)]+=.18*a
        if shot.get('voice'):
            a=read(dest/f'{i}.wav')
            if len(a)>span:raise ValueError(f'Câu {i+1} dài {len(a)/SR:.2f}s, cần tăng frames')
            result[cursor:cursor+len(a)]+=.68*a/max(.01,abs(a).max())
        cursor+=span
    result[-min(result.size,12000):]*=np.linspace(1,0,min(result.size,12000))
    sf.write(dest/'mix.wav',result/max(1.,abs(result).max()/.91),SR)

def compose(plan,dest):
    fps=plan['fps']
    ff=os.environ['FF']
    w=plan['width']
    temp=dest/'preview.tmp.mp4'
    command=[ff,'-nostdin','-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-r',str(fps),'-i','-','-i',str(dest/'mix.wav'),'-c:v','libx264','-preset','fast','-crf','17','-r','30','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(temp)]
    frame=1
    with sp.Popen(command,stdin=sp.PIPE) as encoder:
        for shot in plan['shots']:
            text=shot.get('text','').strip()
            px=w//13
            while True:
                font=ImageFont.truetype(str(ASSETS/'fonts/Lato-Heavy.ttf'),px)
                if font.getlength(text)<w*.91:break
                px-=1
                if px<10:raise ValueError('Phụ đề quá dài')
            for _ in range(shot['frames']):
                with Image.open(dest/'frames'/f'{frame:04d}.jpg') as im:
                    im=im.convert('RGB')
                    ImageDraw.Draw(im).text((w//2,int(im.height*.76)),text,font=font,anchor='mm',fill='#ffebac',stroke_width=max(1,px//12),stroke_fill='#171927')
                    im.save(encoder.stdin,format='JPEG',quality=97)
                frame+=1
    if encoder.returncode:raise RuntimeError('Encoding failed')
    probe=Path(ff).with_name('ffprobe')
    streams=json.loads(sp.check_output([probe,'-v','error','-show_streams','-of','json',temp]))['streams']
    v,a=streams
    if int(v['nb_frames'])!=(frame-1)*30//fps or abs(float(v['duration'])-float(a['duration']))>.04:
        raise ValueError('Frame count or A/V duration mismatch')
    temp.replace(dest/'preview.mp4')
    print(dest/'preview.mp4',v['nb_frames'],'frames',a['duration'],'s')
