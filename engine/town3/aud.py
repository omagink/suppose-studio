import sys,json,re,subprocess,wave,os,numpy as np
from scipy.signal import resample_poly
K=sys.argv[1]; TT=len(sys.argv)>2; J=json.load(open(f"/home/claude/t3/{K}{'_t' if TT else ''}.json")); END=J['END']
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
def ringt(d=.85): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*660*t)*(np.sin(2*np.pi*10*t)>0)+np.sin(2*np.pi*880*t)*(np.sin(2*np.pi*10*t)<=0))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.05).clip(0)*.3+.12*nrm(lp(nz(d),160))[:len(t)]
def rings(a,b,v=.8):
    t=a
    while t<b-.2: add(fx,t,ringt(min(.85,b-t)),v); t+=1.5
def static(d): x=nrm(bp(nz(d),700,6000)); return x*(.5+.5*np.random.default_rng(2).random(len(x)//200+1).repeat(200)[:len(x)])
def fire(d): x=nrm(lp(nz(d),500))*.5; r=np.random.default_rng(3); y=nz(d); y=nrm(bp(y,1500,7000))*np.repeat((r.random(len(y)//300+1)>.93)*r.random(len(y)//300+1),300)[:len(y)]; return x+y
def sadp(t0,t1,v=.8):
    c=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]];t=t0;k=0
    while t<t1-.3: ch=c[k%4];add(mu,t,strings([m-12 for m in ch],min(2.3,t1-t+.3)),1.2*v);[add(mu,t+j*.27,piano(m+12,2.),.8*v) for j,m in enumerate((ch[0],ch[2],ch[1]+12,ch[2])) if t+j*.27<t1];t+=2.15;k+=1
def hb(a,b,v=.6):
    t=a
    while t<b: add(fx,t,heart(),v); t+=max(.42,.95-(t-a)*.04)
def puff(): x=lp(nz(.5),1200); return nrm(x)*np.hanning(len(x))
def cheer2(t,v=.3): add(fx,t,cheer_(1.4),v)
def shine(t,v=.4): [add(fx,t+i*.05,piano(m,1.4),v) for i,m in enumerate((72,76,79,84))]
def paper(t,v=.5): add(fx,t,nrm(bp(nz(.4),400,2500))*np.hanning(int(.4*SR)),v)
def siren_(d): t=np.arange(int(d*SR))/SR; ph=2*np.pi*np.cumsum(850+300*np.sin(2*np.pi*1.6*t))/SR; return lp(np.sign(np.sin(ph))*.5+np.sin(ph)*.5,2600)*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.2).clip(0)*.4
def crack():
    n_=int(.5*SR);o=np.zeros(n_);r=np.random.default_rng(5)
    for i in range(9): 
        j=int((.012+.03*i*r.random())*SR);x=nrm(bp(nz(.06),900,6000));x=x*np.exp(-np.arange(len(x))/SR*90);o[j:j+len(x)]+=x[:max(0,n_-j)]*(1-.07*i)
    return o
def boing(d=.5): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*np.cumsum(180+120*np.sin(2*np.pi*11*t)*np.exp(-t*5)+140*t)/SR)*np.exp(-t*6)
if K=='bend':
    add(fx,0,siren_(2.),.4);add(fx,.02,thud(),.9);B(.02,.8);beat(.1,L(5)-.05,Mj,122,pluck,1.);shine(L(0,'straight'),.3);B(L(1,'ten'),.9);add(fx,L(1,'ten')+.1,horn(55,.3),.4);[add(fx,L(2)+i*.55,boing(.35),.3) for i in range(3)];steps(L(2,'so'),L(2,'across')-.1,2.4);P(L(2,'store'));add(fx,L(2,'across')+.15,horn(52,.35),.4)
    add(fx,L(3),siren_(2.),.35);add(fx,L(3),thud(),.8);add(fx,L(4)+.35,static(.8)*np.hanning(len(static(.8))),.2);x=nrm(bp(nz(.9),2500,9000));add(fx,L(4,'and')+.15,x*np.exp(-np.arange(len(x))/SR*6),1.);B(L(4,'and')+.15,1.1);add(fx,L(4,'and')+.8,thud(),.8);add(fx,L(4,'and')+1.0,thud(),.8);add(fx,L(4,'swat'),siren_(1.6),.3)
    beat(L(5),L(7)-.05,Mn,96,creep,1.);whoo(L(5,'sells'));shine(L(5,'sells')+.05,.45);P(L(6,'pocket'),L(6,'school'));add(fx,L(6,'the#2')+.05,boing(.6),.6);whoo(L(6,'the#2'),.5)
    sadp(L(7),L(9)-.05,.8);hb(L(7),L(8),.4);P(L(8,'leaning'),L(8,'pretending'));beat(L(9),L(10)-.05,Mj,100,pluck,.7,0);add(mu,L(10),drone(33,L(11,'up')+.4-L(10)),1.6);hb(L(10),L(11,'up')+.3,.55);riser(L(11),L(11,'up')+.42,1.)
    c=L(11,'up')+.42;add(fx,c,crack(),1.5);B(c,1.2);add(mu,L(12),strings([60,64,67,72],L(13)-L(12)),2.2);shine(L(12),.6);shine(L(12,'posture'),.5)
    w=L(13,'dropped');add(fx,w+.42,thud(),1.);add(fx,w+.43,static(.12),.6);add(fx,w+.5,boing(.4),.35)
    add(mu,L(14),drone(31,L(15)-L(14)),1.9);steps(L(14,'he')-.5,L(14,'he')+.2,4);add(fx,L(14,'locked'),knk(),1.);add(fx,L(14,'locked')+.08,thud(),.5);whoo(L(14,'curtains')-.5,.6);riser(L(15),L(15,'straight'),1.);c=L(15,'straight');add(fx,c,crack(),1.5);B(c,1.1)
    sadp(L(16),L(17)-.05,1.1);riser(L(17),L(17,"she's"),.8);B(L(17,"she's"),1.);add(fx,L(17,"she's"),crack(),1.1);add(mu,L(17,"she's"),strings([48,55,60,64],L(18)-L(17,"she's")),2.2)
    k=L(18,'knocked');add(mu,L(18),drone(33,L(19)-L(18)),1.6);[add(fx,k+.05+i*.2,knk(),1.4) for i in range(3)];add(fx,L(19),siren_(3.2),.4);B(L(19),1.);beat(L(19),L(19,'angle')+.5,Mn,126,pluck,.9);z=L(19,'angle')+.62;add(fx,z,boing(.7),.9);add(fx,z+.12,horn(50,.45),.5);beat(z+.2,END-.15,Mj,122,pluck,.8)
if K=='btn2':
    ka=lambda t,v=1.:(add(fx,t,thud(),1.1*v),add(fx,t+.02,boom(),.7*v))
    air=lambda a,d,v=.5:add(mu,a,strings([69,76,81,88],d)*.6+0,v); kn=lambda t,v=1.3:[add(fx,t+x,knk(),v) for x in(0,.2,.5,.7)]
    B(.02,1.3);add(fx,.02,creak(1.1),1.1);whoo(.1,.9);add(fx,.05,crack(),.8);add(mu,0,drone(31,L(0,'and')),1.9);w=L(0,'and');whoo(w,.6);air(w,L(1)-w,1.4);B(L(0,'inside'),.7);[add(fx,w+.2+i*.23,horn(84+i%3*3,.08),.10) for i in range(5)]
    add(mu,L(1),drone(33,L(2)-L(1)),1.5);steps(L(1,'look'),L(1,'look')+1.1,4);hb(L(2),L(3),.5);add(mu,L(2),strings([57,60,64],L(3)-L(2)),1.1);B(L(2,'street'),.9)
    air(L(3),L(6)-L(3),1.6);add(mu,L(3),drone(36,L(6)-L(3)),1.3);[whoo(L(3,x),.4) for x in('no','no#1','just')];[add(fx,L(4)+i*.17,horn(82+(i*5)%9,.09),.16) for i in range(14)];x=nrm(bp(nz(2.2),600,3000))*np.hanning(int(2.2*SR));add(fx,L(4),x,.35);add(fx,L(5,'bus')-.1,horn(53,.8),.35);B(L(5,'mountain'),1.)
    P(L(6,'got'));beat(L(6),L(7)-.05,Mn,104,pluck,.75);ka(L(6,'delete'));add(fx,L(6,'delete')+.12,poof(),1.);riser(L(6,'it#1'),L(6,'somewhere')+.05,.9);add(fx,L(6,'somewhere')+.05,boing(.3),.6);shine(L(6,'somewhere')+.05,.4)
    sadp(L(7),L(8,'and')-.05,.9);kn(L(8,'knock'));B(L(8,'knock'),.9);add(mu,L(8,'and'),drone(31,L(10)-L(8,'and')),1.9);kn(L(8,'on')+.05,1.);hb(L(8,'on'),L(10),.6);B(L(9,"don't"),.8)
    air(L(10),L(11)-L(10),1.2);kn(L(10)+.25,.7);add(fx,L(10,'he'),x[:SR],.3)
    add(fx,L(11,'door')-.1,creak(1.1),1.1);riser(L(11),L(11,'open'),.8);air(L(11,'open'),L(12)-L(11,'open'),1.4);sadp(L(12),L(14)-.05,1.);hb(L(13),L(14),.4)
    B(L(14,'max'),1.2);add(mu,L(14),drone(31,L(15)-L(14)),1.8);[add(mu,L(14,'max')+.1+i*.3,creep(m,1.8),.8) for i,m in enumerate((69,72,76,68))]
    riser(L(15),L(15,'brother'),1.);B(L(15,'brother'),1.3);add(mu,L(15,'brother'),drone(28,END-L(15,'brother')-.1),2.2);[add(mu,L(16)+.2+i*.52,creep(m,2.),.8) for i,m in enumerate((69,68,64,60,57)) if L(16)+i*.52<END-.6];B(L(16,'brother')+.35,1.)
if K=='srch':
    add(fx,.02,pop(),.9);add(fx,.02,thud(),.8);B(.03,.8);whoo(.1,.8);beat(.1,L(5)-.05,Mj,112,pluck,.85);P(L(0,'search'));[add(fx,L(1)+.25*i,pop(),.35) for i in range(4)];add(fx,L(2,'crayon')+.2,crack(),.9);add(fx,L(2,'crayon')+.24,boing(.25),.4);P(L(3),L(4));B(L(3,'quit'),.5);add(fx,L(4,'mayor#1'),boing(.35),.5)
    beat(L(5),L(6)-.05,Mj,108,pluck,.75);P(L(5,'one'));B(L(5,'midnight'),.6);steps(L(6),L(6)+1.7,3);add(mu,L(6),strings([57,60,64],L(7)-L(6)),1.1)
    B(L(7,'how'),.9);add(fx,L(7,'how')-.02,pop(),.8);add(mu,L(7),drone(33,L(8)-L(7)),1.5);B(L(7,'adopted'),1.);hb(L(7,'adopted'),L(8),.5)
    sadp(L(8),L(10)-.05,.95);add(fx,L(10,'how'),pop(),.8);shine(L(10,'how'),.5);sadp(L(10),END-.2,1.15);add(mu,L(10,'know'),strings([60,64,67,72],END-L(10,'know')-.1),1.6)
if K=='batt':
    bp_=lambda t,v=.5:[add(fx,t+i*.13,horn(84,.07),v*.5) for i in range(2)]
    B(.02,.9);steps(0,L(1),8);[bp_(.1+i*.62) for i in range(4)];beat(0,L(1)-.05,Mn,138,pluck,.9);x=np.sin(2*np.pi*np.cumsum(np.linspace(620,90,int(.55*SR)))/SR)*np.linspace(1,0,int(.55*SR))*.4;add(fx,L(1,'dies'),x,.8);add(fx,L(1,'dies')+.5,thud(),1.3);B(L(1,'dies')+.5,.8)
    beat(L(2),L(5)-.05,Mj,118,pluck,.85);[add(fx,L(2,'fight')+i*.22,boing(.15),.25) for i in range(4)];B(L(3,'he'),.8);[bp_(L(3,'one')+i*.6) for i in range(2)];steps(L(4),L(4,'just'),8);add(fx,L(4,'plug')-.1,knk(),.8);shine(L(4,'plug'),.5)
    beat(L(5),L(8)-.05,Mj,96,piano,.6,0);bp_(L(5,'three'),.4);add(mu,L(8),drone(33,L(9)-L(8)),1.4);add(mu,L(8),strings([57,60,64],L(9)-L(8)),1.1);bp_(L(8,'and'),.3);sadp(L(9),END-.2,1.2);add(fx,L(10,'plugging'),knk(),.7);shine(L(10,'plugging')+.08,.5);add(mu,L(10),strings([60,64,67,72],END-L(10)-.1),1.6)
if K=='wake':
    rg=lambda a,b,v=.5,q=0:[add(fx,a+i*.075,horn(88+q+(i%2)*3,.05),v*.45) for i in range(int((float(b)-float(a))/.075))]
    rg(0,.55,1.);add(fx,.55,poof(),1.4);B(.55,1.2);add(mu,.6,drone(31,L(1)-.6),1.5);add(fx,L(0,'disappears'),puff(),.8);beat(L(1),L(3)-.05,Mj,114,pluck,.85);[rg(L(1,'so')+i*.21,L(1,'so')+i*.21+.5,.45,i) for i in range(9)]
    [add(fx,L(2)+.2+i*.9,nrm(lp(nz(.6),260))*np.hanning(int(.6*SR)),.5) for i in range(2)];x=nrm(bp(nz(float(L(3)-L(2,'and'))),900,5000));add(fx,L(2,'and'),x*.25,1.);add(fx,L(2,'bathtub'),boing(.3),.5)
    add(mu,L(3),strings([57,60,64],L(4)-L(3)),1.1);add(mu,L(3),drone(33,L(4)-L(3)),1.);[rg(L(4)+i*.17,L(4)+1.5,.35,i) for i in range(5)];add(mu,L(4),drone(31,L(5)-L(4)),1.4);B(L(5)+.55,1.);add(mu,L(5,'and'),strings([60,64,67],2.),.9)
    hb(L(6),L(9),.5);add(mu,L(6),drone(33,L(8)-L(6)),1.6);riser(L(7),L(7,'after'),.9);B(L(7,'after'),1.1);add(mu,L(8),drone(31,L(9)-L(8)),1.4);B(L(8,'note'),.8);paper(L(9)-.1,.7);sadp(L(9),END-.2,1.2);add(mu,L(10),strings([60,64,67,72],END-L(10)-.1),1.7);shine(L(10)+1.3,.35)
if K=='ny':
    tk=lambda t,v=.5:(add(fx,t,coin(60),v),add(fx,t,knk(),.25*v)); fw=lambda t,v=.5:(whoo(t,.6*v),add(fx,t+.25,thud(),.8*v),add(fx,t+.27,puff(),.9*v),paper(t+.32,.7*v))
    B(.02,1.);whoo(.1,.9);[tk(.1+i*.5,.7) for i in range(5)];add(mu,0,drone(33,L(1)),1.6);riser(.2,L(1),.9)
    beat(L(1),L(2)-.05,Mj,120,pluck,.95);cheer2(L(1,'everybody'),.7);fw(L(1,'midnight'));fw(L(1,'goes'));shine(L(1,'2027'),.5)
    B(L(2),1.);add(mu,L(2),drone(31,1.),1.4);beat(L(2,'and'),L(3)-.05,Mn,116,pluck,.8);[paper(L(2,'and')+i*.52,.8) for i in range(3)]
    beat(L(3),L(5)-.05,Mj,116,pluck,.9);P(L(3,'see'),L(3,'next'));add(fx,L(3,'every')+.05,crack(),.7);add(fx,L(4,'ex')+.1,boing(.4),.5);[(paper(L(4,'kevin')+i*.16,.6),add(fx,L(4,'kevin')+i*.16,pop(),.35)) for i in range(9)]
    add(mu,L(5),drone(33,L(6)-L(5)),1.7);hb(L(5),L(6),.6);add(fx,L(5,'opened')+.1,creak(.7),.7);riser(L(6),L(6,'had'),1.);[paper(L(6)+i*.09,.6) for i in range(12)];[P(L(6,'had')+i*.05) for i in range(9)];B(L(6,'my'),.9)
    add(mu,L(6,'had'),drone(31,L(7)-L(6,'had')),1.5);B(L(7,"mom's"),1.2);add(mu,L(7,"mom's"),strings([45,48,52],L(8)-L(7,"mom's")+.4),1.8)
    sadp(L(8),L(9,'saw')-.05,1.);t=L(9,'saw');B(t,1.1);add(mu,t,drone(29,L(10)-t),2.1);add(fx,t,fire(L(10)-t),.8);riser(t,L(9,'2027')+.3,.9)
    sadp(L(10),L(11)-.05,1.1)
    for w_ in('ten','nine','eight'): B(L(11,w_),.9);add(fx,L(11,w_),horn(45,.5),.35)
    add(mu,L(11),strings([45,52,57,60],END-L(11)-.2),2.0);add(mu,L(11),drone(33,END-L(11)-.2),1.5);[tk(L(11)+i*.5,.45) for i in range(int((END-L(11))/.5))];add(fx,L(11),fire(END-L(11)),.35)
if K=='btn1b':
    ka=lambda t,v=1.:(add(fx,t,thud(),1.1*v),add(fx,t+.02,boom(),.7*v),add(fx,t+.12,coin(76),.8*v),add(fx,t+.2,coin(81),.7*v),paper(t+.1,.7*v))
    add(fx,.0,thud(),1.);add(fx,.16,poof(),1.3);B(.16,1.4);add(fx,.17,crack(),.9);add(mu,.1,drone(29,1.4),2.);whoo(.3,.7);ka(L(1,'pressed')+.05,1.1);shine(L(1,'thousand'),.5);whoo(L(2)+.1,.8);whoo(L(2)+.7,.5);beat(L(2),L(4)-.05,Mj,108,pluck,.95);P(L(2,'button'))
    ka(L(3,'press')+.12);riser(L(4),L(4,'something')+.1,.9);t=L(4,'something')+.1;add(fx,t,poof(),1.2);B(t,1.1);add(mu,t,drone(33,L(6)-t),1.4);P(L(5,'never'))
    beat(L(6),L(9)-.05,Mj,112,pluck,.9);ka(L(6,'pressed')+.05,.9);ka(L(6,'twice')+.05,.9);add(fx,L(6,'boat'),horn(46,.7),.6);
    [ (add(fx,L(7,'kevin#1')+i/3.6,boing(.22),.5),add(fx,L(7,'kevin#1')+i/3.6+.06,coin(72+i%5*2),.55)) for i in range(int((float(L(8))-float(L(7,'kevin#1')))*3.6))]
    add(mu,L(9),drone(31,L(10)-L(9)),1.5);x=nrm(bp(nz(2.4),200,900))*np.hanning(int(2.4*SR));add(fx,L(9,'last'),x,.35);B(L(10)+.02,.6);add(fx,L(10,'bird')+.35,boing(.4),.4)
    sadp(L(11),L(12)-.05,.95);add(mu,L(12),drone(33,L(13)-L(12)),1.7);steps(L(12),L(13),5);hb(L(12),L(13),.5)
    riser(L(13)-.5,L(13,'press')+.06,.8);ka(L(13,'press')+.06,1.1);hb(L(13,'i'),L(14),.45);add(mu,L(13,'i'),drone(33,L(14)-L(13,'i')),1.5)
    ka(L(14,'two')+.05,1.1);add(fx,L(14,'two')+.15,puff(),.8);ka(L(14,'three')+.05,1.2);shine(L(14,'in'),.45);cheer2(L(14,'in'),.2)
    beat(L(14,'three')+.1,L(15,'and')-.05,Mj,122,pluck,.85);steps(L(15),L(15,'and'),9);B(L(15,'stopped'),1.1);add(mu,L(15,'stopped'),drone(31,L(16)-L(15,'stopped')),1.7);hb(L(15,'stopped'),L(16),.5)
    riser(L(16),L(16,'just'),1.1);B(L(16,'grass'),1.2);sadp(L(16,'grass'),L(17)-.05,1.)
    rings(L(17)-.3,L(17,'it'),.85);add(mu,L(17),drone(33,L(18)-L(17)),1.6);creep(57,1.);[add(mu,L(18)+i*.62,creep(m,2.),.8) for i,m in enumerate((69,72,76,68)) if L(18)+i*.62<L(18,'cold')]
    B(L(18,'cold')+.42,1.2);add(mu,L(18,'cold')+.3,strings([45,57,60,68],END-L(18,'cold')-.4),2.)
if K=='btn1':
    ka=lambda t,v=1.:(add(fx,t,thud(),1.1*v),add(fx,t+.02,boom(),.7*v),add(fx,t+.12,coin(76),.8*v),add(fx,t+.2,coin(81),.7*v),paper(t+.1,.7*v))
    whoo(.12,.9);whoo(.7,.6);B(.02,.9);beat(0,L(2)-.05,Mj,108,pluck,.95);P(L(0,'button'))
    ka(L(1,'press')+.12);riser(L(2),L(2,'something')+.1,.9);t=L(2,'something')+.1;add(fx,t,poof(),1.2);B(t,1.1);add(mu,t,drone(33,L(4)-t),1.4);P(L(3,'never'))
    beat(L(4),L(8)-.05,Mj,112,pluck,.9);ka(L(4,'pressed')+.05,.9);ka(L(4,'twice')+.05,.9);add(fx,L(4,'boat'),horn(46,.7),.6);ka(L(5,'pressed')+.05,.9);paper(L(5,'and'),.9);cheer2(L(5,'quit'),.4)
    [ (add(fx,L(6,'kevin#1')+i/3.6,boing(.22),.5),add(fx,L(6,'kevin#1')+i/3.6+.06,coin(72+i%5*2),.55)) for i in range(int((float(L(7))-float(L(6,'kevin#1')))*3.6))]
    add(mu,L(8),drone(31,L(9)-L(8)),1.5);x=nrm(bp(nz(2.4),200,900))*np.hanning(int(2.4*SR));add(fx,L(8,'last'),x,.35);B(L(9)+.02,.6);add(fx,L(9,'bird')+.35,boing(.4),.4)
    sadp(L(10),L(11)-.05,.95);add(mu,L(11),drone(33,L(12)-L(11)),1.7);steps(L(11),L(12),5);hb(L(11),L(12),.5)
    riser(L(12)-.5,L(12,'press')+.06,.8);ka(L(12,'press')+.06,1.1);hb(L(12,'i'),L(13),.45);add(mu,L(12,'i'),drone(33,L(13)-L(12,'i')),1.5)
    ka(L(13,'two')+.05,1.1);add(fx,L(13,'two')+.15,puff(),.8);ka(L(13,'three')+.05,1.2);shine(L(13,'in'),.45);cheer2(L(13,'in'),.2)
    beat(L(13,'three')+.1,L(14,'and')-.05,Mj,122,pluck,.85);steps(L(14),L(14,'and'),9);B(L(14,'stopped'),1.1);add(mu,L(14,'stopped'),drone(31,L(16)-L(14,'stopped')),1.7);hb(L(14,'stopped'),L(15),.5)
    whoo(L(15),.4);whoo(L(15,'there#1'),.4);riser(L(16),L(16,'just'),1.1);B(L(16,'grass'),1.2);sadp(L(16,'grass'),L(17)-.05,1.)
    rings(L(17)-.3,L(17,'it'),.85);add(mu,L(17),drone(33,L(18)-L(17)),1.6);creep(57,1.);[add(mu,L(18)+i*.62,creep(m,2.),.8) for i,m in enumerate((69,72,76,68)) if L(18)+i*.62<L(18,'cold')]
    B(L(18,'cold')+.42,1.2);add(mu,L(18,'cold')+.3,strings([45,57,60,68],END-L(18,'cold')-.4),2.)
if K=='pick':
    cheer2(L(0),.35);beat(0,L(6)-.05,Mj,106,pluck,.95);P(L(0,'pick'),L(1,'one'),L(1,'one#1'),L(3),L(4),L(5));whoo(L(0,'own')-.1);shine(L(0,'own'),.3);add(fx,L(5,'he'),horn(55,.25),.4);whoo(L(2))
    sadp(L(6),L(9)-.05,.75);[P(L(7)+i*.15) for i in range(8)];steps(L(7,'and'),L(8)-.1,3)
    beat(L(9),L(12,'he')-.05,Mj,112,pluck,.95);B(L(9,'ten'),.8);cheer2(L(9,'ten'));add(fx,L(10),horn(60,.2),.35);P(L(10,'homework'));whoo(L(11));add(fx,L(11)+.6,thud(),.6)
    B(L(13),.7);sadp(L(12,'he'),L(16),.9);cheer2(L(16),.6);B(L(17),.7);sadp(L(17),L(21),1.);steps(L(18),L(18)+2,5);[P(L(19)),P(L(20))];shine(L(20),.35)
    riser(L(21),L(21,'him'),.8);B(L(21,'him'),1.);cheer2(L(21,'him')+.1,.4);sadp(L(22),L(23),.8);paper(L(22,'and')+.15,.6);riser(L(22,'photo'),L(23,'with'),.9);B(L(23),.6);B(L(23,'with'),1.);[add(mu,L(23,'birthmark')+i*.3,piano(m,2.4),.8) for i,m in enumerate((69,72,76))]
    hb(L(23,'birthmark'),L(25),.4);sadp(L(24),END-.2,1.05);B(L(25,'tell'),.6);add(mu,L(26,'and'),strings([60,64,67,72],END-L(26,'and')-.2),1.5);shine(L(26,'hope'),.45)
if K=='mute':
    tick=lambda t,v=.4:add(fx,t,coin(60),v)
    beat(0,L(6)-.05,Mj,102,pluck,.92);[tick(i*.25,.22) for i in range(1,8)];whoo(L(0,'number'));P(L(0,'number'));P(L(1));B(L(2,'zero'),1.);[tick(L(2)+i*.16,.25) for i in range(12)];P(L(3),L(4));cheer2(L(5),.35);[add(fx,L(5)+i*.24,piano(m,.5),.4) for i,m in enumerate((67,69,71,72,71,69,67,72,76,72))];add(fx,L(5,'pizza')+.2,horn(55,.25),.35)
    sadp(L(6),L(10)-.05,.85);B(L(8,'three'),.8);hb(L(8),L(9),.35)
    add(mu,L(10),drone(33,L(13)-L(10)),1.6);B(L(10,'you'),.9);sadp(L(11),L(12),.7);steps(L(12),L(13),5);add(fx,L(12),thud(),.6)
    riser(L(13),L(15),1.);[add(fx,L(13)+t_,horn(57,.55),.7) for t_ in(.35,1.1)];hb(L(14),L(15),.7);B(L(15),1.1);x=nrm(bp(nz(1.6),300,1500))*np.hanning(int(1.6*SR));add(fx,L(15,'look'),x,.9);[add(fx,L(15,'look')+t_,horn(57,.7),.9) for t_ in(0,.8)];add(fx,L(15,'look')+.55,M.whoosh(),1.)
    B(L(16),.9);hb(L(16),L(17),.5);B(L(17,'zero'),1.);sadp(L(17),L(23)-.05,1.05);P(L(18,'she'));[tick(L(20)+i*.17,.25) for i in range(int((float(L(21))-L(20))/.17))];[add(mu,L(22)+i*.35,piano(m,2.4),.7) for i,m in enumerate((64,67,72))]
    beat(L(23),L(24)-.05,Mj,92,piano,.7,0);sadp(L(24),END-.2,.9);shine(L(24,'and'),.5);add(mu,L(24,'and'),strings([60,64,67,72],END-L(24,'and')-.2),1.5)
if K=='jars':
    beat(0,L(5)-.05,Mj,104,pluck,.95);[add(fx,L(0,x)+.05,piano(m,1.2),.45) for x,m in(('town',79),('you',83),('sell',86))];P(L(1),L(2),L(2,'your'));add(fx,L(1,'paid'),coin(76),.7);add(fx,L(2,'five'),coin(64),.6);[add(fx,L(2,'thousand')+i*.08,coin(74+i*3),.5) for i in range(4)];B(L(3,'gone'),.9);steps(L(4),L(4,'so'),3);add(fx,L(4,'so'),horn(55,.3),.4)
    sadp(L(5),L(9)-.05,.8);P(L(6),L(7),L(8));add(fx,L(7),poof(),.6);add(mu,L(9),drone(33,L(10)-L(9)),1.5);add(fx,L(9,'i#1')+.1,coin(76),.6);add(fx,L(9,'i#1')+.3,coin(80),.6)
    add(mu,L(10),drone(31,L(11)-L(10)),1.5);riser(L(10),L(10,"what's"),.7);B(L(10,'name'),1.);hb(L(10,"what's"),L(11),.5)
    beat(L(11),L(12)-.05,Mn,112,pluck,.9);steps(L(11),L(11,'i#1'),4);add(fx,L(12),creak(1.),.6);riser(L(12),L(12,'and'),.8);B(L(12,'and'),.9);shine(L(12,'and'),.5)
    sadp(L(12,'and')+.3,L(24)-.05,1.);[add(fx,L(13,x) if x else L(13),piano(m,1.6),.45) for x,m in(('',76),('our#1',79),('me',84))];B(L(14,'me'),.6);paper(L(17));B(L(18),.7);B(L(18,'paid'),1.1);add(fx,L(18,'paid'),thud(),.9);hb(L(18,'paid'),L(19),.4);add(fx,L(20)+.55,thud(),.5);[add(fx,L(21,'million')+i*.08,coin(74+i*3),.4) for i in range(5)];B(L(21,'he'),.7);shine(L(22,'it'),.6);add(mu,L(22,'it'),strings([60,64,67,72],L(23)-L(22,'it')),1.5)
    beat(L(24),END-.25,Mj,92,piano,.8,0);cheer2(L(24,'terrible'),.3);shine(L(25,'and'),.45);add(mu,L(25),strings([60,64,67,72],END-L(25)-.2),1.2)
if K=='lie':
    beat(0,L(16)-.1,Mn,100,pluck,.95)
    whoo(L(1));B(L(1),.7);add(fx,L(2,4)-.05,poof(),1.);B(L(2,4)-.05,.8);[whoo(L(i),.25) for i in(3,4,5,6,8,9,13,14)];P(L(4)+.3,L(5)+.3);add(fx,L(6),horn(55,.3),.4);add(fx,L(7,6),pop(),.6)
    add(fx,L(10,5),horn(46,.45),.7);B(L(10,5),.5);add(fx,L(11,4),horn(44,.5),.7);[add(fx,L(11,4)+.1+i*.1,pluck(76-i*3,.3),.7) for i in range(6)];add(fx,L(12,6),pop(),.6);B(L(13),.5);[add(fx,L(14)+.1+i*.11,step(),.6) for i in range(9)]
    t=L(16)
    while t<L(23)+.8: add(fx,t,beep(880,.08),.18);t+=.78
    add(fx,L(23)+1.1,beep(880,min(1.2,J['L'][23]['e']-L(23)-1.1)),.16)
    c=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]];t=L(16);k=0
    while t<L(24)-.3: ch=c[k%4];add(mu,t,strings([m-12 for m in ch],2.3),1.3);[add(mu,t+j*.27,piano(m+12,2.),.75) for j,m in enumerate((ch[0],ch[2],ch[1]+12,ch[2]))];t+=2.15;k+=1
    B(L(17,7),.8);steps(L(24)+.1,L(25)-.2,1.3);add(mu,L(24),strings([45,52],2.6),1.)
    B(L(25),1.);add(fx,L(25),horn(67,.3),.6);beat(L(25),L(30)-.1,Mj,112,pluck,.9);B(L(26),.5);[(add(fx,x,coin(79),.7),P(x)) for x in(L(27,4),L(28),L(28,4)+.4)]
    riser(L(29),L(30),.6);B(L(30),1.);[add(fx,L(30)+.02+i*.06,piano(m,1.8),.6) for i,m in enumerate((72,76,79,84,88))];beat(L(30),END-.2,Mj,112,pluck,1.);add(fx,L(30),cheer_(2.5),.25);P(L(31,3))
