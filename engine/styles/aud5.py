import sys,subprocess,wave,numpy as np
import five
src=open('faudio.py').read().split('# --- music')[0]; K=sys.argv[1]; V=five.VID[K]; sys.argv=['x']; exec(src.replace('D=31.0','D=%f'%V.END))
def env(x,f_): t=np.arange(len(x))/SR; return x*f_(t)
nrm=lambda x:x/(np.abs(x).max()+1e-9)
def pluck(m,d=.5): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f(m)*t)+.4*np.sin(4*np.pi*f(m)*t)+.2*np.sin(6*np.pi*f(m)*t))*np.exp(-t*8)*np.minimum(1,t/.003)*.3
def drone(m,d,v=1.): t=np.arange(int(d*SR))/SR; x=sum(np.sin(2*np.pi*f(m)*k*t*(1+e)+3*np.sin(2*np.pi*.13*t)) /k for k in(1,2,3) for e in(-.004,.003)); return x*np.minimum(1,t/1.)*np.minimum(1,(d-t)/.8).clip(0)*.12*v
def boom(v=1.): t=np.arange(int(1.6*SR))/SR; return np.sin(2*np.pi*(46*t+5*(1-np.exp(-t*20))))*np.exp(-t*2.6)*v
def heart(): o=np.zeros(int(.6*SR)); b=boom()[:int(.28*SR)]; o[:len(b)]+=b; j=int(.2*SR); o[j:j+len(b)]+=b*.65; return o
def beep(fq=1040,d=.09): t=np.arange(int(d*SR))/SR; return np.sign(np.sin(2*np.pi*fq*t))*.22*np.minimum(1,(d-t)/.02)
def pop(): t=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*(420*t+2600*t*t))*np.exp(-t*30)
def step(): x=lp(nz(.07),800); return nrm(x)*np.exp(-np.arange(len(x))/SR*45)
def steps(a,e,r): 
    t=a
    while t<e: add(fx,t,step(),.55); t+=1/(2*r)
