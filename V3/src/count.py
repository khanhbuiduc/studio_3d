from vieneu import Vieneu
import soundfile as sf
v=Vieneu(backend='onnx')
for i,w in enumerate(['Ba!','Hai!','Một!']):
 a=v.infer(w,voice='Hải Đăng')
 print(w,len(a)/v.sample_rate,flush=True)
 sf.write(f'audio/count{i}.wav',a,v.sample_rate)