if K=='words':
    beat(0,L(12,3),Mn,96,creep,1.);P(*[L(1)+.05,L(2)+.05,L(3)+.05]);whoo(L(4),.6);add(fx,L(4,3),cheer_(1.),.25);[whoo(L(i),.25) for i in(2,3,5,7,8,10,11)]
    B(L(6,2),1.);add(fx,L(6,2),horn(43,.5),.5);add(fx,L(9,5),coin(76),.7);[add(fx,L(10,4)+i*.071,click(),.3) for i in range(12)];[add(fx,L(11)+i*(J['L'][11]['e']-L(11))/7,click(),.7) for i in range(5)]
    q=J['L'][12]['e']-1.0;add(fx,q,zap(),.8);B(q,1.);add(mu,L(12,3),drone(33,L(21)-L(12,3)),1.9)
    [(add(fx,L(13,i),thud(),1.),B(L(13,i),.55)) for i in(4,5,6)];add(fx,L(14),creak(1.1),.45)
    t=L(14)
    while t<L(19): add(fx,t,heart(),.55);t+=max(.45,.95-(t-L(14))*.03)
    riser(L(16),L(16,5),.8);B(L(16,5),1.);add(fx,L(16,5),horn(33,.8),.6);riser(L(17),L(17,7),1.);B(L(17,7),.9)
    [add(mu,L(20)+i*.42,creep(m,1.2),.9) for i,m in enumerate((69,68,64,63,69,68))];[add(fx,L(20)+i*.5,click(),.5) for i in range(5)]
    beat(L(21),L(22,6),Mj,100,pluck,.8);steps(L(21)+.05,L(21)+1.3,4);B(L(22,6),.5);add(mu,L(22,6),strings([45,52,57],L(24)-L(22,6)),1.6);steps(L(24),L(25)-.3,1.5);riser(L(24),L(25,3),.9)
    B(L(25,3),1.);add(fx,L(25,3),horn(33,.9),.7);add(mu,L(25,3),drone(29,END-L(25,3)-.1),2.2);[add(fx,L(26)+i*.55,heart(),.8) for i in range(5)];B(L(26)+1.0,1.);x=strings([75,76,82,83],1.6);add(fx,L(26)+1.0,x*np.exp(-np.arange(len(x))/SR*1.5),1.6)
