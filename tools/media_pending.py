"""Exit successfully if this checkout still contains Git LFS pointers."""
from pathlib import Path
import subprocess,sys
names=subprocess.check_output(['git','ls-files','-z','*.mp4','*.zip']).decode().split('\0')
for name in filter(None,names):
    path=Path(name)
    if not path.exists():
        sys.exit(0)
    if path.is_file() and path.stat().st_size<512 and path.read_bytes().startswith(b'version https://git-lfs.github.com/spec/v1'):
        sys.exit(0)
sys.exit(1)
