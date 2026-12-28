import sys
K=sys.argv[1]; import three; V=three.VID[K]
src=open('aud5.py').read(); head=src.split("if K=='plane':")[0].replace("import five","import three as five").replace("K=sys.argv[1]; V=five.VID[K]; sys.argv=['x']","K=sys.argv[1]; V=five.VID[K]; sys.argv=['x']"); tail=src[src.index('def w(b,p,pk):'):].replace("f'five/","f'three/")
exec(head)
def rewsnd(d=.5): t=np.arange(int(d*SR))/SR; x=nrm(bp(nz(d),800,5000))[:len(t)]; return (x*(.5+.5*np.sin(2*np.pi*(14*t+30*t*t)))+.5*np.sin(2*np.pi*(300*t+900*t*t)))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05).clip(0)
def screech(): t=np.arange(int(.7*SR))/SR; return nrm(np.sin(2*np.pi*(1500*t-300*t*t)+2*np.sin(2*np.pi*90*t))+.5*bp(nz(.7),1200,3500)[:len(t)])*np.minimum(1,t/.05)*np.exp(-t*2)
def chord(t,ch,d=2.4,v=1.5): add(mu,t,strings(ch,d),v); [add(mu,t+j*.24,piano(m+12,2.2),.7) for j,m in enumerate(ch)]
if K=='rewind':
    add(fx,0,nrm(lp(nz(32.4),300)),.08); groove(0,9.2,[[57,60,64],[53,57,60]],104,.45); 
    add(fx,.35,pop(),.6); add(fx,.95,nrm(bp(nz(.35),600,5000))*np.exp(-np.arange(int(.35*SR))/SR*9),.7)
    for p,d in((1.35,.6),(3.5,.45),(6.9,.5)): add(fx,p,click(),.9); add(fx,p,rewsnd(d),.7)
    for p in(2.75,4.0,14.5): add(fx,p,pop(),.5)
    add(fx,3.95,boom(),.6); steps(4.6,5.6,2.1); add(fx,5.75,M.whoosh(),.5); add(fx,6.05,horn(48,.4),.6); [add(fx,7.4+i*.1,coin(74+i*4),.8) for i in range(4)]; add(fx,7.4,cheer_(1.6),.35)
    ost(9.2,12.5,[45,52,57,60,64,60,57,52],150,.85)
    for i in range(15): add(fx,9.5+i*.2,rewsnd(.17),.4); add(fx,9.5+i*.2,click(),.6)
    add(fx,12.5,boom(),.7); chord(12.7,[45,52,57,60],3.2); steps(13.2,14.3,2.1); chord(14.5,[41,48,53,57],2.2)
    steps(15.8,16.9,1.7); add(fx,16.1,nrm(lp(nz(.9),260))*np.linspace(.1,1,int(.9*SR)),.6); add(fx,16.45,horn(66,.5),.9); add(fx,16.45,horn(70,.5),.7); add(fx,16.5,screech(),.55); add(fx,17.0,boom(),1.)
    add(mu,17.0,drone(33,6.4),2.); add(mu,17.3,strings([57,58,64],6.1)*np.linspace(.3,1.7,int(len(strings([57,58,64],6.1)))),1.2)
    t=17.4
    while t<23.4: add(fx,t,heart(),.85); t+=max(.42,.95-(t-17.4)*.09)
    add(fx,23.45,click(),1.); add(fx,23.45,rewsnd(.75),1.); add(fx,24.15,nrm(lp(nz(.8),400))*np.hanning(int(.8*SR)),.8)
    add(fx,24.7,pop(),.5);add(fx,26.8,pop(),.4); chord(25.0,[57,60,64],2.2,1.1); chord(27.0,[53,57,60],2.2,1.1); steps(27.6,30,1.6); chord(28.9,[45,52,57,60],3.2)