if K=='knock':
    if TT: add(fx,0,boom(),.6)
    add(fx,0,crick(3),.3);beat(0,L(4,5),Mn,96,creep,1.);steps(.1,1.3,3);add(fx,L(0,6)+.35,click(),1.);B(L(0,6)+.35,.8);B(L(1,4),.5);[add(fx,L(2)+i*.17,knk(),.6) for i in range(5)];whoo(L(2,4),.3);add(fx,L(3),horn(60,.25),.4);whoo(L(3,4),.3);P(L(3,4)+.1)
    add(fx,L(4,5),click(),1.);add(fx,L(4,6),click(),1.);B(L(4,6),1.);add(mu,L(4,5),drone(33,L(7)-L(4,5)),1.8)
    for l,w in((5,(1,2,3)),(12,(7,8,9))): [(add(fx,L(l,i),knk(),1.25),B(L(l,i),.6)) for i in w]
    beat(L(7),L(12),Mn,96,creep,1.);[add(fx,L(q)+.05+i*.17,knk(),.5) for q in(7,8) for i in range(4)];[whoo(L(i),.25) for i in(7,8,9,10)];add(fx,L(9,6),horn(65,.2),.3);P(L(9,9));B(L(10,9),.7);[(add(fx,L(11,i),coin(70+i*2),.6),P(L(11,i))) for i in(5,6,7,8)]
    B(L(12),.8);add(mu,L(12),drone(33,L(24)-L(12)),2.);B(L(13),.6)
    t=L(13)
    while t<L(24)-.2: add(fx,t,heart(),.5);t+=max(.42,1.-(t-L(13))*.028)
    [add(fx,L(14)+.1+i*.35,knk(),.4) for i in range(5)];[add(mu,L(q)+i*.5,creep(m,1.4),.8) for q in(17,18) for i,m in enumerate((69,68,64))]
    B(L(15,3),.6);B(L(20),1.);riser(L(20),L(21),.9);B(L(21),.9);add(fx,L(21),horn(33,.7),.5);riser(L(22),L(22,10),1.1);B(L(22,10),1.);x=lp(nz(1.6),900);add(fx,L(23),nrm(x)*np.hanning(len(x)),.2)
    B(L(24,4),1.);x=strings([75,76,82,83,89],1.8);add(fx,L(24,4),x*np.exp(-np.arange(len(x))/SR*1.2),2.);add(mu,L(24,4),drone(28,END-L(24,4)),2.4)

