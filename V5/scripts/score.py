"""Stellar pulse in F# minor, 120 bpm."""
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
R=48000
rng=np.random.default_rng(53)
mix=np.zeros((60*R,2))
def add(s,y,p=0):
 i=int(s*R);y=y[:len(mix)-i]
 mix[i:i+len(y)]+=y[:,None]*np.sqrt([1-p,1+p])
def clock(d):return np.arange(int(d*R))/R
def note(s,m,d,g,style='keys',p=0):
 t=clock(d);a=2*np.pi*440*2**((m-69)/12)*t
 env=np.minimum(1,(d-t)*16)*np.minimum(1,t*120)
 if style=='pad':
  y=sum(np.sin(a*(1+j*.004))+.22*np.sin(2*a*(1+j*.004)) for j in [-1,0,1])/3
  env*=np.minimum(t*2,1)*(.65-.27*np.cos(t*4*np.pi))
 elif style=='bass':y=np.sin(a)+.26*np.sin(2*a)+.19*np.sin(3*a)
 else:
  y=np.sin(a+.81*np.sin(a*2.003)*np.exp(-t*11))+.31*np.sin(2.006*a)+.16*np.sin(3*a)
  env*=np.exp(-4.4*t)
 add(s,g*y*env,p)
def air(s,d,g,lo,rev=False):
 t=clock(d);y=sosfilt(butter(2,lo,fs=R,btype='high',output='sos'),rng.normal(size=len(t)))
 add(s,g*y*((t/d)**3 if rev else np.exp(-6*t/d)),rng.uniform(-.55,.55))
for b in range(30):
 s=b*2;root,ch=[(42,[57,61,64,68]),(38,[54,57,61,64]),(45,[57,61,64,71]),(40,[56,59,64,66])][b%4]
 if b==29:root,ch=42,[57,61,66,68]
 for i,m in enumerate(ch):
  note(s,m,2.33,.081,'pad',(-1)**i*.55)
  note(s+.041*i,m+12,1.7,.093,p=i*.35-.56)
 for j in range(8):
  u=s+.25*j
  if b<29 and b not in (18,19,23):
   note(u,ch[[0,2,1,3,2,1,3,1][j]]+(12 if j%3 else 0),.56,.094,p=.7*(-1)**j)
  if b in (18,19,23,29):continue
  if j%2:air(u,.164,.073,8700)
  else:
   t=clock(.415);add(u,.57*np.sin(2*np.pi*(49*t-2.75*np.exp(-t*41)))*np.exp(-8*t))
   note(u+.09,root-12,.39,.27,'bass')
   if j%4==2:air(u,.185,.157,1530);air(u+.017,.17,.079,2100)
  if 3<b<18 or 23<b<29:air(u+.125,.056,.038,6700)
 if b in (5,6,7,8,12,13,14,15,20,21,24,25,26,27,28):
  for j,m in enumerate([2,3,1,2] if b%2 else [3,2,1,0]):
   note(s+[0,.375,.75,1.5][j],ch[m]+12,.95,.154)
for s in [0,5,13,21,28,36,43,49,55]:
 if s:air(s-1,1,.112,700,True)
 air(s,1.7,.102,2900)
 for j in range(3):note(s+j*.082,85+j*5,1.7,.065,p=j*.6-.6)
 if s<49:
  for j in range(21):air(s+.09*j,.029,.043,3100)
for d,g in [(.375,.17),(.75,.096),(.043,.075)]:
 i=int(R*d);mix[i:]+=g*mix[:-i,::-1]
mix[-R:]*=np.linspace(1,0,R)[:,None]
sf.write('audio/Orbit.flac',.91*np.tanh(mix*1.68),R)
