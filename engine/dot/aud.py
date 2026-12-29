import sys,json,re,subprocess,wave,os,numpy as np
from scipy.signal import resample_poly
K=sys.argv[1]; TT=False; J=json.load(open(f"/home/claude/dot/{K}.json")); END=J['END']
class Dr(float):
    def __add__(s,o): return Dr(float(s)+float(o))
    __radd__=__add__
    def __sub__(s,o): return Dr(float(s)-float(o))
nw=lambda x:re.sub("[^a-z0-9']",'',x.lower())
def L(l,w=0):
    q=J['L'][l]
    if isinstance(w,str):
        a,_,k=w.partition('#'); h=[i for i,x in enumerate(q['w']) if nw(x[1])==a]; w=h[min(int(k or 0),len(h)-1)]
    t=q['w'][w][0]
    return Dr(t) if q.get('drop') or w in q.get('cut',[]) else t
os.chdir('/home/claude/styles'); sys.path.insert(0,'.')
a5=open('aud5.py').read().split("if K=='plane':")[0]
fa=open('faudio.py').read().split('# --- music')[0].replace('D=31.0','D=%f'%END)
exec(fa); exec(a5[a5.index('def env('):])
_add,_nz,_dr,_st=add,nz,drone,strings
def add(b,t,x,v=1.):
    if TT and (t>=END-.02 or len(x)<2 or (b is fx and isinstance(t,Dr))): return
    _add(b,float(max(t,0)),x,v)