if K=='call':
    if TT: add(fx,0,boom(),1.);add(fx,0,fire(L(0,'phone')),.4)
    beat(0,L(6)-.1,Mn,98,creep,1.);whoo(L(0,'phone'));rings(L(1),L(2),.5);P(L(2,'buy'),L(3,"don't"),L(4,'kevin#1'));add(fx,L(2,'so'),cheer_(1.2),.25);whoo(L(3),.3);whoo(L(4),.4);B(L(4,'no'),.8);add(fx,L(4,'no'),horn(46,.4),.5);[add(fx,L(5)+i*.42,click(),.5) for i in range(5)]
    add(mu,L(6),drone(33,L(11)-L(6)),1.8);rings(L(6,'the#0'),L(7),1.);B(L(7,'but'),.6);add(fx,L(7,'but'),fire(L(8)-L(7,'but')),.35);add(fx,L(8),static(L(10)-L(8)),.10);hb(L(8),L(9),.5)
    add(fx,L(9),fire(L(10)-L(9)),.4);add(fx,L(9,"don't")+.38,static(max(.2,L(9,'let')-L(9,"don't")-.38)),1.);B(L(9,"don't"),1.);B(L(9,'let'),.9);[add(fx,L(10,'dead')+i*.4,beep(480,.2),.5) for i in range(3)]
    beat(L(11),L(14,'i#1')-.05,Mn,108,pluck,.95);[whoo(L(11,x),.3) for x in('i#1','i#2')];steps(L(11),L(11,'i#2'),1.4);add(fx,L(11,'locked')+.05,click(),1.);add(fx,L(11,'locked')+.1,thud(),.8);[add(fx,L(12)+.2+i*.24,step(),.7) for i in range(5)];add(fx,L(13),nrm(lp(nz(2.2),300))*np.hanning(int(2.2*SR)),.6);add(fx,L(13)+.2,horn(58,.35),.6)
    sadp(L(14,'i#1'),L(15)-.1,.6);rings(L(15),L(17),1.);B(L(15),.7);add(mu,L(15),drone(33,L(24)-L(15)),2.);B(L(16),.6);hb(L(17),L(24),.55)
    for a,b in((18,19),(20,22),(23,24)): add(fx,L(a),fire(L(b)-L(a)),.35)
    riser(L(20),L(21),.8);B(L(21,"don't"),.9);B(L(21,'stop'),1.);add(mu,L(21,'stop'),strings([44,45,51],2.6),1.5);riser(L(23),L(24),1.);B(L(24,'house'),1.);add(fx,L(24,'house'),horn(33,.9),.7);add(fx,L(24),fire(END-L(24)),.55);add(mu,L(24),drone(28,END-L(24)-.1),2.2);B(L(25,'smoke'),1.);x=strings([75,76,82],1.6);add(fx,L(25,'smoke')+.1,x*np.exp(-np.arange(len(x))/SR*1.3),1.3)
