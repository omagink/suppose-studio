import skia,math,sys,random,subprocess,numpy as np
W,H,FPS=1080,1920,30; DUR=31.0; GY=1330
OUT='#12121c'
def C(h,a=255):
    h=h.lstrip('#'); return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(max(0,min(255,a))))
def P(c,a=255,**k): return skia.Paint(Color=C(c,a),AntiAlias=True,**k)
def S(c,w,a=255): return skia.Paint(Color=C(c,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def B(p,s): p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)); return p
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def es(u): u=cl(u); return u*u*(3-2*u)
def pr(t,a,b): return es((t-a)/(b-a))
def bk(u): u=cl(u); return 1+2.7*(u-1)**3+1.7*(u-1)**2
FT=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf')
import glob
_a=glob.glob('/home/claude/suppose-studio/**/Anton*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/Anton*.ttf',recursive=True)
AN=skia.Typeface.MakeFromFile(_a[0]) if _a else FT
def path(pts,close=True):
    p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def text(cv,s,x,y,size,c,al=1.,ow=None,tf=AN):
    f=skia.Font(tf,size); w=f.measureText(s); ow=ow or size*.17
    cv.drawString(s,x-w/2,y,f,S('#08080f',ow,255*al)); cv.drawString(s,x-w/2,y,f,P(c,255*al))
def rich(cv,parts,y,size,al,sc):
    f=skia.Font(AN,size); ws=[f.measureText(p[0]) for p in parts]; x=-sum(ws)/2; cv.save(); cv.translate(W/2,y); cv.scale(sc,sc)
    xs=[];
    for (s,c),w in zip(parts,ws): xs.append(x); cv.drawString(s,x,0,f,S('#08080f',size*.18,255*al)); x+=w
    for (s,c),w,x in zip(parts,ws,xs): cv.drawString(s,x,0,f,P(c,255*al))
    cv.restore()
# ---------------------------------------------------------------- backgrounds (one place, five moods)
SEA={'gold':('#f7a35c','#7a4a78','#ffd9a0','#5b7a34','#3d5a26','#2f4a1f','#4f7d2d',1.),
 'rain':('#2c3a56','#141b2e','#8ea3c8','#26402c','#1b3022','#17281d','#23402a',.0),
 'fall':('#d58a5a','#5c4a6b','#ffce96','#6b5a2c','#54461f','#3e3518','#cf6a24',.7),
 'snow':('#8fa8cc','#4b5f8a','#ffffff','#dfe8f5','#c3d1e6','#a9bad6',None,.6),
 'spring':('#8fd3f4','#4c9bd6','#fff6d0','#6fb23c','#569330','#3f7a28','#f2a0c0',1.)}
