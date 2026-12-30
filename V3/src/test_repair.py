"""Test two invalid frames against an isolated copy of a Blender scene."""
import audit,sys,os,shutil,tempfile
from pathlib import Path
base=Path.cwd()
with tempfile.TemporaryDirectory(dir=base/'review') as tmp:
 try:
  os.chdir(tmp)
  Path('scene').mkdir()
  Path('frames').mkdir()
  shutil.copy(base/'scene/Part-01.blend','scene')
  good=Path('frames/0002.jpg')
  shutil.copy(base/good,good)
  original=good.read_bytes()
  bad=Path('frames/0003.jpg')
  bad.write_bytes(b'not a frame')
  assert audit.scan('frames',1,1,3)==[1,3]
  sys.argv+=['--repair-frames','--pixels']
  assert audit.scan('frames',1,1,3)==[]
  sys.argv.remove('--repair-frames')
  assert audit.scan('frames',1,1,3)==[]
  assert good.read_bytes()==original
  assert next(Path('review').glob('repair-*/old-0003.jpg')).read_bytes()==b'not a frame'
  print('OK')
 finally:os.chdir(base)
