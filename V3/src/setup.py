import sys,json
sys.path.insert(0,str(root/'src'))
import rig
N=int(sys.argv[sys.argv.index('--')+1])
clean="clean" in sys.argv
bounds=[0,15,28,45,63,80,98,110]
start,end=bounds[N-1:N+1]
r.fps=15
s.frame_start=start*15+1;s.frame_end=end*15
r.filepath='//../frames/'
s.display.matcap_ssao_samples=6
def prop(*args):return obj(room,*args)
def actor(kind):
 m=kind in 'MG'
 p=group(dict(A='An',M='Mẹ',N='Nam',P='Pizza',D='Bác sĩ',G='Mẹ • ký ức')[kind])
 shirt=dict(A=pine,M=red,N='3495e6',P=cream,D='f5ffff',G='ffd597')[kind]
 hair=dict(A='492229',M='693028',N='f57622',P=dark,D='89879a',G='ffb96c')[kind]