if K=='cake':
    beat(0,L(8)-.05,Mj,104,pluck,.9);P(L(0,'person'),L(2),L(3,'boss'),L(5,'meets'));add(fx,0,cheer_(1.3),.25);add(fx,L(1,'candles')-.05,puff(),.9);[add(mu,L(1,'gone')+i*.08,piano(84-i*3,1.),.5) for i in range(5)];add(fx,L(3,'best'),cheer_(1.4),.3);whoo(L(4));B(L(4,'no'),.8);add(fx,L(4,'no'),horn(44,.5),.6);add(fx,L(5),horn(55,.25),.4);whoo(L(5,'so'),.3);[P(L(6)+i*.22) for i in range(4)];[P(L(7,x)) for x in('dad','max','grandma','kevin')]
    beat(L(8),L(13)-.05,Mj,112,pluck,.95);add(fx,L(8),cheer_(1.5),.35);[add(fx,L(8)+i*.05,piano(m,1.4),.4) for i,m in enumerate((72,76,79,84))];add(fx,L(10,'candles')-.05,puff(),.9);steps(L(10,'i#1'),L(10,'and'),3.4);[(add(fx,L(11,x),coin(72+i*2),.7)) for i,x in enumerate(('dad','max','grandma','kevin'))];add(fx,L(12),cheer_(1.6),.35)
    B(L(13),.9);add(mu,L(13),drone(33,L(17)-L(13)),1.7);riser(L(14),L(15),.8);B(L(15),1.);[add(mu,L(15)+.05+i*.3,piano(m,2.4),.8) for i,m in enumerate((69,64,60))];steps(L(16),L(16)+1,4);hb(L(16),L(17),.4)
    sadp(L(17),L(21,'you'),1.);c=0
    beat(L(21,'you'),END-.25,Mj,92,piano,.75,0);[add(mu,L(21,'you')+i*.12,piano(m,2.),.7) for i,m in enumerate((72,76,79,84))];B(L(22,'really'),.7);P(L(22,'really'));add(mu,L(23),strings([60,64,67,72],END-L(23)-.2),1.3)
