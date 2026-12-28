import sys
_s=open('/home/claude/styles/shoe.py').read().replace("K='shoe'","K='shoeb'").replace('i not in(7,12)','i not in(6,10,11)')
_s=_s.replace("('They Laughed At Your','TAPED-UP SHOES... But They\\'re','The RAREST Pair On Earth!')","('He Offered $100,000 For','TAPED-UP SHOES... Then Told','You Who REALLY Made Them')").replace("s='PART 1' if not fin else 'WANT PART 2?'","s='PART 2' if not fin else 'FOLLOW FOR MORE'")
assert "He Offered" in _s and 'PART 2' in _s
_a,_b=_s.split('WC=[]\n',1)
exec(_a)
KD['gpa']=('#8a6a4a','#6a4e34')
def gpa(cv,x,y,s,mo='flat',a=0.,look=(0,0),lid=.12,T=0.,tilt=0,**k):
    ch(cv,x,y,s,'gpa','flat',look=look,lid=max(lid,blink(T)),br=-.3,tilt=tilt,T=T,**k)
    cv.save(); cv.translate(x,y); cv.scale(s,s); cv.translate(0,-128+k.get('hdy',0)); cv.rotate(tilt); ex=look[0]*16; ey=look[1]*13
    cv.drawOval(skia.Rect.MakeXYWH(ex-40,ey+54,80,56),P('#f1edf9'))
    if mo=='talk': cv.drawOval(skia.Rect.MakeXYWH(ex-24,ey+74,48,14+30*a),P('#4a1030')); cv.drawOval(skia.Rect.MakeXYWH(ex-24,ey+74,48,14+30*a),S(OL,6))
    elif mo=='smile': q=skia.Path(); q.moveTo(ex-28,ey+82); q.quadTo(ex,ey+106,ex+28,ey+82); cv.drawPath(q,S(OL,7))
    F(cv,cub((ex-76,ey+84),(ex-60,ey+38,ex-18,ey+40,ex,ey+56),(ex+18,ey+40,ex+60,ey+38,ex+76,ey+84),(ex+40,ey+76,ex+16,ey+80,ex,ey+70),(ex-16,ey+80,ex-40,ey+76,ex-76,ey+84)),'#e9e7f0',7)
    for q in(-1,1): F(cv,cub((q*118,-88),(q*176,-90,q*186,10,q*138,40),(q*128,0,q*132,-50,q*118,-88)),'#e9e7f0',7)
    cp=cub((-128,-66),(-136,-190,136,-190,128,-66),(60,-92,-60,-92,-128,-66)); F(cv,cp,'#5c7a5a',8); F(cv,cub((-120,-74),(-60,-104,90,-104,176,-60),(90,-66,-40,-70,-120,-74)),'#48634a',7)
    cv.restore()
def tag(cv,s,x,y,z,c='#ffd84a',r=-5):
    f=skia.Font(AN,120); w=f.measureText(s); cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(z,z); cv.drawString(s,-w/2,0,f,S(OL,26)); cv.drawString(s,-w/2,0,f,P(c)); cv.restore()
def shop(cv):
    cv.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=lin((0,0),(0,PH),['#a8703c','#5a3420']))); R=random.Random(9)
    for k in range(12): cv.drawLine(k*96,0,k*96,640,S('#6d4326',5,130))
    for y in(150,330):
        cv.drawRect(skia.Rect.MakeXYWH(560,y+92,500,18),P('#4a2c1a'))
        for k in range(3): shoe(cv,585+k*158,y+86,.2,col=(['#e05a5a','#39a0c0','#e0a83a','#5fa85a','#8a5fd0','#e58ab0'][k+(3 if y>200 else 0)],'#f2ead8'),plain=True)
    cv.drawRect(skia.Rect.MakeXYWH(60,90,300,250),P('#ffe9b0')); cv.drawRect(skia.Rect.MakeXYWH(60,90,300,250),S('#4a2c1a',16)); cv.drawLine(210,90,210,340,S('#4a2c1a',9)); cv.drawLine(60,215,360,215,S('#4a2c1a',9)); cv.drawPath(path([(60,90),(360,90),(760,PH),(200,PH)]),B(P('#ffe6a0',70),40))
    cv.drawRect(skia.Rect.MakeXYWH(0,640,PW,260),skia.Paint(Shader=lin((0,640),(0,900),['#8a5630','#4a2c1a']))); cv.drawLine(0,640,PW,640,S(OL,7))
