import skia,math,sys,random,json,os,wave,subprocess,numpy as np
from friend import C,P,S,B,cl,es,pr,bk,path,FT,AN
W,H,FPS=1080,1920,30; PW,PH,PY=1080,900,500; OL='#1c1442'; K='shoe'
L=[x['t'] for x in json.load(open(f'{K}/lines.json'))]; N=len(L)
def dur(i):
    f=f'{K}/vo2/{i:03d}.wav'
    if not os.path.exists(f): return len(L[i].split())/3.1+.2
    w=wave.open(f); return w.getnframes()/w.getframerate()
ST=[];D=[];t=.12
for i in range(N): ST.append(t); D.append(dur(i)); t+=D[-1]+(.16 if i not in(7,12) else .3)
END=t+1.5; A=[0]+[x-.06 for x in ST[1:]]; E=A[1:]+[END]
WD=json.load(open(f'{K}/words.json')) if os.path.exists(f'{K}/words.json') else {}
def lin(a,b,cs,pos=None): return skia.GradientShader.MakeLinear([a,b],[C(c) for c in cs],pos)
def F(cv,p,c,w=6,sh=None):
    pa=P(c) if isinstance(c,str) else skia.Paint(AntiAlias=True,Shader=c); cv.drawPath(p,pa)
    if w: cv.drawPath(p,S(OL,w))
def shade(cv,p,fn): cv.save(); cv.clipPath(p,True); fn(); cv.restore()
def rrp(x,y,w,h,r): q=skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r); return q
def cub(m,*cs):
    p=skia.Path(); p.moveTo(*m)
    for c in cs: p.lineTo(*c) if len(c)==2 else p.cubicTo(*c)
    p.close(); return p
def offs(fn,w=PW,h=PH,blur=0):
    sf=skia.Surface(w,h); fn(sf.getCanvas()); im=sf.makeImageSnapshot()
    if blur:
        s2=skia.Surface(w,h); pa=skia.Paint(); pa.setImageFilter(skia.ImageFilters.Blur(blur,blur,skia.TileMode.kClamp)); s2.getCanvas().drawImage(im,0,0,skia.SamplingOptions(),pa); im=s2.makeImageSnapshot()
    return im
# ------------------------------------------------ backgrounds
def hall(cv):
    R=random.Random(3); cv.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=lin((0,0),(0,PH),['#e9dcc3','#cdb58f'])))
    vx,vy=430,400
    cv.drawPath(path([(0,0),(PW,0),(vx+75,vy-70),(vx-75,vy-70)]),P('#d8cdb8'))
    for k in(.18,.42,.66): 
        z=1-k; cv.drawPath(path([(vx+(-90)*z*3,vy-70-(330)*z),(vx+90*z*3,vy-70-330*z),(vx+80*z*2.4,vy-70-300*z*.86),(vx-80*z*2.4,vy-70-300*z*.86)]),P('#fffdf2'))
    cv.drawPath(path([(0,PH),(PW,PH),(vx+75,vy+75),(vx-75,vy+75)]),skia.Paint(Shader=lin((0,470),(0,PH),['#cfc3ad','#8f8674'])))
    for k in range(9): x=-900+k*330; cv.drawLine(vx+(x-vx)*.12,vy+76,x,PH,S('#6d6455',3,90))
    for k in range(7): y=vy+76+(PH-vy-76)*(k/7)**1.8; cv.drawLine(0,y,PW,y,S('#6d6455',3,80))
    # windows left
    cv.drawPath(path([(0,0),(vx-75,vy-70),(vx-75,vy+75),(0,PH)]),skia.Paint(Shader=lin((0,0),(vx,0),['#e8d9ba','#c7b28c'])))
    for a,b in((.02,.36),(.44,.66),(.71,.86)):
        f=lambda u,v:(u*(vx-75),v*PH*(1-u)+u*((vy-70)+v*145)); p=path([f(a,.12),f(b,.12),f(b,.62),f(a,.62)]); cv.drawPath(p,skia.Paint(Shader=lin((0,80),(0,560),['#a5dcff','#e7f8ff']))); cv.save(); cv.clipPath(p,True); cv.drawCircle(f(a,.6)[0]+40,f(a,.62)[1]-10,90*(1-a),P('#79c267')); cv.drawCircle(f(b,.6)[0],f(b,.62)[1],80*(1-a),P('#5fae58')); cv.restore(); cv.drawPath(p,S('#8c7657',10*(1-a)+3))
    # light on floor
    cv.drawPath(path([(60,PH),(420,PH),(vx+10,vy+110),(vx-50,vy+110)]),B(P('#fff6d8',80),20))
    # end door
    cv.drawRect(skia.Rect.MakeXYWH(vx-46,vy-40,92,115),P('#a9713c')); cv.drawRect(skia.Rect.MakeXYWH(vx-34,vy-28,30,46),P('#d9f2ff')); cv.drawRect(skia.Rect.MakeXYWH(vx+5,vy-28,30,46),P('#d9f2ff'))
    # lockers right, teal
    us=[0]; 
    while us[-1]<1: us.append(us[-1]+.055+(us[-1])*.16)
    f=lambda u,v:(vx+75+u*(PW-vx-75),(vy-50)*(1-u)+u*(-120)+v*((125)*(1-u)+u*(PH+230)))
    for a,b in zip(us,us[1:]):
        for v0,v1 in((0,.5),(.5,1)):
            p=path([f(a,v0),f(b,v0),f(b,v1),f(a,v1)]); cv.drawPath(p,skia.Paint(AntiAlias=True,Shader=lin(f(a,0),f(b,0),['#1f8f8a','#35b8ae']))); cv.drawPath(p,S('#0d4a50',2+5*b))
            for q in(.08,.12,.16): m=a+(b-a)*.28;m2=a+(b-a)*.72; cv.drawLine(*f(m,v0+q*.9),*f(m2,v0+q*.9),S('#0f5d60',2+6*a))
            m=a+(b-a)*.82; cv.drawLine(*f(m,v0+.27),*f(m,v0+.33),S('#e8eef0',3+8*a))
