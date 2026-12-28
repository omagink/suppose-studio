import skia,math,sys,random,subprocess,numpy as np
import friend as Q
from friend import C,P,S,B,cl,es,pr,bk,path,text,rich,mix,IDLE,SIT,SAD,HOLD,walk,fig,bubble,cap,run_in,cheer,clap,trophy,confetti,AN,FT,OUT,WH,GO,BL,TY,TF,TR,RP,W,H,FPS
RED='#ff5b5b'; GR='#8ee06f'
def grad(a,b,cs,pos=None): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([a,b],[C(c) for c in cs],pos))
def rect(cv,x,y,w,h,c,r=0,o=0,a=255):
    q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r); cv.drawRRect(q,c if isinstance(c,skia.Paint) else P(c,a)); 
    if o: cv.drawRRect(q,S(OUT,o))
def ell(cv,x,y,rx,ry,c,o=0,a=255):
    q=skia.Rect.MakeXYWH(x-rx,y-ry,2*rx,2*ry); cv.drawOval(q,c if isinstance(c,skia.Paint) else P(c,a)); 
    if o: cv.drawOval(q,S(OUT,o))
def shp(cv,p,c,o=6): cv.drawPath(p,c if isinstance(c,skia.Paint) else P(c)); cv.drawPath(p,S(OUT,o)) if o else None
def vig(cv,a=170,cy=1000,r=1250): cv.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,cy),r,[C('#000000',0),C('#000000',15),C('#04040c',a)],[0,.5,1])))
CA={}
def cached(k,fn,w=W,h=H):
    if k not in CA: sf=skia.Surface(w,h); fn(sf.getCanvas()); CA[k]=sf.makeImageSnapshot()
    return CA[k]
def caps(cv,t,L,END):
    for a,b,rows in L:
        if a<=t<b:
            u=(t-a)/.2; al=cl(u*1.6)*cl((b-t)/.1 if b<END else 1)
            for i,r in enumerate(rows): rich(cv,r,300+i*114,92,al,.82+.18*bk(cl(u)))
def cam(cv,z,fx,fy,sh=0,t=0): cv.translate(W/2+sh*math.sin(t*71),H/2+sh*math.cos(t*63)+ (fy-H/2)*.0); cv.scale(z,z); cv.translate(-fx,-fy)
def person(cv,x,pose,face=1,s=1.4,y=1330,n=None,c=WH,tint=TY,prop=None,al=1.,shadow=True): return fig(cv,x,pose,face,s,y,label=n,lc=c,tint=tint,al=al,prop=prop,shadow=shadow)
def crv(m,*cs):
    p=skia.Path(); p.moveTo(*m)
    for c in cs: p.lineTo(*c) if len(c)==2 else p.cubicTo(*c)
    p.close(); return p
def led(cv,x,y,s,size,c,w=None):
    f=skia.Font(AN,size); w=w or f.measureText(s)+50; rect(cv,x-w/2,y-size*1.0,w,size*1.32,'#14141d',14,7); cv.drawString(s,x-f.measureText(s)/2,y,f,B(P(c,150),10)); cv.drawString(s,x-f.measureText(s)/2,y,f,P(c))
def smoke(cv,x,y,t,n,c,dx,dy,r0,r1,sp=.7):
    for k in range(n): a=(t*sp+k/n)%1; cv.drawCircle(x+dx*a+18*math.sin(k*7+t*3),y+dy*a,r0+(r1-r0)*a,B(P(c,170*(1-a)),14))