def hq(cv):
    cv.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=lin((0,0),(0,PH),['#ff9d5c','#ffe3a3']))); cv.drawCircle(180,300,130,B(P('#fff3c4',220),40))
    for k,x in enumerate((-20,150,820,960)): h=(360,260,300,430)[k]; cv.drawRect(skia.Rect.MakeXYWH(x,700-h,160,h+20),P('#c47a5c'))
    b=skia.Rect.MakeXYWH(330,40,430,680); cv.drawRect(b,skia.Paint(Shader=lin((330,0),(760,0),['#3f6fb0','#8fc6ee','#4a7fc0'],[0,.6,1]))); 
    for x in range(330,760,54): cv.drawLine(x,40,x,720,S('#23406e',4,170))
    for y in range(40,720,62): cv.drawLine(330,y,760,y,S('#23406e',4,170))
    cv.drawRect(b,S(OL,9)); F(cv,rrp(365,90,360,190,16),'#ffffff',8); shoe(cv,415,240,.4,one=True); F(cv,rrp(480,590,130,130,8),'#1c2c4e',8); cv.drawRect(skia.Rect.MakeXYWH(0,718,PW,190),P('#8b8494')); cv.drawLine(0,718,PW,718,S(OL,7))
_ob=bgi
def bgi(n):
    if n in('shop','hq') and n not in BGC: BGC[n]=offs({'shop':shop,'hq':hq}[n],blur=3 if n=='shop' else 0)
    return _ob(n)
def case(cv,x,y,s,op,T):
    cv.save(); cv.translate(x,y); cv.scale(s,s)
    if op>0:
        cv.drawCircle(0,-60,330*op,B(P('#fff0a0',150*op),60)); lid=rrp(-250,-20-250*op,500,250*op+20,20); F(cv,lid,'#3a2a22',9)
        for r in range(2):
            for k in range(5): 
                p=rrp(-222+k*90,-92+r*46,82,52,6); F(cv,p,'#6fcf7a',6); cv.drawRect(skia.Rect.MakeXYWH(-222+k*90+30,-90+r*46,22,48),P('#fdf6e6'))
    F(cv,rrp(-262,-6,524,150,22),lin((0,0),(0,144),['#6a4a38','#33231a']),9)
    for q in(-130,130): F(cv,rrp(q-24,8,48,34,6),'#ffcf3f',6)
    cv.restore()