def lockers(cv,c1='#1f8f8a',c2='#35b8ae',dk='#0d4a50'):
    for k in range(6):
        x=k*200-40; cv.drawRect(skia.Rect.MakeXYWH(x,0,200,PH),skia.Paint(Shader=lin((x,0),(x+200,0),[c1,c2,c1],[0,.6,1]))); cv.drawRect(skia.Rect.MakeXYWH(x,0,200,PH),S(dk,7))
        for y in(60,90,120): cv.drawLine(x+55,y,x+145,y,S(dk,8))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x+62,165,76,34),4,4),P('#efe6cf')); cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x+158,400,18,70),8,8),P('#dfe7ea')); cv.drawLine(x,520,x+200,520,S(dk,7))
    cv.drawPath(path([(150,0),(420,0),(760,PH),(330,PH)]),B(P('#ffffff',34),30))
def floor(cv):
    cv.save(); cv.translate(0,-330); lockers(cv); cv.restore(); cv.drawRect(skia.Rect.MakeXYWH(0,480,PW,40),P('#5f5340')); cv.drawRect(skia.Rect.MakeXYWH(0,520,PW,380),skia.Paint(Shader=lin((0,520),(0,900),['#d9cdb6','#a39780'])))
    for k in range(12): cv.drawLine(540+(k-6)*110,520,540+(k-6)*330,900,S('#7a705e',4,120))
    for y in(560,625,720,850): cv.drawLine(0,y,PW,y,S('#7a705e',4,110))
    cv.drawPath(path([(120,520),(330,520),(260,900),(-60,900)]),B(P('#fff7de',110),18))
def room(cv):
    cv.drawRect(skia.Rect.MakeWH(PW,PH),P('#0d1026')); cv.drawCircle(540,360,520,B(P('#2b5fa8',120),140))
    for k in range(5): cv.drawRect(skia.Rect.MakeXYWH(30+k*50,140,36,300),P(['#1b2145','#232a57','#161b3a'][k%3]))
    for x in(860,930,1000): cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,220,52,90),6,6),P('#1a2045')); shoe(cv,x+2,296,.07,col=('#e05a5a','#f2f2f2'),plain=True)
def street(cv):
    cv.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=lin((0,0),(0,600),['#6fc1f2','#d8f1ff'])))
    for x,y,r in((180,120,60),(250,110,80),(330,130,55),(800,90,60),(880,80,75)): cv.drawCircle(x,y,r,P('#ffffff',220))
    b=rrp(120,190,840,430,6); cv.drawPath(b,skia.Paint(Shader=lin((0,190),(0,620),['#d08a5a','#b36d43']))); cv.drawPath(b,S(OL,7))
    R=random.Random(1)
    for _ in range(260): cv.drawRect(skia.Rect.MakeXYWH(R.uniform(125,930),R.uniform(200,610),26,10),P('#8e5230',60))
    for x in(170,290,410,640,760,870-20):
        for y in(240,410): q=skia.Rect.MakeXYWH(x,y,78,104); cv.drawRect(q,skia.Paint(Shader=lin((x,y),(x+78,y+104),['#cfeeff','#7fb9dc']))); cv.drawRect(q,S(OL,6)); cv.drawLine(x+39,y,x+39,y+104,S(OL,4))
    d=skia.Rect.MakeXYWH(510,440,96,180); cv.drawRect(d,P('#2c7f80')); cv.drawRect(d,S(OL,6)); r=rrp(400,140,300,64,8); F(cv,r,'#f6ead0'); f=skia.Font(AN,44); cv.drawString('SCHOOL',550-f.measureText('SCHOOL')/2,190,f,P(OL))
    for x in(50,1010): cv.drawCircle(x,470,120,P('#5aa552')); cv.drawCircle(x,470,120,S(OL,6)); cv.drawRect(skia.Rect.MakeXYWH(x-14,560,28,80),P('#6b4630'))
    cv.drawRect(skia.Rect.MakeXYWH(0,620,PW,60),P('#cfc8ba')); cv.drawRect(skia.Rect.MakeXYWH(0,676,PW,224),P('#4a4f5c')); cv.drawLine(0,676,PW,676,S(OL,6))
    for x in range(-20,PW,210): cv.drawRect(skia.Rect.MakeXYWH(x,846,120,14),P('#f3d76a'))
BGC={}
def bgi(n):
    if n not in BGC: BGC[n]={'hall':lambda:offs(hall,blur=3),'hallb':lambda:offs(hall,blur=11),'lock':lambda:offs(lockers,blur=5),'floor':lambda:offs(floor,blur=3),'room':lambda:offs(room,blur=3),'street':lambda:offs(street)}[n]()
    return BGC[n]
