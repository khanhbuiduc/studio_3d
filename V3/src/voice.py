from vieneu import Vieneu
import soundfile as sf
v=Vieneu(backend='onnx')
for l in open('story.txt'):
 t,text=l.strip().split('|')
 a=v.infer(text,voice='Hải Đăng')
 print(t,len(a)/v.sample_rate,flush=True)
 sf.write('audio/'+t+'.wav',a,v.sample_rate)
