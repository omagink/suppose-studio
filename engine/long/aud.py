import sys,json,re,subprocess,wave,os,numpy as np
from scipy.signal import resample_poly
K=sys.argv[1]; TT=False; J=json.load(open(f"/home/claude/long/{K}.json")); END=J['END']
class Dr(float):
    def __add__(s,o): return Dr(float(s)+float(o))
    __radd__=__add__
    def __sub__(s,o): return Dr(float(s)-float(o))
nw=lambda x:re.sub("[^a-z0-9']",'',x.lower())
IDX={q.get('id'):n for n,q in enumerate(J['L'])}
def L(l,w=0):
    if isinstance(l,str): l=IDX[l]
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
S=lambda l:J['L'][IDX[l]]['s']


def beatbed(a,b,ch,bpm=92,v=1.,mel=pluck,dr=1): beat(a,b,ch,bpm,mel,v,dr)
def tk(c): 
    t=c
    while t<END-.2: add(fx,t,click(),.55); t+=.5
def end_(l):
    c=S(l)-.2; whoo(c+.05,.6);whoo(c+.3,.6);B(c+.3,.7);P(c+.75);tk(c+.8);return c
def msg(t,v=.9): add(fx,t,recv(),v)
def note(t): add(fx,t,ding(),.8);add(fx,t,buzz(),.5)
def sadp(t0,t1,v=.8):
    c=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]];t=t0;k=0
    while t<t1-.3: ch=c[k%4];add(mu,t,strings([m-12 for m in ch],min(2.3,t1-t+.3)),1.2*v);[add(mu,t+j*.27,piano(m+12,2.),.8*v) for j,m in enumerate((ch[0],ch[2],ch[1]+12,ch[2])) if t+j*.27<t1];t+=2.15;k+=1
def shut(): t=np.arange(int(.25*SR))/SR; x=nrm(bp(nz(.25),1200,7000)); return x[:len(t)]*(np.exp(-t*40)+np.where(t>.1,np.exp(-(t-.1).clip(0)*40),0))
def bell(): t=np.arange(int(2.0*SR))/SR; a=lambda q:sum(np.sin(2*np.pi*q*k*t)*np.exp(-t*(2.2+k))/k for k in(1,2,3)); y=a(659)*.5; z=a(523)*.5; k=int(.5*SR); y[k:]+=z[:-k]; return y
Mn2=[[57,60,64],[53,57,60],[50,53,57],[52,56,59]]

Z=lambda l:J['L'][IDX[l]]['e']
def cam(t,v=.7): add(fx,t,shut(),v)
def mon(a,b,n):
    for i in range(n): cam(a+(b-a)*i/n,.6)
def warm(a,b,v=.8): beat(a,b,[[60,64,67],[57,60,64],[53,57,60],[55,59,62]],70,piano,v,0)
def dr_(a,b,m_=33,v=1.7): add(mu,a,drone(m_,b-a),v)
def snip(t): x=nrm(bp(nz(.12),2500,9000)); add(fx,t,x*np.exp(-np.arange(len(x))/SR*30),1.); add(fx,t+.14,x*np.exp(-np.arange(len(x))/SR*45),1.1)
r=rain(1.6)
def rn(a,b,v=.05):
    t=a
    x=rain(b-a); n=int(.25*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); add(fx,a,x,v)
