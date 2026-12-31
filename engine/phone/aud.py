import sys,json,re,subprocess,wave,os,numpy as np
from scipy.signal import resample_poly
K=sys.argv[1]; TT=False; J=json.load(open(f"/home/claude/tri/{K}.json")); END=J['END']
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
if K=='al': add(fx,0,rain(END),.02)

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
if K=='rm':
    beatbed(0,L(1),Mj,118,1.15);add(fx,0,cheer_(3.),.5);B(0,.8);[add(fx,L(0,'two')+i*.05,coin(76+i*3),.5) for i in range(5)];B(L(0,'two'),.8)
    beatbed(L(1),L(1,'removed')-.05,Mj,96,.7,piano,0);msg(L(1,'they'));sting(L(1,'removed')-.05,.9);x=L(1,'removed')
    beatbed(x+.4,L(9),Mn2,92,.95);[whoo(L(i),.25) for i in(2,5,7)];add(fx,L(2),thud(),.6);[P(L(2,'four')+i*.09) for i in range(4)];[add(fx,L(2,'five')+i*.08,coin(74+i*2),.55) for i in range(4)]
    typ(L(3)-.1,L(3,'chat')-.05,.4);add(fx,L(3,'chat'),send(),.7);dots(S(3)+.12,L(4,'what')-.1,.15);msg(L(4,'what')-.05);B(L(4,'what'),.6)
    typ(L(5,"where's")-.1,L(5,'ticket')-.05,.4);add(fx,L(5,'ticket'),send(),.7);dots(S(5)+.1,L(6,'what')-.1,.15);msg(L(6,'what')-.05);B(L(6,'what'),.6)
    note(L(7,'bri')-.05);msg(L(7,"they're")-.05);typ(L(8,'payments'),L(8,'payments')+.4,.4);whoo(L(8),.3);add(fx,L(8,'five'),pop(),.8);B(L(8,'five'),.5);add(fx,L(8,'for'),coin(81),.8)
    add(fx,L(9,'screenshot')-.05,send(),.9);add(mu,L(9),drone(33,L(10,'fifty')-L(9)),1.8);hb(L(9,'three'),L(10));dots(L(9,'three'),L(10,'delete')-.1,.2);riser(L(9,'three'),L(10,'delete'),.7)
    msg(L(10,'delete')-.05);msg(L(10,'and')-.05);sting(L(10,'fifty'),.6);[add(fx,L(10,'fifty')+i*.06,coin(79+i*2),.5) for i in range(4)]
    note(L(11,'bri')-.05);msg(L(11,"don't")-.05);B(L(11,"don't"),.7);msg(L(12,"wasn't")-.05);hb(L(11),L(13));add(mu,L(11),drone(32,L(13)-L(11)),1.8);riser(L(12),L(13,'twenty'),1.1)
    q=L(13,'twenty')-.04;sting(q,1.1);[add(fx,q+i*.045,coin(70+i),.35) for i in range(14)];B(q+.6,.9);add(mu,q,drone(28,L(14)-q),2.);c=end_(14);beatbed(L(14),END-.1,Mn2,92,1.05)
if K=='sh':
    beatbed(0,L(2),Mn2,88,.85);note(.02);P(L(0,'sharing')-.1);B(L(0,'screen'),.5);whoo(L(1),.3);typ(L(1,'and'),S(1),.4);riser(L(1,'and'),L(2,'nora'),.6)
    typ(L(2,'nora')-.05,L(2,'nora')+.45,.4);typ(L(2,'we')-.05,L(2,'we')+.45,.4);P(L(2,'nora'),L(2,'we'));add(mu,L(2),drone(33,L(3)-L(2)),1.6);sting(S(2)-.05,.5)
    whoo(L(3),.5);add(fx,L(3,'expelled')+.1,thud(),1.4);B(L(3,'expelled')+.1,1.);add(fx,L(3,'tomorrow'),pop(),.7);beatbed(L(4)-.2,L(6),Mn2,92,.95);dots(L(4),L(4,'she')-.1,.15);msg(L(4,'she')-.05);msg(L(4,"it's")-.05);B(L(4,"it's"),.6)
    typ(L(5,'then')-.05,L(5,'then')+.45,.4);add(fx,S(5),send(),.5);dots(L(6)-.1,L(7)-.1,.2);hb(L(6)-.2,L(7));riser(L(6),L(7)-.05,1.);add(mu,L(6),drone(32,L(8)-L(6)),1.8);msg(L(7)-.05);sting(L(7)-.05,1.1)
    whoo(L(8),.5);P(L(8,'my'));sadp(L(8),L(10),.75);B(L(9,'reported'),.8);add(mu,L(10),drone(33,L(12)-L(10)),1.9);hb(L(10),L(12));riser(L(10),L(10,'looking')-.2,.9);sting(L(10,'looking')-.2,.8)
    note(L(11,'get')-.1);dots(L(11,'text'),L(11,'please')-.1,.15);msg(L(11,'please')-.05);add(fx,L(12)-.02,shut(),1.4);B(L(12),1.);whoo(L(12)+.12,.4);end_(13);beatbed(L(12)+.2,END-.1,Mn2,92,1.05)