if K=='nine':
    if TT: add(fx,L(0,"nobody's")+.12,poof(),1.2);add(fx,L(0,"nobody's")+.12,boom(),1.)
    beat(0,L(6,'he')-.05,Mn,94,creep,1.);whoo(L(0,'house')-.4,.3);[whoo(L(1,x),.35) for x in(0,"there's#1",'and')];B(L(1,'just'),.8);steps(L(2),L(2,'the#1'),3.4);add(fx,L(2,'the#1'),horn(62,.12),.4);add(fx,L(2,'the#1')+.2,horn(60,.14),.4);[(P(L(a,b)),B(L(a,b),.5)) for a,b in((3,'what'),(4,'what'),(4,'what#1'))];add(fx,L(5,'except'),horn(57,.25),.4);add(fx,L(6,'stood'),nrm(bp(nz(.35),300,2500))*np.hanning(int(.35*SR)),.6)
    B(L(7),1.);add(mu,L(7),drone(33,L(10)-L(7)),2.);[add(fx,L(7)+.2+i*.35,zap(),.35) for i in range(4)];riser(L(8),L(8,'sit'),.9);B(L(8,'sit'),1.);x=strings([68,69,75],1.2);add(fx,L(8,'sit'),x*np.exp(-np.arange(len(x))/SR*2),1.);hb(L(7,'quiet'),L(9),.45);B(L(9,'gone'),.9)
    add(mu,L(10),drone(33,L(12)-L(10)),1.8);riser(L(10),L(11,"who's"),.7);B(L(11,"who's"),1.);beat(L(12),L(14)-.05,Mn,118,pluck,.9);steps(L(12),L(13),3.6);whoo(L(13),.4);whoo(L(13,'there#1'),.4);B(L(14),1.);add(mu,L(14),drone(31,L(18)-L(14)),1.8);steps(L(15),L(15)+.9,4);add(fx,L(16),thud(),.8);hb(L(16),L(21),.5);B(L(17,'teacher'),.8)
    [add(mu,L(18)+i*.62,creep(m,1.6),.95) for i,m in enumerate((69,68,64,60,69,68,64,60,57)) if L(18)+i*.62<L(21)];add(mu,L(18),strings([45,52,57],L(21)-L(18)),1.4);add(fx,L(19,'took')+.1,nrm(bp(nz(.4),400,2500))*np.hanning(int(.4*SR)),.5);riser(L(20),L(21),1.);B(L(21,'who'),1.);add(mu,L(21),drone(28,END-L(21)-.1),2.4);x=strings([75,76,82,83],1.8);add(fx,L(21,'you')+.35,x*np.exp(-np.arange(len(x))/SR*1.2),1.6)