def shot(cv,i,t,T):
    d=E[i]-A[i]; u=es(t/d); v=t/d
    if i==0:
        cam(cv,u,1.0,1.12,0,0); bgd(cv,'shop'); k=bk(cl(t/.3)); q=pr(t,1.4,1.9)
        def ar(c,cc): pass
        gpa(cv,400,620,1.15,'talk',talk(T) if t<d-.2 else 0,look=(.35,.15-.3*q),T=T,tilt=3*math.sin(T*2.4)); y=820-40*k
        cv.drawCircle(800,y-110,170,B(P('#ffe27a',130),40)); shoe(cv,640,y,.52,one=True); hand(cv,720,y+40,.8,-14,'#8a6a4a'); hand(cv,930,y+40,.8,14,'#8a6a4a')
    elif i==1:
        cam(cv,u,1.0,1.1,0,-20); bgd(cv,'hall'); ch(cv,540,470,1.1,'suit','flat',look=(0,.8),lid=0,tilt=0,T=T); op=bk(cl((t-d*.45)/.3)); case(cv,540,770,1.05,max(0,op),T); hand(cv,250,830,.8,30,'#23263a'); hand(cv,830,830,.8,-30,'#23263a')
    elif i==2:
        cam(cv,u,1.0,1.1,0,0,5*max(0,1-t/.4),T); bgd(cv,'hallb')
        for n,(k,x) in enumerate((('girl',120),('curl',960),('glas',330),('bun',760))): ch(cv,x,560+30*(n>1),.8,k,'o',look=(.6 if x<540 else -.6,.8),br=-.8,wide=1.15,hdy=-8*abs(math.sin(T*5+n)),T=T)
        case(cv,540,760,1.15,1,T); rays(cv,540,640,330,430,18,'#fff3b0',10,T*.6,.8); tag(cv,'$50,000',540,250,bk(cl((t-.1)/.25))*1.25,'#7dea8a')
    elif i==3:
        cam(cv,u,1.05,1.15); bgd(cv,'lock'); f=cl((t-.25)/.5); ch(cv,500,600,1.2,'bran','o',look=(0,.3+.4*f),br=-1,wide=1.28,T=T); phone(cv,790+20*f,520+430*f*f,1.2,-6+130*f); hand(cv,820,800,1.0,20+8*math.sin(T*30),'#5b2d8e')
    elif i==4:
        if t<d*.36: cam(cv,t/d,1.05,1.3,0,40); bgd(cv,'lock'); ch(cv,540,590,1.3,'bran','talk',talk(T),look=(0,.2),br=.2,wide=1.2,tilt=4*math.sin(T*9),T=T)
        else: q=(t-d*.36)/(d*.64); cam(cv,q,1.0,1.16,0,-20); bgd(cv,'floor'); cv.drawOval(skia.Rect.MakeXYWH(200,725,720,60),B(P('#20162e',120),16)); shoe(cv,230,690,1.05,tape=3,peel=.4,leg=True); [tag(cv,'?',170+k*370,260+40*math.sin(T*4+k),.9+.1*math.sin(T*7+k),'#ffffff',-14+k*14) for k in range(3)]
    elif i in(5,6):
        z0,z1=(1.05,1.55) if i==5 else (1.55,2.35); uu=u if i==5 else pr(t,0,1.2); z=z0+(z1-z0)*uu; tx,ty=230+130*1.05,690-105*1.05; f=.0 if i==5 else uu
        g=u*.45 if i==5 else .45+.55*uu; cv.translate(540,450); cv.scale(z,z); cv.translate(-(540+(tx-540)*g),-(450+(ty-450)*g)); bgd(cv,'floor'); pp=.4+.6*pr(t,.3,d-.4) if i==5 else 1
        off=pr(t,d-.45,d) if i==5 else 1
        shoe(cv,230,690,1.05,tape=2,leg=True,glow=(.0 if i==5 else .8+.2*math.sin(T*8)))
        if off<1:
            cv.save(); cv.translate(-120*off,-240*off); cv.saveLayerAlpha(None,int(255*(1-off))); cv.translate(230,690); cv.scale(1.05,1.05); cv.translate(40,-150); cv.rotate(-70*pp); q=path([(20,-40),(176,20),(140,104),(-18,44)]); F(cv,q,lin((0,-40),(100,100),['#8d95a6','#e6ebf3','#a9b2c2']),6); cv.restore(); cv.restore()
            hand(cv,230+20-120*off,560-60*pp-240*off,.62,-150,'#23263a')
        if i==6:
            k=pr(t,.9,1.3) if d>2.2 else pr(t,.5,.8); f=skia.Font(AN,34); cv.save(); cv.translate(230+128*1.05,690-34); cv.rotate(-3); 
            for pa in(S(OL,8,255*k),P('#fff3b8',255*k)): cv.drawString('WALTER',-f.measureText('WALTER')/2,0,f,pa)
            cv.restore()
    elif i==7:
        cam(cv,u,1.0,1.1,20,0); bgd(cv,'shop'); b=rrp(430,120,610,500,10); F(cv,b,'#1f4f9a',12); cv.save(); cv.clipPath(b,True); [cv.drawLine(430+k*40,120,430+k*40,620,S('#6fa0e6',2,110)) for k in range(16)]; [cv.drawLine(430,120+k*40,1040,120+k*40,S('#6fa0e6',2,110)) for k in range(13)]; rv=pr(t,.15,d*.7); cv.clipRect(skia.Rect.MakeXYWH(430,120,610*rv,500)); shoe(cv,500,500,.78,col=('#4a7fd0','#dcebff'),plain=False); cv.restore()
        px=430+610*rv; cv.drawLine(px,470,px+56,390,S(OL,22)); cv.drawLine(px,470,px+56,390,S('#ffcf3f',12)); gpa(cv,240,680,1.0,'smile',look=(.8,-.2),T=T)
    elif i==8:
        cv.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=lin((0,0),(PW,PH),['#6d3cb0','#2c1259']))); rays(cv,540,450,60,1100,18,'#8a55d6',46,T*.25,.35)
        if t<d*.45: k=bk(cl(t/.3)); cv.drawCircle(540,480,330,B(P('#ffd95a',130),50)); cv.save(); cv.translate(540,560); cv.scale(k,k); cv.translate(-540,-560); shoe(cv,200,640,1.05,glow=.8); cv.restore(); tag(cv,'#1',820,250,k,'#ffd84a',8)
        else:
            q=t-d*.45; cs=[('#ff5d5d','#ffffff'),('#39c0ff','#ffffff'),('#ffd23f','#22223a'),('#5fe08a','#ffffff'),('#ff9ff3','#ffffff'),('#ff8b3d','#22223a')]
            for k in range(6): x=70+(k%2)*490; y=330+(k//2)*215; r=bk(cl((q-k*.09)/.2)); cv.save(); cv.translate(x+200,y-60); cv.scale(max(0,r),max(0,r)); cv.translate(-200,60); shoe(cv,0,0,.62,col=cs[k],plain=True); cv.restore(); (tag(cv,'COPY',x+220,y-20,.62*bk(cl((q-.6-k*.08)/.12)),'#ff5b5b',-12) if q>.6+k*.08 else None)
    elif i==9:
        cam(cv,u,1.05,1.2,0,30); bgd(cv,'hallb'); ch(cv,540,640,1.2,'suit','talk',talk(T)*(t<d-.25),look=(-.1,.2),br=.3,T=T); tag(cv,'$100,000',540,215,bk(cl((t-.1)/.25))*1.2,'#7dea8a')
    elif i==10:
        no=t>d-.75
        if t<d*.45: 
            cam(cv,u,1.0,1.08); bgd(cv,'hall')
            for n,(k,x,y,s) in enumerate((('curl',480,470,.4),('girl',250,560,.6),('bun',820,570,.62),('glas',540,640,.75),('bran',220,820,.95),('suit',860,820,.95))): ch(cv,x,y,s,k,'flat' if n%2 else 'o',look=(0,.1),br=-.6,wide=1.1,lid=blink(T,n*.3) if k!='suit' else 0,T=T,bl=0 if n>2 else 2)
        else: cv.save(); cam(cv,(t-d*.45)/(d*.55),1.05,1.3,0,90,9*max(0,1-(t-d+.75)/.3) if no else 0,T); bgd(cv,'hallb'); ch(cv,540,600,1.25,'hero','flat' if not no else 'talk',.7 if no and t<d-.35 else 0,look=(0,0),lid=0,br=.6*pr(t,d*.45,d*.7),T=T); cv.restore(); (tag(cv,'NO.',540,175,bk(cl((t-d+.75)/.15))*1.3,'#ff5b5b') if no else None)
    elif i==11:
        cam(cv,u,1.0,1.2,0,30); bgd(cv,'hallb'); sm=t>.5; tk=t>1.5; ch(cv,540,600,1.25,'suit','talk' if tk and t<d-.2 else ('smile' if sm else 'flat'),talk(T),look=(0,.1),br=-.4*pr(t,.5,.8),glasses=float(max(.001,pr(t,.5,1.0))),tilt=3*pr(t,.5,1.),T=T)
        ch(cv,140,920,1.0,'hero','flat',look=(.7,-.6),bl=9,T=T)
    elif i==12:
        k=pr(t,d*.45,d*.62); cam(cv,u,1.25-.25*k,1.05,0,0,6*max(0,1-abs(t-d*.6)/.2),T); bgd(cv,'hq')
        if k<1: cv.drawRect(skia.Rect.MakeXYWH(-60,-60,PW+120,PH+120),P('#fff3d6',255*(1-k)*.0))
        if t>d*.55: rays(cv,545,185,240,330+30*math.sin(T*6),20,'#fff6c8',10,T*.4,.9)
        ch(cv,290,730,.95,'hero','o',look=(.3,-.9),br=-1,wide=1.25,T=T); gx,gy=830,700; cv.saveLayerAlpha(None,int(200*pr(t,.2,.7))); gpa(cv,gx,gy,.85,'smile',look=(-.6,.1),T=T); cv.restore()
    else:
        if t<d*.6:
            q=t/(d*.6); cam(cv,q,1.0,1.1); bgd(cv,'floor'); x=-520+750*(1-(1-cl(t/1.0))**3); hp=-40*abs(math.sin(cl(t/1.0)*math.pi*2)); cv.drawOval(skia.Rect.MakeXYWH(x,725,680,50),B(P('#20162e',120),16)); shoe(cv,x,690+hp,1.05,col=('#ff5d5d','#ffffff'),plain=True,tape=3,leg=True)
            if t>1.0: rays(cv,560,560,380,460,16,'#ffffff',9,.2,cl(1-(t-1.0)/.5))
        else: q=(t-d*.6); cam(cv,cl(q/2.),1.0,1.1); bgd(cv,'hall'); ch(cv,330,640,1.05,'bran','sad' if q<1.0 else 'smile',look=(.7,.1) if q>.5 else (-.7,.5),lid=.15,br=-.5,T=T,tilt=-3); ch(cv,780,690,1.05,'hero','smirk',look=(-.7,0),lid=.2+.8*(1.1<q<1.22),br=.1,T=T,hdy=-6*abs(math.sin(T*6)))
exec('WC=[]\n'+_b)