def click2(t): add(fx,t,shut(),.8)
if K=='sh2':
    q=L(0,'sent')-.05;beatbed(0,L(1),Mn2,92,1.);typ(.05,q,.3);add(fx,q,send(),1.1);whoo(q+.1,.6);B(q,.8);msg(L(0,'to'));B(L(0,'everyone'),.7)
    m=L(1,'buzzed')-.35;[add(fx,m+i*.03,recv(),.35) for i in range(12)];[add(fx,m+i*.2,buzz(.5),.9) for i in range(4)];add(mu,L(1),drone(33,L(3)-L(1)),1.7);riser(L(2),L(2,'he#1'),.9);sting(L(2,'he#1')-.05,1.)
    note(L(3)+.02);beatbed(L(3),L(4),Mn2,88,.9);B(L(3,'everybody'),.9);P(L(3,'leave'));B(L(3,'now'),.8);add(mu,L(4),drone(29,L(5)-L(4)),2.);hb(L(4),L(5)+.4,.6);P(L(4))
    add(fx,L(5,'mic')-.1,click(),1.5);sadp(L(5),L(7)-.05,.95);sting(L(6,'changed'),.6);B(L(6,'blame'),.7);add(mu,L(7),drone(33,L(9)-L(7)),1.9);hb(L(7),L(9)-.1,.5);riser(L(8),L(9)-.05,1.1)
    sting(L(9)-.05,1.1);beatbed(L(9)+.1,L(13)-.05,Mj,96,1.05);[P(L(9)+.4*i) for i in range(1,5)];whoo(L(10),.35);msg(L(10,"don't")-.05);B(L(11,'she#1'),.8);[add(fx,L(11,'she#1')+i*.05,piano(m_,1.4),.45) for i,m_ in enumerate((72,76,79,84))]
    whoo(L(12),.4);B(L(12,'fired'),.7);add(fx,L(12,'fixed')-.1,thud(),1.2);add(fx,L(13,'blame')-.1,nrm(bp(nz(.45),600,5000))*np.hanning(int(.45*SR)),.9);sadp(L(13),L(14),.9);end_(14);beatbed(L(14),END-.1,Mn2,92,1.05)
if K=='rm2':
    beatbed(0,L(3)-.05,Mn2,100,1.05);B(.02,.8);ks([L(0,"kai's")-.2+i*.17 for i in range(3)]);add(fx,L(1),creak(.7),.6);sting(L(1,'five'),.5);[add(fx,L(1,'million')+i*.05,coin(76+i*3),.4) for i in range(4)];P(L(2,'lost'))
    B(L(3),1.1);add(mu,L(3),drone(31,L(5)-L(3)),1.9);hb(L(3),L(4,'who'),.6);riser(L(4),L(4,'who')-.05,1.);sting(L(4,'who')-.05,1.);dots(L(4,'who')+.3,L(5)-.1,.2);whoo(L(5),.4);beatbed(L(5),L(6)-.05,Mn2,96,.9);B(L(5,"phone's"),.8)
    P(L(6),L(6)+.18);add(mu,L(6),drone(33,L(7)-L(6)),1.9);click2(L(6,'and')-.1);riser(L(6,'and'),L(7)-.08,1.2);sting(L(7)-.08,1.3);beatbed(L(8),L(10)-.05,Mn,94,1.05);P(L(8,'kai'),L(8,'jordan'));note(L(8,'warning')-.3);whoo(L(9),.4);add(fx,L(9,'cash'),coin(79),.7)
    click2(L(10));B(L(10),.8);beatbed(L(10)+.1,L(13)-.05,Mj,104,1.05);riser(L(11),L(11,'ticket'),.6);[add(fx,L(11,'ticket')+i*.05,piano(m_,1.2),.45) for i,m_ in enumerate((72,76,79,84))];steps(L(12),L(12,'we')-.2,3);sting(L(12,'we')-.1,.8);add(fx,L(13),cheer_(2.2),.5);[add(fx,L(13)+i*.05,coin(70+i),.35) for i in range(14)]
    beatbed(L(13),L(14),Mj,118,1.15);end_(14);beatbed(L(14),END-.1,Mn2,92,1.05)
