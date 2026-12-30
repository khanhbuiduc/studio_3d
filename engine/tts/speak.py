"""Synthesize one project-local voice take using a named preset."""
import argparse
from pathlib import Path
import numpy as np
import soundfile as sf

def speak(text,voice,path):
    from vieneu import Vieneu
    root=Path(__file__).resolve().parents[2]
    path=path.resolve()
    if not path.is_relative_to(root) or path.suffix.lower()!='.wav':
        raise ValueError('Đường dẫn WAV phải nằm trong Studio 3D.')
    if path.exists():raise FileExistsError(f'Đã có {path}. Hãy chọn tên khác.')
    if not text.strip():raise ValueError('Câu thoại trống')
    model=Vieneu(backend='onnx',precision='fp32')
    if voice not in dict(model.list_preset_voices()).values():
        raise ValueError(f'Giọng không tồn tại: {voice}')
    samples=np.asarray(model.infer(text,voice=voice)).squeeze()
    if samples.ndim!=1 or not np.isfinite(samples).all() or not samples.size or abs(samples).max()<.001:
        raise RuntimeError('Tín hiệu thoại không hợp lệ')
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('xb') as stream:sf.write(stream,samples,model.sample_rate,format='WAV')
    print(path,round(len(samples)/model.sample_rate,2),'s')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('text')
    parser.add_argument('output',type=Path)
    parser.add_argument('--voice',default='Hải Đăng')
    args=parser.parse_args()
    speak(args.text,args.voice,args.output)