# ------------------------------------------------ the shoe
def shoe(cv,x,y,s,open_=0,tape=0,peel=0,glow=0,col=('#b8483c','#e9dfc6'),plain=False,leg=False,one=True):
    cv.save(); cv.translate(x,y); cv.scale(s,s); cr,cw=col
    if leg:
        p=cub((40,-215),(20,-760),(262,-760),(238,-215)); F(cv,p,lin((20,0),(260,0),['#2f4f86','#4c79bd','#2c4a80']),7); q=rrp(26,-262,226,56,14); F(cv,q,'#7ba3dc',7); shade(cv,p,lambda:[cv.drawLine(a,-700,a+20,-300,S('#1f3866',5,110)) for a in(80,150,205)])
    up=cub((10,0),(-14,-80,0,-190,28,-248),(60,-272,92,-236,130,-226),(172,-216,196,-250,214,-292),(268,-286),(290,-215,345,-160,425,-130),(530,-100,628,-88,642,-18),(642,2))
    # sole front hinge
    sl=cub((-12,-4),(334,-4),(334,50),(20,50),(-10,48,-20,24,-12,-4)); fr=cub((330,-4),(655,-8),(672,22,652,50,620,50),(330,50))
    if open_>0:
        a=17*open_; gap=cub((334,0),(640,0),(640+0,20+math.tan(math.radians(a))*300),(334,40)); cv.drawPath(gap,P('#2a1420'))
        n=9
        for k in range(n): xx=352+k*31; h=math.tan(math.radians(a))*(xx-334); cv.drawLine(xx,-2,xx+4,-2+h*.35,S('#d8c9a4',4)); cv.drawLine(xx+12,h-2,xx+9,h*.65,S('#d8c9a4',4))
        if open_>.6: F(cv,cub((420,-2),(470,24,560,24,628,-2)),'#f3f3f3',5)
        cv.save(); cv.translate(334,24); cv.rotate(a); cv.translate(-334,-24); F(cv,fr,'#f3ecd9',7); cv.drawLine(346,30,640,28,S('#c9bfa4',6)); cv.restore()
    F(cv,up,cw,8)
    def pan():
        cv.drawPath(cub((0,0),(-10,-80,0,-190,30,-262),(120,-240),(150,-120,190,-60,215,0)),P(cr)); cv.drawPath(cub((470,0),(480,-60,520,-105,560,-112),(700,-90),(700,0)),P('#f7f2e4')); cv.drawPath(cub((470,0),(480,-60,520,-105,560,-112),(700,-90),(700,0)),S(OL,5)); cv.drawPath(cub((0,0),(-10,-80,0,-190,30,-262),(120,-240),(150,-120,190,-60,215,0)),S(OL,5))
        cv.drawRect(skia.Rect.MakeXYWH(-30,-46,720,60),B(P('#3b2a4a',90),16)); cv.drawPath(cub((260,-20),(330,-60,420,-60,470,-20),(400,-36,320,-36,260,-20)),P(cr))
        if not plain:
            R=random.Random(5)
            for _ in range(70): cv.drawCircle(R.uniform(0,640),R.uniform(-240,0),R.uniform(1.5,5),P('#6b5138',70))
    shade(cv,up,pan); cv.drawPath(up,S(OL,8))
    for k in range(5): a=252+k*37; b=-236+k*27+(6 if k>2 else 0); cv.drawLine(a-20,b+20,a+34,b+4,S(OL,17)); cv.drawLine(a-20,b+20,a+34,b+4,S('#fffdf5',9))
    if open_<=0: F(cv,fr,'#f3ecd9',7); 
    F(cv,sl,'#f3ecd9',7); cv.drawLine(0,30,(326 if open_>0 else 640),30,S('#c9bfa4',6))
    if open_<=0: cv.drawLine(334,2,334,46,S('#f3ecd9',9))
    if not plain and one:
        if glow: cv.drawCircle(108,-112,90,B(P('#ffd95a',210*glow),30))
        ro=S('#2a2350' if not glow else '#fff3b8',7); cv.drawCircle(108,-112,42,ro); cv.drawLine(96,-124,110,-138,ro); cv.drawLine(110,-138,110,-88,ro); cv.drawLine(96,-88,124,-88,ro)
    for k,(a0,a1,w) in enumerate((((392,-168),(408,78),62),((500,-140),(520,80),62),((40,-150),(196,-84),92))):
        u=cl(tape-k)
        if u<=0: continue
        (xa,ya),(xb,yb)=a0,a1
        cv.save()
        if k==2 and peel>0: cv.translate(xa,ya); cv.rotate(-62*peel); cv.scale(1,1-.25*peel); cv.translate(-xa,-ya)
        xe,ye=xa+(xb-xa)*u,ya+(yb-ya)*u; n=math.hypot(xb-xa,yb-ya); nx,ny=-(yb-ya)/n*w/2,(xb-xa)/n*w/2
        p=path([(xa+nx,ya+ny),(xe+nx,ye+ny),(xe-nx,ye-ny),(xa-nx,ya-ny)]); F(cv,p,skia.GradientShader.MakeLinear([(xa+nx,ya+ny),(xa-nx,ya-ny)],[C('#8d95a6'),C('#e6ebf3'),C('#a9b2c2')]),6)
        def wr():
            R=random.Random(k)
            for _ in range(6): q=R.random(); cv.drawLine(xa+(xb-xa)*q+nx,ya+(yb-ya)*q+ny,xa+(xb-xa)*(q+R.uniform(-.1,.1))-nx*.2,ya+(yb-ya)*(q+.06)-ny*.2,S('#6d7688',4,130))
        shade(cv,p,wr); cv.restore()
    cv.restore()
# ------------------------------------------------ people
def eye(cv,x,y,look,lid,s=1.,wide=1.):
    w,h=25*s*(1+.1*(wide-1)),37*s*wide; r=skia.Rect.MakeXYWH(x-w,y-h,2*w,2*h); cv.save(); q=skia.Path(); q.addOval(r)
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x-60*s,y-h+2*h*lid,x+60*s,y+90*s),True); cv.drawPath(q,skia.Paint(AntiAlias=True,Shader=lin((0,y-h),(0,y+h),['#1c1442','#3b2c86']))); cv.drawCircle(x+look[0]*8*s+5*s,y+look[1]*12*s-11*s,8.5*s,P('#ffffff')); cv.drawCircle(x+look[0]*8*s-7*s,y+look[1]*12*s+12*s,4.5*s,P('#ffffff',220)); cv.restore()
    if lid>.04: cv.drawLine(x-w-7*s,y-h+2*h*lid,x+w+7*s,y-h+2*h*lid,S(OL,8*s))
    cv.restore()
def mouth(cv,x,y,k,a=0.):
    st=S(OL,8)
    if k=='talk':
        q=skia.Path(); h=6+30*a; w=30+8*a; q.addOval(skia.Rect.MakeXYWH(x-w,y-h*.55,2*w,h*1.5)); cv.drawPath(q,P('#4a1030')); shade(cv,q,lambda:(cv.drawCircle(x,y+h*.95,w*.7,P('#ff7f8f')),cv.drawRect(skia.Rect.MakeXYWH(x-w,y-h,2*w,h*.55+4),P('#ffffff')) if a>.35 else None)); cv.drawPath(q,S(OL,7)); return
    p=skia.Path()
    if k=='flat': p.moveTo(x-22,y); p.lineTo(x+22,y)
    if k=='sad': p.moveTo(x-26,y+10); p.quadTo(x,y-16,x+26,y+10)
    if k=='smirk': p.moveTo(x-34,y+4); p.quadTo(x+8,y+20,x+38,y-16)
    if k=='smile': p.moveTo(x-36,y-6); p.quadTo(x,y+28,x+36,y-6)
    if k=='o': cv.drawOval(skia.Rect.MakeXYWH(x-13,y-15,26,34),P('#4a1030')); cv.drawOval(skia.Rect.MakeXYWH(x-13,y-15,26,34),S(OL,7)); return
    if k=='grin':
        q=cub((x-46,y-14),(x+46,y-14),(x+40,y+36,x-40,y+36,x-46,y-14)); F(cv,q,'#ffffff',7); cv.drawLine(x-40,y+4,x+40,y+4,S(OL,3)); return
    cv.drawPath(p,st)