if K=='steal':
    add(fx,0,cheer_(1.4),.35); ost(0,8.2,[45,52,57,60,57,52,45,52],116,.75); [add(mu,q,strings(c,2.7),1.) for q,c in((0,[45,52,57]),(2.7,[41,48,53]),(5.4,[44,50,56]))]
    add(fx,.05,coin(76),.8);add(fx,2.8,boom(),.6);add(fx,5.5,horn(45,.6),.6);add(fx,8.3,boom(),.8)
    for k in range(10):
        if 8.3+k<17.6: add(fx,8.3+k,beep(880 if k<6 else 1250,.1 if k<6 else .16),.9)
        if k>=6 and 8.8+k<17.6: add(fx,8.8+k,beep(1250,.07),.6)
    ost(8.3,13,[45,46,45,51],120,.7); ost(13,17.5,[45,46,51,52,45,46,57,58],168,.85); add(fx,11.0,pop(),.5);add(fx,13.7,pop(),.5)
    t=12.5
    while t<17.5: add(fx,t,heart(),.75); t+=max(.36,.8-(t-12.5)*.09)
    add(fx,17.6,thud(),1.);add(fx,17.62,boom(),1.);add(fx,17.62,click(),.8); [add(fx,18.4+i*.11,coin(70+i*2),.7) for i in range(9)]; add(fx,18.5,cheer_(2.8),.5); groove(18.4,21.2,MJ,128,.6)
    add(mu,21.4,drone(33,2.2),1.5); [add(fx,21.4+i*.09,thud(),.18+.02*i) for i in range(16)]; add(fx,22.9,boom(),1.); add(fx,22.9,coin(69),.7)
    x=lp(nz(1.4),500); add(fx,23.7,nrm(x)*np.hanning(len(x)),.5); add(fx,25.0,boom(),.5)
    for q,c in((24.9,[45,52,57,60]),(26.9,[41,48,53,57]),(28.9,[48,52,55,60]),(30.9,[43,50,55,59])): chord(q,c,2.4)
    add(fx,26.6,pop(),.5)
if K=='wish':
    x=bp(nz(1.1),300,2500); add(fx,0,nrm(x)*np.exp(-np.arange(len(x))/SR*3),.8); [add(fx,.05+i*.06,piano(m,1.4),.7) for i,m in enumerate((72,76,79,84,88,91))]; add(fx,0,boom(),.6)
    groove(.6,17,[[60,64,67],[65,69,72],[57,60,64],[67,71,74]],108,.5); add(fx,2.75,horn(43,.45),.6);add(fx,2.75,boom(),.5)
    for p in(6.0,10.0,14.0,19.7,22.2,24.4,27.0): add(fx,p,pop(),.55)
    [add(fx,7.0+i*.1,coin(72+i*2),.7) for i in range(7)]; [add(fx,7.6+i*.07,coin(74+i),.7) for i in range(16)]
    for q in(6.85,10.85): [add(fx,q+i*.04,piano(80+i*3,.8),.4) for i in range(5)]
    for q in(11.0,11.35,11.53): add(fx,q+.12,thud(),1.);add(fx,q+.12,boom(),.5)
    add(mu,17,strings([57,61],2.2),1.); [add(mu,17+i*.35,pluck(m,.5),.9) for i,m in enumerate((57,60,63))]; [add(fx,17.9+i*.05,piano(m,1.2),.8) for i,m in enumerate((84,88,91))]
    ost(18.4,23.5,[45,52,57,60,57,52],112,.75,False); add(fx,22.2,horn(46,.5),.5); add(mu,22.2,drone(33,1.5),1.5)
    add(fx,23.6,boom(),1.);add(fx,23.6,M.whoosh(),1.); [add(fx,23.6+i*.1,coin(82-i*2),.5) for i in range(10)]; [add(fx,24.35+i*.22,thud(),.9) for i in range(4)]
    [add(mu,24.6+i*.42,pluck(m,.6),1.) for i,m in enumerate((64,63,62,61))]; add(fx,26.0,M.whoosh(),.4); groove(26.4,32.6,[[60,64,67],[65,69,72]],108,.55); add(fx,27.1,laugh_() if 'laugh_' in globals() else pop(),.4)
exec(tail)