def bg(name):
    top,mid0,lt,g1,g2,g3,leaf,sun=SEA[name]; sf=skia.Surface(W,H); cv=sf.getCanvas(); R=random.Random(4)
    pa=skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,1150)],[C(mid0),C(top)])); cv.drawRect(skia.Rect.MakeWH(W,H),pa)
    if sun>.5 and name!='snow': cv.drawCircle(820,850,330,B(P(lt,120),110)); cv.drawCircle(820,850,95,P(lt,235))
    if name in('rain','snow'):
        for _ in range(16): cv.drawOval(skia.Rect.MakeXYWH(R.uniform(-200,W),R.uniform(120,640),R.uniform(300,620),R.uniform(70,150)),B(P('#0e1424' if name=='rain' else '#dbe5f3',110),40))
    else:
        for _ in range(7): cv.drawOval(skia.Rect.MakeXYWH(R.uniform(-100,W-100),R.uniform(300,800),R.uniform(200,460),R.uniform(26,60)),B(P(lt,95),14))
    for k,(y,a,c) in enumerate(((900,.35,mid0),(980,.6,mid0))):   # skyline
        x=-20
        while x<W:
            w=R.randint(60,130); h=R.randint(90,330)-k*50; dark=skia.Color4f(C(mid0)); m=.75-.25*k
            cc=skia.Color(int(dark.fR*255*m),int(dark.fG*255*m),int(dark.fB*255*m),255); cv.drawRect(skia.Rect.MakeXYWH(x,1090-h,w,h+20),skia.Paint(Color=cc,AntiAlias=True))
            for yy in range(int(1090-h)+16,1070,30):
                for xx in range(int(x)+12,int(x+w)-14,24):
                    if R.random()<.42: cv.drawRect(skia.Rect.MakeXYWH(xx,yy,11,15),P('#ffd77a',170 if name!='spring' else 60))
            x+=w+R.randint(-6,16)
    hd=path([(-10,1110),(150,1060),(330,1075),(520,1045),(760,1070),(930,1050),(1090,1080),(1090,1250),(-10,1250)])
    cv.drawPath(hd,P(g3)); cv.drawPath(hd,S(OUT,5))
    gp=skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1160),(0,H)],[C(g1),C(g3)])); cv.drawRect(skia.Rect.MakeLTRB(0,1160,W,H),gp)
    for _ in range(7000):
        y=1165+(H-1165)*R.random()**.8; x=R.uniform(0,W); z=(y-1100)/500; l=(5+13*R.random())*(.5+z); c=R.choice((g1,g2,g3,lt)); cv.drawLine(x,y,x+R.uniform(-4,4),y-l,S(c,1.2+1.3*z,40 if c==lt else (90 if name!='snow' else 40)))
    pth=skia.Path(); pth.moveTo(-10,1290); pth.cubicTo(300,1262,700,1300,1090,1270); pth.lineTo(1090,1440); pth.cubicTo(700,1480,330,1430,-10,1470); pth.close()
    pc={'snow':'#eef3fb','rain':'#3b4456'}.get(name,'#b9976b'); cv.drawPath(pth,P(pc,235)); cv.drawPath(pth,S(OUT,3,90))
    cv.save(); cv.clipPath(pth,True)
    for _ in range(420): x,y=R.uniform(0,W),R.uniform(1260,1480); cv.drawOval(skia.Rect.MakeXYWH(x,y,R.uniform(5,22),R.uniform(2,6)),P('#000000' if R.random()<.6 else '#ffffff',26))
    if name=='rain':
        for x,y,w in((180,1400,260),(700,1330,300),(520,1430,200)): cv.drawOval(skia.Rect.MakeXYWH(x,y,w,30),P('#7f9ccf',90))
    cv.restore()
    # tree
    tr=skia.Path(); tr.moveTo(80,1262); tr.cubicTo(140,1180,120,900,95,700); tr.lineTo(190,700); tr.cubicTo(190,900,200,1180,262,1262); tr.close()
    cv.drawPath(tr,P('#5b3f2d')); cv.save(); cv.clipPath(tr,True); cv.drawRect(skia.Rect.MakeXYWH(60,690,70,600),B(P('#1f1410',150),22))
    for _ in range(40): x=R.uniform(90,240);y=R.uniform(700,1240); cv.drawLine(x,y,x+R.uniform(-5,5),y+R.uniform(20,60),S('#2c1c14',3,150))
    cv.restore(); cv.drawPath(tr,S(OUT,6))
    for a,b,c,d,w in((150,820,320,640,26),(135,780,10,600,26),(150,740,190,520,30)): cv.drawLine(a,b,c,d,S(OUT,w+11)); cv.drawLine(a,b,c,d,S('#5b3f2d',w))
    if leaf:
        bl=[(R.gauss(150,150),R.gauss(560,105),R.uniform(60,105)) for _ in range(26)]
        for x,y,r in bl: cv.drawCircle(x,y,r+6,P(OUT))
        for x,y,r in bl: cv.drawCircle(x,y,r,P(leaf))
        for x,y,r in bl: cv.drawCircle(x+r*.25,y-r*.3,r*.55,B(P(lt,75),14)); cv.drawCircle(x-r*.2,y+r*.4,r*.5,B(P('#101020',70),18))
        for _ in range(420): x,y,r=R.choice(bl); a=R.uniform(0,6.3); q=r*R.random()**.5; cv.drawOval(skia.Rect.MakeXYWH(x+q*math.cos(a),y+q*math.sin(a),13,7),P(lt if R.random()<.5 else g3,70))
    else:
        for a,b,c,d in((320,640,400,560),(320,640,290,540),(10,600,-60,500),(190,520,250,410),(190,520,130,420)): cv.drawLine(a,b,c,d,S(OUT,19)); cv.drawLine(a,b,c,d,S('#5b3f2d',11)); cv.drawLine(a,b-7,c,d-6,S('#ffffff',7))
    # lamp
    cv.drawLine(930,1262,930,760,S(OUT,24)); cv.drawLine(930,1262,930,760,S('#39424f',13)); cv.drawLine(926,1250,926,770,S('#8b98aa',3,140))
    q=skia.Path(); q.moveTo(930,765); q.cubicTo(930,680,850,680,838,735); cv.drawPath(q,S(OUT,22)); cv.drawPath(q,S('#39424f',11))
    sh=path([(790,770),(886,770),(862,728),(814,728)]); cv.drawPath(sh,P('#39424f')); cv.drawPath(sh,S(OUT,6))
    lit=name!='spring'
    cv.drawOval(skia.Rect.MakeXYWH(808,760,60,28),P('#ffeaa6' if lit else '#cfd8e2')); 
    if lit: cv.drawCircle(838,790,150,B(P('#ffd97a',90 if name=='rain' else 45),60)); cone=path([(800,785),(876,785),(1060,1270),(610,1270)]); cv.drawPath(cone,B(P('#ffe39a',46 if name=='rain' else 16),26))
    # bench (seat y ~1190)
    for x in(385,745):
        cv.drawLine(x,1200,x-8,1292,S(OUT,20)); cv.drawLine(x,1200,x-8,1292,S('#2f3742',10))
    for y,h in((1050,30),(1094,30),(1138,30),(1184,30)):
        r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(325,y,480,h),9,9); cv.drawRRect(r,P('#a8663a' if name!='snow' or y<1180 else '#c9d6ea')); cv.drawLine(338,y+8,792,y+8,S('#e0a06a',4,120)); cv.drawRRect(r,S(OUT,6))
    if name=='snow': cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(325,1036,480,18),9,9),P('#ffffff'))
    # light grade
    if name=='rain': cv.drawRect(skia.Rect.MakeWH(W,H),P('#0a1230',70))
    cv.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,1000),1250,[C('#000000',0),C('#000000',20),C('#05050f',190)],[0,.55,1])))
    return sf.makeImageSnapshot()