KD={'hero':('#f0b429','#c98a12'),'bran':('#5b2d8e','#3d1b66'),'suit':('#23263a','#12142a'),'curl':('#e4694f','#b14a35'),'girl':('#4fa3d9','#2f78a8'),'glas':('#5fa85a','#3f7a3c'),'bun':('#e58ab0','#b9608a')}
def ch(cv,x,y,s,k,mo='flat',a=0.,look=(0,0),lid=.0,br=0.,wide=1.,tilt=0.,hdy=0.,arm=None,bl=0,T=0.,glasses=None,flip=False):
    """(x,y)=neck base."""
    cv.save(); cv.translate(x,y); cv.scale(s*(-1 if flip else 1),s); c,dk=KD[k]
    if bl: pa=skia.Paint(); pa.setImageFilter(skia.ImageFilters.Blur(bl,bl,skia.TileMode.kDecal)); cv.saveLayer(None,pa)
    big=1.12 if k in('bran','suit') else 1.
    if k=='girl': F(cv,cub((-150,-160),(-170,40,-160,140,-128,190),(128,190),(160,140,170,40,150,-160)),'#7a4a2c')
    bd=cub((-70*big,6),(-130*big,20,-168*big,50,-180*big,120),(-200*big,560),(200*big,560),(180*big,120),(168*big,50,130*big,20,70*big,6)); F(cv,bd,c,8)
    def sh():
        cv.drawPath(path([(-240,0),(-105,0),(-130,600),(-260,600)]),B(P(dk,170),18)); cv.drawPath(path([(150,60),(260,60),(260,600),(130,600)]),B(P(dk,110),16)); cv.drawOval(skia.Rect.MakeXYWH(-110,-30,220,90),B(P(dk,170),14)); cv.drawLine(-90,120,-84,520,S('#ffffff',8,55))
        if k=='hero': cv.drawLine(0,40,0,560,S(OL,5,120)); cv.drawPath(cub((-104,300),(104,300),(140,470),(-140,470)),S(OL,6)); 
        if k=='bran':
            for yy in(130,235,340,450): cv.drawLine(-230,yy,230,yy+6,S(dk,9,190)); cv.drawLine(-230,yy+12,230,yy+18,S('#ffffff',4,50))
            cv.drawLine(0,30,0,560,S('#d9b23a',9))
        if k=='suit':
            cv.drawPath(path([(-62,0),(62,0),(0,250)]),P('#f4f5fa')); cv.drawPath(path([(-62,0),(62,0),(0,250)]),S(OL,6)); cv.drawPath(path([(-17,36),(17,36),(12,62),(26,200),(0,232),(-26,200),(-12,62)]),P('#a51d36')); cv.drawPath(path([(-17,36),(17,36),(12,62),(26,200),(0,232),(-26,200),(-12,62)]),S(OL,5))
            for q in(-1,1): z=path([(q*62,-4),(q*122,90),(q*86,120),(q*96,140),(0,262)]); cv.drawPath(z,P('#30344d')); cv.drawPath(z,S(OL,6))
    shade(cv,bd,sh); cv.drawPath(bd,S(OL,8))
    if k=='hero':
        F(cv,cub((-112,30),(-120,-30,120,-30,112,30),(80,76,-80,76,-112,30)),dk,7)
        for q in(-1,1): z=skia.Path(); z.moveTo(q*34,52); z.cubicTo(q*52,110,q*22,130,q*36,180+6*math.sin(T*3+q)); cv.drawPath(z,S(OL,18)); cv.drawPath(z,S('#fff6dc',9))
    if k=='bran': 
        z=skia.Path(); z.moveTo(-84,20); z.cubicTo(-60,130,60,130,84,20); cv.drawPath(z,S(OL,17)); cv.drawPath(z,S('#ffd34d',9))
    if arm: arm(cv,c)
    cv.save(); cv.translate(0,-128+hdy); cv.rotate(tilt); r=142; hd=skia.Path(); hd.addCircle(0,0,r)
    if k=='curl':
        for q in range(14): an=math.pi*(.98+1.04*q/13); cv.drawCircle(math.cos(an)*138,math.sin(an)*138,48,P(OL)); 
        for q in range(14): an=math.pi*(.98+1.04*q/13); cv.drawCircle(math.cos(an)*138,math.sin(an)*138,41,P('#2f2430'))
    if k=='bun': cv.drawCircle(0,-172,54,P('#2b2036')); cv.drawCircle(0,-172,54,S(OL,8))
    F(cv,hd,skia.GradientShader.MakeRadial((45,-45),225,[C('#ffffff'),C('#f5f2fd'),C('#b9aede')],[0,.6,1]),8)
    ex=look[0]*16; ey=look[1]*16
    shd=glasses if glasses is not None else (k=='suit')
    if not shd:
        for q in(-1,1): eye(cv,q*54+ex,2+ey,look,lid,1.,wide); 
    if k=='glas' or shd:
        if shd is True or k=='suit':
            gy=shd if isinstance(shd,float) else 0
            gg=26*gy
            if gy: 
                for q in(-1,1): eye(cv,q*54+ex,2+ey-8,look,.0,1.,wide)
            for q in(-1,1): z=rrp(q*56-46+ex,-34+ey+gy*52,92,62,20); F(cv,z,lin((0,-34+gy*52),(0,30+gy*52),['#0d0d1c','#34365a']),7); cv.drawLine(q*56-26+ex,-20+ey+gy*52,q*56-2+ex,8+ey+gy*52,S('#ffffff',6,120))
            cv.drawLine(-10+ex,-14+ey+gy*52,10+ex,-14+ey+gy*52,S(OL,8))
        else:
            for q in(-1,1): z=rrp(q*56-46+ex,-44+ey,92,90,20); cv.drawPath(z,P('#bfe6ff',60)); cv.drawPath(z,S(OL,8))
            cv.drawLine(-10+ex,-4+ey,10+ex,-4+ey,S(OL,8))
    for q in(-1,1): cv.drawLine(q*88+ex,-66+ey+br*(-13)-(4 if k=='bran' and q>0 else 0)-(wide-1)*30,q*26+ex,-62+ey+br*19-(wide-1)*30,S(OL if k!='suit' else '#6d7284',14))
    mouth(cv,ex*1.1,76+ey*.8,mo,a)
    if k=='hero':
        be=cub((-150,-46),(-158,-190,158,-190,150,-46),(90,-84,-90,-84,-150,-46)); F(cv,be,'#e2572b',8); shade(cv,be,lambda:([cv.drawLine(q,-190,q*1.12,-40,S('#b63f1a',6,150)) for q in range(-130,140,26)],cv.drawCircle(60,-150,50,B(P('#ff9a6b',150),18)))); cv.drawPath(be,S(OL,8)); bd2=cub((-154,-34),(-150,-92,150,-92,154,-34),(96,-70,-96,-70,-154,-34)); F(cv,bd2,'#f06a3a',8)
    if k=='bran':
        z=cub((-146,-30),(-170,-150,-90,-196,-10,-180),(20,-236,150,-216,158,-110),(156,-70,150,-50,146,-34),(130,-90,70,-112,10,-98),(-60,-84,-120,-80,-146,-30)); F(cv,z,'#f3cf5e',8); cv.drawPath(cub((0,-172),(50,-206,120,-190,136,-120),(100,-160,50,-172,0,-172)),P('#fff0ab',170)); cv.drawLine(-110,-120,-40,-150,S('#c99b2e',6))
    if k=='suit':
        z=cub((-148,-20),(-160,-160,-60,-176,10,-172),(110,-172,160,-120,148,-20),(136,-80,90,-116,0,-112),(-90,-116,-136,-80,-148,-20)); F(cv,z,'#9aa0b4',8); cv.drawLine(-90,-130,60,-150,S('#d5d9e6',7)); 
    if k=='glas': F(cv,cub((-148,-10),(-170,-180,170,-180,148,-10),(140,-54),(60,-66),(-60,-66),(-140,-54)),'#6b3f22',8)
    if k=='girl': F(cv,cub((-148,20),(-178,-190,178,-190,148,20),(120,-60,60,-96,20,-112),(-30,-70,-110,-40,-148,20)),'#7a4a2c',8)
    if k=='bun': F(cv,cub((-146,-20),(-160,-178,160,-178,146,-20),(110,-90,-110,-90,-146,-20)),'#2b2036',8)
    if k=='curl':
        for q in(-90,-45,0,45,90): cv.drawCircle(q,-118+abs(q)*.22,33,P('#2f2430'))
    cv.restore()
    if bl: cv.restore()
    cv.restore()