def thud(): x=lp(nz(.25),220); return nrm(x)*np.exp(-np.arange(len(x))/SR*16)
def wind(d,a,b): x=bp(nz(d),a,b); t=np.arange(len(x))/SR; return nrm(x)*(.6+.4*np.sin(2*np.pi*.4*t)*np.sin(2*np.pi*.17*t+1))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.1).clip(0)
def crick(d): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*21*t)>0)*(np.sin(2*np.pi*.9*t)>.1)*.12
def coin(m): t=np.arange(int(.35*SR))/SR; return (np.sin(2*np.pi*f(m)*t)*(t<.06)+np.sin(2*np.pi*f(m+5)*t)*(t>=.06))*np.exp(-t*9)*.35
def click(): return nrm(bp(nz(.035),900,6000))
def growl(d=.9): t=np.arange(int(d*SR))/SR; return nrm(np.sin(2*np.pi*(74*t+6*np.sin(2*np.pi*7*t)/7)) *(.5+.5*np.sin(2*np.pi*19*t)))*np.hanning(len(t))
def clink(): t=np.arange(int(.35*SR))/SR; return sum(np.sin(2*np.pi*q*t) for q in(2650,3980,5210))*np.exp(-t*18)*.15
def zap(): x=nz(.3); t=np.arange(len(x))/SR; return nrm(bp(x,1500,7000)*(np.sin(2*np.pi*60*t)>.2))*np.exp(-t*7)
def cheer_(d): x=bp(nz(d),500,2600); t=np.arange(len(x))/SR; return nrm(x)*(.55+.45*np.sin(2*np.pi*2.1*t)**2)*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.5).clip(0)
def horn(m,d=.5): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f(m)*k*t)/k for k in range(1,9))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.08)*.14
def crackle(): x=nz(.4); return nrm(bp(x,300,4000))*np.exp(-np.arange(len(x))/SR*6)
def groove(t0,t1,chs,bpm,mel=.5,dr=True,o=12):
    b=60/bpm;k=0;t=t0
    while t<t1-.05:
        c=chs[(k//4)%len(chs)]
        if k%4==0: add(mu,t,strings([m+12 for m in c],min(b*4.2,t1-t+.3)),1.1); add(mu,t,piano(c[0]-12,2),.9)
        add(mu,t,piano(c[(k*2)%3]+o,1.2),mel); add(mu,t+b/2,piano(c[(k*2+1)%3]+o,1.),mel*.7)
        if dr: add(mu,t,kick(.6)); add(mu,t+b/2,snap(.08)); add(mu,t,snap(.33)) if k%2 else None
        k+=1;t+=b
def ost(t0,t1,seq,bpm,v=.7,kk=True):
    b=60/bpm/2;t=t0;k=0
    while t<t1-.03: 
        add(mu,t,pluck(seq[k%len(seq)],.35),v)
        if kk and k%4==0: add(mu,t,kick(.6))
        if kk and k%4==2: add(mu,t,snap(.18))
        t+=b;k+=1
MJ=[[60,64,67],[67,71,74],[65,69,72]]; SADC=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]]
if K=='plane':
    add(fx,0,wind(18.6,250,1400),.42); add(fx,0,nrm(lp(nz(18.6),90)),.45)
    for k in range(20): 
        if k*.7<13: add(fx,k*.7,beep(760,.22),.55); add(fx,k*.7+.28,beep(570,.22),.55)
    ost(0,13.0,[45,57,52,57,48,57,52,57],132,.8); add(mu,0,strings([45,52,57],6.5),1.2); add(mu,6.2,strings([41,48,53],3.6),1.4); add(mu,9.7,strings([43,50,55],3.6),1.4)
    add(fx,1.1,pop(),.5);add(fx,3.05,M.whoosh(),.6);add(fx,3.3,thud(),.7);steps(3.5,4.45,3);add(fx,4.45,M.whoosh(),1.);add(fx,8.3,pop(),.5);add(fx,10.4,pop(),.5);steps(6.2,6.9,2.2)
    add(fx,13.05,M.whoosh(),.8);add(fx,13.15,boom(),1.);
    for i in(0,1): add(fx,13.7+i*.35,coin(76+i*5),1.)
    add(fx,16.6,pop(),.5); add(mu,13.3,drone(45,2.4),1.); ost(15.7,18.5,[57,60,57,64,57,60,66,64],100,.8,False)
    add(fx,18.6,wind(4.3,400,3500),.8); add(fx,18.55,M.whoosh(),.8);add(fx,19.6,thud(),1.);add(fx,19.62,nrm(bp(nz(.5),1000,5000))*np.exp(-np.arange(int(.5*SR))/SR*5),.6);add(fx,20.2,pop(),.6)
    for i in range(9): add(mu,18.9+i*.22,pluck(76-i*2,.4),.8); 
    for i in range(6): add(mu,20.9+i*.3,pluck((64,63,62,61,60,59)[i],.5),.8)
    add(fx,22.75,M.whoosh(),.5);add(fx,22.9,wind(5.7,200,900),.18);groove(22.9,28.0,MJ,92,.5,False);add(fx,24.4,pop(),.5)
