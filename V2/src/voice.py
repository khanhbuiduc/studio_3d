from vieneu import Vieneu
import soundfile as sf,json
v=Vieneu(backend="onnx")
for i,line in enumerate(json.load(open('story.json'))['voices']):
 sf.write(f"audio/{i}.wav",v.infer(' '.join(line['text']),voice=line['speaker']),v.sample_rate)
