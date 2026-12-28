import sys,subprocess,wave,os,numpy as np
from scipy.signal import resample_poly
exec(open('faudio.py').read().split('# --- music')[0].replace('D=31.0','D=5.0'))
import importlib; sh=importlib.import_module('shoe2'); D=sh.END; n=int(SR*D); mu=np.zeros(n);fx=np.zeros(n);vo=np.zeros(n); ST,A,E=sh.ST,sh.A,sh.E
for i in range(sh.N):
    w=wave.open(f'shoeb/vo2/{i:03d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; r=w.getframerate(); a=resample_poly(a,SR,r) if r!=SR else a; add(vo,ST[i],a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.1)
def pluck(m,d=.5,v=1.): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f(m)*t)+.4*np.sin(4*np.pi*f(m)*t)+.2*np.sin(6*np.pi*f(m)*t))*np.exp(-t*8)*np.minimum(1,t/.003)*v*.3
b=60/96; t=0;k=0; seq=[[57,60,64,69],[53,57,60,65],[55,59,62,67],[52,56,59,64]]
while t<D-1:
    c=seq[(k//8)%4]; quiet=A[5]<=t<A[7]+.1 or A[11]<=t<A[13]
    add(mu,t,pluck(c[(0,2,1,3,2,1,3,2)[k%8]]+(0 if quiet else 0),.6),.8)
    if k%8==0: add(mu,t,strings([c[0]-12,c[0]],b*4.3),1.5 if quiet else .8); add(mu,t,piano(c[0]-24,1.8),.8)
    if not quiet:
        if k%4==0: add(mu,t,kick(.55))
        if k%4==2: add(mu,t,snap(.3))
        if k%2: add(mu,t,snap(.05))
    t+=b/2;k+=1
def rip(): x=bp(nz(.5),700,6500); t=np.arange(len(x))/SR; return x/np.abs(x).max()*np.exp(-t*6)*(.6+.4*np.sign(np.sin(2*np.pi*46*t)))
def tapes(d): x=bp(nz(d),1200,7000); t=np.arange(len(x))/SR; return x/np.abs(x).max()*(.5+.5*np.sin(2*np.pi*31*t))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05).clip(0)
def pop(): t=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*(420*t+2600*t*t))*np.exp(-t*30)
def click(): x=bp(nz(.03),2000,9000); return x/np.abs(x).max()
def buzz(): t=np.arange(int(.26*SR))/SR; return np.sign(np.sin(2*np.pi*165*t))*.3*(np.sin(2*np.pi*12*t)>-.4)
def boom(): t=np.arange(int(1.6*SR))/SR; return np.sin(2*np.pi*(46*t+5*(1-np.exp(-t*20))))*np.exp(-t*2.6)
def laugh():
    o=np.zeros(int(1.3*SR))
    for q in range(6): x=bp(nz(.12),500,1700); x=x/np.abs(x).max()*np.hanning(len(x)); j=int(q*.19*SR); o[j:j+len(x)]+=x
    return o
def step(v=1.): x=lp(nz(.08),700); return x/np.abs(x).max()*np.exp(-np.arange(len(x))/SR*40)*v

def cash(): t=np.arange(int(.5*SR))/SR; return (np.sin(2*np.pi*f(84)*t)*(t<.08)+np.sin(2*np.pi*f(91)*t)*(t>=.08))*np.exp(-t*7)*.5
dd=lambda i:E[i]-A[i]
[add(fx,A[0]+.05+k*.09,piano(m,1.4),.5) for k,m in enumerate((72,76,79))]
add(fx,A[1]+dd(1)*.45-.2,click(),1.);add(fx,A[1]+dd(1)*.45-.08,click(),1.);add(fx,A[1]+dd(1)*.45,M.whoosh(),.5);[add(fx,A[1]+dd(1)*.45+.1+k*.07,piano(m,1.2),.4) for k,m in enumerate((79,83,86,91))]
add(fx,A[2]+.1,boom(),.8);[add(fx,A[2]+.1+k*.12,cash(),.6) for k in range(3)]
add(fx,A[3]+.35,M.whoosh(),.4);add(fx,A[3]+min(.95,dd(3)-.1),step(),1.);add(fx,A[3]+min(.98,dd(3)-.05),click(),.9)
[add(fx,A[4]+dd(4)*.36+k*.15,pop(),.5) for k in range(3)]
add(fx,A[5]+.4,tapes(max(.6,dd(5)-.9)),.4);add(fx,A[5]+dd(5)-.4,rip(),.7)
add(fx,A[6]+.1,boom(),.8);[add(fx,A[6]+.9+k*.1,piano(m,1.6),.5) for k,m in enumerate((81,84,88))]
x=bp(nz(1.3),2500,7000);add(fx,A[7]+.15,x/np.abs(x).max()*np.abs(np.sin(np.arange(len(x))/SR*22)),.18)
add(fx,A[8],boom(),.7);[add(fx,A[8]+dd(8)*.45+k*.09,pop(),.45) for k in range(6)];[add(fx,A[8]+dd(8)*.45+.6+k*.08,step(),1.) for k in range(6)]
add(fx,A[9]+.1,boom(),.8);[add(fx,A[9]+.1+k*.1,cash(),.6) for k in range(5)]
h=A[10]
while h<A[10]+dd(10)-1.: add(fx,h,boom()[:int(.3*SR)],.7);add(fx,h+.18,boom()[:int(.3*SR)],.45);h+=.7
add(fx,A[10]+dd(10)-.75,boom(),1.);add(fx,A[11]+.5,M.whoosh(),.3)
add(fx,A[12]+dd(12)*.55,boom(),.9);[add(fx,A[12]+dd(12)*.55+k*.09,piano(m,1.8),.6) for k,m in enumerate((72,76,79,84,88))]
[add(fx,A[13]+k*.5,step(),1.) for k in range(3)];add(fx,A[13]+dd(13)*.6+.3,pop(),.5);add(fx,sh.END-1.4,cash(),.5)
def w(b,p,pk):
    b=b/np.abs(b).max()*pk; k=int(.35*SR); b[-k:]*=np.linspace(1,0,k)
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((b*32767).astype('<i2').tobytes())
w(vo,'shoeb/v.wav',.95);w(mu,'shoeb/m.wav',.8);w(fx,'shoeb/f.wav',.8)
subprocess.run(['ffmpeg','-v','error','-y','-i','shoeb/v.wav','-i','shoeb/m.wav','-i','shoeb/f.wav','-filter_complex','[0]asplit=2[v][k];[1]volume=0.36[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=260[d];[2]volume=0.4[s];[v][d][s]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aformat=channel_layouts=stereo','-ar','48000','-c:a','aac','-b:a','192k','shoeb/mix.m4a'],check=True);print('mixed',round(D,1))
