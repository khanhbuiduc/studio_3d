"""Fail fast before rendering when a dependency or real media is absent."""
import hashlib
import json
import importlib,sys,subprocess,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
os.chdir(root)
errors=[]
def check(label,fn):
    try:print('OK',label,fn())
    except Exception as exc:errors.append(f'{label}: {exc}')
def version(cmd):
    return subprocess.check_output(cmd,stderr=subprocess.STDOUT,text=True).splitlines()[0]
for exe in ('ffmpeg','ffprobe','blender'):
    check(exe,lambda:version([exe,'-v' if exe=='blender' else '-version']))
for package in ('numpy','scipy','soundfile','PIL'):
    check(package,lambda:importlib.import_module(package).__version__)
def check_files():
    if not Path('.git').exists():return 'source export'
    files=subprocess.check_output(['git','ls-files','*.mp4','*.zip'],text=True).splitlines()
    bad=[p for p in files if not Path(p).is_file() or Path(p).stat().st_size<512]
    if bad:raise ValueError('Thiếu dữ liệu LFS. Chạy lại setup.sh. '+str(bad))
    if '--check-hashes' in sys.argv:
        listing = subprocess.check_output(['git', 'lfs', 'ls-files', '--json', '--long'])
        expected = {item['name']: item['oid'] for item in json.loads(listing)['files']}
        changed = []
        for name in files:
            with Path(name).open('rb') as stream:
                digest = hashlib.file_digest(stream, 'sha256').hexdigest()
            if digest != expected.get(name):
                changed.append(name)
        if changed:
            raise ValueError('Khác bản Git LFS, kiểm tra bản dựng lại hoặc tệp hỏng: ' + str(changed))
        return f'{len(files)} tệp khớp SHA-256'
    return len(files)
if '--skip-media' not in sys.argv:check('Git LFS',check_files)
for f in ['Lato-Regular.ttf','Lato-Heavy.ttf']:
    check(f,lambda:importlib.import_module('PIL.ImageFont').truetype(str(root/'assets/fonts'/f),42).getname())
def voice():
    from vieneu import Vieneu
    v=Vieneu(backend='onnx')
    presets={k for _,k in v.list_preset_voices()}
    missing={'Hải Đăng','Thanh Bình','Phạm Tuyên','Thiện Minh','Trúc Ly'}-presets
    if missing:raise ValueError(missing)
    import numpy as np
    test=np.asarray(v.infer('Xin chào.',voice='Hải Đăng'))
    if not test.size or not np.isfinite(test).all() or np.max(np.abs(test))<.001:
        raise ValueError('Không tạo được tiếng nói')
    return f'{len(presets)} giọng, {v.sample_rate} Hz'
if '--core' not in sys.argv:check('VieNeu CPU offline',voice)
if errors:raise SystemExit('\n'.join(errors))