if K=='al2':
    add(fx,.05,knk(),.6);add(fx,.3,coin(60),.4);add(fx,L(0,'opened')-.05,creak(1.1),.9);add(mu,0,drone(33,L(3)),1.9);hb(.2,L(1),.5);B(L(1,'you'),.7);[add(mu,L(1,'you')+i*.4,piano(m_,2.),.7) for i,m_ in enumerate((69,72,76))];riser(L(2),L(2,'is')-.05,.6);sting(L(2,'ellie'),.8)
    pulse(L(3),L(6),.95);click2(L(3,'my'));note(L(3,'the')-.05);whoo(L(4),.4);P(L(4,'green'));B(L(4,'mole'),.7);P(L(5));riser(L(5,'and'),L(5,'mirror'),.9);sting(L(5,'mirror')-.1,.8)
    note(L(6)+.05);msg(L(6,'cropped')-.4);riser(L(6,"here's"),L(7),.8);click2(L(7));B(L(7),.6);sadp(L(7),L(8)-.05,.9);hb(L(8)-.6,L(9),.6);sting(L(8,'baby')-.1,1.1);sadp(L(8,'too')+.2,L(9),.9)
    add(mu,L(9),drone(33,L(10)-L(9)),1.7);add(fx,L(9)-.0,thud(),1.);add(fx,L(9,'same#1')-.05,thud(),1.);riser(L(9,"isn't"),L(10)-.03,1.2);sting(L(10)-.03,1.3);sadp(L(10)+.3,L(14),1.05);add(fx,L(11),nrm(bp(nz(.4),600,5000))*np.hanning(int(.4*SR)),.8);steps(L(12),L(12,'behind'),4);B(L(13,"i'm"),.8)
    end_(14);sadp(L(14),END-.1,1.)
if K=='al':
    note(.02);beatbed(0,L(1),Mj,84,.6,piano,0);B(L(0,'by'),.4);whoo(L(1),.3);typ(L(1,'before')-.05,L(1,'before')+.95,.3)
    pulse(L(1),L(5),.85);add(fx,L(2),shut(),.6);B(L(2,'hugging')+.1,.7);[(add(fx,L(q),shut(),.6),whoo(L(q),.3)) for q in(3,4)];riser(L(3,'back')-.35,L(3,'back')+.05,.5);B(L(3,'back')+.05,.8);riser(L(4,'across')-.35,L(4,'across')+.05,.5);B(L(4,'across')+.05,.8)
    [add(fx,L(5)+i*.06,click(),.4) for i in range(int((L(5,'two')-L(5))/.06))];[(B(L(5,w)-.05,.8+.1*i),add(fx,L(5,w)-.05,shut(),.7)) for i,w in enumerate(('two','five','ten'))];riser(L(5),L(5,'ten'),.9)
    sadp(L(6),L(8),.85);typ(L(7,'bracelet'),L(7,'bracelet')+.7,.3);sting(L(7,'name')-.1,.9);whoo(L(8),.4);msg(L(8,'she')-.06);B(L(8,'never'),.7);add(mu,L(8),drone(33,L(11)-L(8)),1.8);hb(L(8),L(12))
    dots(L(9,'loads'),L(9,'loads')+.5,.25);riser(L(9,'loads'),L(9,'front'),.8);sting(L(9,'front'),.7);add(fx,L(10),shut(),1.);B(L(10),1.);msg(L(11,"i'm")-.06);B(L(11,'done'),.7);d=L(12)-.75;add(mu,L(11),drone(29,END-L(11)-.1),2.1)
    add(fx,d,bell(),1.);add(fx,L(12)+.1,bell(),.9);riser(d-.6,d,.5);B(d,.6);[add(fx,L(12)+.9+i*.18,knk(),.9) for i in range(2)];end_(13);pulse(L(13),END-.1,.9)
os.chdir('/home/claude/tri')
w=wave.open(f"{K}{'_t' if TT else ''}_vo.wav");v=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.;v=resample_poly(v,SR,w.getframerate()) if SR!=w.getframerate() else v;vo=np.zeros(n);vo[:min(n,len(v))]=v[:n]
def wr(b,p,pk):
    b=nrm(b)*pk;k=int(.15*SR);b[-k:]*=np.linspace(1,0,k)
    with wave.open(p,'wb') as h:h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((b*32767).astype('<i2').tobytes())
wr(vo,'_v.wav',.95);wr(np.tanh(mu*1.0/np.percentile(np.abs(mu),99.5)*.8),'_m.wav',.8);wr(np.tanh(fx*1.1),'_f.wav',.8)
subprocess.run(['ffmpeg','-v','error','-y','-i','_v.wav','-i','_m.wav','-i','_f.wav','-filter_complex','[0]acompressor=threshold=0.1:ratio=3:attack=5:release=80:makeup=1.5,asplit=2[v][k];[1]volume=0.34[m];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=220[d];[2]volume=0.36[s];[v][d][s]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aformat=channel_layouts=stereo','-ar','48000','-c:a','aac','-b:a','192k',f"{K}{'_t' if TT else ''}.m4a"],check=True);print(K,'mixed',round(END,1))
