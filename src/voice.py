from vieneu import Vieneu
import soundfile as sf
v=Vieneu(backend="onnx")
for i,line in enumerate(["Đêm giao thừa, An chạy ào vào nhà.","Mẹ ơi, con nhớ mẹ quá!","Lần đầu tiên sau ba năm, mẹ đã về kịp đón Tết."]):
 a=v.infer(line,voice="Hải Đăng")
 print(i,len(a)/v.sample_rate)
 sf.write(f"audio/{i}.wav",a,v.sample_rate)
