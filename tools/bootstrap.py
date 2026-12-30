"""Fetch pinned Linux tools into the checkout. No system package changes."""
from pathlib import Path
import base64,hashlib,shutil,subprocess,tarfile,zipfile,os,sys,tempfile
ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'.runtime'
BIN=R/'bin'
BIN.mkdir(exist_ok=True,parents=True)
def fetch(url,checksum):
    archive=R/url.split('/')[-1]
    algo='sha512' if len(checksum)==128 else 'sha256'
    def verified(path):
        h=hashlib.new(algo)
        with path.open('rb') as stream:
            for data in iter(lambda:stream.read(2**20),b''):h.update(data)
        return h.hexdigest()==checksum
    if archive.exists() and verified(archive):return archive
    tmp=archive.with_suffix('.part')
    print('Downloading',archive.name,flush=True)
    subprocess.run(['curl','--proto','=https','--proto-redir','=https','-fsSL','--retry','3','-o',str(tmp),url],check=True)
    if not verified(tmp):raise SystemExit('Checksum mismatch: '+archive.name)
    tmp.replace(archive)
    return archive
def install(key,url,sha,source,commands):
    dst=R/key
    if not dst.exists():
        file=fetch(url,sha)
        with tempfile.TemporaryDirectory(dir=R) as scratch:
            if file.suffix=='.whl':
                with zipfile.ZipFile(file) as z:z.extractall(scratch)
            else:
                with tarfile.open(file) as t:t.extractall(scratch,filter='data')
            loc=Path(scratch)/source
            for exe in commands:(loc/exe).chmod(0o755)
            loc.rename(dst)
    for exe in commands:
        link=BIN/exe
        if not link.exists():link.symlink_to(Path('..')/key/exe)
def main():
    install('uv-0.13.0','https://files.pythonhosted.org/packages/c3/75/1901383808ba0d421f32060ba0e9884169b685a722e1af5d87fdd4225ba6/uv-0.13.0-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl','52c7da0fd9056d9551124777ec77de53f0df7017daf8f98a19e947b7837416ed','uv-0.13.0.data/scripts',['uv'])
    install('media-4.0.542','https://registry.npmjs.org/@remotion/compositor-linux-x64-gnu/-/compositor-linux-x64-gnu-4.0.542.tgz',base64.b64decode('9M/6vpjIMH4y+sNzLNDFVgc638vRLAHtdO91pp6J1cUAQ7Wxmtme/VBCbgsnb5oqSyhDCJ+6l4ze1wmAUZFHfA==').hex(),'package',['ffmpeg','ffprobe'])
    if not shutil.which('git-lfs') and (ROOT/'.git').exists():
        install('lfs-3.6.1','https://github.com/git-lfs/git-lfs/releases/download/v3.6.1/git-lfs-linux-amd64-v3.6.1.tar.gz','2138d2e405a12f1a088272e06790b76699b79cb90d0317b77aafaf35de908d76','git-lfs-3.6.1',['git-lfs'])
    if '--system-blender' not in sys.argv:
        install('blender-5.3.0','https://download.blender.org/release/Blender5.3/blender-5.3.0-linux-x64.tar.xz','dacb8264197a3f7fda6001285a5a506fc97ee943881261c2c3bd63c882f22e05','blender-5.3.0-linux-x64',['blender'])
if __name__=='__main__':main()
