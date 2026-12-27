import sys,subprocess,wave,numpy as np
sys.path.insert(0,'/home/claude/suppose-studio/engine/diner'); import music_tools as M
SR=M.SR; D=31.0; n=int(SR*D); mu=np.zeros(n); fx=np.zeros(n); R=np.random.default_rng(2)
def add(b,t,s,g=1.):
    i=int(max(t,0)*SR); j=min(n,i+len(s))
    if j>i: b[i:j]+=s[:j-i]*g
f=lambda m:440*2**((m-69)/12)
def piano(m,d=2.2,v=1.):
    t=np.arange(int(d*SR))/SR; s=sum(a*np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*t)*np.exp(-t*(1.5+.9*k)) for k,a in((1,1),(2,.5),(3,.24),(4,.12),(5,.06))); s*=np.minimum(1,t/.004); return s*v*.3
def strings(ch,d,v=1.):
    t=np.arange(int(d*SR))/SR; e=np.minimum(1,t/.7)*np.minimum(1,(d-t)/.6).clip(0); s=sum(np.sin(2*np.pi*f(m)*t*(1+x)+k*.5*np.sin(2*np.pi*5.1*t)*.6)/(k) for m in ch for x in(-.002,.0022) for k in(1,2,3)); return s*e*.035*v
def lp(x,c):
    X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(fr/c)**4),len(x))
def bp(x,a,b): return lp(x,b)-lp(x,a)
def nz(d): return R.normal(0,1,int(d*SR))
def kick(v=1.): t=np.arange(int(.35*SR))/SR; return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*9)*v
def snap(v=1.): x=bp(nz(.18),900,6000); return x*np.exp(-np.arange(len(x))/SR*26)*.7*v
def cheer(d,v=1.):
    x=bp(nz(d),500,2600); t=np.arange(len(x))/SR; return x/np.abs(x).max()*(.55+.45*np.sin(2*np.pi*2.1*t)**2)*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.5).clip(0)*v
# --- music: bright / stop / lonely piano / build / full
b=.5
def groove(t0,t1,chs,full=True):
    k=0;t=t0
    while t<t1-.05:
        ch=chs[(k//4)%len(chs)]
        if k%4==0: add(mu,t,strings([m+12 for m in ch],min(2.1,t1-t+.3)),1.1); add(mu,t,piano(ch[0]-12,2),.9)
        add(mu,t,piano(ch[(k*2)%3]+12,1.2),.6); add(mu,t+b/2,piano(ch[(k*2+1)%3]+12,1.),.42)
        if full:
            add(mu,t,kick(.6)); 
            if k%2: add(mu,t,snap(.35))
            add(mu,t+b/2,snap(.08))
        k+=1;t+=b
maj=[[60,64,67],[67,71,74],[69,72,76],[65,69,72]]
groove(0,3.6,maj)
for t,m in((4.6,57),(5.4,60),(6.2,64),(7.0,62),(7.8,60),(8.6,57),(9.4,53)): add(mu,t,piano(m,3.2),.9)
add(mu,4.2,strings([45,52],5.6),1.)
for t,ch in((10.9,[53,60,65,69]),(12.5,[55,62,67,71]),(14.1,[57,60,64,69]),(15.8,[53,57,60,65]),(17.5,[60,64,67,72]),(19.3,[55,59,62,67])):
    add(mu,t,strings(ch,2.0),1.2)
    for i,m in enumerate(ch): add(mu,t+i*.2,piano(m+(12 if t>14 else 0),2.4),.62); add(mu,t+.9+i*.2,piano(m+12,1.8),.4)
groove(21.1,24.4,[[65,69,72],[67,71,74]],True)
groove(24.4,30.2,[[60,64,67],[67,71,74],[65,69,72]]); add(mu,30.2,strings([60,64,67,72],.8),2); add(mu,30.2,piano(72,.8),1)
# --- fx
add(fx,0,cheer(3.7,.5)); add(fx,24.5,cheer(6.4,.5))
for i in range(26):
    c=snap(.35)
    for a,e in((0,3.6),(24.6,30.6)):
        t=a+i*.23+R.random()*.05
        if t<e: add(fx,t,c)
def thunder(d=2.4,v=1.): x=lp(nz(d),170); t=np.arange(len(x))/SR; return x/np.abs(x).max()*np.exp(-t*1.6)*np.minimum(1,t/.01)*v
add(fx,3.76,thunder(),.95); add(fx,8.32,thunder(2.6),.5)
r=bp(nz(10.5),1500,8000); t=np.arange(len(r))/SR; add(fx,3.8,r/np.abs(r).max()*np.minimum(1,t/.4)*np.minimum(1,(10.5-t)/.5),.34)
pit=bp(nz(2.8),300,1300); add(fx,11.3,pit/np.abs(pit).max(),.22)
def clang(): t=np.arange(int(.9*SR))/SR; return sum(np.sin(2*np.pi*q*t)*np.exp(-t*d) for q,d in((820,6),(1370,8),(2210,11),(3120,15)))*.25
add(fx,4.24,clang(),.8); add(fx,4.42,clang(),.35)
def step(v=1.): x=lp(nz(.07),900); return x/np.abs(x).max()*np.exp(-np.arange(len(x))/SR*45)*v
def steps(a,e,f_): 
    t=a
    while t<e: add(fx,t,step(.5)); t+=1/(2*f_)
steps(4.4,6.1,2.1);steps(5.15,6.1,2.6);steps(9.75,11.2,2.6);steps(22.75,24.4,2.5);steps(24.7,25.9,2.6);steps(26.4,27.5,1.8)
def pop(): t=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*(420*t+2600*t*t))*np.exp(-t*30)
for t in(.7,4.45,7.0,15.7,25.2): add(fx,t,pop(),.45)
for t in(14.05,17.45,21.05): add(fx,t-.1,M.whoosh(),.4)
add(fx,24.35,M.whoosh(),.6)
for t in(27.95,): 
    for i,m in enumerate((84,88,91,96)): add(fx,t+i*.07,piano(m,1.2),.55)
def w(b,p,pk):
    b=b/np.abs(b).max()*pk; k=int(.25*SR); b[-k:]*=np.linspace(1,0,k)
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((b*32767).astype('<i2').tobytes())
w(mu,'friend/m.wav',.8);w(fx,'friend/f.wav',.8)
subprocess.run(['ffmpeg','-v','error','-y','-i','friend/m.wav','-i','friend/f.wav','-filter_complex','[0]volume=1[a];[1]volume=.62[b];[a][b]amix=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aformat=channel_layouts=stereo','-ar','48000','-c:a','aac','-b:a','192k','friend/mix.m4a'],check=True); print('mixed')