nz=lambda d:_nz(max(float(d),.06)); drone=lambda m,d,v=1.:_dr(m,max(float(d),.25),v); strings=lambda c,d=2.,*a:_st(c,max(float(d),.25),*a)
def creep(m,d,v=1.): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f(m)*t+1.5*np.sin(2*np.pi*4.6*t)*.02)*np.exp(-t*3)*np.minimum(1,t/.003)*.35*v+.12*v*np.sin(2*np.pi*f(m+12)*t)*np.exp(-t*5)
def creak(d=.9): t=np.arange(int(d*SR))/SR; return nrm(np.sin(2*np.pi*np.cumsum(190+90*np.sin(2*np.pi*1.1*t)+25*np.random.default_rng(1).standard_normal(len(t)).cumsum()/60)/SR)*(.5+.5*np.sign(np.sin(2*np.pi*31*t))))*np.hanning(len(t))
def knk(): x=lp(nz(.16),520); t=np.arange(len(x))/SR; return nrm(x)*np.exp(-t*30)+.8*np.sin(2*np.pi*110*t)*np.exp(-t*26)
def poof(): x=bp(nz(.7),300,3000); return nrm(x)*np.exp(-np.arange(len(x))/SR*7)
def beat(t0,t1,ch,bpm,mel,v=1.,dr=1):   # trap-ish loop under the voice
    b=60/bpm;k=0;t=t0
    while t<t1-.05:
        c=ch[(k//8)%len(ch)]; e=min(1,(t1-t)/.4+.3)
        if k%8==0: add(mu,t,drone(c[0]-24,min(b*4,t1-t+.1)),1.1*v); add(mu,t,strings([m for m in c],min(b*4.1,t1-t+.2)),.5*v)
        add(mu,t,mel(c[(0,2,1,2,0,2,1,2)[k%8]]+12+(12 if k%8==4 else 0),.6),.75*v*e)
        if dr:
            if k%8 in(0,3,6): add(mu,t,kick(.75),v)
            if k%8 in(4,): add(mu,t,snap(.42),v)
            add(mu,t,snap(.05),v); 
        k+=1;t+=b/2
def whoo(t,v=.35): add(fx,t-.12,M.whoosh(),v)
def riser(t0,t1,v=1.): d=max(float(t1-t0),.3); x=strings([57,58,64],d)[:int(d*SR)]; add(mu,t0,x*np.linspace(.1,2,len(x))**1.5,v)
P=lambda *q:[add(fx,x,pop(),.45) for x in q]; B=lambda t,v=1.:add(fx,t,boom(),v)
Mn=[[57,60,64],[53,57,60],[55,59,62],[52,56,59]]; Mj=[[60,64,67],[57,60,64],[65,69,72],[67,71,74]]

def ding(): t=np.arange(int(.7*SR))/SR; return (np.sin(2*np.pi*1318*t)*np.exp(-t*9)+np.where(t>.09,np.sin(2*np.pi*1760*(t-.09))*np.exp(-(t-.09).clip(0)*8),0))*.5
def send(): t=np.arange(int(.2*SR))/SR; return np.sin(2*np.pi*(500*t+2600*t*t))*np.exp(-t*14)*.5
def recv(): t=np.arange(int(.22*SR))/SR; return np.sin(2*np.pi*(980*t-900*t*t))*np.exp(-t*15)*.5
def buzz(d=.45): t=np.arange(int(d*SR))/SR; return np.sign(np.sin(2*np.pi*155*t))*.25*np.hanning(len(t))**.3
def key(): x=bp(nz(.03),1500,6500); return nrm(x)*np.exp(-np.arange(len(x))/SR*120)
def typ(a,b,v=.3):
    r=np.random.default_rng(int(a*100)); t=a
    while t<b: add(fx,t,key(),v*(.7+.6*r.random())); t+=.05+.06*r.random()
def rain(d): x=bp(nz(d),900,7000); return nrm(lp(x,5200))
def dots(a,b,v=.12):
    t=a
    while t<b: add(fx,t,click(),v); t+=.26
def pulse(a,b,v=1.):  # low tension bed
    c=[33,33,29,32]; t=a;k=0
    while t<b-.2:
        d=min(3.4,b-t+.2); add(mu,t,drone(c[k%4],d),1.5*v); add(mu,t,strings([c[k%4]+24,c[k%4]+31],d),.45*v)
        for j in range(4):
            if t+j*.85<b: add(mu,t+j*.85,creep((69,68,64,63,69,71,68,64)[(k*4+j)%8],1.3),.62*v)
        t+=3.4;k+=1
def hb(a,b,v=.5):
    t=a
    while t<b: add(fx,t,heart(),v); t+=max(.42,.95-(t-a)*.05)
def sting(t,v=1.): B(t,v); x=strings([75,76,82,83],1.4); add(fx,t,x*np.exp(-np.arange(len(x))/SR*2.2),1.1*v)
def ks(l): [(add(fx,q,knk(),1.4),B(q,.55)) for q in l]
S=lambda l:J['L'][l]['s']
add(fx,0,rain(END),.045)
if K=='dot1':
    kn=[S(16)+.42,S(16)+.68,S(16)+.94]
    add(fx,0.02,ding(),.8);add(fx,.02,buzz(),.5);B(0,.6);pulse(0,S(16)+.2)
    sting(L(1),.8);[P(L(2,w)) for w in('mom','dad','theo','me')];whoo(L(2),.3);riser(L(3),L(3,'fifth'),.7);sting(L(3,'fifth'),.8);P(L(4),L(4,'picture'));whoo(L(4,'and'),.55);B(L(4,'inside'),.7)
    typ(L(5,"who's")-.05,L(5,'dot'),.4);add(fx,L(5,'dot')+.12,send(),.7);dots(L(6)-.1,L(7,'go')-.1);add(fx,L(7,'go')-.08,recv(),.9);B(L(7,'zoe'),.4)
    whoo(L(8),.25);B(L(9,'moves'),.9);[(B(L(10,w),.6),add(fx,L(10,w),beep(620+i*160,.1),.5)) for i,w in enumerate(('kitchen','stairs','hallway'))];steps(L(10),L(11)-.2,2.6);riser(L(10),L(10,'hallway'),.7)
    add(fx,L(11,'private')-.05,ding(),.8);add(fx,L(11,'private')-.05,buzz(),.5);typ(L(13)-.05,L(13,"he's"),.4);add(fx,L(13,'asleep')-.05,send(),.7)
    dots(L(14)-.1,L(14,'they')+.2,.2);dots(L(14,'they#1')+.35,L(15,"that's")-.1,.2);hb(L(14),S(16)+.3);add(fx,L(15,"that's")-.05,recv(),.9);riser(L(15,'just'),L(16),.9);add(fx,L(16)-.04,recv(),.8);sting(L(16)-.02,1.)
    ks(kn);add(mu,kn[2]+.3,drone(28,END-kn[2]-.4),2.);hb(kn[2]+.6,L(18));add(fx,L(17)-.35,creak(.8),.3);sting(S(17)+.12,.8)
    c=S(18)-.25;whoo(c+.05,.6);whoo(c+.3,.6);B(c+.3,.7);P(c+.75);pulse(c,END-.1,.8);t=c+.8
    while t<END-.2: add(fx,t,click(),.55); t+=.5
if K[:4]=='dot2':
    A_=K[-1]=='A'
    if A_:
        ks([.05,.3]);pulse(0,L(5),.9);add(fx,L(0,'so')+.4,creak(1.),.55);riser(L(0,'so'),L(1),.7);B(L(1),.8);add(fx,L(2),thud(),.5);whoo(L(2),.35)
        ww=wave.open('/home/claude/dot/dot1_vo.wav');th=np.frombuffer(ww.readframes(ww.getnframes()),'<i2')/32768.;D1=json.load(open('/home/claude/dot/dot1.json'))['L'][17];y=th[int(D1['t']*48000):int(D1['w'][3][0]*48000)];y=resample_poly(y,SR,48000) if SR!=48000 else y;y=nrm(bp(np.asarray(y),500,3000));add(fx,L(3,'voice')+.05,y,.5)
    else:
        ks([.05,.3,.55]);pulse(0,L(5),.9);typ(L(1)-.15,L(1,'at'),.4);add(fx,L(1,'at'),send(),.7);add(fx,L(2,"don't")-.05,recv(),.9);add(fx,L(2,"that's")-.05,recv(),.9);sting(L(2,"that's"),.8);ks([L(3)-.1]);B(L(3,'stops'),.7)
    b=4;pulse(L(b),L(b+6),.95);add(fx,L(b,'gone'),pop(),.9);B(L(b,'gone'),.6)
    typ(L(b+1,'did')-.1,L(b+1,'was'),.4);add(fx,L(b+1,'was')+.1,send(),.7);dots(S(b+1)+.1,L(b+2,'see'),.15);add(fx,L(b+2,'see')-.05,recv(),.9);B(L(b+2,'who'),.5)
    typ(L(b+3),L(b+3,'weird'),.35);add(fx,L(b+3,'weird'),send(),.7);dots(L(b+4),L(b+5,'zoe'),.2);add(fx,L(b+5,'zoe')-.05,recv(),.9);riser(L(b+5,'zoe'),L(b+5,"mom's"),.8);add(fx,L(b+5,"mom's")-.05,recv(),.9);sting(L(b+5,"mom's"),1.)
    hb(L(b+6),L(b+11));riser(L(b+6),L(b+7),.7);sting(L(b+7,'mine'),1.);add(mu,L(b+7,'mine'),drone(28,END-L(b+7,'mine')-.1),2.);add(fx,L(b+8),creak(1.2),.35);whoo(L(b+9),.3)
    add(fx,L(b+10,'buzzes'),buzz(.6),.9);add(fx,L(b+10,'buzzes'),ding(),.6);add(fx,L(b+11,'look')-.05,recv(),.8)
    d=L(b+11,'down');riser(d-.4,d+.55,.9);sting(d+.55,1.2);c=S(b+11)+1.15;whoo(c,.6);whoo(c+.25,.6);P(c+.6);t=c+.7
    while t<END-.2: add(fx,t,click(),.55); t+=.5
os.chdir('/home/claude/dot')
w=wave.open(f"{K}{'_t' if TT else ''}_vo.wav");v=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.;v=resample_poly(v,SR,w.getframerate()) if SR!=w.getframerate() else v;vo=np.zeros(n);vo[:min(n,len(v))]=v[:n]
def wr(b,p,pk):
    b=nrm(b)*pk;k=int(.15*SR);b[-k:]*=np.linspace(1,0,k)
    with wave.open(p,'wb') as h:h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((b*32767).astype('<i2').tobytes())
wr(vo,'_v.wav',.95);wr(np.tanh(mu*1.0/np.percentile(np.abs(mu),99.5)*.8),'_m.wav',.8);wr(np.tanh(fx*1.1),'_f.wav',.8)
subprocess.run(['ffmpeg','-v','error','-y','-i','_v.wav','-i','_m.wav','-i','_f.wav','-filter_complex','[0]acompressor=threshold=0.1:ratio=3:attack=5:release=80:makeup=1.5,asplit=2[v][k];[1]volume=0.34[m];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=220[d];[2]volume=0.36[s];[v][d][s]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aformat=channel_layouts=stereo','-ar','48000','-c:a','aac','-b:a','192k',f"{K}{'_t' if TT else ''}.m4a"],check=True);print(K,'mixed',round(END,1))