if K=='button':
    add(mu,0,drone(33,20),1.2);add(fx,0,nrm(lp(nz(28.6),120)),.12)
    t=0;
    while t<17: add(fx,t,click(),.18 if int(t*2)%2 else .28); t+=.5
    add(fx,3.0,pop(),.5)
    for i,p in enumerate(V.PT): add(fx,p,thud(),.9);add(fx,p+.02,click(),.5);add(fx,p+.05,coin(72+min(19,i//3)),.75 if i<14 else .5)
    ost(5.4,8.6,[45,52,57,52],96,.7,False);ost(8.6,12,[45,52,57,60],120,.8);ost(12,PT_ if (PT_:=V.PT[-1]) else 16,[45,57,60,57,46,58,61,58],150,.85)
    t=8.6
    while t<17: add(fx,t,heart(),.6);t+=max(.36,.9-(t-8.6)*.07)
    e=V.PT[-1]; add(fx,e+.05,boom(),1.); add(fx,17.6,pop(),.5)
    for k in range(4): add(fx,17.2+k*1.1,heart(),.55)
    x=lp(nz(1.4),500);add(fx,19.6,nrm(x)*np.hanning(len(x)),.5);add(fx,20.72,boom(),1.);add(fx,20.7,crackle(),.4)
    for i,(t,ch) in enumerate(((20.8,[45,52,57,60]),(22.7,[41,48,53,57]),(24.6,[43,50,55,59]),(26.4,[45,52,57,60]))): add(mu,t,strings(ch,2.4),1.8);[add(mu,t+j*.22,piano(m+12,2.4),.7) for j,m in enumerate(ch)]
    for k in range(6): add(fx,24.7+k*.65,click(),.35)
    for k in range(5): add(fx,24.8+k*.75,heart(),.5)
if K=='turn':
    add(fx,0,crick(12.5),.5);add(fx,12.6,crick(8),.5);add(mu,0,drone(33,12.4),1.1);add(fx,0,nrm(lp(nz(22.9),200)),.1)
    for b in V.BT: add(fx,b-.55,zap(),.35);add(fx,b-.3,zap(),.45);add(fx,b-.1,boom(),.7);add(fx,b+.3,zap(),.3);add(mu,b+.3,strings([44,45,51],1.7),1.6)
    t=3.4
    while t<12: add(fx,t,heart(),.75);t+=max(.38,1.0-(t-3.4)*.075)
    for t in(9.9,10.35,10.75): add(fx,t,step(),1.)
    x=strings([68,69,75,76],1.7);add(mu,10.6,x*np.linspace(.2,2.,len(x)),1.6);add(fx,11.15,thud(),1.)
    add(fx,12.6,pop(),.6);[add(mu,12.7+i*.17,piano(m,1.4),.7) for i,m in enumerate((60,64,67,72))];groove(13.4,18.4,[[60,64,67],[65,69,72]],84,.4,False);add(fx,14.9,pop(),.5)
    x=lp(nz(3.8),140);add(fx,16.3,nrm(x)*np.minimum(1,np.arange(len(x))/SR/1.2)*np.linspace(1,.35,len(x)),.8);x=bp(nz(.7),2500,8000);add(fx,17.8,nrm(x)*np.exp(-np.arange(len(x))/SR*5),.35);add(fx,18.5,pop(),.5)
    add(mu,20.3,drone(29,2.7),2.);x=strings([44,45,50,51],2.4);add(mu,20.5,x*np.linspace(.3,2.2,len(x)),1.5)
    for k in range(5): add(fx,20.6+k*.45,heart(),.9)
    add(fx,22.88,zap(),.7);add(fx,22.9,boom(),.8)
    x=sum(np.sin(2*np.pi*f(m)*np.arange(int(.85*SR))/SR*(1+.01*np.sin(2*np.pi*31*np.arange(int(.85*SR))/SR))) for m in(75,76,82,83,89))*.16+nrm(bp(nz(.85),900,5000))[:int(.85*SR)]*.35;add(fx,23.5,x,.95);add(fx,23.5,boom(),1.)
    add(mu,24.6,drone(33,2.4),1.)
if K=='dad':
    add(fx,0,nrm(lp(nz(31),160)),.05)
    T=0
    for i in range(9):
        c=SADC[i%4]; t=i*1.85
        if t>16.4: break
        soft=10.2<t; add(mu,t,strings([m-(0 if not soft else 12) for m in c],2.1),.9 if not soft else 1.4);[add(mu,t+j*.46,piano(m,2.4),.75) for j,m in enumerate((c[0],c[2],c[1]+12,c[2]))]
    for t in(1.0,4.8,7.7,20.4+2.2): x=lp(nz(.5),700);add(fx,t,nrm(x)*np.hanning(len(x)),.4)
    for t in(1.3,5.1,7.9,20.4,22.6): add(fx,t,pop(),.4)
    for t in(2.75,8.75): add(fx,t,growl(),.7)
    for t in(3.0,3.7,6.2,6.8,9.0,9.6,11.2,12.1,13.4,14.4,15.3,25.6,26.2,26.9,27.5,28.3): add(fx,t,clink(),.6)
    add(fx,10.2,crick(6.2),.3);add(fx,10.35,nrm(bp(nz(.5),200,500))*np.hanning(int(.5*SR)),.35)
    steps(17.4,18.9,2.0);[add(mu,16.6+i*.3,piano(m,2),.7) for i,m in enumerate((60,64,67,72,71,67,64))];add(fx,18.9,M.whoosh(),.4)
    for i,c in enumerate(([60,64,67],[65,69,72])): add(mu,19.0+i*1.9,strings(c,2.2),1.2);[add(mu,19.0+i*1.9+j*.46,piano(m+12,2.2),.7) for j,m in enumerate((c[0],c[1],c[2],c[1]))]
    add(mu,22.6,strings([67,71,74],2.6),1.5);groove(25.0,30.4,[[60,64,67],[65,69,72],[67,71,74]],80,.55,True);add(mu,30.2,piano(72,.8),1.)
if K=='box':
    for k in range(20): add(fx,k,beep(1040 if k<17 else 1400,.09 if k<17 else .2),.9 if k<13 else 1.1)
    for k in range(6): add(fx,17+k*.5+.5 if k<6 else 0,beep(1400,.06),.6) if 17.5+k*.5<20 else None
    ost(0,4.3,[52,None or 55,59,55,51,55,58,55],104,.7,False);ost(4.3,7.2,[52,59,64,59],150,.8);ost(8.0,13.1,[52,55,59,64,63,59,55,51],168,.8)
    for t in(.5,1.7,2.9,3.3,3.7,16.2,16.9,17.6,18.3,19): add(fx,t,thud(),.6)
    add(fx,2.9,pop(),.5);add(fx,4.4,thud(),.4);steps(5.0,5.8,2.6);add(fx,5.8,M.whoosh(),1.);add(fx,6.42,thud(),.9);add(fx,6.44,crackle(),.3);add(fx,6.5,pop(),.7)
    [add(fx,7.4+i*.32,piano(m,1.4),1.3) for i,m in enumerate((76,72))];add(fx,8.0,M.whoosh(),.6);add(fx,8.5,thud(),.7);add(fx,8.55,boom(),.5)
    t=10.3
    while t<13.1: add(fx,t,thud(),.6);t+=np.pi/7
    add(fx,13.2,boom(),1.);add(fx,13.18,zap(),.5);add(mu,13.3,drone(33,6.8),2.)
    t=13.6
    while t<20: add(fx,t,heart(),.8);t+=max(.33,.85-(t-13.6)*.08)
    x=strings([57,58,64,65],2.9);add(mu,17.0,x*np.linspace(.2,2.4,len(x)),1.5)
    add(fx,20.0,boom(),.9);add(fx,20.0,crackle(),.5);[add(fx,20.02+i*.12,horn(m,.45),.8) for i,m in enumerate((67,72,76))];add(fx,20.1,cheer_(7.6),.45);groove(20.3,27.4,MJ,128,.55);add(fx,23.0,pop(),.6);add(fx,20.0,pop(),.6);add(mu,27.3,strings([60,64,67,72],.7),2.)
def w(b,p,pk):
    b=nrm(b)*pk; k=int(.2*SR); b[-k:]*=np.linspace(1,0,k)
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((b*32767).astype('<i2').tobytes())
w(mu,f'five/{K}_m.wav',.75);w(fx,f'five/{K}_f.wav',.85)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'five/{K}_m.wav','-i',f'five/{K}_f.wav','-filter_complex','[0]volume=.8[a];[1]volume=.75[b];[a][b]amix=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aformat=channel_layouts=stereo','-ar','48000','-c:a','aac','-b:a','192k',f'five/{K}.m4a'],check=True); print(K,'mixed',D)
