"""Deterministic 48-kHz instrument and foley samples for new shorts."""
import numpy as np
from pathlib import Path
import soundfile as sf
root=Path(__file__).resolve().parents[1]/'assets'
sr=48000
def write(name,x):
    x[-480:]*=np.linspace(1,0,480)
    sf.write(root/(name+'.wav'),x*.76/abs(x).max(),sr)
def note(seconds,hz,decay=4,end=None):
    t=np.arange(round(sr*seconds))/sr
    phase=t*np.pi*2*(hz+.5*((end or hz)-hz)*t/seconds)
    return np.minimum(1,t*180)*np.exp(-decay*t/seconds)*(np.sin(phase)+.21*np.sin(2.002*phase)+.07*np.sin(3.01*phase))
def motif(name,notes,step,duration):
    out=np.zeros(sr*duration)
    for i,n in enumerate(notes):
        start=round(sr*i*step)
        sample=note(step*3,440*2**((n-69)/12))
        out[start:start+len(sample)]+=sample[:len(out)-start]
    write(name,out)
motif('sfx/doorbell',[81,76],.29,2)
motif('sfx/magic',[74,78,81,86,90,93,98],.113,2)
motif('sfx/coin',[86,89,86,89],.095,1)
write('sfx/step',note(.22,131,6,42))
write('sfx/tick',note(.12,1130,9))
write('sfx/heartbeat',np.concatenate([note(.18,82,4,43),note(.22,77,5,40),np.zeros(28800)]))
motif('music/home',[50,57,62,66,69,66,62,57,47,54,59,62,66,62,59,54,43,50,59,62,66,62,59,50,45,52,57,61,64,61,57,52],.375,13)
motif('music/remember',[59,66,71,74,73,66,59,66,67,62,59,55,57,64,69,73,71,69,66,62],.61,14)