# =========================================================== 1. PARACHUTES
class Plane:
    N='3 People 2 Parachutes'; END=28.6
    CAPS=[(.05,2.7,[[('3 PEOPLE.',WH)],[('2 PARACHUTES.',GO)]]),(3.0,5.9,[[("HE DIDN'T EVEN ASK.",WH)]]),(6.3,9.4,[[('SO NOW THERE\'S ',WH),('ONE LEFT.',RED)]]),(9.7,12.7,[[('AND ',WH),('TWO',GO),(' OF YOU.',WH)]]),(13.3,15.4,[[('WAIT.',GO)]]),(15.7,18.4,[[('THEN WHAT DID ',WH),('HE',GO),(' TAKE?',WH)]]),(19.4,22.6,[[('YOUR SCHOOL BAG.',GR)]]),(23.2,28.6,[[('NEVER BE THE FIRST ONE',WH)],[('TO GRAB.',GO)]])]
    def sky(s,cv,t,fall=1.,warm=0):
        cv.drawRect(skia.Rect.MakeXYWH(-600,-600,W+1200,H+1200),grad((0,0),(0,H),['#2f7fd0','#9bd7f7','#dff4ff'] if not warm else ['#5a4a8a','#f2935c','#ffd9a0']))
        for i,(a,b,c,d) in enumerate(RP[:22]):
            y=((b*2300-t*fall*(700+500*c))%2400)-250; x=(a*1500-200-t*160*fall)%1600-260; r=50+70*d
            cv.saveLayerAlpha(None,int(170+70*c)); [cv.drawCircle(x+q*r*.8,y+(12 if q%2 else 0),r*(1 if q in(0,1) else .7),P('#ffffff')) for q in(-1,0,1,2)]; cv.restore()
    def packs(s,cv,n):
        for i in range(n):
            x=60+i*150; cv.drawLine(x-26,905,x-26,1080,S(OUT,16)); cv.drawLine(x+26,905,x+26,1080,S(OUT,16)); cv.drawLine(x-26,905,x-26,1080,S('#3a3f4e',8)); cv.drawLine(x+26,905,x+26,1080,S('#3a3f4e',8))
            rect(cv,x-52,940,104,140,'#f28a2e',20,7); rect(cv,x-34,1010,68,52,'#ffb45e',10,5); cv.drawLine(x-20,955,x+20,955,S('#ffe0b0',7)); cv.drawCircle(x+38,962,9,P('#e5383b')); cv.drawCircle(x+38,962,9,S(OUT,4))
        rect(cv,-12,818,300,60,'#e5383b',8,6); f=skia.Font(AN,42); cv.drawString('PARACHUTES',138-f.measureText('PARACHUTES')/2,865,f,P('#ffffff'))
    def bag(s,cv,x,y,k=1.,r=0):
        cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(k,k); q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(-22,-150,44,50),180,180); cv.drawPath(q,S(OUT,14)); cv.drawPath(q,S('#2f7a45',7)); rect(cv,-52,-130,104,130,'#46b06a',24,7); rect(cv,-36,-62,72,48,'#35914f',10,5); cv.drawLine(-36,-88,36,-88,S('#ffe27a',5)); cv.drawCircle(26,-44,9,P('#ffe27a')); cv.restore()
    def hull(s,cv,t,alarm):
        def st(c):
            c.translate(300,0); body=crv((-300,700),(700,700),(860,700,960,760,985,850),(985,1450),(900,1500,700,1520,-300,1520)); shp(c,body,grad((0,700),(0,1520),['#8f9bb0','#cfd6e2','#9aa5b8','#4e586b'],[0,.2,.7,1]),9); c.save(); c.clipPath(body,True)
            R=random.Random(2)
            for x in range(-300,1000,170):
                c.drawRect(skia.Rect.MakeXYWH(x,700,22,640),P('#7b869b')); c.drawLine(x,700,x,1340,S('#4a5366',4)); c.drawLine(x+22,700,x+22,1340,S('#e6ebf3',3,120))
                for y in range(730,1330,60): c.drawCircle(x+11,y,4,P('#4a5366'))
            for x in(345,515,685): 
                rect(c,x-46,860,92,124,'#4a5366',44,6); rect(c,x-34,872,68,100,grad((0,870),(0,980),['#6fb9ec','#d9f2ff']),34,5)
            c.drawRect(skia.Rect.MakeXYWH(-300,1340,1300,180),grad((0,1340),(0,1500),['#5b657a','#343b4b'])); c.drawLine(-300,1340,1000,1340,S(OUT,8))
            for x in range(-300,1000,90): c.drawLine(x,1350,x-30,1500,S('#7d889e',4,120))
            for _ in range(200): x=R.uniform(-300,980); y=R.uniform(700,1330); c.drawLine(x,y,x+R.uniform(5,30),y,S('#5b657a',2,70))
            c.restore()
        cv.drawImage(cached('hull',st,1400,1600),-300,0)
        d=crv((800,1344),(800,905),(800,860,840,850,870,850),(985,850),(985,1344)); cv.save(); cv.clipPath(d,True); cv.translate(700,300); cv.scale(.7,.7); s.sky(cv,t*1.6); cv.restore(); cv.drawPath(d,S(OUT,10))
        if alarm: k=.5+.5*math.sin(t*9); cv.drawCircle(480,770,150,B(P('#ff2a2a',110*k),50)); ell(cv,480,765,34,26,'#ff4a4a' if k>.5 else '#8a2020',6)
        if t%1<.5: pass
    def d(s,cv,t):
        if t<18.6:
            sh=5+7*(t<1); z,fx,fy=1.0,540,960
            if t<3: z=1.04-.02*t; 
            elif t<6.2: z=1.0
            elif t<13.1: k=pr(t,6.2,7); z=1+.30*k; fx=540+112*k; fy=960+80*k
            elif t<18.6: k=es((t-13.1)/.22); z=1.32; fx=652-330*k; fy=1040
            cv.save(); s.sky(cv,t); cam(cv,z,fx,fy,sh,t); tilt=-7+1.5*math.sin(t*1.7); cv.translate(500,1200); cv.rotate(tilt); cv.translate(-500,-1200)
            smoke(cv,930,720,t,12,'#22242e',420,-700,34,150,1.1); smoke(cv,930,720,t+.3,6,'#ff7a2e',90,-120,24,50,1.8); s.hull(cv,t,True); s.packs(cv,2)
            sw=3*math.sin(t*5)
            if t<3.35: s.bag(cv,372,1345)
            # grandpa + you
            old=dict(IDLE,t=14+sw,h=10,ar=(26,18)); 
            def cane(c,w,a,b):
                if w=='front': c.drawLine(b[0],b[1]-6,b[0]+12,0,S(OUT,13)); c.drawLine(b[0],b[1]-6,b[0]+12,0,S('#8a5a34',6))
            yx=215; yp=dict(IDLE,t=sw,al=(-30+8*math.sin(t*9),-20),ar=(30,24)); gx=705
            if t>=6.2: yx=run_in(215,440,t,6.2,6.9)
            if 6.2<=t<13.1:
                yp=mix(yp,dict(IDLE,h=22,t=6),pr(t,6.6,7.4)); 
                if t>10.3: yp=mix(yp,dict(IDLE,al=(-40,-150),ar=(40,150),h=8+10*math.sin(t*12)),pr(t,10.3,10.6)*(1-pr(t,12.2,12.6)))
            if t>=13.1: yp=dict(IDLE,ar=(-96,-92),h=-6,t=-3); old=dict(old,ar=(26,18))
            if 8.2<t<13.1: old=dict(old,al=(64*pr(t,8.2,8.6),76*pr(t,8.2,8.6)))
            _,hg=person(cv,gx,old,-1 if t>6 or t<2.4 else 1,1.32,1345,'GRANDPA','#d9dbe6',tint='#c9ccda',prop=cane)
            f=1 if t<13.1 else 1
            _,hy=person(cv,yx,yp if not 6.2<=t<6.9 else walk(t,2.2),f,1.4,1345,'YOU',WH)
            if t<5.3:
                if t<3.0: x=462; q=dict(IDLE,t=sw,al=(-20,-8),ar=(20+70*pr(t,1.0,1.3),20+80*pr(t,1.0,1.3))); fc=1; y=1345; r=0
                elif t<3.5: x=462-50*pr(t,3,3.2); q=mix(IDLE,dict(IDLE,t=48,ar=(30,20),al=(20,10)),pr(t,3,3.25)); fc=-1; y=1345; r=0
                elif t<4.45: x=run_in(410,890,t,3.5,4.45); q=walk(t,3.0,True); fc=1; y=1345; r=0
                else: u=t-4.45; x=890+u*620; y=1345-260*u+1500*u*u; q=dict(HOLD,ll=(-40,-60),lr=(40,10)); fc=1; r=70*u
                cv.save(); cv.translate(x,y-250); cv.rotate(r); cv.translate(-x,-(y-250))
                if t>3.35: s.bag(cv,x-52*fc,y-205,1.12)
                _,hr=person(cv,x,q,fc,1.4,y,'RICH GUY' if t<4.45 else None,GO,TF); cv.restore()
                if 1.1<t<3.0: bubble(cv,560,hr[1]-125,"I'M TOO RICH TO DIE!",(t-1.1)/.2,cl((3.0-t)/.15))
            if t>13.1: pass
            if 8.3<t<13.0: bubble(cv,hg[0]+30,hg[1]-105,'TAKE IT, KID.' if t<10.4 else "I'VE HAD MY TURN.",(t-(8.3 if t<10.4 else 10.4))/.2)
            if t>13.5:
                for i in(0,1): u=bk((t-13.6-i*.28)/.2); 
                for i in(0,1):
                    u=bk((t-13.7-i*.35)/.2)
                    if t>13.7+i*.35: cv.save(); cv.translate(60+i*150,1010); cv.scale(u,u); cv.drawCircle(0,0,98,S('#ffe14d',12)); text(cv,str(i+1),0,-118,90,GO); cv.restore()
            if t>15.7: bubble(cv,hy[0]+60,hy[1]-105,'UH OH...',(t-16.6)/.2)
            cv.restore(); vig(cv,120)
            al=max(0,10000-t*520); led(cv,W/2,1660,f'ALTITUDE  {int(al):,} FT',64,'#ff5b4d',620)
        elif t<22.9:
            u=t-18.6; s.sky(cv,t*1.5,1.6); cv.save(); cam(cv,1+.05*u,540,960,4,t); 
            for a,b,c,d in RP[:30]: y=(b*2000-t*(2600+900*c))%2100; cv.drawLine(a*W,y,a*W,y+120,S('#ffffff',4,90))
            pull=u>1.0; x=540+30*math.sin(t*2); y=1330+24*math.sin(t*3)
            q=dict(HOLD,al=(-130+20*math.sin(t*15),-150),ar=(130-20*math.sin(t*17),150),ll=(-34,-50+15*math.sin(t*14)),lr=(34,50),t=6*math.sin(t*6)) if u>1.35 else dict(HOLD,ar=(50,118-20*pr(u,.5,.9)),al=(-120,-140),ll=(-34,-50),lr=(34,50))
            s.bag(cv,x-70,y-230,1.25,-14+10*math.sin(t*9)); _,h=person(cv,x,q,1,1.55,y,'RICH GUY',GO,TF,shadow=False)
            if pull:
                k=u-1.0
                for i in range(16):
                    a,b,c,d=RP[i+40]; xx=x-60+(a-.5)*760*min(1.6,k); yy=y-330-k*(350+420*b)+(c-.5)*160; 
                    if yy<-100: continue
                    cv.save(); cv.translate(xx,yy); cv.rotate(t*200*(d-.5)*2+i*40)
                    if i%4==0: rect(cv,-34,-44,68,88,['#e5533d','#3d8fe5','#8a5fd0','#e5b13d'][i//4],6,5); rect(cv,-20,-28,40,16,'#ffffff',3)
                    elif i%4==1: rect(cv,-30,-38,60,76,'#ffffff',2,4); [cv.drawLine(-20,-24+j*14,20,-24+j*14,S('#7aa0d8',3)) for j in range(4)]
                    elif i%4==2: cv.drawLine(-34,0,28,0,S(OUT,17)); cv.drawLine(-34,0,28,0,S('#ffcf3f',9)); cv.drawLine(28,0,38,0,S(OUT,8))
                    else: shp(cv,path([(-36,20),(36,20),(0,-32)]),'#f2d08a',5); cv.drawLine(-30,8,30,8,S('#6bbf59',9))
                    cv.restore()
            if u>1.6: bubble(cv,h[0]+150,h[1]-90,"THAT'S HOMEWORK!",(u-1.6)/.2)
            cv.restore(); vig(cv,100)
        else:
            u=t-22.9; s.sky(cv,t*.12,1.,1); cv.save(); cam(cv,1.04-.01*u,540,960)
            for x,n,ti,c,ph,sc in((330,'YOU',TY,'#5ab4ff',0,1.2),(750,'GRANDPA','#c9ccda','#ff6b6b',1.1,1.15)):
                a=4*math.sin(t*1.3+ph); cv.save(); cv.translate(x,620); cv.rotate(a); cv.translate(-x,-620); y=1180+14*math.sin(t*1.6+ph)
                for q in(-170,-90,90,170): cv.drawLine(x+q,700,x+(26 if q>0 else -26),y-560*sc/1.4+60,S(OUT,5))
                dm=crv((x-200,710),(x-190,520,x+190,520,x+200,710)); q=skia.Path(); q.moveTo(x-200,710); q.cubicTo(x-190,520,x+190,520,x+200,710)
                for j in range(5): q.quadTo(x+200-j*80-40,672,x+200-(j+1)*80,710)
                q.close(); cv.drawPath(q,P(c)); cv.save(); cv.clipPath(q,True); 
                for j in(-1,1): cv.drawPath(crv((x+j*60,560),(x+j*90,600,x+j*120,660,x+j*122,720),(x+j*40,720),(x+j*40,640,x+j*30,590,x+j*10,560)),P('#ffffff',210))
                cv.drawOval(skia.Rect.MakeXYWH(x-140,560,150,40),B(P('#ffffff',110),12)); cv.restore(); cv.drawPath(q,S(OUT,8))
                pz=dict(HOLD,al=(-160,-176),ar=(160,176),ll=(-14+8*math.sin(t*2+ph),-20),lr=(14+8*math.sin(t*2+ph),8)); _,h=person(cv,x,pz,1,sc,y,None,tint=ti,shadow=False); text(cv,n,x-(100 if x<540 else -130),y-330,40,WH if x<540 else '#d9dbe6',1,8)
                if x>540:
                    ry=y+470*.9; person(cv,x+16,dict(HOLD,al=(-172,-176),ar=(172,176),ll=(-24+20*math.sin(t*6),-40),lr=(24+20*math.sin(t*6),30)),1,.95,ry-60,None,tint=TF,shadow=False); text(cv,'RICH GUY',x+150,y+120,40,GO,1,8); bubble(cv,x-20,y+470,'...SORRY.',(u-1.5)/.2,1,1)
                cv.restore()
            cv.restore(); vig(cv,110)
# =========================================================== 2. THE BUTTON
class Button:
    N='The Button'; END=28.6
    CAPS=[(.05,2.3,[[('EVERY PRESS',WH)],[('= $10,000',GR)]]),(2.5,5.0,[[('BUT A STRANGER',WH)],[('LOSES A YEAR.',RED)]]),(5.4,8.2,[[('EASY MONEY.',GR)]]),(8.6,11.6,[[('JUST ONE MORE.',WH)]]),(12.0,15.4,[[('...ONE MORE.',WH)]]),(17.0,19.3,[[('WAIT. ',WH),('WHO IS HE?',GO)]]),(21.2,24.3,[[('IT WAS ',WH),('NEVER',RED),(' A STRANGER.',WH)]]),(24.7,28.6,[[('WOULD YOU PRESS IT',WH)],[('ONE LAST TIME?',GO)]])]
    PT=[4.55,5.5,6.3,7.0,7.6,8.1,8.55]; x=8.55
    while len(PT)<59: x+=max(.075,.42-.011*len(PT)); PT.append(x)
    def n(s,t): return sum(1 for p in s.PT if p<=t)
    def room(s,cv):
        cv.drawRect(skia.Rect.MakeWH(W,H),grad((0,0),(0,1340),['#15171f','#3b404d'])); R=random.Random(7)
        for y in range(420,1340,152):
            for x in range(-60,W,190): xx=x+(95 if (y//152)%2 else 0); rect(cv,xx,y,186,148,['#454b59','#4c5261','#40465330'[:7]][R.randint(0,2)],3); cv.drawRect(skia.Rect.MakeXYWH(xx,y,186,148),S('#23262f',4))
        for _ in range(1500): x=R.uniform(0,W);y=R.uniform(400,1340); cv.drawCircle(x,y,R.uniform(1,4),P('#1a1d25' if R.random()<.7 else '#8b93a6',40))
        cv.drawRect(skia.Rect.MakeXYWH(0,1300,W,640),grad((0,1300),(0,H),['#5a606e','#1b1d25'])); cv.drawLine(0,1300,W,1300,S(OUT,8))
        for k in range(-4,14): cv.drawLine(k*120,1300,540+(k*120-540)*2.6,H,S('#2c303b',4))
        for y in(1345,1420,1540,1720): cv.drawLine(0,y,W,y,S('#2c303b',4))
        for x,c in((270,'#fff1c4'),(810,'#cfe2ff')): 
            rect(cv,x-70,404,140,34,'#23262f',8,6); cv.drawPath(path([(x-60,440),(x+60,440),(x+290,1420),(x-290,1420)]),B(P(c,52),26)); ell(cv,x,1390,230,44,B(P(c,80),20))
        vig(cv,200)
    def d(s,cv,t):
        n=s.n(t); yrs=max(1,60-n); age=n/59; lp=max([p for p in s.PT if p<=t],default=-9); im=max(0,1-(t-lp)/.16)
        rate=1 if t<8 else min(3,1+ (t-8)*.25); cv.save(); zo=pr(t,19.5,21.5)
        z=1.01+.05*pr(t,8,15)+.05*zo; cam(cv,z,540+44*zo,960+20*zo,(6*im if t>8.5 else 2*im),t); cv.drawImage(cached('room',s.room),0,0)
        led(cv,270,620,f'${n*10000:,}',74,GR,400); led(cv,810,620,f'{yrs} YEARS' if yrs>1 else '1 YEAR',74,'#ff5b4d' if yrs<21 else '#ffcf3f',400); 
        hl=1-pr(t,24.4,24.7); text(cv,'YOUR MONEY',270,505,38,WH,hl,8); text(cv,"STRANGER'S TIME LEFT" if t<20.3 else 'YOUR TIME LEFT',810,505,38,WH,hl,8)
        # stranger, ages
        a=age; tr=1*math.sin(t*30)*(a>.6)
        q=dict(IDLE,t=5+40*a+tr,h=4+22*a,al=(-10+30*a,10+14*a),ar=(14+26*a,8+20*a),ll=(-7-6*a,-4+16*a),lr=(7+14*a,4-14*a),y=16*a)
        if im and t<16.5: q=dict(q,t=q['t']+10*im)
        if t>20.8: q=mix(q,dict(q,h=-14,t=q['t']-8),pr(t,20.8,21.5))
        g=[int(v) for v in(247-105*a,247-103*a,252-88*a)]; col='#%02x%02x%02x'%tuple(g)
        def cane(c,w,aa,b):
            if w=='front' and a>.42: c.drawLine(b[0]+6,b[1]-8,b[0]+14,0,S(OUT,13)); c.drawLine(b[0]+6,b[1]-8,b[0]+14,0,S('#8a5a34',6))
        _,hs=person(cv,830,q,-1,1.4-.1*a,1330,None,tint=col,prop=cane)
        # glass
        gy=-1000*es((t-19.6)/1.3)
        if gy>-990:
            cv.save(); cv.clipRect(skia.Rect.MakeXYWH(560,690,520,660)); cv.translate(0,gy); rect(cv,580,700,470,640,'#9fb8d8',10,0,150); cv.drawRect(skia.Rect.MakeXYWH(580,700,470,640),B(P('#dfeaff',60),20)); cv.drawPath(path([(620,1330),(760,700),(840,700),(700,1330)]),P('#ffffff',45)); cv.drawPath(path([(870,1330),(990,760),(1020,760),(900,1330)]),P('#ffffff',35)); cv.drawRect(skia.Rect.MakeXYWH(580,700,470,640),S(OUT,12)); cv.drawRect(skia.Rect.MakeXYWH(580,700,470,640),S('#7c8799',5)); cv.restore()
        if t<20.6: text(cv,'STRANGER',830,740,40,'#d9dbe6',cl((gy+260)/200) if t>19.6 else 1,8)
        else: k=bk((t-20.7)/.2); text(cv,'YOU',hs[0],hs[1]-90,40+34*max(0,1-(t-20.7)),GO if t<23 else WH,1,9)
        rect(cv,522,470,36,870,'#2b2f3a',0,7)
        # money pile
        m=min(1,n/45); 
        if m>0:
            R=random.Random(5)
            for i in range(int(90*m)): cv.save(); cv.translate(60+R.gauss(70,62)+ (R.random()-.5)*90,1372-R.random()*150*m*max(.2,1-abs(R.gauss(0,.5)))); cv.rotate(R.uniform(-35,35)); rect(cv,-34,-16,68,32,'#6fcf7a',3,4); cv.drawCircle(0,0,8,P('#3f9c50')); cv.restore()
        for p in s.PT:
            u=t-p
            if 0<u<.75:
                for j in(0,1): cv.save(); cv.translate(120+((p*977+j*331)%190),650+u*u*1250+j*30); cv.rotate(u*400*(1 if j else -1)); rect(cv,-34,-16,68,32,'#6fcf7a',3,4); cv.drawCircle(0,0,8,P('#3f9c50')); cv.restore()
        # you + pedestal
        ped=crv((330,1360),(350,1110),(490,1110),(505,1360)); shp(cv,ped,grad((330,0),(505,0),['#6d7688','#c3cad8','#7a8396']),7); rect(cv,338,1086,164,32,'#ffcf3f',6,6); [cv.drawPath(path([(350+k*38,1090),(368+k*38,1090),(356+k*38,1114),(338+k*38,1114)]),P('#1c1c26')) for k in range(4)]
        dp=16*im if t<17 else 0; ell(cv,420,1084,58,17,'#5c1016',6); rect(cv,368,1046+dp,104,36-dp,'#e5383b',12,6); ell(cv,420,1048+dp,52,16,'#ff6b6b',6)
        if im>0: cv.drawCircle(420,1050,90,B(P('#ff5b5b',150*im),26))
        rs=im if t<17 else (.55+.06*math.sin(t*7) if t>24.7 else 0); base=dict(IDLE,ar=(72,96),al=(-12,-4),t=4,h=8)
        yq=dict(base,ar=(66-10*rs,82-14*rs),t=6+10*rs,h=12+6*rs) if t>3.6 else mix(IDLE,base,pr(t,.6,1.2))
        if t<3.6 and t>2.5: yq=dict(yq,h=-4)
        if 17<t<24.7: yq=mix(base,dict(IDLE,h=-2,t=0,ar=(30,40)),pr(t,17,17.4)); 
        if 22.2<t<24.7: yq=mix(yq,dict(IDLE,h=36,t=12,ar=(54,150),al=(44,140)),pr(t,22.2,22.8))
        _,hy=person(cv,235,yq,1,1.4,1335,None); text(cv,'YOU',hy[0],hy[1]-90,40,WH,1,8)
        if 3.0<t<4.5: bubble(cv,hy[0]+40,hy[1]-110,"DON'T KNOW HIM.",(t-3.0)/.2,cl((4.5-t)/.15))
        if 17.6<t<19.6: bubble(cv,hy[0]+30,hy[1]-110,'HELLO?',(t-17.6)/.2,cl((19.6-t)/.15))
        cv.restore()
        if t>24.7 and int(t*7)%9==0: cv.drawRect(skia.Rect.MakeWH(W,H),P('#000000',90))
# =========================================================== 3. DON'T TURN AROUND
class Turn:
    N="Dont Turn Around"; END=27.0; BT=[3.1,5.5,7.6,9.4]
    CAPS=[(.05,2.8,[[('LAST BUS: ',WH),('3 MINUTES.',GO)]]),(3.5,5.2,[[("HE WASN'T THERE",WH)],[('BEFORE.',RED)]]),(5.9,7.3,[[("HE'S CLOSER.",RED)]]),(8.0,9.1,[[('CLOSER.',RED)]]),(9.8,12.0,[[("DON'T TURN AROUND.",WH)]]),(13.3,16.4,[[('OH. HE WAS JUST',WH)],[('BEING NICE.',GR)]]),(20.5,22.8,[[('WHAT FRIEND?',WH)]]),(24.7,27.0,[[("DON'T TURN AROUND.",RED)]])]
    def st(s,cv):
        cv.drawRect(skia.Rect.MakeWH(W,H),grad((0,0),(0,1200),['#070a18','#141c3a','#2a3157'])); R=random.Random(3)
        for _ in range(110): cv.drawCircle(R.uniform(0,W),R.uniform(0,800),R.uniform(1,3),P('#ffffff',R.randint(60,200)))
        cv.drawCircle(860,560,64,P('#f3efd8')); cv.drawCircle(860,560,130,B(P('#f3efd8',60),50)); cv.drawCircle(884,545,56,P('#141b38'))
        x=-40
        while x<W: 
            w=R.randint(150,250); h=R.randint(260,430); c=R.choice(('#10152c','#141a35','#0d1126')); cv.drawRect(skia.Rect.MakeXYWH(x,1190-h,w,h+20),P(c)); cv.drawPath(path([(x-14,1190-h),(x+w/2,1190-h-90),(x+w+14,1190-h)]),P(c)); 
            for yy in range(int(1190-h)+40,1130,90):
                for xx in(x+34,x+w-76): cv.drawRect(skia.Rect.MakeXYWH(xx,yy,40,50),P('#ffcf6b' if R.random()<.16 else '#1d2444'))
            x+=w+R.randint(10,60)
        cv.drawRect(skia.Rect.MakeXYWH(0,1190,W,90),P('#1b2138')); 
        for q in range(0,W,38): cv.drawRect(skia.Rect.MakeXYWH(q,1120,14,86),P('#0a0d1c')); 
        cv.drawRect(skia.Rect.MakeXYWH(0,1136,W,10),P('#0a0d1c'))
        cv.drawRect(skia.Rect.MakeXYWH(0,1206,W,230),grad((0,1206),(0,1436),['#4a5068','#363b51'])); 
        for q in range(-2,14): cv.drawLine(q*110,1206,q*110-90,1436,S('#23273a',4))
        cv.drawLine(0,1206,W,1206,S(OUT,6)); cv.drawRect(skia.Rect.MakeXYWH(0,1436,W,26),P('#6a7088')); cv.drawLine(0,1436,W,1436,S(OUT,6)); cv.drawRect(skia.Rect.MakeXYWH(0,1462,W,500),grad((0,1462),(0,H),['#181b29','#0b0d16'])); cv.drawLine(0,1462,W,1462,S(OUT,5))
        for q in range(-20,W,260): cv.drawRect(skia.Rect.MakeXYWH(q,1660,150,18),P('#c9b458',170))
        for x,y,w in((120,1530,300),(640,1590,360),(380,1790,300)): ell(cv,x+w/2,y,w/2,18,B(P('#8aa0d8',70),5))
        cv.drawLine(300,1300,300,900,S(OUT,20)); cv.drawLine(300,1300,300,900,S('#7a8299',9)); rect(cv,240,830,120,120,'#2a6fd0',16,7); f=skia.Font(AN,54); cv.drawString('BUS',300-f.measureText('BUS')/2,910,f,P('#ffffff'))
    def lit(s,t):
        k=1.
        for b in s.BT:
            if b-.55<t<b+.35: k=0. if (b-.1<t<b+.3 or int((t-b)*26)%2==0) else 1.
        return k
    def guy(s,cv,x,sc,y,q,face,t,al=1.,eyes=0):
        _,h=person(cv,x,q,face,sc,y,None,tint='#30344a',al=al)
        cv.save(); cv.translate(*h); cv.scale(sc,sc); shp(cv,crv((-56,-20),(-44,-34,44,-34,56,-20),(44,-10,-44,-10,-56,-20)),'#1b1d2b',5); shp(cv,crv((-36,-26),(-36,-74),(-20,-84,20,-84,36,-74),(36,-26)),'#262a3d',5); cv.drawLine(-34,-38,34,-38,S('#7a2230',9)); cv.restore(); return h
    def d(s,cv,t):
        L=s.lit(t); pan=pr(t,20.6,22.0); cv.save(); z=1.02+.10*pr(t,3,11)+.06*pr(t,20.6,22.6); cam(cv,z,540-150*pan,960+90*pr(t,3,11),2.5*(9.4<t<12.1),t); cv.save(); cv.drawImageRect(cached('st',s.st),skia.Rect.MakeXYWH(-200,-60,W+400,H+120)) if 0 else cv.drawImage(cached('st',s.st),0,0)
        if pan>0: cv.save(); cv.scale(-1,1); cv.drawImage(cached('st',s.st),0,0); cv.restore()
        cv.restore()
        # lamp
        cv.drawLine(620,1300,620,720,S(OUT,24)); cv.drawLine(620,1300,620,720,S('#4a5166',13)); q=skia.Path(); q.moveTo(620,724); q.cubicTo(620,640,540,640,528,690); cv.drawPath(q,S(OUT,22)); cv.drawPath(q,S('#4a5166',11)); shp(cv,path([(482,722),(574,722),(550,682),(506,682)]),'#4a5166',6)
        if L: cv.drawCircle(528,735,150,B(P('#ffdf90',90),50)); cv.drawPath(path([(490,730),(566,730),(880,1420),(176,1420)]),B(P('#ffe6a6',62),24)); ell(cv,528,1372,340,46,B(P('#ffe6a6',90),20))
        ell(cv,528,726,34,13,'#fff2c4' if L else '#3a4056',5)
        # bus
        if t>16.4:
            bx=1200-1*(1-(1-cl((t-16.4)/1.5))**3)*560; bx=max(bx,640) if t<23 else 640
            cv.save(); cv.translate(bx,0); rect(cv,0,930,900,470,grad((0,930),(0,1400),['#f0b83a','#c98a1c']),36,9); rect(cv,40,980,130,190,'#bfe4ff',12,7); 
            for k in range(4): rect(cv,210+k*150,980,120,130,'#ffeeb0',12,7)
            cv.drawRect(skia.Rect.MakeXYWH(0,1210,900,22),P('#7a4d10')); rect(cv,46,1000,120,330,'#34394e',8,7) if t>18 else None
            for wx in(230,): cv.drawCircle(wx,1400,64,P('#15161f')); cv.drawCircle(wx,1400,64,S(OUT,8)); cv.drawCircle(wx,1400,30,P('#aab2c4'))
            cv.drawCircle(4,1300,24,P('#fff6cf')); cv.drawPath(path([(0,1290),(0,1320),(-620,1460),(-620,1240)]),B(P('#fff3c0',70),24)); cv.restore()
        n=sum(1 for b in s.BT if t>=b); POS=[(0,0,0),(930,.72,1262),(850,.95,1286),(770,1.2,1312),(655,1.5,1338)]
        # the other one
        if t>20.4:
            sw=2*math.sin(t*1.2); cx=62; q=dict(IDLE,t=8+sw,h=24,al=(4,8),ar=(16,10)); cv.save(); fig(cv,cx,q,1,2.05,1352,tint='#0c0c14'); 
            hd=(cx+0,1352); _,hh=fig(cv,cx,q,1,2.05,1352,tint='#0c0c14',shadow=False); bl=0 if t%2.3<.08 else 1
            if bl: 
                for dx in(-8,40): cv.drawCircle(hh[0]+dx,hh[1]-4,26,B(P('#ffffff',150),12)); cv.drawCircle(hh[0]+dx,hh[1]-4,12,P('#ffffff'))
            cv.restore()
        yx=400; face=-1; ph=dict(IDLE,ar=(34,132),h=24,al=(-6,4)); 
        if t>5.6: ph=dict(ph,h=10+2*math.sin(t*20)); 
        if t>7.7: ph=dict(IDLE,al=(-20,-120),ar=(26,130),h=-4+2*math.sin(t*34),t=-3+1.2*math.sin(t*38))
        if t>12.0: face=1; ph=dict(IDLE,al=(-30,-60),ar=(24,30),t=-6) if t<12.5 else mix(dict(IDLE,t=-4),dict(IDLE,ar=(74,88)),pr(t,14.2,14.6)*(1-pr(t,15.6,16)))
        if t>17: ph=dict(IDLE)
        if t>19.4: ph=dict(IDLE,h=6,t=2)
        if t>21.6: ph=dict(IDLE,h=2*math.sin(t*36),t=1.3*math.sin(t*41),al=(-14,-6)); face=1
        def phone(c,w,a,b):
            if w=='front' and t<7.7: c.drawCircle(b[0],b[1]-20,56,B(P('#9fd0ff',120),20)); rect(c,b[0]-14,b[1]-46,28,50,'#dff1ff',5,5)
            if w=='front' and 14.6<t<20: rect(c,b[0]-20,b[1]-18,42,28,'#8a5a34',5,5)
        _,hy=person(cv,yx,ph,face,1.4,1340,None,prop=phone); 
        if n:
            x,sc,y=POS[n]; q=dict(IDLE,h=14,al=(-6,0),ar=(8,4)); hp=pr(t,10.6,11.2)
            if n==4:
                q=dict(q,h=20*(1-pr(t,12.3,12.8)))
                if t<12.6: q=dict(q,ar=(8+80*hp,4+88*hp))
                elif t<14.6: q=dict(q,ar=(70,84),h=4)
                if t>18.6: q=dict(q,ar=(70*pr(t,18.6,19),86*pr(t,18.6,19)),h=6)
                if t>19.9: q=dict(q,ar=(8,4),t=-6)
                if t>15.4: x=655
            hg=s.guy(cv,x,sc,y,q,-1,t)
            if 12.7<t<14.6: gx=x-1.5*(66*math.sin(math.radians(70))+64*math.sin(math.radians(84)))-10; rect(cv,gx-32,1338-1.5*250,62,42,'#8a5a34',6,6)
            if n<4: text(cv,'???',hg[0],hg[1]-112*sc,40,RED,1,8)
            if 12.6<t<14.8: bubble(cv,hg[0]+110,hg[1]-160,'YOU DROPPED THIS.',(t-12.6)/.2,cl((14.8-t)/.15))
            if 18.5<t<20.9: bubble(cv,hg[0]+60,hg[1]-160,'WHO\'S YOUR FRIEND?',(t-18.5)/.2,cl((20.9-t)/.15))
        text(cv,'YOU',hy[0],hy[1]-88,40,WH,1,8)
        if 14.9<t<16.6: bubble(cv,hy[0]-60,hy[1]-120,'OH! THANKS!',(t-14.9)/.2,cl((16.6-t)/.15))
        if 7.7<t<12: 
            for k in(0,1): a=(t*1.4+k*.5)%1; ell(cv,hy[0]+34*(1 if k else -1),hy[1]-30+70*a,6,10,'#8fd0ff',3,255*(1-a))
        if not L: cv.drawRect(skia.Rect.MakeXYWH(-600,-300,W+1200,H+600),P('#02030a',232))
        else: cv.drawRect(skia.Rect.MakeXYWH(-600,-300,W+1200,H+600),P('#0a1030',36))
        cv.restore(); vig(cv,215)
        if t>22.9: 
            cv.drawRect(skia.Rect.MakeWH(W,H),P('#000000'))
            if 23.5<t<24.35:
                u=(t-23.5)/.85; z=1+.9*u; cv.save(); cv.translate(W/2+14*math.sin(t*90),930+14*math.cos(t*80)); cv.scale(z,z); cv.drawCircle(0,0,330,P('#0e0e18')); cv.drawCircle(0,0,330,S('#2c2f45',10)); 
                for q in(-1,1): cv.drawCircle(q*120,-30,92,B(P('#ffffff',150),34)); cv.drawCircle(q*120,-30,56,P('#ffffff')); cv.drawCircle(q*120,-30,9,P('#000000'))
                cv.drawPath(crv((-150,120),(-60,180,60,180,150,120),(70,250,-70,250,-150,120)),P('#000000')); [cv.drawPath(path([(-120+k*30,138+22*math.sin(k/8*3.1)),(-96+k*30,138+22*math.sin((k+.8)/8*3.1)),(-108+k*30,186+10*math.sin(k/8*3.1))]),P('#e9e9f2')) for k in range(8)]; cv.restore()
# =========================================================== 4. I ALREADY ATE
class Dad:
    N='I Already Ate'; END=31.0
    CAPS=[(.05,4.1,[[('DAD ',BL),('NEVER ATE WITH YOU.',WH)]]),(4.5,7.0,[[('EVERY NIGHT.',WH)],[('SAME ANSWER.',WH)]]),(7.4,10.0,[[('YOU ',WH),('BELIEVED',GO),(' HIM.',WH)]]),(10.6,13.0,[[('UNTIL ONE NIGHT...',WH)]]),(13.3,16.3,[[('HE ATE WHAT ',WH),('YOU LEFT.',GO)]]),(16.8,18.8,[[('YOU NEVER FORGOT IT.',WH)]]),(19.2,21.6,[[('YEARS LATER...',WH)]]),(25.4,31.0,[[('NOW IT\'S ',WH),('YOUR TURN.',GO)],[('GO CALL HIM.',BL)]])]
    def kit(s,m):
        def f(cv):
            wl,wd,sk={'day':(['#f0c987','#d99b5b'],'#c98a4b',['#ff9f68','#ffd9a0']),'cold':(['#a9b3cc','#77809c'],'#8a93ad',['#5d7bb0','#c9dcf5']),'night':(['#2b3157','#1a1e3a'],'#262b4b',['#0b1030','#26305e']),'rich':(['#fbe3b8','#eab676'],'#d99b5b',['#7cc8f5','#e6f7ff'])}[m]; R=random.Random(6)
            cv.drawRect(skia.Rect.MakeWH(W,H),grad((0,300),(0,1300),wl)); [cv.drawRect(skia.Rect.MakeXYWH(x,0,34,1230),P(wd,60)) for x in range(0,W,84)]
            cv.drawRect(skia.Rect.MakeXYWH(0,1120,W,130),P('#8a5a3a' if m!='night' else '#2a2038')); cv.drawLine(0,1120,W,1120,S(OUT,6)); [cv.drawLine(x,1126,x,1240,S(OUT,3,120)) for x in range(20,W,70)]
            cv.drawRect(skia.Rect.MakeXYWH(0,1240,W,700),grad((0,1240),(0,H),['#a86d42','#5b3621'] if m!='night' else ['#2f2742','#120f1f'])); cv.drawLine(0,1240,W,1240,S(OUT,7))
            for y in(1300,1390,1510,1670,1860): cv.drawLine(0,y,W,y,S('#2a1810',4,130))
            for _ in range(60): x=R.uniform(0,W); y=R.uniform(1250,H); cv.drawLine(x,y,x+R.uniform(30,120),y,S('#2a1810',3,70))
            rect(cv,396,640,290,300,'#e9e0cf' if m!='night' else '#474d6e',8,8); cv.save(); cv.clipRect(skia.Rect.MakeXYWH(416,660,250,260)); cv.drawRect(skia.Rect.MakeXYWH(416,660,250,260),grad((0,660),(0,920),sk)); 
            if m=='night': [cv.drawCircle(R.uniform(416,666),R.uniform(660,860),2.5,P('#ffffff')) for _ in range(22)]; cv.drawCircle(610,720,26,P('#f3efd8'))
            if m=='cold': [cv.drawCircle(R.uniform(416,666),R.uniform(660,920),5,P('#ffffff')) for _ in range(40)]; cv.drawRect(skia.Rect.MakeXYWH(416,895,250,30),P('#ffffff'))
            if m in('day','rich'): cv.drawCircle(500,860 if m=='day' else 720,38,P('#fff0b8')); cv.drawCircle(640,930,70,P('#5b9a4a')); cv.drawCircle(440,940,60,P('#4a8a3d'))
            cv.restore(); cv.drawLine(541,656,541,924,S(OUT,10)); cv.drawLine(412,790,670,790,S(OUT,10)); rect(cv,380,934,322,24,'#d9cbb0' if m!='night' else '#3a4060',5,6)
            for q in(-1,1): shp(cv,crv((541+q*170,632),(541+q*170,952),(541+q*(120),930,541+q*90,760,541+q*96,632)),'#d9534f' if m!='night' else '#4a2a48',6)
            fx=880; rect(cv,fx,760,190,480,grad((fx,0),(fx+190,0),['#e8edf3','#b7c1cf']) if m!='night' else '#3a4262',16,8); cv.drawLine(fx,930,fx+190,930,S(OUT,6)); cv.drawLine(fx+22,800,fx+22,890,S('#7c8799',9)); cv.drawLine(fx+22,970,fx+22,1080,S('#7c8799',9))
            if m!='rich': rect(cv,fx+60,800,90,74,'#fffbe6',2,4); cv.drawCircle(fx+90,840,14,P('#5ab4ff')); cv.drawCircle(fx+122,846,10,P('#ffcf3f')); cv.drawLine(fx+66,868,fx+146,868,S('#6bbf59',6))
            else: [ (rect(cv,fx+50+k*44,790+k*12,56,66,c,2,4)) for k,c in enumerate(('#fffbe6','#d6f0ff'))]
            for yy in(700,840): rect(cv,30,yy,250,16,'#7a4a2c' if m!='night' else '#2f2440',3,5)
            for x,yy,c in((60,700,'#e5533d'),(120,700,'#f2d08a'),(180,700,'#5ab4ff'),(70,840,'#8ee06f'),(150,840,'#ffffff'),(215,840,'#e58ab0')): rect(cv,x,yy-58,46,58,c if m!='night' else '#434a6e',8,5)
            vig(cv,150 if m!='night' else 215)
        return cached('kit'+m,f)
    def lamp(s,cv,on,a=1.):
        cv.drawLine(540,0,540,470,S(OUT,8)); shp(cv,path([(440,560),(640,560),(585,470),(495,470)]),'#2a8a86',7)
        if on: cv.drawPath(path([(446,564),(634,564),(860,1240),(220,1240)]),B(P('#ffe39a',70*a),24)); ell(cv,540,566,84,16,'#fff2c4',4)
    def chair(s,cv,x,f): 
        for a,b,c,d in((x-46*f,1130,x-46*f,1345),(x+50*f,1210,x+50*f,1345),(x-46*f,960,x-46*f,1210)): cv.drawLine(a,b,c,d,S(OUT,22)); cv.drawLine(a,b,c,d,S('#7a4a2c',12))
        rect(cv,x-62,1204,124,24,'#8f5a36',6,6)
    def table(s,cv):
        for x in(400,680): cv.drawLine(x,1160,x,1350,S(OUT,26)); cv.drawLine(x,1160,x,1350,S('#6e4126',15))
        rect(cv,352,1128,376,38,grad((0,1128),(0,1166),['#c98652','#8f5a36']),8,7)
    def plate(s,cv,x,y,full=1.,steam=0,t=0):
        ell(cv,x,y,62,14,'#ffffff',5); ell(cv,x,y-2,42,8,'#dfe5ee')
        if full>.05:
            if full>.5: ell(cv,x-14,y-22,32,22,'#c9762f',5); cv.drawLine(x+10,y-24,x+34,y-36,S(OUT,16)); cv.drawLine(x+10,y-24,x+34,y-36,S('#fff3df',8)); ell(cv,x+30,y-8,15,9,'#6bbf59',4)
            else: cv.drawLine(x-20,y-10,x+16,y-14,S(OUT,14)); cv.drawLine(x-20,y-10,x+16,y-14,S('#fff3df',7)); ell(cv,x+28,y-7,8,5,'#c9762f',3)
        if steam: smoke(cv,x,y-40,t,4,'#ffffff',8,-90,6,18,.7)
    def d(s,cv,t):
        cv.save(); z=1.04+.03*math.sin(t*.4)
        def sit(h=0,t_=4,al=(20,62),ar=(28,70)): return dict(SIT,h=h,t=t_,al=al,ar=ar)
        def kid(x,sc,pose,ag,f=1): 
            y=1212+88*sc if pose['y']==68 else 1345; _,h=person(cv,x,pose,f,sc,y,None); text(cv,'YOU',h[0],h[1]-(46+22)*sc-(34 if ag else 0),40,WH,1,8); text(cv,ag,h[0],h[1]-(46+16)*sc,32,GO,1,7) if ag else None; return h
        def dad(x,sc,pose,f=-1,ti=TR,al=1): y=1212+88*sc if pose['y']==68 else 1345; _,h=person(cv,x,pose,f,sc,y,None,tint=ti); text(cv,'DAD',h[0],h[1]-(46+20)*sc,40,BL,1,8); return h
        if t<10.2:
            i=0 if t<4.3 else 1 if t<7.2 else 2; t0=(0,4.3,7.2)[i]; u=t-t0; sc=(.82,1.02,1.24)[i]; ag=('AGE 6','AGE 10','AGE 14')[i]; m=('day','cold','day')[i]
            cam(cv,z,540,960); cv.drawImage(s.kit(m),0,0); s.lamp(cv,True); s.chair(cv,250,1); s.chair(cv,830,-1)
            sl=pr(u,.5,1.0) if i else pr(u,1.0,1.6); px=640-190*sl; eat=u>(1.9 if i==0 else 1.4)
            k=abs(math.sin(t*8)) if eat else 0
            hd=dad(812,1.4-.03*i,sit(h=6+(8 if eat else 0),t_=6+3*i,ar=(74-30*pr(u,1.5,1.9),86-20*pr(u,1.5,1.9)) if u<2.2 or i else (30,70)),ti=['#7cc4ff','#7cbcf0','#7fb3dd'][i])
            hk=kid(268,sc,sit(h=8+10*k,t_=8,ar=(44,120+18*k) if eat else (30,80)),ag); s.table(cv); s.plate(cv,px,1118,1. if not eat else max(.6,1-(u-1.6)*.2),not eat,t)
            tb=(1.3,.8,.7)[i]
            bubble(cv,hd[0]-40,hd[1]-112,'I ALREADY ATE.',(u-tb)/.2) if u>tb else None
            if i==0 and u>2.7: 
                for j in range(3): a=(t*1.6+j/3)%1; q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(790-50*a-20,1070-50*a,100*a+40,100*a),150,60); cv.drawPath(q,S('#ffffff',6,230*(1-a)))
                text(cv,'GRRRR...',940,1050,46,'#ffb0a0',cl((u-2.7)/.2),8)
            if i==2 and u>1.5: text(cv,'GRRRR...',945,1050,46,'#ffb0a0',cl((u-1.5)/.2),8)
        elif t<16.5:
            u=t-10.2; k=pr(t,13,14.2); cam(cv,z+.07*k,540-14*k,960+45*k); cv.drawImage(s.kit('night'),0,0); s.lamp(cv,True,.75); s.chair(cv,830,-1); 
            e=abs(math.sin(t*3.2)); hd=dad(812,1.34,sit(h=34+6*e,t_=20+2*e,ar=(46,118+22*e),al=(30,84)),ti='#6f9fc8'); s.chair(cv,250,1); s.table(cv); s.plate(cv,640,1118,.3); rect(cv,430,1100,70,20,'#ffffff',2,4); rect(cv,440,1092,70,20,'#fff3df',2,4); text(cv,'BILLS',466,1080,28,RED,1,6)
            dx=-10; rect(cv,-60,700,150,650,'#05060f',0,8); hk=kid(70+30*pr(u,.2,1.0),1.24,dict(IDLE,t=10,h=8+10*pr(t,13.6,14.2),al=(-6,4),ar=(24,-20)),None)
            if t>14.4: a=((t-14.4)*.8)%1; ell(cv,hk[0]+24,hk[1]+4+60*a,6,10,'#8fd0ff',3,255*(1-a))
        elif t<19.0:
            u=t-16.5; cam(cv,z,540,960); m='day'; cv.drawImage(s.kit(m),0,0); s.lamp(cv,False); s.table(cv)
            def cs(c,w,a,b):
                if w=='back': rect(c,a[0]-34,a[1]+2,68,58,'#a8663a',8,6); c.drawLine(a[0]-12,a[1]+2,a[0]+12,a[1]+2,S(OUT,8))
            x=run_in(560,-140,t,17.4,18.9); q=walk(t,2.0) if t>17.4 else dict(IDLE,ar=(60,80)); f=-1 if t>17.4 else 1
            hd=dad(790,1.32,dict(IDLE,t=6,ar=(140,160+18*math.sin(t*9)),h=4),ti='#7fb3dd')
            _,h=person(cv,x,q,f,1.4,1345,None,prop=cs); text(cv,'YOU',h[0],h[1]-90,40,WH,1,8)
        else:
            u=t-19.0; k=pr(t,25,27); cam(cv,z+.12*k,540,960+50*k); cv.drawImage(s.kit('rich'),0,0); s.lamp(cv,True); s.chair(cv,250,1); s.chair(cv,830,-1); sl=pr(t,22.6,23.2); 
            up=0; e=abs(math.sin(t*6)) if t>25.2 else 0; pu=pr(t,22.4,22.8)*(1-pr(t,23.3,23.7))
            hd=dad(812,1.22,sit(h=26-22*pr(t,23.4,24)+8*e,t_=18-6*pr(t,23.4,24),ar=(44,118+20*e) if t>24.6 else (30,72),al=(20+46*pr(t,20.4,20.7)*(1-pr(t,21.8,22)),62+70*pr(t,20.4,20.7)*(1-pr(t,21.8,22)))),ti='#a9bccf')
            hk=kid(268,1.4,sit(h=6*(t<25)+8*e,t_=6+14*pu,ar=(28+40*pu,70+18*pu) if t<25.2 else (40,118+18*e)),None); s.table(cv); 
            s.plate(cv,430 if t<22.4 else 430,1118,1 if t>25 else 0,t>25,t); s.plate(cv,540+90*sl if t>=22.4 else 540,1118,1.,1,t); 
            if t<22.4 or True: ell(cv,520 if sl>.9 else 470,1112,1,1,'#ffffff')
            if 20.4<t<22.3: bubble(cv,hd[0]-50,hd[1]-105,'I ALREADY ATE.',(t-20.4)/.2,cl((22.3-t)/.15))
            if 22.6<t<25.2: bubble(cv,hk[0]+60,hk[1]-120,"NO, YOU DIDN'T.",(t-22.6)/.2,cl((25.2-t)/.15))
            if t>25.6:
                for j in range(5): a=((t-25.6)*.45+j*.2)%1; cv.save(); cv.translate(540+90*math.sin(j*2.1+a*3),1040-a*330); cv.scale(.6+.5*a,.6+.5*a); shp(cv,crv((0,24),(-46,-8,-26,-36,0,-12),(26,-36,46,-8,0,24)),skia.Paint(Color=C('#ff5b6e',255*(1-a)),AntiAlias=True),0); cv.restore()
        cv.restore()
# =========================================================== 5. THE BOX
class Box:
    N='The Box'; END=28.0; T0=20.0
    CAPS=[(.05,2.7,[[('A BOX SHOWED UP.',WH)],[("IT HAS A TIMER.",RED)]]),(4.4,6.8,[[('SO YOU GOT ',WH),('RID OF IT.',GO)]]),(7.9,10.0,[[('IT CAME BACK.',RED)]]),(10.4,12.8,[[('YOU TRIED ',WH),('EVERYTHING.',GO)]]),(13.4,16.0,[[('THEN THE LIGHTS',WH)],[('WENT OUT.',WH)]]),(20.5,23.4,[[('YOU FORGOT YOUR',WH)],[('OWN BIRTHDAY.',GO)]]),(24.0,28.0,[[('TAG THE FRIEND',WH)],[('IN THE BOX.',GO)]])]
    def rm(s,cv):
        cv.drawRect(skia.Rect.MakeWH(W,H),grad((0,0),(0,1240),['#3e5f8f','#7fa3cf'])); R=random.Random(8)
        for y in range(0,1240,90):
            for x in range(0,W+90,90): cv.drawCircle(x+(45 if (y//90)%2 else 0),y,9,P('#ffffff',26))
        cv.drawRect(skia.Rect.MakeXYWH(0,1206,W,40),P('#f0ead8')); cv.drawLine(0,1206,W,1206,S(OUT,5)); cv.drawRect(skia.Rect.MakeXYWH(0,1244,W,700),grad((0,1244),(0,H),['#c08a58','#6b4428'])); cv.drawLine(0,1244,W,1244,S(OUT,7))
        for y in(1320,1420,1560,1740): cv.drawLine(0,y,W,y,S('#3a2214',4,120))
        ell(cv,520,1430,420,92,'#d9534f',7); ell(cv,520,1430,340,68,'#f2d6a0',5); ell(cv,520,1430,250,46,'#d9534f',0)
        rect(cv,40,720,170,526,'#a8663a',6,9); rect(cv,64,750,122,190,'#8f5230',4,5); rect(cv,64,970,122,230,'#8f5230',4,5); cv.drawCircle(184,1000,13,P('#ffcf3f')); cv.drawCircle(184,1000,13,S(OUT,5))
        rect(cv,300,700,130,170,'#2a3157',4,6); cv.drawCircle(365,770,36,P('#ffcf3f')); cv.drawLine(320,850,410,850,S('#ff6b6b',8)); rect(cv,456,740,100,130,'#fff3df',4,6); shp(cv,path([(470,850),(506,776),(540,850)]),'#6bbf59',4)
        rect(cv,640,680,270,330,'#f0ead8',8,8); cv.drawRect(skia.Rect.MakeXYWH(660,700,230,290),grad((0,700),(0,990),['#39c0ff','#d9f4ff'])); cv.drawCircle(720,800,34,P('#ffffff',220)); cv.drawCircle(760,790,44,P('#ffffff',220)); cv.drawCircle(860,1000,60,P('#5b9a4a')); cv.save(); cv.restore(); cv.drawRect(skia.Rect.MakeXYWH(660,700,230,290),S(OUT,6))
        # bed
        rect(cv,850,1010,250,330,'#7a4a2c',10,8); rect(cv,790,1150,320,120,'#ffffff',30,7); rect(cv,760,1190,340,130,'#6f7fe0',26,7); cv.drawLine(780,1230,1080,1230,S('#9aa6f5',8)); cv.drawLine(790,1320,790,1360,S(OUT,20))
        vig(cv,140)
    def box(s,cv,x,y,t,r=0,k=1.,op=0,left=None):
        cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(k,k); ell(cv,0,4,120,16,B(P('#000000',90),9)) if abs(r)<30 else None
        rect(cv,-104,-150,208,150,grad((-104,0),(104,0),['#c98d52','#e3b27a','#b87a42']),6,8); cv.drawRect(skia.Rect.MakeXYWH(-16,-150,32,46),P('#f2dcb0'))
        if not op: rect(cv,-112,-166,224,34,'#d9a468',5,7)
        else:
            for q in(-1,1): shp(cv,path([(q*104,-150),(q*170,-206),(q*150,-226),(q*84,-160)]),'#d9a468',7)
        v=max(0,left); led(cv,0,-42,f'0:{int(math.ceil(v)):02d}',58,'#ff4a3d',150); cv.restore()
    def d(s,cv,t):
        left=s.T0-t; dark=13.2<=t<s.T0; cv.save(); sh=0
        if t>17: sh=(t-17)*2.2 if t<20 else max(0,(20.5-t)*26)
        z=1.03; fy=960
        if dark: z=1.03+.22*pr(t,14,19.6); fy=960+150*pr(t,14,19.6)
        cam(cv,z,540,fy,sh,t); cv.drawImage(cached('rm',s.rm),0,0)
        bx,by,br,sb=520,1390,2.4*math.sin(t*40)*(math.sin(t*2.4)>.55),True; yx,face,q=250,1,dict(IDLE)
        if t<2.4: q=dict(IDLE,t=12,h=14,al=(-20,-30),ar=(34,60)); yx=270
        elif t<4.2: q=dict(IDLE,t=26+6*math.sin(t*9),ar=(60,84),h=10); yx=305; br=5*math.sin(t*44)*(t>2.9)
        elif t<5.0: q=mix(dict(IDLE,t=40,ar=(50,60),al=(40,50)),dict(IDLE,t=-4,ar=(80,100),al=(72,96)),pr(t,4.3,4.8)); yx=350; k=pr(t,4.3,4.8); bx,by=520-30*k,1390-150*k; br=0
        elif t<5.8: yx=run_in(350,570,t,5.0,5.8); q=dict(walk(t,2.6,True),ar=(80,100),al=(72,96)); bx,by=yx+145,1240; br=6*math.sin(t*20)
        elif t<7.4: 
            yx=570; k=t-5.8; q=mix(dict(IDLE,t=16,ar=(96,100),al=(92,98)),dict(IDLE,al=(-20,-8),ar=(24,10)),pr(t,6.4,6.8)); sb=k<.62; bx,by=715+100*k,1240-900*k+430*k*k; br=420*k; bk_=1-.55*k/.62
            if 6.75<t<7.4: q=dict(IDLE,al=(18,112+22*abs(math.sin(t*12))),ar=(34,128))
        elif t<8.0: yx=570; face=-1; q=dict(IDLE,h=-6,al=(-24,-40),ar=(24,40)); sb=False
        elif t<10.2: yx=570; face=-1; bx=run_in(60,300,t,8.0,8.5); br=0 if t>8.5 else -6; q=dict(IDLE,al=(-40,-150),ar=(40,150),t=-6,h=-4+3*math.sin(t*30))
        elif t<13.2:
            k=t-10.2; hop=abs(math.sin(t*7)); bx=430; by=1390-34*hop; br=7*math.sin(t*14); yx=430; face=1; q=dict(SIT,t=4+8*math.sin(t*14),h=0,al=(-60,-90),ar=(60,90))
        elif dark: bx,by,br=430,1390-(16*abs(math.sin(t*9)) if t>16 else 0),3*math.sin(t*40)*(t>16); yx=880; face=-1; q=dict(IDLE,t=36,h=-10+3*math.sin(t*36),y=70,ll=(50,-30),lr=(60,-26),ar=(60,120),al=(50,110))
        else: bx,by,br=430,1390,0; yx=800; face=-1; q=dict(IDLE,t=-10*(1-pr(t,20.4,21)),al=(-50,-140),ar=(50,140)) if t<21.6 else dict(cheer(t,.5)) if t>23.9 else dict(IDLE,al=(20,130),ar=(40,140),h=16)
        def bdraw(): s.box(cv,bx,by,t,br,1. if not (5.8<=t<7.4) else 1-.6*(t-5.8)/.62,0,left)
        party=t>=s.T0
        if party:
            u=t-s.T0; f=skia.Font(AN,84); cv.save(); cv.translate(540,600-420*(1-bk(cl(u/.35)))); 
            for i,c in enumerate('HAPPY BIRTHDAY'):
                x=-455+i*70; y=26*math.sin(i/13*math.pi)
                if c!=' ': shp(cv,path([(x-34,y-50),(x+34,y-50),(x+34,y+46),(x,y+70),(x-34,y+46)]),['#ff5d5d','#ffcf3f','#5ad1ff','#7dde6a','#ff9ff3'][i%5],6); g=skia.Font(AN,64); cv.drawString(c,x-g.measureText(c)/2,y+26,g,P('#ffffff')); 
            cv.restore()
            for i,(x,ti,sc,y) in enumerate(((120,TF,1.15,1290),(300,TR,1.05,1275),(600,'#ffb3c7',1.05,1275),(960,'#b7f0a0',1.2,1296))): person(cv,x,cheer(t+i*.13,i*1.3) if u<3.3 else clap(t+i*.2),1 if x<540 else -1,sc,y+320*(1-bk(cl((u-.04*i)/.25))),None,tint=ti)
        if t>=10.2 and t<13.2: bdraw(); rect(cv,320,by-176,220,40,'#6f7fe0',18,6); _,hy=person(cv,yx,q,face,1.3,by-176+88*1.3+22,None,shadow=False)
        else:
            if sb and not party and not(4.2<t<6.5): bdraw()
            if dark: cv.save()
            _,hy=person(cv,yx,q,face,1.4,1390,None)
            if sb and 4.2<=t<6.5: bdraw()
            if dark: cv.restore(); rect(cv,760,1190,340,130,'#6f7fe0',26,7); cv.drawLine(780,1230,1080,1230,S('#9aa6f5',8))
        text(cv,'YOU',hy[0],hy[1]-88,40,WH,1,8)
        if 2.9<t<4.2: bubble(cv,hy[0]+20,hy[1]-120,'...HELLO?',(t-2.9)/.2)
        if 6.45<t<7.4: bubble(cv,900,930,'OW!',(t-6.45)/.12,1,-1)
        if 7.4<t<8.4: k=bk((t-7.4)/.15); cv.save(); cv.translate(230,640); cv.rotate(-8+4*math.sin(t*40)); cv.scale(k,k); text(cv,'DING DONG!',0,0,84,GO,1,14); cv.restore()
        if party:
            u=t-s.T0; pop=bk(cl(u/.3)); fy=1390
            cv.save(); cv.clipRect(skia.Rect.MakeXYWH(0,0,W,1290)); fq=dict(cheer(t,0)) if u<3.0 else dict(IDLE,al=(-60,-20),ar=(60,20),t=4*math.sin(t*9)); _,hf=person(cv,430,fq,1,1.25,1420+300*(1-pop),None,tint='#ffb36b',shadow=False); cv.restore()
            cv.save(); cv.translate(*hf); cv.rotate(18); rect(cv,-34,-34,68,22,'#fff3df',6,4); cv.restore(); s.box(cv,430,1390,t,0,1.,1,0)
            if t>23.0: bubble(cv,540,hf[1]-120,'YOU THREW ME OUT A WINDOW!',(t-23.0)/.2); bubble(cv,hf[0]+90,hf[1]-34,'A WINDOW!',(t-23.35)/.2) if 0 else None
            if u<1.7: k=bk(u/.2); cv.save(); cv.translate(540,860); cv.scale(k,k); text(cv,'SURPRISE!',0,0,190,GO,cl((1.7-u)/.2),30); cv.restore()
            confetti(cv,t,s.T0)
            if u<.18: cv.drawRect(skia.Rect.MakeXYWH(-300,-300,W+600,H+600),P('#ffffff',255*(1-u/.18)))
        if dark:
            a=225*cl((t-13.2)/.08); cv.saveLayer(); cv.drawRect(skia.Rect.MakeXYWH(-400,-400,W+800,H+800),P('#04050f',a)); pa=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kDstOut,Shader=skia.GradientShader.MakeRadial((bx,by-60),430+40*math.sin(t*6.28),[C('#000000',235),C('#000000',90),C('#000000',0)],[0,.45,1])); cv.drawCircle(bx,by-60,480,pa); cv.restore(); cv.drawCircle(bx,by-60,300,B(P('#ff2a2a',40+25*math.sin(t*6.28)),80))
            for dx in(-15,17): cv.drawCircle(hy[0]+dx-6,hy[1],9,P('#ffffff')) if t%2.1>.1 else None
        cv.restore()
        if not party:
            v=left; k=1+.12*max(0,1-(math.ceil(v)-v)/.18); cv.save(); cv.translate(W/2,585); cv.scale(k,k); led(cv,0,0,f'0:{int(math.ceil(v)):02d}',96,'#ff4a3d',250); cv.restore()
        if 17<=t<20: v=int(math.ceil(left)); u=1-(left-(v-1)); k=1.5-.5*es(u/.25); cv.save(); cv.translate(W/2,900); cv.scale(k,k); text(cv,str(v),0,0,420,'#ff4a3d',cl((1-u)/.2),40); cv.restore()
VID={'plane':Plane,'button':Button,'turn':Turn,'dad':Dad,'box':Box}
def draw(v,cv,t): cv.save(); v.d(cv,t); cv.restore(); caps(cv,t,v.CAPS,v.END)
if __name__=='__main__':
    v=VID[sys.argv[1]](); cmd=sys.argv[2]
    if cmd=='sheet':
        ts=[float(x) for x in sys.argv[3].split(',')]; c=7; sf=skia.Surface(c*280,((len(ts)+c-1)//c)*498); g=sf.getCanvas()
        for i,t in enumerate(ts): g.save(); g.translate((i%c)*280,(i//c)*498); g.scale(280/W,498/H); g.clipRect(skia.Rect.MakeWH(W,H)); draw(v,g,t); g.restore()
        sf.makeImageSnapshot().save(sys.argv[4],skia.kPNG)
    else:
        a=np.zeros((H,W,4),np.uint8); sf=skia.Surface(a); cv=sf.getCanvas(); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra' if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else 'rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for f in range(int(v.END*FPS)): cv.clear(0xFF000000); draw(v,cv,f/FPS); p.stdin.write(a.tobytes())
        p.stdin.close(); print(sys.argv[1],'rc',p.wait())