def hand(cv,x,y,s,r=0,c='#f0b429'):
    cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); cv.drawLine(0,60,0,300,S(OL,112)); cv.drawLine(0,60,0,300,S(c,98)); cv.drawLine(-40,54,40,54,S(OL,30)); 
    F(cv,rrp(-50,-50,100,100,36),'#f7f4ff',8)
    for k in range(4): F(cv,rrp(-52+k*26,-92,27,72,13),'#f7f4ff',7)
    F(cv,cub((-50,10),(-96,-10,-90,-60,-66,-56),(-50,-40,-40,-20,-34,0)),'#f7f4ff',7); cv.restore()
def phone(cv,x,y,s,r=0,screen=None,back=True):
    cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); q=rrp(-60,-110,120,220,18); F(cv,q,'#20243f' if back else '#e9f3ff',8)
    if back: cv.drawCircle(-30,-80,13,P('#5b6390')); cv.drawCircle(-30,-46,13,P('#5b6390'))
    cv.restore()
def rays(cv,x,y,r0,r1,n,c,w,ph=0,al=1.):
    for k in range(n): a=2*math.pi*k/n+ph; cv.drawLine(x+r0*math.cos(a),y+r0*math.sin(a),x+r1*math.cos(a),y+r1*math.sin(a),S(c,w,255*al))
def talk(t): return .5+.5*math.sin(t*23)*math.sin(t*7.3+1)
def blink(t,p=0): k=(t+p)%2.6; return 1. if k<.09 else 0.
def cam(cv,u,z0=1.,z1=1.08,dx=0,dy=0,sh=0,T=0,cx=540,cy=450):
    z=z0+(z1-z0)*u; cv.translate(cx+dx*u+sh*math.sin(T*61),cy+dy*u+sh*math.cos(T*53)); cv.scale(z,z); cv.translate(-cx,-cy)
def bgd(cv,n,px=0): cv.drawImageRect(bgi(n),skia.Rect.MakeXYWH(-60+px,-50,PW+120,PH+100),skia.SamplingOptions(skia.FilterMode.kLinear))
def post(cv,x,y,s,T,t,likes=True):
    """phone screen with the picture of the shoe"""
    cv.save(); cv.translate(x,y); cv.scale(s,s); q=rrp(-230,-400,460,800,46); F(cv,q,'#14162b',12); v=rrp(-206,-376,412,752,30); cv.drawPath(v,P('#ffffff'))
    cv.save(); cv.clipPath(v,True); cv.drawImageRect(bgi('floor'),skia.Rect.MakeXYWH(330,300,420,520),skia.Rect.MakeXYWH(-206,-270,412,470),skia.SamplingOptions(skia.FilterMode.kLinear)); cv.save(); cv.clipRect(skia.Rect.MakeXYWH(-206,-270,412,470)); shoe(cv,-160,120,.5,tape=3,leg=True); cv.restore()
    cv.drawCircle(-160,-322,28,P('#5b2d8e')); f=skia.Font(FT,34); cv.drawString('BRANDON',-118,-310,f,P('#1a1a2e')); g=skia.Font(FT,30); cv.drawString('LOL who wears these',-180,330,g,P('#1a1a2e'))
    n=int(37+ (t**2)*2300) if likes else 0; hs=1+.2*abs(math.sin(T*9)); cv.save(); cv.translate(-155,250); cv.scale(hs,hs); h=cub((0,26),(-52,-10,-30,-40,0,-14),(30,-40,52,-10,0,26)); cv.drawPath(h,P('#ff3355')); cv.restore(); cv.drawString(f'{n:,}',-112,264,f,P('#1a1a2e')); cv.restore(); cv.restore()
