"""Prepare an isolated snapshot cache for the CPU voice engine."""
import hashlib,json,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'models'
for repo,spec in json.loads((root/'manifest.json').read_text()).items():
    cache=root/'cache/hub'/('models--'+repo.replace('/','--'))
    revision=spec['revision']
    for name,sha in spec['files'].items():
        dest=cache/'snapshots'/revision/name
        dest.parent.mkdir(exist_ok=True,parents=True)
        def valid(path):
            if not path.is_file():return False
            with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()==sha
        if valid(dest):continue
        tmp=dest.with_suffix('.partial')
        print('Model:',repo,name,flush=True)
        subprocess.run(['curl','--proto','=https','--proto-redir','=https','--retry','3','-fsSL',f'https://huggingface.co/{repo}/resolve/{revision}/{name}','-o',str(tmp)],check=True)
        if not valid(tmp):raise SystemExit('Invalid model checksum: '+name)
        tmp.replace(dest)
    (cache/'refs').mkdir(exist_ok=True)
    (cache/'refs/main').write_text(revision)
