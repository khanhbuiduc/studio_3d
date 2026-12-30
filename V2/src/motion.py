from math import sin,pi
def ease(t):
 u=min(1,max(0,t));return u*u*(3-2*u)
def run(t):
 strength=1-ease((t-3.98)/.87)
 return sin(4*pi*t)*strength, max(0,5.75-1.2*t)
def welcome(t):
 return ease((t-2.88)/1.15)
def embrace(t):
 return ease((t-4.17)/1.04)
def hold(t):
 return sin(t*2.6)*.025*ease((t-5.16)/.61)
def relief(t):
 return ease((t-11.65)/1.6)
def camera(shot,u,y):
 k=ease(u)
 if shot=='track':return (.38+1.39*k,y-4.82,1.22+.64*k),(0,y,1.56)
 if shot=='reverse':return (-2.02,2.48-.47*k,2.05),(-.48,-1.07,2.12)
 if shot=='wide':return (6.32-1.55*k,-.46-.68*k,1.29+.85*k),(0,-.45,1.68)
 if shot=='mother':return (-2.42+.23*k,2.16-.29*k,2.96),(-.27,-.81,2.36)
 if shot=='close':return (3.29-1.09*k,-3.21+.75*k,2.64),(.32,-.38,2.24)
 raise ValueError(shot)