# ---------------------------------------------------------------- figure
L_=dict(torso=122,ua=66,la=64,th=78,sh=78,hr=46)
def pt(p,a,l): a=math.radians(a); return (p[0]+l*math.sin(a),p[1]+l*math.cos(a))
def cap(cv,a,b,w,tone=1.,tint='#f4f5fb'):
    cv.drawLine(*a,*b,S(OUT,w+11)); cv.drawLine(*a,*b,S(tint,w)); 
    dx,dy=b[0]-a[0],b[1]-a[1]; n=math.hypot(dx,dy)+1e-6; ox,oy=-dy/n*w*.27,dx/n*w*.27
    if ox>0: ox,oy=-ox,-oy
    cv.drawLine(a[0]+ox,a[1]+oy,b[0]+ox,b[1]+oy,S('#9298b8',w*.40,170))
IDLE=dict(t=0,al=(-14,-6),ar=(14,6),ll=(-7,-4),lr=(7,4),h=0,y=0)
def mix(a,b,u):
    o={}
    for k in a:
        o[k]=tuple(x+(y-x)*u for x,y in zip(a[k],b[k])) if isinstance(a[k],tuple) else a[k]+(b[k]-a[k])*u
    return o
SIT=dict(t=6,al=(20,62),ar=(28,70),ll=(66,4),lr=(76,8),h=0,y=68)
SAD=dict(t=30,al=(8,52),ar=(16,58),ll=(66,4),lr=(76,8),h=46,y=68)
def walk(t,f=2.1,run=False):
    p=t*f*2*math.pi; A=46 if run else 30; k=math.sin(p); 
    def leg(s): return (A*s,A*s-(58 if run else 34)*max(0,math.cos(p+(0 if s==k else math.pi)))**1)
    return dict(t=16 if run else 5,al=(-A*k*1.1,-A*k*1.1+(70 if run else 18)),ar=(A*k*1.1,A*k*1.1+(70 if run else 18)),ll=leg(k),lr=leg(-k),h=0,y=-abs(math.cos(p))*(16 if run else 8))
