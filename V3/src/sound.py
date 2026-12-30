import numpy as np, soundfile as sf,json
from scipy.signal import butter,sosfilt
sr=48000
size=110*sr
rng=np.random.default_rng(63)
mix=np.zeros((size,2),'f')
def add(start,w,pan=0):
 i=int(start*sr);w=w[:size-i]
 mix[i:i+len(w),0]+=w*(1-pan)
 mix[i:i+len(w),1]+=w*(1+pan)
def tone(x,hz,d,v,pan=0,end=None,decay=5,attack=.008):
 t=np.arange(round(d*sr))/sr
 phase=2*np.pi*t*(hz+.5*((end or hz)-hz)*t/d)
 vol=np.minimum(1,t/attack)*np.minimum(1,(d-t)*30)*np.exp(-decay*t/d)
 add(x,vol*v*(np.sin(phase)+.19*np.sin(phase*2.002)+.055*np.sin(phase*3.01)),pan)
def noise(x,d,v,hz,decay=5):
 t=np.arange(round(d*sr))/sr
 w=sosfilt(butter(3,hz,fs=sr,output='sos'),rng.normal(size=len(t)))
 add(x,v*w*np.exp(-decay*t/d)*np.minimum(t*70,1)*np.minimum((d-t)*11,1))
def bell(x,n,v=.032,d=2.3,p=0):
 hz=440*2**((n-69)/12)
 tone(x,hz,d,v,p)
 tone(x,hz*2.71,d*.36,v*.14,-p)
 tone(x+.18,hz,d*.81,v*.21,-p)
progress=[[50,57,62,66],[45,52,61,64],[47,54,59,62],[43,50,59,62],[40,47,55,59],[45,52,57,61]]
for a,b,step,seq in [(0,15,.375,[0,1,2,3,0]),(15,28,.27,[3,1,0,1,3,0]),(28,45,.52,[2,3,4,5,2]),(48,63,.31,[0,3,1,2,3,0]),(64,87,.72,[2,4,3,5]),(90,94,.49,[0]),(99,110,.52,[3,1,0])]:
 for j,x in enumerate(np.arange(a,b-.35,step)):
  ch=progress[seq[(j//8)%len(seq)]]
  n=ch[[0,1,2,3,1,2,3,2][j%8]]
  bell(x,n,.039 if j%4==0 else .025,step*5.1,(-1)**j*.27)
  if j%8==0:
   for note in ch[:3]:tone(x,440*2**((note-69)/12),step*8,.018,attack=.32,decay=2.2)
  if j%4==2:bell(x,ch[3]+12,.022,step*5,.36)
for a in [0,45,87]:
 for j in range(3):
  tone(a+j,1130,.098,.049);noise(a+j,.064,.1,4200)
for x in [6.42,18.66,48.48,90.69,101.54]:
 for j in range(7):bell(x+j*.072,[74,78,81,86,90,93,98][j],.039,1.61,(j-3)/7)
for j in range(12):tone(3+.24*j,121,.15,.073,end=53)
tone(17.86,884,.42,.05,end=179)
noise(18.78,.5,.21,740)
for j in range(11):noise(24+.34*j,.25,.022,8200)
noise(57,3,.022,8600,.42)
for x in (1.4,3.82,6.8,105.26,106.53,108.25):
 noise(x,.94,.24,440);tone(x,91,.96,.092,end=39)
 for j in range(14):noise(x+.08+j*.027,.09,.035,4100)
for n in [74,81,86,93]:bell(65+(n-74)*.006,n,.066,.61)
noise(65,.18,.13,7000)
for j in range(28):tone(66+j*.993,936,.124,.019,decay=1)
mix[int(93.5*sr):94*sr]*=np.linspace(1,0,sr//2)[:,None]
mix[94*sr:98*sr]=0
cues=[]
def voice(x,file,text):
 w,h=sf.read('audio/'+file+'.wav')
 assert h==sr
 w=w*.64/np.max(abs(w))
 add(x,w);add(x+.11,w*.05,-.24);add(x+.174,w*.034,.22)
 words=text.split();n=len(words)
 for j in range(0,n,3):
  block=words[j:j+3]
  t=x+len(w)/sr*j/n
  end=x+len(w)/sr*(j+len(block))/n
  if j+len(block)==n:end+=.19
  cues.append((t,end,block))
for line in open('story.txt'):
 stamp,text=line.strip().split('|');x=int(stamp)
 if x in (45,87):
  for j,word in enumerate(['Ba…','Hai…','Một!']):voice(x+j+.09,'count'+str(j),word)
 else:voice(x+.11,stamp,text)
json.dump(cues,open('audio/cues.json','w'),ensure_ascii=False)
mix[-sr:]*=np.linspace(1,0,sr)[:,None]
mix*=.91/np.abs(mix).max()
sf.write('audio/score.wav',mix,sr)
cut=[0,15,28,45,63,80,98,110]
for i,(a,b) in enumerate(zip(cut,cut[1:]),1):
 sf.write(f'audio/part{i}.wav',mix[a*sr:b*sr],sr)
