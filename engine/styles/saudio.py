import sys,subprocess,wave,os,numpy as np
from scipy.signal import resample_poly
exec(open('faudio.py').read().split('# --- music')[0].replace('D=31.0','D=5.0'))
import importlib; sh=importlib.import_module('shoe'); D=sh.END; n=int(SR*D); mu=np.zeros(n);fx=np.zeros(n);vo=np.zeros(n); ST,A,E=sh.ST,sh.A,sh.E
for i in range(sh.N):
    w=wave.open(f'shoe/vo2/{i:03d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; r=w.getframerate(); a=resample_poly(a,SR,r) if r!=SR else a; add(vo,ST[i],a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.1)
def pluck(m,d=.5,v=1.): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f(m)*t)+.4*np.sin(4*np.pi*f(m)*t)+.2*np.sin(6*np.pi*f(m)*t))*np.exp(-t*8)*np.minimum(1,t/.003)*v*.3
b=60/96; t=0;k=0; seq=[[57,60,64,69],[53,57,60,65],[55,59,62,67],[52,56,59,64]]
while t<D-1:
    c=seq[(k//8)%4]; quiet=A[7]<=t<A[10] or t>A[13]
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
add(fx,A[0]+.4,rip(),1.);add(fx,A[0]+.42,boom(),.5);add(fx,A[0]+.18,step(),.6)
add(fx,A[1]+.5,pop(),.5);add(fx,A[2]+1.4,laugh(),.35);add(fx,A[2]+1.9,laugh(),.3)
for k in range(5): add(fx,A[3]+k*(E[3]-A[3])/5,pop(),.4)
for k in range(3): dd=(E[4]-A[4]-.75)/3; add(fx,A[4]+.25+k*dd,tapes(dd*.85),.35)
add(fx,A[5]+.75,click(),1.);add(fx,A[5]+.83,click(),.8);add(fx,A[5]+1.0,M.whoosh(),.5)
for k in range(7): add(fx,A[6]+.3+k*.16,buzz(),.45); add(fx,A[6]+.3+k*.16,pop(),.25)
add(fx,A[7]+(E[7]-A[7])-.8,tapes(.7),.35);add(fx,A[8]+.25,boom(),.9)
for i,m in enumerate((81,84,88)): add(fx,A[8]+.35+i*.08,piano(m,1.4),.5)
add(fx,A[9]+(E[9]-A[9])*.45,M.whoosh(),.6);add(fx,A[9]+(E[9]-A[9])*.45,boom(),.6)
x=lp(nz(1.6),260);t=np.arange(len(x))/SR;add(fx,A[10]+.05,x/np.abs(x).max()*np.minimum(1,t/.2)*np.exp(-t*1.6),.8);y=bp(nz(.35),1800,3600);add(fx,A[10]+.95,y/np.abs(y).max()*np.hanning(len(y)),.3)
q=A[11]
while q<E[11]: add(fx,q,step(),.8);q+=.42
add(fx,A[12],M.whoosh(),.3);h=A[12]+(E[12]-A[12])*.5
for k in range(3): add(fx,h+k*.55,boom()[:int(.3*SR)],.7);add(fx,h+k*.55+.16,boom()[:int(.3*SR)],.45)
add(fx,A[14]+1.2,M.whoosh(),.5);add(fx,END_-1.45 if (END_:=sh.END) else 0,boom(),1.)
def w(b,p,pk):
    b=b/np.abs(b).max()*pk; k=int(.35*SR); b[-k:]*=np.linspace(1,0,k)
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((b*32767).astype('<i2').tobytes())
w(vo,'shoe/v.wav',.95);w(mu,'shoe/m.wav',.8);w(fx,'shoe/f.wav',.8)
subprocess.run(['ffmpeg','-v','error','-y','-i','shoe/v.wav','-i','shoe/m.wav','-i','shoe/f.wav','-filter_complex','[0]asplit=2[v][k];[1]volume=0.36[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=260[d];[2]volume=0.4[s];[v][d][s]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aformat=channel_layouts=stereo','-ar','48000','-c:a','aac','-b:a','192k','shoe/mix.m4a'],check=True);print('mixed',round(D,1))