os.chdir('/home/claude/t3')
w=wave.open(f"{K}{'_t' if TT else ''}_vo.wav");v=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.;v=resample_poly(v,SR,w.getframerate()) if SR!=w.getframerate() else v;vo=np.zeros(n);vo[:min(n,len(v))]=v[:n]
def wr(b,p,pk):
    b=nrm(b)*pk;k=int(.15*SR);b[-k:]*=np.linspace(1,0,k)
    with wave.open(p,'wb') as h:h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((b*32767).astype('<i2').tobytes())
wr(vo,'_v.wav',.95);wr(np.tanh(mu*1.0/np.percentile(np.abs(mu),99.5)*.8),'_m.wav',.8);wr(np.tanh(fx*1.1),'_f.wav',.8)
subprocess.run(['ffmpeg','-v','error','-y','-i','_v.wav','-i','_m.wav','-i','_f.wav','-filter_complex','[0]acompressor=threshold=0.1:ratio=3:attack=5:release=80:makeup=1.5,asplit=2[v][k];[1]volume=0.34[m];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=220[d];[2]volume=0.36[s];[v][d][s]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aformat=channel_layouts=stereo','-ar','48000','-c:a','aac','-b:a','192k',f"{K}{'_t' if TT else ''}.m4a"],check=True);print(K,'mixed',round(END,1))