TY,TF,TR='#f7f7fc','#ffd866','#7cc4ff'
def fig(cv,x,pose,face=1,s=1.4,y=GY,label=None,lc='#fff',tint='#f4f5fb',al=1.,scarf=None,shadow=True,prop=None,wet=0):
    q=pose; hip=(0,-(L_['th']+L_['sh'])+q['y'])
    cv.save(); cv.translate(x,y); 
    if shadow: cv.drawOval(skia.Rect.MakeXYWH(-85*s,-9*s,170*s,24*s),B(P('#000000',95*al),9))
    cv.scale(s*face,s)
    if al<1: cv.saveLayerAlpha(None,int(255*al))
    ta=180-q['t']; sho=pt(hip,ta,L_['torso']); neck=pt(hip,ta,L_['torso']+12); hd=pt(neck,180-q['t']-q['h'],L_['hr']+2)
    def limb(a,ang,l1,l2,w):
        m=pt(a,ang[0],l1); e=pt(m,ang[1],l2); cap(cv,a,m,w,tint=tint); cap(cv,m,e,w*.94,tint=tint); return e
    s1=(sho[0]-15,sho[1]+8); s2=(sho[0]+15,sho[1]+8)
    limb((hip[0]-10,hip[1]),q['ll'],L_['th'],L_['sh'],25); hl=limb(s1,q['al'],L_['ua'],L_['la'],21)
    limb((hip[0]+10,hip[1]),q['lr'],L_['th'],L_['sh'],25)
    cap(cv,hip,(sho[0],sho[1]+6),39,tint=tint)
    if scarf:
        cv.drawLine(sho[0]-14,sho[1]-3,sho[0]+15,sho[1]-3,S(OUT,27)); cv.drawLine(sho[0]-14,sho[1]-3,sho[0]+15,sho[1]-3,S(scarf,17)); cv.drawLine(sho[0]-10,sho[1]+4,sho[0]-17,sho[1]+46,S(OUT,22)); cv.drawLine(sho[0]-10,sho[1]+4,sho[0]-17,sho[1]+46,S(scarf,13))
    r=L_['hr']; cv.drawCircle(*hd,r+5.5,P(OUT))
    cv.drawCircle(*hd,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((hd[0]+14*face,hd[1]-16),r*1.55,[C('#ffffff'),C(tint),C('#9aa0c0')],[0,.5,1])))
    if prop: prop(cv,'back',hl,None)
    hr=limb(s2,q['ar'],L_['ua'],L_['la'],21)
    if prop: prop(cv,'front',hl,hr)
    if al<1: cv.restore()
    cv.restore()
    if label: text(cv,label,x+hd[0]*s*face,y+(hd[1]-r-20)*s,40,lc,al,8)
    return (x+hr[0]*s*face,y+hr[1]*s),(x+hd[0]*s*face,y+hd[1]*s)
def trophy(cv,x,y,s=1.,rot=0,al=1.):
    cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s)
    for sx in(-1,1): h=skia.Path(); h.moveTo(sx*34,-92); h.cubicTo(sx*82,-96,sx*70,-34,sx*24,-44); cv.drawPath(h,S(OUT,19)); cv.drawPath(h,S('#f2b632',9))
    b=skia.Path(); b.moveTo(-44,-112); b.lineTo(44,-112); b.cubicTo(42,-50,26,-32,9,-28); b.lineTo(9,-12); b.lineTo(-9,-12); b.lineTo(-9,-28); b.cubicTo(-26,-32,-42,-50,-44,-112); b.close()
    cv.drawPath(b,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(-44,0),(44,0)],[C('#c67f12'),C('#ffe27a'),C('#e39a1c')]))); cv.drawPath(b,S(OUT,6))
    r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-32,-14,64,26),5,5); cv.drawRRect(r,P('#3b2a3a')); cv.drawRRect(r,S(OUT,6)); cv.drawLine(-22,-98,-16,-62,S('#ffffff',7,190)); cv.restore()
def bubble(cv,x,y,s,u,al=1.,tail=-1):
    if u<=0 or al<=0: return
    f=skia.Font(AN,50); w=f.measureText(s)+54; k=.6+.4*bk(u); cv.save(); cv.translate(x,y); cv.scale(k,k)
    if al<1: cv.saveLayerAlpha(None,int(255*al))
    r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-126,w,84),26,26); tl=path([(tail*10-20,-50),(tail*10+22,-50),(tail*34,2)])
    cv.drawRRect(r,S(OUT,13)); cv.drawPath(tl,S(OUT,13)); cv.drawRRect(r,P('#fdfaf0')); cv.drawPath(tl,P('#fdfaf0')); cv.drawString(s,-w/2+27,-66,f,P('#14141f'))
    if al<1: cv.restore()
    cv.restore()
def umbrella(cv,x,y,s=1.):
    cv.save(); cv.translate(x,y); cv.scale(s,s); cv.drawLine(0,20,0,-190,S(OUT,15)); cv.drawLine(0,20,0,-190,S('#8d5a3b',7))
    d=skia.Path(); d.moveTo(-190,-180); d.cubicTo(-170,-330,170,-330,190,-180)
    for k in range(4): x0=190-k*95; d.quadTo(x0-47,-214,x0-95,-180)
    d.close(); cv.drawPath(d,P('#e5383b')); cv.save(); cv.clipPath(d,True)
    for a,b in((-95,-20),(95,20)):
        q=skia.Path(); q.moveTo(0,-296); q.quadTo(a*.9,-270,a,-170); q.lineTo(b*.1,-170); q.close(); cv.drawPath(q,P('#b3202c' if a<0 else '#ff6b6b'))
    cv.restore(); cv.drawPath(d,S(OUT,8)); cv.restore()