rn(0,L('c1'),.022); rn(L('h1'),L('h12'),.03); rn(L('c11','he#1')-.1,S('c11')+.4,.06)
# 1
add(fx,.05,bell(),1.);B(0,.6);pulse(0,L('b1'),1.);mon(L('a2'),L('a3'),8);sting(L('a3')-.05,.8);add(fx,L('a4')+.3,ding(),.7);typ(L('a5','before'),L('a5','before')+.9,.3)
for q in('a6','a7','a8','a10'): cam(L(q)); whoo(L(q),.25)
B(L('a6','hugging'),.7);B(L('a7',"he's")+.3,.7);B(L('a8',"he's")+.3,.7);mon(L('a9'),Z('a9'),3);typ(L('a10','bracelet'),L('a10','bracelet')+.6,.3);sting(L('a10','name'),.6);msg(L('a11','she')-.05);B(L('a11','never'),.7)
[P(L('a12','who')-.05,L('a12',"i'd#1")+.1,L('a13','lie')-.05)];[B(q,.5) for q in(L('a12','who')-.05,L('a12',"i'd#1")+.1,L('a13','lie')-.05)];riser(L('a13'),S('a14')-.25,.9);add(fx,S('a14')-.25,bell(),1.);B(S('a14')-.25,.7)
# 2
add(fx,L('b1','chain'),click(),1.6);add(fx,L('b1','chain')+.12,click(),1.8);add(fx,L('b1','open'),creak(1.4),.55);dr_(L('b1'),L('b11'),33,1.8);hb(L('b1'),L('b3'));strs=strings([57,60,64],3.);add(mu,L('b2'),strs,.7);sting(S('b5')+.15,1.);hb(S('b5'),L('b8'),.4);beatbed(L('b6'),L('b11')-.1,Mn2,84,.6)
riser(L('b10','but'),S('b10')+.1,.7);sting(S('b10')+.1,.8);pulse(L('b11'),L('c1')-.3,.85);riser(L('b13'),L('b13','cut'),.6);snip(L('b13','cut')-.05);B(L('b13','cut'),.8);add(fx,L('b15','shut')+.25,thud(),1.5);B(L('b15','shut')+.25,.7);add(fx,L('b15','lock'),click(),2.);add(fx,L('b15','lock')+.1,click(),1.6)
# 3
dr_(L('c1')-.4,L('c5'),31,1.8);add(fx,L('c1')-.3,creak(.9),.35);cam(S('c2')+.15,.5);B(S('c2')+.15,.6);sadp(L('c4'),L('c12'),.8);mon(L('c5'),Z('c5'),4);sting(S('c7')+.1,.8);B(L('c10'),.4)
pulse(L('c12'),L('d1'),.8);whoo(L('c13'),.3);B(L('c14'),.6);riser(L('c15'),L('c15','two')+1.05,.9);[add(fx,L('c15','two')+i*.055,click(),.5) for i in range(20)];sting(L('c15','two')+1.05,.8)
# 4
beatbed(L('d1'),L('d4')-.1,Mn2,88,.9);sting(L('d2','drop')-.3,.6);[cam(L('d3')+i*.62,.7) for i in range(3)];riser(L('d3','so'),L('d4','camera')-.1,.9);sting(L('d4','camera')-.1,1.);dr_(L('d4','camera'),L('d10'),32,1.8);[add(fx,L('d4')+i*.5,beep(1200,.06),.25) for i in range(3)]
whoo(L('d5','third'),.5);B(L('d5','know'),.6);whoo(L('d6','i'),.5);warm(L('d6','i')-.1,S('d7')+.1,.5);cam(S('d7')+.15,1.2);B(L('d8'),.8);sadp(L('d10')-.2,L('d15'),.95);sting(S('d10')+.15,.5);B(L('d13'),.5);add(fx,L('d15','buzzes'),buzz(.5),.9);add(fx,L('d15','buzzes'),ding(),.6)
# 5
pulse(L('e1')-.2,L('e5'),.9);[msg(q) for q in(L('e1')-.05,L('e1','it')-.05,L('e3')-.05,L('e3','i')-.05)];add(fx,L('e2'),send(),.7);sting(L('e3','tablet'),.7);dr_(L('e5'),L('e8'),33,1.8);hb(L('e5'),L('e7'));whoo(L('e5','green')-.1,.4);P(L('e5','mole'));riser(L('e6'),L('e7','mirror')-.1,1.);[(whoo(L('e7','seen'),.4))];sting(L('e7','mirror')-.1,1.1)
beatbed(L('e8'),L('e12'),Mn2,92,1.);P(L('e9','come'));whoo(L('e10','take')-.1,.5);msg(L('e11','busy')-.1);B(L('e11','busy'),.8);[B(L(q),.4) for q in('e9','e10','e11')];dr_(L('e12'),L('e17'),31,1.8);B(L('e12',"it's"),.6);hb(L('e14'),L('e18'),.45);add(mu,L('e15'),strings([57,60,63],5.),.7);sting(S('e17')+.12,.8);sadp(L('e18'),L('f1')-.1,.9)
# 6
pulse(L('f1')-.2,L('f3'),.8);[msg(q) for q in(L('f1')-.05,L('f1',"it's")-.05,L('f2')+.1)];B(L('f1','cropped'),.7);dr_(L('f3'),L('f6','baby')-.2,32,2.);[whoo(L(q),.4) for q in('f3','f4','f5')];hb(L('f3'),L('f6'));riser(L('f3'),L('f6','baby')-.15,1.2);sting(L('f6','baby')-.05,1.2);sadp(L('f7'),L('f11'),1.);[B(L('f7',w),.4) for w in('two','two#1','one')];typ(L('f8','eleanor'),L('f8','eleanor')+.6,.3);B(L('f8','october'),.6);cam(L('f10'),.7);beatbed(L('f11'),L('f12')-.1,Mn2,80,.8);[(whoo(L('f11',w)+.4,.5),B(L('f11',w)+.45,.5)) for w in('best','half')];riser(L('f11','half'),L('f12','twin')-.05,1.);sting(L('f12','twin')-.05,1.3);sadp(L('f12','twin')+.4,L('g1')-.4,1.)
# 7
dr_(L('g1')-.4,L('g2'),31,1.8);add(fx,L('g1')-.45,creak(.7),.5);B(L('g1','now'),.7);sadp(L('g2')-.1,L('g4')-.1,.85);B(L('g2','screaming'),.5);[snip(S('g4')+.25+i*.32) for i in range(2)];riser(L('g4'),S('g4')+.2,.4);dr_(L('g4'),L('g6'),30,1.9);B(L('g5'),.6);B(L('g5','like'),.6);sting(L('g6','died')-.1,.6);sting(L('g7','same')-.05,.7);sadp(L('g6'),L('g11'),.9);B(L('g10'),.5)
add(fx,L('g12'),pop(),.8);B(L('g12'),.7);warm(L('g12'),L('g15'),.75);[cam(q,.7) for q in(L('g14'),L('g14',"ellie's#1"),L('g14','ellie'))];sadp(L('g15'),L('h1'),1.1);[(whoo(L('g15',w),.35),B(L('g15',w)+.5,.55)) for w in('in#1','across','on')]
# 8
dr_(L('h1'),L('h7'),32,1.9);hb(L('h2'),L('h6'),.45);add(fx,S('h2')+.35,buzz(.45),.8);add(fx,S('h2')+.35,ding(),.6);cam(L('h3'),.9);B(L('h3','and'),.6);sting(L('h4'),.8);P(L('h5'));riser(L('h5','he'),L('h6'),.9);B(L('h6'),.9);add(mu,L('h6'),strings([57,60,64,69],4.),.9);steps(L('h7'),S('h8'),2.2);sadp(L('h8'),S('h11')+.3,1.05)
warm(S('h11')+.4,END-.4,1.1);cam(L('h13'),1.2);add(mu,L('h14'),strings([60,64,67,72],4.5),.8);q=S('h15');whoo(q,.5);P(q,q+.25,q+.7)
os.chdir('/home/claude/long')
w=wave.open(f"{K}{'_t' if TT else ''}_vo.wav");v=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.;v=resample_poly(v,SR,w.getframerate()) if SR!=w.getframerate() else v;vo=np.zeros(n);vo[:min(n,len(v))]=v[:n]
def wr(b,p,pk):
    b=nrm(b)*pk;k=int(.15*SR);b[-k:]*=np.linspace(1,0,k)
    with wave.open(p,'wb') as h:h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((b*32767).astype('<i2').tobytes())
wr(vo,'_v.wav',.95);wr(np.tanh(mu*1.0/np.percentile(np.abs(mu),99.5)*.8),'_m.wav',.8);wr(np.tanh(fx*1.1),'_f.wav',.8)
subprocess.run(['ffmpeg','-v','error','-y','-i','_v.wav','-i','_m.wav','-i','_f.wav','-filter_complex','[0]acompressor=threshold=0.1:ratio=3:attack=5:release=80:makeup=1.5,asplit=2[v][k];[1]volume=0.34[m];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=220[d];[2]volume=0.36[s];[v][d][s]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aformat=channel_layouts=stereo','-ar','48000','-c:a','aac','-b:a','192k',f"{K}{'_t' if TT else ''}.m4a"],check=True);print(K,'mixed',round(END,1))