def shot(cv,i,t,T):
    d=E[i]-A[i]; u=es(t/d); v=t/d
    if i==0:
        op=bk(cl((t-.42)/.25)); im=max(0,1-(t-.42)/.35) if t>.42 else 0; cam(cv,u,1.0,1.16,-40,-30,14*im,T); bgd(cv,'floor')
        dy=-150*(1-es(t/.28)); cv.drawOval(skia.Rect.MakeXYWH(200,725,720,60),B(P('#20162e',120),16)); shoe(cv,230,690+dy,1.05,open_=max(0,op),leg=True,one=False)
        if im>0: rays(cv,860,700,70+120*(1-im),130+190*(1-im),11,'#ffffff',12,.2,im); 
        if .42<t<1.5: f=skia.Font(AN,120); cv.save(); cv.translate(770,430); cv.rotate(-9); k=bk((t-.42)/.2); cv.scale(k,k); cv.drawString('RRRIP!',-150,0,f,S(OL,24)); cv.drawString('RRRIP!',-150,0,f,P('#ffd84a')); cv.restore()
    elif i==1:
        cam(cv,u,1.04,1.12,-30,0); bgd(cv,'hallb'); dn=pr(t,.55,.85)
        for n,(k,x,y,s) in enumerate((('glas',150,470,.72),('bun',930,480,.72),('curl',400,560,.95),('girl',720,590,1.0))): q=pr(t,.45+n*.08,.7+n*.08); ch(cv,x,y,s,k,'flat' if q<.5 else 'o',look=((.9-1.8*(x>540))*(1-q)*-1,1.0*q),lid=.1 if q>.5 else blink(T,n),br=-.7*q,tilt=(5 if x<540 else -5)*q,hdy=10*q,T=T)
    elif i==2:
        sh=6 if t>1.2 else 0; cam(cv,u,1.0,1.14,0,50); bgd(cv,'lock'); 
        ch(cv,300,820,.5,'glas','grin',look=(.8,0),lid=.2,bl=5,hdy=-6*abs(math.sin(T*11))); ch(cv,890,800,.5,'bun','grin',look=(-.8,0),bl=5,hdy=-6*abs(math.sin(T*10+1)))
        def ar(c,cc): c.drawLine(190,150,300,300,S(OL,110)); c.drawLine(190,150,300,300,S(cc,94)); hand(c,330,150,.8,18+4*math.sin(T*8),cc)
        ch(cv,540,560,1.25,'bran','talk',talk(T),look=(-.2,.3),lid=.28,br=.75,tilt=-4+3*math.sin(T*5),hdy=-5*abs(math.sin(T*8)),T=T)
    elif i==3:
        cv.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=lin((0,0),(PW,PH),['#6d3cb0','#2c1259']))); rays(cv,540,450,60,1100,18,'#8a55d6',46,T*.25,.35)
        cs=[('#ff5d5d','#fff'),('#39c0ff','#ffffff'),('#ffd23f','#22223a'),('#5fe08a','#ffffff'),('#ff9ff3','#ffffff'),('#ff8b3d','#22223a')]
        cs=[(a,'#ffffff' if b=='#fff' else b) for a,b in cs]; dx=-t*760
        for k in range(9):
            x=120+k*560+dx
            if -700<x<1200: cv.drawOval(skia.Rect.MakeXYWH(x-20,690,520,46),B(P('#12062c',150),12)); shoe(cv,x,670-26*abs(math.sin(T*6+k)),.72,col=cs[k%6],plain=True)
        days=['MON','TUE','WED','THU','FRI']; f=skia.Font(AN,130); w=days[min(4,int(v*5))]; cv.drawString(w,540-f.measureText(w)/2,250,f,S(OL,24)); cv.drawString(w,540-f.measureText(w)/2,250,f,P('#ffffff'))
    elif i==4:
        cam(cv,u,1.12,1.0,0,-10); bgd(cv,'floor'); tp=3*pr(t,.25,d-.5); cv.drawOval(skia.Rect.MakeXYWH(200,725,720,60),B(P('#20162e',120),16)); shoe(cv,230,690,1.05,open_=max(0,1-tp*1.6),tape=tp,leg=True,one=False)
        k=min(int(tp),2); q=cl(tp-k); a,b=[((392,-168),(408,78)),((500,-140),(520,80)),((40,-150),(196,-84))][k]; hx,hy=230+(a[0]+(b[0]-a[0])*q)*1.05,690+(a[1]+(b[1]-a[1])*q)*1.05
        if tp<2.98: cv.drawCircle(hx+30,hy-20,62,P('#aeb7c7')); cv.drawCircle(hx+30,hy-20,62,S(OL,9)); cv.drawCircle(hx+30,hy-20,30,P('#8a6a45')); cv.drawCircle(hx+30,hy-20,30,S(OL,7)); hand(cv,hx+70,hy+20,.95,-32,'#f0b429')
    elif i==5:
        fl=max(0,1-(t-.75)/.22) if t>.75 else 0
        if t<1.0:
            cam(cv,t,1.0,1.06); bgd(cv,'lock'); 
            ch(cv,520,570,1.2,'bran','smirk',look=(.1,.35),lid=.3,br=.7,tilt=5,T=T); hand(cv,690,760,1.15,-8,'#5b2d8e'); phone(cv,672,600,1.35,-6)
            if fl: cv.drawCircle(632,490,60+240*(1-fl),B(P('#ffffff',255*fl),40)); cv.drawRect(skia.Rect.MakeWH(PW,PH),P('#ffffff',190*fl))
        else:
            q=es((t-1.0)/.3); cam(cv,v,1,1.05); bgd(cv,'hallb'); post(cv,540,470+500*(1-q),1.0,T,max(0,t-1.3))
    elif i==6:
        cam(cv,u,1.0,1.12,20,-20); bgd(cv,'hall')
        for n,(k,x,y,s) in enumerate((('girl',330,470,.36),('curl',560,460,.36),('glas',160,600,.62),('bun',880,590,.62),('girl',520,640,.72),('curl',770,790,.95),('glas',270,800,.95))):
            q=bk(cl((t-.3-n*.16)/.22)); lk=(0,1) if q>.3 else (0,0); ch(cv,x,y,s,k,'o' if q>.8 and n%2 else ('grin' if q>.8 else 'flat'),look=lk,lid=.12 if q<.3 else .3,hdy=8*q,bl=0 if n>3 else 2,T=T)
            if q>0: phone(cv,x+70*s,y+330*s-150*s*q,s*1.0,-8+3*math.sin(T*40)*(t<2.4)); 
            if 0<q and t<.9+n*.16: 
                for m in(1,2): z=skia.Path(); z.addArc(skia.Rect.MakeXYWH(x+70*s-90*s*m,y+90*s-90*s*m,180*s*m,180*s*m),-60,120); cv.drawPath(z,S('#ffffff',9*s+3)); z=skia.Path(); z.addArc(skia.Rect.MakeXYWH(x+70*s-90*s*m,y+90*s-90*s*m,180*s*m,180*s*m),120,120); cv.drawPath(z,S('#ffffff',9*s+3))
    elif i in(7,8):
        z0,z1=(1.05,2.0) if i==7 else (2.0,2.5); cam(cv,u,z0,z1,0,0,0,T,cx=230+120*1.05,cy=690-112*1.05); 
        cv.translate(-(230+126-540)*(0 if i==7 else 0),0); g=0 if i==7 else pr(t,.3,.9); 
        cv.save(); tx=(540-356)*(u if i==7 else 1)/(1 if i==7 else 1); ty=(450-572)*(u if i==7 else 1); cv.translate(tx/ (z0+(z1-z0)*u),ty/(z0+(z1-z0)*u)); bgd(cv,'floor'); shoe(cv,230,690,1.05,tape=3,peel=(pr(t,d-.75,d-.05)*.75 if i==7 else .75+.25*pr(t,0,.4)),glow=g*(.8+.2*math.sin(T*8)),leg=True); cv.restore()
    elif i==9:
        if t<d*.45:
            cam(cv,t/d,1.0,1.1); bgd(cv,'lock'); ch(cv,540,570,1.2,'bran','grin',look=(-.8,.1),lid=.2+blink(T),br=.3,tilt=4*math.sin(T*6),hdy=-6*abs(math.sin(T*7)),T=T)
        else:
            q=(t-d*.45)/(d*.55); cam(cv,q,1.0,1.25,0,30); bgd(cv,'room'); m=rrp(250,140,580,390,18); F(cv,m,'#0a0c1c',12); cv.save(); cv.clipPath(rrp(270,160,540,350,8),True); cv.drawImageRect(bgi('floor'),skia.Rect.MakeXYWH(240,140,600,400),skia.SamplingOptions(skia.FilterMode.kLinear)); zz=1+1.3*es(q*1.4); cv.translate(420,400); cv.scale(zz,zz); cv.translate(-420,-400); shoe(cv,350,455,.58,tape=3,peel=1,leg=True,glow=.6*es(q*1.4)); cv.restore(); cv.drawCircle(540,340,420,B(P('#7fc0ff',50),80))
            hb=cub((250,900),(250,700,400,650,540,650),(680,650,830,700,830,900)); F(cv,hb,'#0b0d1e',8); cv.drawCircle(540,560,118,P('#0b0d1e')); z=skia.Path(); z.addArc(skia.Rect.MakeXYWH(422,442,236,236),200,140); cv.drawPath(z,S('#8fd0ff',9)); cv.drawLine(300,720,430,660,S('#8fd0ff',7)); cv.drawLine(780,720,650,660,S('#8fd0ff',7))
    elif i==10:
        cam(cv,u,1.0,1.1,0,-30); bgd(cv,'street'); x=1150-820*(1-(1-cl(t/1.25))**3); r=T*0-t*900*(1-cl(t/1.25)); dip=8*math.sin(cl((t-1.0)/.5)*math.pi)
        cv.drawOval(skia.Rect.MakeXYWH(x-10,800,640,40),B(P('#0a0a18',160),10)); cv.save(); cv.translate(x,690+dip)
        b=cub((0,100),(-6,40,20,20,70,14),(150,8),(200,-70,260,-84,330,-84),(430,-84,470,-50,510,8),(590,20,622,40,620,100)); F(cv,b,lin((0,-84),(0,100),['#3a3d55','#0e0f1c']),8); g=cub((170,8),(212,-56,262,-66,318,-66),(318,8)); F(cv,g,lin((170,-60),(318,8),['#7c96b8','#1d2740']),6); g=cub((334,-66),(420,-66,452,-40,484,8),(334,8)); F(cv,g,lin((334,-60),(484,8),['#7c96b8','#1d2740']),6); cv.drawLine(20,46,600,46,S('#8088a8',5,150)); cv.drawOval(skia.Rect.MakeXYWH(-2,42,34,26),P('#fff3b8')); cv.drawCircle(10,55,60,B(P('#fff3b8',90),24)); cv.restore()
        for wx in(120,500): cv.save(); cv.translate(x+wx,795); cv.drawCircle(0,0,54,P('#11121f')); cv.drawCircle(0,0,54,S(OL,8)); cv.rotate(r); cv.drawCircle(0,0,28,P('#c3cad8')); [cv.drawLine(0,0,26*math.cos(k*1.257),26*math.sin(k*1.257),S('#5b6278',6)) for k in range(5)]; cv.restore()
    elif i==11:
        cam(cv,u,1.0,1.06); bgd(cv,'hall'); x=1230-1120*v; bob=-9*abs(math.sin(t*7.5))
        F(cv,cub((x-75,905),(x-70,800),(x+70,800),(x+75,905)),'#23263a'); ch(cv,x,520+bob,1.02,'suit','flat',look=(-.5,.15),br=.2,tilt=-2,T=T)
        near=x<470; lk=max(-1,min(1,(x-330)/300)); ch(cv,300,760,1.0,'bran','smile' if x>560 else 'flat',look=(lk,-.35),lid=blink(T),br=-.8 if x<560 else 0,wide=1.12 if x<560 else 1,T=T,hdy=0,tilt=6*lk)
    elif i==12:
        if t<d*.52: q=t/(d*.52); cam(cv,q,1.0,1.1,0,20); bgd(cv,'hallb'); ch(cv,540,520,1.25,'suit','flat' if q<.6 else 'o',look=(0,.9*es(q*2)),br=-.6*es(q*2),tilt=0,hdy=16*es(q*2),T=T)
        else:
            q=(t-d*.52)/(d*.48); cam(cv,q,1.15,1.3,0,0); bgd(cv,'floor'); shoe(cv,120,560,.8,tape=3,peel=1,leg=True,glow=.35); k=1+0*q; 
            for sx,r in((640,-24),(900,22)): hand(cv,sx+9*math.sin(T*58+sx),690+7*math.cos(T*49+sx),1.5,r+2*math.sin(T*47),'#23263a')
    elif i==13:
        cam(cv,u,1.05,1.22,0,30); bgd(cv,'hallb'); sl=pr(t,.35,.75); ch(cv,560,560,1.3,'suit','talk',talk(T)*(1 if t<d-.35 else .1),look=(-.3,.25),br=-.5,wide=1.1,tilt=-3,glasses=float(max(.001,sl)),T=T)
        ch(cv,150,900,1.05,'hero','flat',look=(.8,-.6),bl=9,T=T)
    else:
        w=pr(t,.5,1.1); cam(cv,u,1.0,1.42,0,60); bgd(cv,'hallb'); se=pr(t,1.3,2.0); 
        if se>0: cv.drawRect(skia.Rect.MakeXYWH(-100,-100,PW+200,PH+200),P('#2a1608',150*se))
        if se>0:
            cv.saveLayerAlpha(None,int(215*se)); cv.drawCircle(840,250,190,B(P('#ffd98a',150),50)); gx,gy=830,260; F(cv,cub((gx-110,gy+190),(gx-110,gy+70,gx-50,gy+50,gx,gy+50),(gx+50,gy+50,gx+110,gy+70,gx+110,gy+190)),'#8a6a4a',6); cv.drawCircle(gx,gy-12,66,P('#fdf6e6')); cv.drawCircle(gx,gy-12,66,S(OL,6)); cv.drawLine(gx-34,gy-20,gx-14,gy-20,S(OL,6)); cv.drawLine(gx+14,gy-20,gx+34,gy-20,S(OL,6)); F(cv,cub((gx-44,gy+6),(gx-20,gy-8,gx+20,gy-8,gx+44,gy+6),(gx+30,gy+84,gx-30,gy+84,gx-44,gy+6)),'#e8e6ea',6); F(cv,rrp(gx-70,gy+120,140,70,8),'#c98d52',6); cv.restore()
        ch(cv,460,600,1.15,'hero','flat' if w<.5 else 'o',look=(.15,-.25*w),lid=blink(T) if w<.2 else 0,br=-.9*w,wide=1+.28*w,T=T)