WH,GO,BL='#ffffff','#ffcf3f','#7fd0ff'
CAPS=[(0.05,3.7,[[('WHEN YOU ',WH),('WON,',GO)],[('EVERYONE SHOWED UP.',WH)]]),(3.95,6.0,[[('THEN YOU ',WH),('LOST.','#ff6b6b')]]),(6.3,9.6,[[('EVERYONE LEFT.',WH)]]),
(10.6,13.9,[[('ONE',BL),(' CAME BACK.',WH)]]),(14.5,17.4,[[("HE DIDN'T SAY MUCH.",WH)]]),(17.8,21.0,[[('HE JUST ',WH),('STAYED.',BL)]]),(21.4,24.2,[[('UNTIL YOU GOT ',WH),('BACK UP.',GO)]]),
(24.6,28.0,[[('SO WHEN YOU ',WH),('WON AGAIN...',GO)]]),(28.2,31,[[('YOU KNEW ',WH),('WHO TO THANK.',BL)]])]
BG={}
RN=random.Random(9); RP=[(RN.random(),RN.random(),RN.random(),RN.random()) for _ in range(260)]
def place(cv,t):
    seq=[(0,'gold'),(3.7,'rain'),(14.1,'fall'),(17.5,'snow'),(21.1,'spring'),(24.4,'gold')]
    k=max(i for i,(a,_) in enumerate(seq) if t>=a); a,n=seq[k]
    for m in(n,seq[k-1][1]) if k else (n,):
        if m not in BG: BG[m]=bg(m)
    fd=.35
    if k and t-a<fd: cv.drawImage(BG[seq[k-1][1]],0,0); cv.drawImage(BG[n],0,0,skia.SamplingOptions(),skia.Paint(Alphaf=es((t-a)/fd)))
    else: cv.drawImage(BG[n],0,0)
    return n
def confetti(cv,t,t0):
    cs=('#ffcf3f','#ff5d5d','#5ad1ff','#7dde6a','#ff9ff3','#ffffff')
    for i,(a,b,c,d) in enumerate(RP[:120]):
        y=((b*1900+(t-t0)*(260+260*c))%1980)-40; x=a*W+30*math.sin(t*2.2+d*9); cv.save(); cv.translate(x,y); cv.rotate(t*240*(d-.5)*2+a*360); cv.scale(1,abs(math.cos(t*5+c*7))+.15); cv.drawRect(skia.Rect.MakeXYWH(-8,-6,16,12),P(cs[i%6])); cv.restore()
def cheer(t,ph): k=abs(math.sin(t*6.2+ph)); return dict(t=0,al=(-158-10*k,-168),ar=(158+10*k,168),ll=(-9,-6-8*k),lr=(9,6+8*k),h=0,y=-26*k)
def clap(t): k=abs(math.sin(t*9)); return dict(t=2,al=(22,112+22*k),ar=(38,128-6*k),ll=(-8,-4),lr=(8,4),h=0,y=-4*k)
HOLD=dict(t=0,al=(-150,-172),ar=(150,172),ll=(-9,-4),lr=(9,4),h=0,y=0)
CROWD=[(120,1.12,1240,.0),(320,1.05,1232,1.3),(790,1.08,1236,2.2),(985,1.15,1242,.7)]
def crowd(cv,t,mode,t0=0):
    for i,(x,s,y,ph) in enumerate(CROWD):
        c='#aeb4cc'
        if mode=='cheer': fig(cv,x,cheer(t+ph*.2,ph),1,s,y,tint=c,al=1)
        else:
            d=-1 if x<540 else 1; u=max(0,t-t0-i*.12); xx=x+d*u*430
            if -120<xx<W+120: fig(cv,xx,walk(t+ph),d,s,y,tint=c)
        if mode=='in': pass