WC=[]
for i in range(N):
    ws=WD.get(str(i)) or [[k*D[i]/len(L[i].split()),(k+1)*D[i]/len(L[i].split()),w] for k,w in enumerate(L[i].split())]; cur=[]
    for j,(a,b,w) in enumerate(ws):
        cur.append((a+ST[i],b+ST[i],w)); s=' '.join(c[2] for c in cur)
        if len(cur)>=4 or w[-1] in '.,?!' or len(s)+(len(ws[j+1][2]) if j+1<len(ws) else 0)>19: WC.append(cur);cur=[]
    if cur: WC.append(cur)
def frame(cv,T):
    cv.drawRect(skia.Rect.MakeWH(W,H),P('#000000')); i=max(k for k in range(N) if A[k]<=T)
    cv.save(); cv.translate(0,PY); cv.clipRect(skia.Rect.MakeWH(PW,PH)); shot(cv,i,T-A[i],T); cv.restore()
    f=skia.Font(FT,56); 
    for k,s in enumerate(('They Laughed At Your','TAPED-UP SHOES... But They\'re','The RAREST Pair On Earth!')): cv.drawString(s,W/2-f.measureText(s)/2,280+k*74,f,P('#ffffff'))
    c=[k for k,q in enumerate(WC) if q[0][0]-.05<=T]
    if c:
        q=WC[c[-1]]; en=WC[c[-1]+1][0][0]-.05 if c[-1]+1<len(WC) else END
        if T<min(en,q[-1][1]+.5):
            g=skia.Font(AN,84); ws=[x[2].upper() for x in q]; sp=g.measureText(' ')*1.2; tw=sum(g.measureText(w) for w in ws)+sp*(len(ws)-1); x=W/2-tw/2; act=max([k for k in range(len(q)) if q[k][0]<=T+.03],default=0)
            for k,w in enumerate(ws): cv.drawString(w,x,PY+PH-46,g,S('#000000',17)); cv.drawString(w,x,PY+PH-46,g,P('#ffd84a' if k==act else '#ffffff')); x+=g.measureText(w)+sp
    fin=T>END-1.6; s='PART 1' if not fin else 'WANT PART 2?'; g=skia.Font(AN,56 if not fin else 74); cv.drawString(s,W/2-g.measureText(s)/2,PY+PH+92,g,P('#ffffff' if not fin else '#ffd84a'))
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        fr=[float(x) for x in sys.argv[2].split(',')]; ts=[(i,q) for i in range(N) for q in fr]; c=5; sf=skia.Surface(c*400,((len(ts)+c-1)//c)*334); g=sf.getCanvas()
        for n,(i,q) in enumerate(ts): g.save(); g.translate((n%c)*400,(n//c)*334); g.scale(400/PW,400/PW); g.clipRect(skia.Rect.MakeWH(PW,PH)); shot(g,i,(E[i]-A[i])*q,A[i]+(E[i]-A[i])*q); g.restore()
        sf.makeImageSnapshot().save(sys.argv[3],skia.kPNG); print(round(END,1))
    else:
        a=np.zeros((H,W,4),np.uint8); sf=skia.Surface(a); cv=sf.getCanvas(); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra' if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else 'rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        for f in range(int(END*FPS)): frame(cv,f/FPS); p.stdin.write(a.tobytes())
        p.stdin.close(); print('rc',p.wait(),END)