def run_in(x0,x1,t,a,b): return x0+(x1-x0)*cl((t-a)/(b-a))
def frame(cv,t):
    cv.save(); z=1.03+.02*math.sin(t*.35); shx=shy=0
    if 3.7<t<4.3: k=(4.3-t)*22; shx,shy=k*math.sin(t*70),k*math.cos(t*61)
    push=0
    if 6.2<=t<14.1: push=.17*pr(t,6.4,9.5)
    if 14.1<=t<21.1: push=.15
    if 28<=t: push=.12*pr(t,28,29.4)
    z+=push; fx,fy=540,1130; cv.translate(W/2+shx,H/2+shy+110*push/.17*0); cv.scale(z,z); cv.translate(-(W/2+(fx-W/2)*push*4),-(H/2+(fy-H/2)*push*2.2))
    n=place(cv,t); lab=lambda s:s
    if t<3.7:      # win
        crowd(cv,t,'cheer'); j=cheer(t,0)
        fig(cv,850,clap(t),-1,label='REAL',lc=BL,tint=TR)
        p=dict(HOLD); p['y']=-22*abs(math.sin(t*6.2)); h1=[0]
        def tp(c,w,a,b):
            if w=='front': trophy(c,0,(a[1]+b[1])/2-2,.98,5*math.sin(t*6))
        fig(cv,555,p,1,label=None,prop=tp); text(cv,'YOU',555,GY-745+p['y']*1.4,40,WH,1,8)
        f=cheer(t,1.2); f=dict(f,ar=(96,100),t=8); _,hd=fig(cv,262,f,1,label=None,tint=TF); text(cv,'FAKE',hd[0],hd[1]-95,40,GO,1,8); bubble(cv,250,hd[1]-140,"THAT'S MY BEST FRIEND!" if 0 else 'MY BEST FRIEND!',(t-.7)/.25)
        confetti(cv,t,0)
    elif t<6.2:    # loss
        crowd(cv,t,'leave',4.3)
        u=cl((t-3.75)/.5); ty=GY-560+(560-6)*u*u; 
        q=mix(HOLD,dict(IDLE,h=30,t=8,al=(-6,4),ar=(10,14)),pr(t,3.75,4.5)); fig(cv,555,q,1,label='YOU',lc=WH); trophy(cv,555+120*u,ty,.98,96*u)
        if t>4.25:
            cv.drawLine(645,GY-70,668,GY-44,S(OUT,5)); cv.drawLine(668,GY-44,655,GY-22,S(OUT,5))
        x=265 if t<5.0 else 265-(t-5.0)*380; _,hd=fig(cv,x,mix(IDLE,dict(IDLE,ar=(35,140),h=8),pr(t,4.3,4.6)) if t<5.0 else walk(t),1 if t<5.0 else -1,label='FAKE',lc=GO,tint=TF); bubble(cv,max(x,170),hd[1]-120,"UH... I'M BUSY.",(t-4.45)/.2)
        x=830 if t<5.15 else 830+(t-5.15)*560; fig(cv,x,IDLE if t<5.15 else walk(t,2.6,True),-1 if t<5.15 else 1,label='REAL',lc=BL,tint=TR)
    elif t<14.1:   # alone, umbrella
        br=math.sin(t*2)*1.5; q=dict(SAD,t=30+br); near=pr(t,11.7,12.6); q=mix(q,dict(SIT,t=8,h=-14),near)
        cv.save(); cv.translate(0,0); trophy(cv,300,GY+22,.98,96); cv.restore()
        def ph(c,w,a,b):
            if w=='front' and 6.9<t<9.4:
                k=es((t-6.9)/.3)*es((9.4-t)/.3); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(b[0]-15,b[1]-52,32,56),5,5); c.drawCircle(b[0],b[1]-30,70,B(P('#9fd0ff',120*k),22)); c.drawRRect(r,P('#dff1ff',255*k)); c.drawRRect(r,S(OUT,5,255*k))
        _,hd=fig(cv,520,q,1,label=None,prop=ph,y=GY-3)
        text(cv,'YOU',hd[0]-(95*pr(t,11,11.4)),hd[1]-92*(1-pr(t,11,11.4))+15*pr(t,11,11.4),40,WH,1,8)
        if 6.9<t<9.5: bubble(cv,hd[0]+150,hd[1]-60,'0 MESSAGES',(t-7.0)/.2,cl((9.4-t)/.2))
        if t>9.7:
            arr=11.2; x=run_in(1250,808,t,9.7,arr); rn=t<arr
            base=walk(t,2.6,True) if rn else dict(IDLE); L=pr(t,arr,arr+.5); hold=dict(IDLE,ar=(84,112),al=(-14,-4),t=4)
            q=dict(base,ar=(70,120)) if rn else mix(dict(base,ar=(70,120)),hold,L)
            def um(c,w,a,b):
                if w=='front': c.save(); c.translate(b[0],b[1]); c.rotate(-6-10*L if rn else -8); umbrella(c,0,0,.86 if rn else .95); c.restore()
            _,hq=fig(cv,x,q,-1,label=None,prop=um,tint=TR); text(cv,'REAL',hq[0]+(0 if rn else 120),hq[1]-(92 if rn else 40),40,BL,1,8)
    elif t<21.1:   # seasons on the bench
        sn=t>=17.5; sc='#e5383b' if sn else None
        cup=lambda c,b: (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(b[0]-15,b[1]-26,30,36),5,5),P('#ffffff')),c.drawRect(skia.Rect.MakeXYWH(b[0]-15,b[1]-16,30,13),P('#c1763d')),c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(b[0]-15,b[1]-26,30,36),5,5),S(OUT,5)))
        lean=0*pr(t,18.2,18.8) if sn else 0; give=pr(t,18.0,18.6)-pr(t,19.1,19.5); got=t>19.0
        def pa(c,w,a,b):
            if w=='front' and sn and got: cup(c,b)
        def pb(c,w,a,b):
            if w=='front' and sn: cup(c,b if not got else a)
        q=mix(dict(SIT,h=20,t=16),dict(SIT,h=-6,t=6),pr(t,15.4,16.2) if not sn else 1)
        if sn: q=dict(q,ar=(40+30*give,96))
        _,h1=fig(cv,415,q,1,label=None,y=GY-3,scarf=sc if sn and t>99 else None,prop=pa); text(cv,'YOU',h1[0],h1[1]-92,40,WH,1,8)
        q=dict(SIT,t=5,h=4*math.sin(t*1.5)); 
        if sn: q=dict(q,ar=(40+36*give,96-10*give),al=(26,86))
        elif 15.2<t<17.4: q=dict(q,ar=(80,96),h=8)
        _,h2=fig(cv,715,q,-1,label=None,y=GY-3,scarf=sc,prop=pb,tint=TR); text(cv,'REAL',h2[0],h2[1]-92,40,BL,1,8)
        if sn:
            for k in range(5): a=(t*.8+k*.2)%1; cv.drawCircle(600+(-70 if got else 0)+10*math.sin(a*7+k),1120-a*110,7+13*a,B(P('#ffffff',150*(1-a)),6))
        elif t>15.7: bubble(cv,h2[0]+90,h2[1]-120,'YOU HUNGRY?',(t-15.7)/.2,1,-1)
    elif t<24.4:   # back up
        up=pr(t,21.9,22.5); go=t>22.75
        if not go:
            _,h1=fig(cv,415+80*up,mix(dict(SIT,ar=(70,92)),dict(IDLE,ar=(74,88)),up),1,label=None); _,h2=fig(cv,735,dict(IDLE,ar=(72+6*math.sin(t*3),86),t=-4*up),-1,label=None,tint=TR)
        else:
            u=t-22.75; x=495+u*330; _,h1=fig(cv,x,walk(t,2.5,True),1,label=None); _,h2=fig(cv,735+u*330,walk(t+.13,2.5,True),1,label=None,tint=TR)
        text(cv,'YOU',h1[0],h1[1]-92,40,WH,1,8); text(cv,'REAL',h2[0],h2[1]-92,40,BL,1,8)
    else:          # win again
        crowd(cv,t,'cheer'); arr=25.9; xf=run_in(-140,215,t,24.7,arr); past=t>26.4
        x=run_in(500,665,t,26.4,27.5) if past else 500
        tk=pr(t,27.6,28.1)
        def tp(c,w,a,b):
            if w=='front' and tk<1: trophy(c,b[0] if past else 0,(b[1] if past else (a[1]+b[1])/2)-2,.98,3*math.sin(t*5))
        if not past: q=dict(HOLD,y=-14*abs(math.sin(t*6)))
        elif t<27.5: q=dict(walk(t,1.8),ar=(150,170))
        else: q=mix(dict(IDLE,ar=(150,170)),dict(IDLE,ar=(140,168),al=(-20,-8)),tk)
        if t<27.5: fp=walk(t,2.6,True) if t<arr else dict(IDLE,al=(-82,-94),ar=(82,94),y=-6*abs(math.sin(t*7)))
        else: fp=mix(dict(IDLE,al=(-82,-94),ar=(82,94)),dict(IDLE,h=26,t=8),pr(t,27.5,28.4))
        if t<arr: fp=dict(fp,al=(84,96),ar=(96,86))
        _,hf=fig(cv,xf,fp,1,label=None,tint=TF); text(cv,'FAKE',hf[0],hf[1]-92,40,GO,1,8); bubble(cv,max(hf[0]-10,215),hf[1]-120,'MY BEST FRIEND!',(t-25.2)/.2,cl((27.3-t)/.25))
        rq=clap(t) if t<27.5 else mix(IDLE,dict(IDLE,ar=(140,168),al=(-20,-8)),tk); rq=dict(rq,y=rq['y']-(10*abs(math.sin(t*6)) if t>28.2 else 0))
        _,hr=fig(cv,900,rq,-1,label=None,tint=TR); text(cv,'REAL',hr[0]+20*tk,hr[1]-92,40,BL,1,8)
        _,h1=fig(cv,x,dict(q,y=q['y']-(10*abs(math.sin(t*6)) if t>28.2 else 0)),1,label=None,prop=tp)
        text(cv,'YOU',h1[0]-(40 if past else 0),h1[1]-(92 if past else 285),40,WH,1,8)
        if tk>=1: trophy(cv,783,GY-505-(10*abs(math.sin(t*6)) if t>28.2 else 0)*1.4,1.45,2*math.sin(t*4))
        confetti(cv,t,24)
    # weather
    if n=='rain' or (n=='fall' and t<14.4):
        ux=(735-150) if t>11.2 else run_in(1250,735,t,9.7,11.2)-120 if t>9.7 else 9999
        for a,b,c,d in RP:
            y=((b*2000+t*(1900+700*c))%2050)-60; x=(a*1200-60)-y*.05
            if ux<2000 and abs(x-ux)<215 and y>780: continue
            cv.drawLine(x,y,x-4,y+46+30*c,S('#a9c1ee',2.6,115))
        for a,b,c,d in RP[:46]:
            k=(t*2.6+d)%1; cv.drawOval(skia.Rect.MakeXYWH(a*W-20*k,1300+b*180-5*k,40*k,10*k),S('#c4d6f7',2,150*(1-k)))
        for tf in(3.78,4.02,8.3):
            if 0<=t-tf<.16: cv.drawRect(skia.Rect.MakeWH(W,H),P('#dfe8ff',150*(1-(t-tf)/.16)))
    if n=='snow':
        for a,b,c,d in RP[:170]: cv.drawCircle((a*W+36*math.sin(t*1.1+d*8))%W,(b*1950+t*(70+110*c))%1950,3+6*c,P('#ffffff',215))
    if n in('fall','spring'):
        cc=('#e07a2c','#f2b04a','#b5451c') if n=='fall' else ('#ffc2dc','#ffffff','#ff9cc4')
        for i,(a,b,c,d) in enumerate(RP[:34 if n=='fall' else 24]):
            y=(b*1500+t*(120+110*c))%1500; cv.save(); cv.translate((a*W+70*math.sin(t*1.3+d*8)+t*20)%W,y); cv.rotate(t*130*(d-.5)*2+a*300); cv.drawOval(skia.Rect.MakeXYWH(-13,-7,26,14),P(cc[i%3])); cv.drawOval(skia.Rect.MakeXYWH(-13,-7,26,14),S(OUT,2,150)); cv.restore()
    cv.restore()
    for a,b,rows in CAPS:
        if a<=t<b:
            u=(t-a)/.22; al=cl(u*1.6)*cl((b-t)/.12 if b<31 else 1); 
            for i,r in enumerate(rows): rich(cv,r,330+i*112-(56 if len(rows)>1 else 0)+30,94,al,.82+.18*bk(cl(u)))
def main():
    cmd=sys.argv[1]
    if cmd=='sheet':
        ts=[float(x) for x in sys.argv[2].split(',')]; n=len(ts); c=6; sf=skia.Surface(c*300,((n+c-1)//c)*534); g=sf.getCanvas()
        for i,t in enumerate(ts):
            g.save(); g.translate((i%c)*300,(i//c)*534); g.scale(300/W,534/H); g.clipRect(skia.Rect.MakeWH(W,H)); frame(g,t); g.restore()
        sf.makeImageSnapshot().save(sys.argv[3],skia.kPNG)
    else:
        a=np.zeros((H,W,4),np.uint8); sf=skia.Surface(a); cv=sf.getCanvas()
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra' if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else 'rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        s,e=(int(float(x)*FPS) for x in (sys.argv[3:5] if len(sys.argv)>4 else (0,DUR)))
        for f in range(s,e): cv.clear(0xFF000000); frame(cv,f/FPS); p.stdin.write(a.tobytes())
        p.stdin.close(); print('rc',p.wait())
if __name__=='__main__': main()
