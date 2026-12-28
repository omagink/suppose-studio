import sys,five
from five import *
from friend import GY
import friend as Q
PU='#c79bff'
def hold(prop_fn):
    def f(c,w,a,b):
        if w=='front': prop_fn(c,b)
    return f
def remote(c,b,k=1.,on=0):
    c.save(); c.translate(b[0]+4,b[1]-14); c.rotate(8); c.scale(k,k); rect(c,-15,-40,30,74,'#2b2f3f',9,6); ell(c,0,-22,8,8,'#ff4d4d' if on<.3 else '#ffd0d0',3)
    for i in range(3): c.drawLine(-6,-4+i*11,6,-4+i*11,S('#8c93ab',4))
    c.restore()
def car(cv,x,y,k=1.,face=1,lights=1):
    cv.save(); cv.translate(x,y); cv.scale(k*face,k)
    if lights: cv.drawPath(path([(205,-95),(900,-190),(900,40),(205,-55)]),B(P('#fff3b8',85),22))
    b=crv((-215,-40),(-222,-120,-190,-132,-150,-138),(-100,-215,-60,-222,20,-222),(90,-222,120,-180,142,-138),(200,-130,222,-110,220,-40)); shp(cv,b,grad((0,-222),(0,-40),['#ff6b5e','#c22a30']),8)
    shp(cv,crv((-122,-140),(-84,-198,-60,-204,-14,-204),(-14,-140)),'#a9dcf7',6); shp(cv,crv((4,-140),(4,-204),(60,-204,84,-186,112,-140)),'#a9dcf7',6)
    for q in(-125,125): cv.drawCircle(q,-38,46,P('#1c1c28')); cv.drawCircle(q,-38,46,S(OUT,7)); cv.drawCircle(q,-38,20,P('#c3cad8'))
    ell(cv,206,-86,13,18,'#fff3b8',5); cv.restore()
def rew(cv,t,a=1.):
    # tape-rewind look: tint, scan bars, arrows
    cv.drawRect(skia.Rect.MakeWH(W,H),P('#4a7dff',70*a))
    for i in range(9): y=((i*230-t*2600)%2100)-90; cv.drawRect(skia.Rect.MakeXYWH(0,y,W,16+i%3*16),P('#ffffff',46*a))
    for j in(0,1): cv.drawPath(path([(470+j*110,960),(580+j*110,890),(580+j*110,1030)]),P('#ffffff',235*a)); cv.drawPath(path([(470+j*110,960),(580+j*110,890),(580+j*110,1030)]),S(OUT,9,255*a))
# =========================================================== 1. REWIND
class Rewind:
    N='The Rewind'; END=32.4
    CAPS=[(.05,2.5,[[('THIS REWINDS',WH)],[('10 SECONDS.',BL)]]),(2.7,5.5,[[('BUT EVERY TIME,',WH)],[('SOMEONE FORGETS YOU.',RED)]]),(5.8,8.9,[[('WORTH IT.',GR)]]),(9.1,12.6,[[('JUST ONE MORE.',WH)]]),(12.9,15.6,[[('UNTIL ONLY ',WH),('ONE',GO)],[('WAS LEFT.',WH)]]),
     (18.0,20.4,[[('PRESS IT, ',WH),('SHE LIVES.',GR)]]),(20.6,23.3,[[('BUT SHE ',WH),('FORGETS YOU.',RED)]]),(28.9,32.4,[[('WOULD YOU',WH)],[('PRESS IT?',GO)]])]
    # press moments
    PR=[1.35,3.5,6.9]+[9.5+i*.2 for i in range(15)]+[23.45]
    CNT=[(0,100),(1.45,99),(3.6,98),(7.0,97)]
    def n(s,t):
        if t<1.45: return 100
        if t<3.6: return 99
        if t<7.0: return 98
        if t<9.5: return 97
        if t<12.5: return max(1,int(97-96*((t-9.5)/3.0)**.8))
        return 1 if t<23.9 else 0
    def city(s,cv):
        cv.drawRect(skia.Rect.MakeWH(W,H),grad((0,0),(0,1200),['#33306e','#c8648a','#ffc58a'])); R=random.Random(12)
        cv.drawCircle(250,930,260,B(P('#ffe0a0',130),90))
        for k,c in enumerate(('#6b4a86','#443463')):
            x=-30
            while x<W:
                w=R.randint(120,210); h=R.randint(260,560)-k*120; cv.drawRect(skia.Rect.MakeXYWH(x,1210-h,w,h+10),P(c))
                for yy in range(1210-h+24,1190,48):
                    for xx in range(x+18,x+w-24,40):
                        if R.random()<.55: rect(cv,xx,yy,18,24,'#ffd98a',2,0,190)
                x+=w+R.randint(-4,14)
        # shopfront
        rect(cv,-20,820,330,400,'#7c4a5e',4,7); [cv.drawPath(path([(-20+i*47,860),(27+i*47,860),(20+i*47,926),(-27+i*47,926)]),P('#fdf6e6' if i%2 else '#e5525a')) for i in range(7)]; cv.drawLine(-20,860,310,860,S(OUT,7)); rect(cv,20,950,150,170,'#ffe3a3',6,6); rect(cv,205,950,84,268,'#4a2f45',4,6); text(cv,'COFFEE',148,846,48,'#ffffff')
        cv.drawRect(skia.Rect.MakeXYWH(0,1210,W,190),grad((0,1210),(0,1400),['#b9aebf','#8d8299'])); cv.drawLine(0,1210,W,1210,S(OUT,7))
        for x in range(-100,W+200,170): cv.drawLine(x,1212,x-40,1396,S('#6d6379',4,150))
        cv.drawRect(skia.Rect.MakeXYWH(0,1396,W,30),P('#d9d0de')); cv.drawLine(0,1398,W,1398,S(OUT,5)); cv.drawLine(0,1426,W,1426,S(OUT,6)); cv.drawRect(skia.Rect.MakeXYWH(0,1428,W,500),grad((0,1428),(0,H),['#4b4a5e','#2a2938']))
        for x in range(-40,W,260): rect(cv,x,1640,150,20,'#f3d76a',4)
        cv.drawLine(985,1220,985,760,S(OUT,24)); cv.drawLine(985,1220,985,760,S('#4a5268',13)); cv.drawLine(985,770,900,745,S(OUT,20)); cv.drawLine(985,770,900,745,S('#4a5268',10)); cv.drawCircle(890,765,110,B(P('#ffe6a0',110),40)); ell(cv,890,758,34,16,'#fff0c0',5)
        for _ in range(900): cv.drawCircle(R.uniform(0,W),R.uniform(1430,H),R.uniform(1,4),P('#ffffff',18))
        vig(cv,130)
    CR=[(110,1.02,.3),(300,1.0,1.4),(690,1.0,2.3),(860,1.03,.9),(985,1.05,3.1)]
    def crowd(s,cv,t,k0=0):
        n=s.n(t)
        for i,(x,sc,ph) in enumerate(s.CR):
            th=97-(i+1)*18.8
            if n>th: 
                k=abs(math.sin(t*4+ph)); q=dict(IDLE,ar=(150+12*k,168)) if i%2 else dict(IDLE,al=(-150-12*k,-168)); person(cv,x,q,1 if x<540 else -1,sc,1290,tint=['#ffb3a6','#a9e6a0','#ffe08a','#b7a6ff','#8fd8ff'][i])
            else:
                # when did it cross
                tc=9.5+3.0*((97-th)/96)**1.25; u=t-tc
                if u<1.6: d=-1 if x<540 else 1; person(cv,x+d*u*320,walk(t+ph),d,sc,1290,tint='#8a8a9c',al=cl(1.4-u)); 
                if u<.7: text(cv,'?',x,760-60*u,110,'#d9dbe6',cl(1-u/.7))
    def d(s,cv,t):
        n=s.n(t); lp=max([p for p in s.PR if p<=t],default=-9); ip=t-lp
        cv.save(); sh=0
        if t<15.8: z=1.0+.05*pr(t,9.3,12.4); fx,fy=540,960
        elif t<28.4: k=pr(t,16.6,17.6)*(1-pr(t,24.4,25.2)); z=1+.10*k; fx=540+20*k; fy=960+80*k
        else: k=pr(t,28.4,30); z=1+.07*k; fx=540-20*k; fy=960+40*k
        if 9.4<t<12.5: sh=4
        if ip<.15: sh=8*(1-ip/.15)
        cam(cv,z,fx,fy,sh,t); cv.translate(0,110); ci=cached('city',s.city); cv.drawImageRect(ci,skia.Rect.MakeXYWH(0,0,W,2),skia.Rect.MakeXYWH(0,-140,W,142)); cv.drawImage(ci,0,0)
        on=1 if ip<.15 else 0; arm=dict(ar=(40-10*on,118-8*on)); rp=hold(lambda c,b:remote(c,b,1.25,on))
        if t<2.6:       # coffee
            fw=cl(t/.75) if t<1.35 else cl(1-(t-1.35)/.6)
            q=mix(dict(IDLE,al=(-20,-80),**arm),dict(IDLE,t=20,h=-10,al=(-70,-120),y=-14,**arm),math.sin(fw*math.pi*.5) if t<1.35 else fw)
            _,h=person(cv,470,q,1,1.45,1345,'YOU',prop=rp)
            u=fw; cx=330-120*u; cy=1105-190*math.sin(u*math.pi*.8)+190*u*u; cv.save(); cv.translate(cx,cy); cv.rotate(-150*u); shp(cv,path([(-26,-46),(26,-46),(19,40),(-19,40)]),'#fdf6e6',6); cv.drawRect(skia.Rect.MakeXYWH(-24,-22,46,28),P('#b9764a')); rect(cv,-30,-56,60,14,'#7c4a2c',4,5); cv.restore()
            if u>.25:
                for i in range(12): a,b,c,d_=RP[i]; v=(u-.25)/.75; ell(cv,cx-20-170*a*v+60*b*v,cy-130*v*b+330*v*v*c,5+7*d_,7+9*d_,'#a8693f',3)
            if t<1.35: bubble(cv,h[0]+70,h[1]-110,'NOOO!',(t-.25)/.15)
        elif t<5.6:     # friend forgets
            u=pr(t,3.75,4.3); q=dict(IDLE,h=6,**arm) if t<4.5 else dict(IDLE,h=-8,ar=(60,130),al=(-60,-130))
            _,h=person(cv,330,q,1,1.45,1345,'YOU',prop=rp if t<4.5 else rp)
            k=abs(math.sin(t*6)); a=dict(IDLE,al=(-20,-10),ar=(150+12*k,168)); x=790
            if t>4.6: x=790+(t-4.6)*330; a=walk(t)
            elif t>3.6: a=mix(a,dict(IDLE,h=16,al=(-24,-120)),u)
            _,h2=person(cv,x,a,-1 if t<4.6 else 1,1.4,1345,'SAM' if t<3.7 else '',BL,tint='#7cc4ff' if u<.5 else '#8a8a9c')
            if t<3.6: bubble(cv,h2[0]-60,h2[1]-120,'HEY, BESTIE!',(t-2.75)/.15)
            elif t<5.5: bubble(cv,min(h2[0]-40,790),h2[1]-110,'...WHO ARE YOU?',(t-4.0)/.15)
        elif t<9.2:     # lotto
            _,h=person(cv,400,dict(IDLE,h=8,al=(-30,-14),**arm) if t<7.5 else dict(cheer(t,0),ar=(150,168)),1,1.45,1345,'YOU',prop=rp)
            win=t>7.35; fl=es((t-5.75)/.25); cv.save(); cv.translate(790,960+20*math.sin(t*2)); cv.rotate(5); cv.scale(fl*(1+.12*max(0,1-(t-7.35)/.25)*(t>7.35)),fl); 
            if win: cv.drawCircle(0,0,260,B(P('#ffe27a',150),50))
            rect(cv,-190,-130,380,260,'#fff6d8',16,9); rect(cv,-190,-130,380,72,'#3d7fe0' if not win else '#2fa85a',16,7); text(cv,'LOTTERY',0,-72,56,'#ffffff'); text(cv,'LOSER' if not win else 'WINNER',0,56,104,RED if not win else GR); cv.restore()
            if win: confetti(cv,t,7.35)
        elif t<15.8:    # everyone goes
            s.crowd(cv,t); q=dict(IDLE,h=4,**arm); 
            if t>12.7: q=mix(q,dict(IDLE,h=24,t=8,ar=(20,60)),pr(t,12.7,13.2))
            hx=470; _,h=person(cv,hx,q,1,1.45,1345,'YOU',prop=rp)
            if t>13.2:
                x=run_in(1200,700,t,13.2,14.3); qh=walk(t) if t<14.3 else dict(IDLE,al=(-20,-10),ar=(84,96),h=-4); _,h2=person(cv,x,qh,-1,1.38,1345,'HER','#ff9fc4',tint='#ffc2d8')
                if t>14.5: bubble(cv,h2[0]-10,h2[1]-110,"I'M STILL HERE.",(t-14.5)/.18)
        elif t<23.45 or t<24.2:
            # walking into the road, frozen
            if t<16.9: hx=run_in(700,770,t,15.8,16.9); hy=1345+(1500-1345)*cl((t-15.9)/1.0); q=walk(t,1.7); cx=1700-(t-16.1)*560 if t>16.1 else 1900
            else: hx,hy=770,1500; q=mix(walk(16.9,1.7),dict(IDLE,al=(-70,-140),ar=(70,140),h=-14,t=-8),pr(t,16.95,17.1)); cx=1252-(t-16.9)*18
            if t>23.45: v=cl((t-23.45)/.7); hx=770-70*v; hy=1500-155*v; cx=1200+900*v; q=walk(-t*3,1.7)
            cx-=0; person(cv,430 if t>17.2 else 470-40*pr(t,16.9,17.2),mix(dict(IDLE,h=4,**arm),dict(IDLE,t=10,al=(80,96),**arm),pr(t,16.9,17.15)) if t<23.4 else dict(IDLE,**arm),1,1.45,1345,'YOU',prop=hold(lambda c,b:remote(c,b,1.25+.3*pr(t,18,18.6),on or (t>18 and math.sin(t*9)>0))))
            _,h2=person(cv,hx,q,1 if t<16.9 else 1,1.38,hy,'HER','#ff9fc4',tint='#ffc2d8'); car(cv,cx,1590,1.25,-1)
            if 16.5<t<17.9: bubble(cv,440,690,'WATCH OUT!',(t-16.5)/.12)
            if 17.0<t<23.45: k=pr(t,17.0,17.3); cv.drawRect(skia.Rect.MakeXYWH(-200,-200,W+400,H+400),P('#2a4fa8',84*k)); [cv.drawCircle(a*W,300+b*1300,3+5*c,P('#ffffff',150*k)) for a,b,c,_ in RP[:40]]
        else:
            # she lives
            if t<25.1: x=700+0*t
            away=t>27.6; x=720 if not away else 720+(t-27.6)*150
            q=dict(IDLE,h=-4,ar=(40,110)) if t<26.9 else (dict(IDLE,h=4) if not away else walk(t,1.6))
            if x<1250: _,h2=person(cv,x,q,-1 if not away else 1,1.38,1345,None,tint='#ffc2d8')
            y=mix(dict(IDLE,**arm),dict(IDLE,h=20,t=8,ar=(16,24)),pr(t,25.6,26.4)); 
            if t>28.6: y=mix(y,dict(IDLE,h=40,t=16,ar=(14,20),al=(8,16)),pr(t,28.6,29.4))
            _,h=person(cv,400,y,1,1.45,1345,'YOU',prop=rp)
            if t<25.0: car(cv,1500-(t-24.1)*2300,1620,1.25,-1)
            if 24.7<t<26.6: bubble(cv,h2[0]-60,h2[1]-110,'SORRY... DO I KNOW YOU?',(t-24.7)/.18,cl((26.6-t)/.1))
            if 26.8<t<28.7: bubble(cv,h[0]+20,h[1]-115,'...NO.',(t-26.8)/.18,cl((28.7-t)/.1))
            if t>25.4: cv.drawRect(skia.Rect.MakeXYWH(-200,-200,W+400,H+400),P('#141a3c',90*pr(t,25.4,28.5)))
        cv.restore()
        for p,d_ in((1.35,.6),(3.5,.4),(6.9,.45),(23.45,.75)):
            if p<=t<p+d_: rew(cv,t,cl((p+d_-t)/.1))
        if 9.5<t<12.5: rew(cv,t,.45)
        if t<28.6 and not 17.9<t<23.4 or t>=17.9 and t<23.4:
            pk=max(0,1-ip/.3) if n>0 or t<24.6 else 0; f=1-pr(t,28.3,28.7); cv.save()
            if f<1: cv.saveLayerAlpha(None,int(255*f))
            text(cv,'PEOPLE WHO REMEMBER YOU',540,500,40,WH,1,8); cv.translate(540,604); cv.scale(1+.18*pk,1+.18*pk); led(cv,0,0,str(n),92,GR if n>60 else ('#ffcf3f' if n>1 else '#ff5b4d'),230)
            if f<1: cv.restore()
            cv.restore()
# =========================================================== 2. SHARE OR STEAL
class Steal:
    N='Share or Steal'; END=33.0
    CAPS=[(.05,2.6,[[('SHARE: ',GR),('YOU BOTH',WH)],[('GET $500,000.',WH)]]),(2.8,5.3,[[('STEAL: ',RED),('YOU TAKE',WH)],[('ALL $1,000,000.',WH)]]),(5.5,8.0,[[('BOTH STEAL?',RED)],[('YOU BOTH GET ',WH),('$0.',RED)]]),(8.3,10.8,[[('YOU HAVE ',WH),('10 SECONDS.',GO)]]),(18.9,21.2,[[('YOU TOOK IT ',WH),('ALL.',GR)]]),(21.5,23.4,[[('AND THEY CHOSE...',WH)]]),(25.0,28.8,[[('IT WAS YOUR ',WH),('MOM.',GO)]]),(29.4,33.0,[[('SHARE OR STEAL?',WH)],[('BE HONEST.',GO)]])]
    T0=8.3; TP=17.6
    def room(s,cv):
        cv.drawRect(skia.Rect.MakeWH(W,H),grad((0,0),(0,1340),['#120f26','#3a2f63'])); R=random.Random(3)
        for x in range(-20,W,130): rect(cv,x,400,122,900,grad((x,400),(x+122,400),['#3b3268','#4c4186','#352c5e']),6,0); cv.drawLine(x+61,430,x+61,1280,S('#2a2350',4))
        for x in range(30,W,85): cv.drawCircle(x,436,26,B(P('#ffd76a',120),12)); cv.drawCircle(x,436,11,P('#fff3c4'))
        cv.drawRect(skia.Rect.MakeXYWH(0,1300,W,640),grad((0,1300),(0,H),['#5c4a96','#17122e'])); cv.drawLine(0,1300,W,1300,S(OUT,8))
        for k in range(-4,14): cv.drawLine(k*120,1300,540+(k*120-540)*2.6,H,S('#2a2150',4))
        for y in(1345,1420,1540,1720): cv.drawLine(0,y,W,y,S('#2a2150',4))
        for x,c in((290,'#fff1c4'),(830,'#d9c8ff')): cv.drawPath(path([(x-60,440),(x+60,440),(x+290,1420),(x-290,1420)]),B(P(c,46),26)); ell(cv,x,1390,230,44,B(P(c,80),20))
        vig(cv,190)
    def d(s,cv,t):
        left=max(0,10-int(max(0,t-s.T0))); k=pr(t,23.7,25.2); z=1.01+.05*pr(t,10,17)*(1-pr(t,18,18.5))+.05*k
        hit=max(0,1-(t-s.TP)/.2) if t>s.TP else 0
        cv.save(); cam(cv,z,540+20*k,960+20*k,10*hit+(2 if 14<t<s.TP else 0),t); cv.drawImage(cached('sroom',s.room),0,0)
        # pot of money at the start
        if t<8.2 or 18<t:
            pass
        # other player
        shake=2*math.sin(t*26)*(13<t<17.6); qm=dict(IDLE,t=6+shake,h=8,ar=(60,88),al=(-10,-4))
        if t>17.2: qm=dict(IDLE,t=8,h=16,al=(26,70),ar=(30,76))
        if t>25.4: qm=mix(qm,dict(IDLE,t=6,h=0,ar=(90,120),al=(-14,-6)),pr(t,25.4,26))
        # mom: bun + apron
        pose=qm; _,hm=person(cv,860,pose,-1,1.3,1330,None,tint='#f3c9d8' if t>23.5 else '#c9c4e6')
        cv.drawCircle(hm[0]+38,hm[1]-62,33,P(OUT)); cv.drawCircle(hm[0]+38,hm[1]-62,26,P('#cfc6d8')); ha=skia.Path(); ha.addArc(skia.Rect.MakeXYWH(hm[0]-61,hm[1]-61,122,122),178,190); cv.drawPath(ha,S(OUT,31)); cv.drawPath(ha,S('#cfc6d8',20))
        gy=-1000*es((t-23.6)/1.3)
        if gy>-990:
            cv.save(); cv.clipRect(skia.Rect.MakeXYWH(585,690,520,660)); cv.translate(0,gy); rect(cv,600,700,460,640,'#6f63a8',10,0,238); cv.drawPath(path([(640,1330),(780,700),(860,700),(720,1330)]),P('#ffffff',36)); cv.drawRect(skia.Rect.MakeXYWH(600,700,460,640),S(OUT,12)); cv.drawRect(skia.Rect.MakeXYWH(600,700,460,640),S('#9a8fd0',5))
            # silhouette only
            f=skia.Font(AN,250); cv.drawString('?',830-f.measureText('?')/2,1110,f,P('#ffffff',70)); cv.restore()
            text(cv,'PLAYER 2',830,745+max(gy,-40),40,'#d9dbe6',cl((gy+200)/160),8)
        rect(cv,545,470,34,870,'#2a2350',0,7)
        # top panel
        cap1=1-pr(t,29.0,29.3)
        if t<s.T0: text(cv,'IN THE BANK',540,545,40,WH,1,8); led(cv,540,650,'$1,000,000',92,GR)
        elif t<18.4: led(cv,540,570,f'0:{left:02d}' if t<s.TP else 'LOCKED',110 if t<s.TP else 84,'#ff5b4d' if left<5 or t>s.TP else '#ffcf3f')
        elif cap1>0:
            text(cv,'YOU',285,545,40,WH,cap1,8); text(cv,'THEM' if t<24 else 'MOM',815,545,40,WH,cap1,8); cv.save(); cv.saveLayerAlpha(None,int(255*cap1)); led(cv,285,640,'STEAL',74,'#ff5b4d',330)
            sp=t>22.9; led(cv,815,640,'SHARE' if sp else ('. '*(1+int(t*3)%3)).strip(),74,GR if sp else '#d9dbe6',330); cv.restore(); cv.restore()
        # money
        m=es((t-18.3)/1.4)
        if m>0:
            R=random.Random(8)
            for i in range(int(100*m)): cv.save(); cv.translate(80+R.gauss(80,75),1376-R.random()*170*m*max(.2,1-abs(R.gauss(0,.5)))); cv.rotate(R.uniform(-35,35)); rect(cv,-34,-16,68,32,'#6fcf7a',3,4); cv.drawCircle(0,0,8,P('#3f9c50')); cv.restore()
        if 18.2<t<21.3:
            for i,(a,b,c,d_) in enumerate(RP[:46]):
                y=430+((b*1000+(t-18.2)*(600+300*c))%1000)
                if t<18.2+b*.9: continue
                cv.save(); cv.translate(a*500+20,y); cv.rotate(t*300*(d_-.5)*2+i*50); rect(cv,-34,-16,68,32,'#6fcf7a',3,4); cv.drawCircle(0,0,8,P('#3f9c50')); cv.restore()
        # desk with two buttons
        shp(cv,crv((285,1362),(300,1130),(528,1130),(540,1362)),grad((285,0),(540,0),['#574b8f','#9a8fd8','#574b8f']),7); rect(cv,284,1104,260,32,'#ffcf3f',6,6)
        ps=16*max(0,min(1,(t-s.TP)/.06)) if t>s.TP else 0
        for bx,c,c2,lb,dp in((352,'#2fae5a','#7dea9a','SHARE',0),(478,'#d8323a','#ff7a7a','STEAL',ps)):
            on=(lb=='SHARE' and t<2.6) or (lb=='STEAL' and 2.8<t<5.3) or (5.5<t<8 and lb=='STEAL')
            if on: cv.drawCircle(bx,1066,80+8*math.sin(t*10),B(P(c2,170),24))
            if lb=='STEAL' and hit>0: cv.drawCircle(bx,1066,150,B(P(c2,220*hit),30))
            ell(cv,bx,1102,54,15,'#1b1533',5); rect(cv,bx-47,1066+dp,94,34-dp,c,11,6); ell(cv,bx,1068+dp,47,15,c2,6); text(cv,lb,bx,1180,38,'#ffffff')
        # you
        aS=dict(ar=(50,84)); aT=dict(ar=(74,98)); base=dict(IDLE,al=(-12,-4),t=6,h=12)
        if t<10.9: q=dict(base,**(aS if t<2.7 else aT)); q=mix(dict(base,**aS),dict(base,**aT),pr(t,2.6,2.9)) if t<5.4 else dict(base,ar=(20,60),h=2)
        elif t<s.TP: w=.5+.5*math.sin((t-10.9)*(2.2+.55*(t-10.9))); q=mix(dict(base,**aS),dict(base,**aT),es(w)); q=dict(q,ar=(q['ar'][0]+1.5*math.sin(t*50),q['ar'][1]))
        elif t<18.3: q=dict(base,ar=(66,80),t=16,h=16)
        elif t<21.3: q=cheer(t,0)
        elif t<23.6: q=mix(dict(IDLE,al=(-14,-6),ar=(14,6)),dict(IDLE,h=-2,ar=(30,40)),1)
        else: q=mix(dict(IDLE,h=-6),dict(IDLE,h=36,t=12,ar=(54,150),al=(44,140)),pr(t,25.2,25.9))
        if 7.0<t<10.9 and t>=5.4: q=dict(base,ar=(24,118),h=0)
        _,h=person(cv,205,q,1,1.4,1335,None); text(cv,'YOU',h[0],h[1]-90,40,WH,1,8)
        if 11.0<t<13.4: bubble(cv,800,860,'TRUST ME.',(t-11.0)/.18,cl((13.4-t)/.1),1)
        if 13.7<t<16.2: bubble(cv,300,h[1]-105,"THAT'S WHAT A LIAR SAYS.",(t-13.7)/.18,cl((16.2-t)/.1))
        if 26.6<t<29.0: bubble(cv,770,hm[1]-125,"IT'S OK. I WANTED",(t-26.6)/.18,cl((29-t)/.1),1) if 0 else bubble(cv,745,hm[1]-92,"I'D GIVE YOU MY HALF TOO.",(t-26.6)/.18,cl((29-t)/.1),1)
        cv.restore()
        if t>24.5: cv.drawRect(skia.Rect.MakeWH(W,H),P('#0c0a24',70*pr(t,24.5,27)))
        if s.TP<=t<s.TP+.1: cv.drawRect(skia.Rect.MakeWH(W,H),P('#ff3030',110))
# =========================================================== 3. THREE WISHES
class Wish:
    N='Three Wishes'; END=33.2
    CAPS=[(.05,2.5,[[('YOU GET ',WH),('3 WISHES.',PU)]]),(2.7,5.5,[[('BUT YOUR ENEMY',WH)],[('GETS DOUBLE.',RED)]]),(5.8,9.2,[[('WISH 1',PU)]]),(9.5,13.2,[[('WISH 2',PU)]]),(13.5,16.6,[[("HE'S ",WH),('LOVING',RED),(' THIS.',WH)]]),(16.9,19.3,[[('THEN YOU GOT',WH)],[('AN IDEA.',GO)]]),(23.9,26.2,[[('YOU LOST ',WH),('EVERYTHING.',RED)]]),(26.4,29.0,[[('BUT ',WH),('SO DID HE.',GR)]]),(29.3,33.2,[[("WHAT'S YOUR",WH)],[('3RD WISH?',PU)]])]
    def yard(s,cv):
        cv.drawRect(skia.Rect.MakeWH(W,H),grad((0,0),(0,1200),['#3f9be6','#c9efff'])); R=random.Random(6)
        for x,y,r in((150,700,60),(230,680,80),(320,705,56),(800,620,66),(890,600,84),(985,625,58)): cv.drawCircle(x,y,r,P('#ffffff',235))
        cv.drawPath(crv((-10,1130),(200,1040,420,1050,560,1100),(760,1030,960,1050,1090,1110),(1090,1260),(-10,1260)),P('#6fbf5a')); cv.drawRect(skia.Rect.MakeXYWH(0,1190,W,760),grad((0,1190),(0,H),['#7fd25c','#3c8a34'])); cv.drawLine(0,1190,W,1190,S('#3c8a34',5))
        for _ in range(3000): y=1195+720*R.random()**.8; x=R.uniform(0,W); l=8+(y-1190)*.03; cv.drawLine(x,y,x+R.uniform(-4,4),y-l,S(R.choice(('#4fa33f','#a6e878','#2f7a2c')),2.4,120))
        for x in range(-20,W,1): pass
        vig(cv,80)
    def house(s,cv,x,y,k,c,u):
        if u<=0: return
        cv.save(); cv.translate(x,y); e=bk(cl(u)); cv.scale(k*(.6+.4*e),k*e)
        rect(cv,-170,-250,340,250,grad((0,-250),(0,0),['#fff6e2','#e2cfa8']),4,8); shp(cv,path([(-210,-245),(0,-390),(210,-245)]),c,8)
        for q in(-125,-60,60,125): rect(cv,q-11,-245,22,245,'#ffffff',3,5)
        rect(cv,-30,-120,60,120,'#8a4b2c',4,6); [rect(cv,q-24,z,44,56,'#8fd3f7',4,5) for q in(-92,94) for z in(-215,-105)]; cv.drawCircle(0,-300,24,P('#ffe27a')); cv.drawCircle(0,-300,24,S(OUT,6)); cv.restore()
    def pile(s,cv,x,n,seed):
        R=random.Random(seed)
        for i in range(int(n)): cv.save(); cv.translate(x+R.gauss(0,58),1384-R.random()*130*min(1,n/60)*max(.2,1-abs(R.gauss(0,.5)))); cv.rotate(R.uniform(-35,35)); rect(cv,-34,-16,68,32,'#6fcf7a',3,4); cv.drawCircle(0,0,8,P('#3f9c50')); cv.restore()
    def genie(s,cv,t,al,mouth=0):
        if al<=0: return
        x,y=540,1010+14*math.sin(t*2.2); cv.saveLayerAlpha(None,int(255*al)); p=skia.Path(); w=22*math.sin(t*3)
        p.moveTo(540,1400); p.cubicTo(470+w,1330,620-w,1280,560,1180); p.cubicTo(640,1170,640,1080,610,y+50); p.lineTo(470,y+50); p.cubicTo(440,1080,440,1180,520,1200); p.cubicTo(560,1290,430+w,1330,540,1400); p.close()
        cv.drawPath(p,B(P('#b58bff',150),26)); shp(cv,p,grad((0,y),(0,1400),['#a674ff','#6a3fd0']),7)
        for q in(-1,1): cap(cv,(x+q*68,y+62),(x+q*116,y+112+6*math.sin(t*3+q)),26,tint='#a674ff'); cap(cv,(x+q*116,y+112+6*math.sin(t*3+q)),(x+q*30,y+126),24,tint='#a674ff'); cv.drawLine(x+q*100,y+118,x+q*84,y+122,S('#ffcf3f',30))
        cv.drawCircle(x,y-20,70,P(OUT)); cv.drawCircle(x,y-20,63,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x+18,y-40),110,[C('#e0ccff'),C('#a674ff'),C('#6a3fd0')],[0,.5,1])))
        cv.drawCircle(x,y-96,19,P('#ffcf3f')); cv.drawCircle(x,y-96,19,S(OUT,6)); shp(cv,crv((x-66,y-44),(x-52,y-104,x+52,y-104,x+66,y-44),(x+30,y-62,x-30,y-62,x-66,y-44)),'#ffcf3f',6)
        for q in(-1,1): ell(cv,x+q*24,y-22,9,13,'#1c1040')
        cv.restore()
    def lamp(s,cv,t):
        p=crv((455,1402),(440,1360,500,1346,540,1346),(600,1346,618,1366,676,1330),(668,1390,610,1416,540,1416),(500,1416,466,1416,455,1402)); q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(406,1346,70,54),60,250); cv.drawPath(q,S(OUT,20)); cv.drawPath(q,S('#e39a1c',10)); shp(cv,p,grad((0,1346),(0,1416),['#ffe27a','#d98f14']),7); rect(cv,504,1412,72,16,'#d98f14',6,6); cv.drawCircle(540,1338,11,P('#ffe27a')); cv.drawCircle(540,1338,11,S(OUT,5))
    TX=23.6
    def d(s,cv,t):
        cv.save(); sh=6*max(0,1-t/.4)+ (7*max(0,1-(t-s.TX)/.5) if t>s.TX else 0)+(4 if 11.0<t<11.4 else 0); k=pr(t,17,19)*(1-pr(t,23,23.4)); z=1.0+.05*k; cam(cv,z,540-22*k,960+20*k,sh,t); cv.drawImage(cached('yard',s.yard),0,0)
        fall=lambda d0: es((t-s.TX-.7-d0)/.7)
        s.house(cv,215,1240,.95,'#e5525a',(t-11.0)/.35-9*fall(0)*(t>s.TX) if t<s.TX else 1-fall(0))
        for hx,hc,dd in((760,'#4a7fe0',.0),(960,'#e0a83a',.18)): s.house(cv,hx,1235-(30 if dd else 0),1.12,hc,(t-11.35-dd)/.35 if t<s.TX else 1-fall(.25+dd))
        # fence
        for x in(): pass
        m1=30*es((t-7.0)/.8)*(1-es((t-s.TX)/.7)); m2=70*es((t-7.5)/.9)*(1-es((t-s.TX-.25)/.7)); s.pile(cv,95,m1,3); s.pile(cv,985,m2,4)
        # money rain
        for a0,a1,x0,x1,n in((6.9,8.0,30,330,16),(7.4,8.8,720,1050,34)):
            if a0<t<a1:
                for i,(a,b,c,d_) in enumerate(RP[:n]): cv.save(); cv.translate(x0+a*(x1-x0),500+((b*900+(t-a0)*1100)%900)); cv.rotate(t*300*(d_-.5)*2+i*50); rect(cv,-34,-16,68,32,'#6fcf7a',3,4); cv.drawCircle(0,0,8,P('#3f9c50')); cv.restore()
        if s.TX<t<s.TX+1.5:   # taxman's bills fly out
            for i,(a,b,c,d_) in enumerate(RP[:44]):
                u=t-s.TX-(.25 if i%3 else 0); 
                if u<0: continue
                x=(120 if i%3==0 else 960)+(a-.5)*200; cv.save(); cv.translate(x+(b-.5)*200*u,1350-u*(700+700*c)); cv.rotate(t*300*(d_-.5)*2); rect(cv,-34,-16,68,32,'#6fcf7a',3,4); cv.restore()
        s.lamp(cv,t); ga=es(t/.35)*(1-pr(t,25.9,26.3)); s.genie(cv,t,ga)
        if t<1.0: [cv.drawCircle(540+(a-.5)*700*t,1250-600*t*b,(40+90*c)*(1-t*.4),B(P('#c9a6ff',200*(1-t)),16)) for a,b,c,_ in RP[:26]]
        # you
        th=dict(IDLE,al=(20,92),ar=(38,150),h=10)
        if t<2.6: q=dict(IDLE,al=(-120,-150),ar=(120,150),h=-6) if t<1.6 else IDLE
        elif t<5.6: q=dict(IDLE,h=2,ar=(24,30))
        elif t<7.0: q=dict(IDLE,ar=(150,172),h=-6)
        elif t<9.4: q=cheer(t,0) if t<7.6 else mix(IDLE,dict(IDLE,h=6,t=4),1)
        elif t<11.0: q=dict(IDLE,ar=(150,172),h=-6)
        elif t<13.3: q=cheer(t,0) if t<11.6 else dict(IDLE,h=8,t=5)
        elif t<16.8: q=dict(IDLE,t=8,h=14,al=(20,80),ar=(26,86))
        elif t<19.4: q=mix(th,dict(IDLE,ar=(150,176),h=-10),pr(t,17.9,18.1))
        elif t<22.0: q=dict(IDLE,ar=(150,172),h=-6)
        elif t<23.6: q=dict(IDLE,t=-3,al=(30,128),ar=(40,136),h=-4)
        elif t<26.4: q=dict(IDLE,h=10,t=5)
        else: k2=abs(math.sin(t*11)); q=dict(IDLE,t=16+8*k2,h=-10-8*k2,al=(34,96),ar=(40,100),y=-3*k2)
        _,h=person(cv,250,q,1,1.35,1345,'YOU',WH)
        # enemy
        if t<2.7: e=dict(IDLE,al=(-30,-120),ar=(30,120))
        elif t<5.6: e=dict(IDLE,t=-4,al=(30,128),ar=(40,136),h=-4) 
        elif t<7.6: e=IDLE
        elif t<9.4 or 11.6<t<17 : e=cheer(t,.7)
        elif t<23.6: e=dict(IDLE,t=-4,al=(30,128),ar=(40,136),h=-6+4*math.sin(t*3))
        else: e=mix(dict(IDLE,al=(-150,-172),ar=(150,172)),dict(IDLE,t=30,h=30,al=(10,50),ar=(18,56)),pr(t,25.6,26.3))
        _,he=person(cv,840,e,-1,1.35,1345,'YOUR ENEMY',RED,tint='#ff9a9a')
        if 6.0<t<7.0+.5: bubble(cv,300,h[1]-110,'$1 MILLION!',(t-6.0)/.15,cl((7.5-t)/.1))
        if 10.0<t<11.2: bubble(cv,300,h[1]-110,'A MANSION!',(t-10.0)/.15,cl((11.2-t)/.1))
        if 14.0<t<16.8: bubble(cv,790,he[1]-125,'THANKS, BRO!',(t-14.0)/.15,cl((16.8-t)/.1),1)
        if 17.9<t<19.4: u=bk((t-17.9)/.2); cv.save(); cv.translate(h[0]+130,h[1]-110); cv.scale(u,u); cv.drawCircle(0,0,90,B(P('#ffe14d',150),24)); cv.drawCircle(0,-6,42,P('#ffe14d')); cv.drawCircle(0,-6,42,S(OUT,7)); rect(cv,-19,32,38,30,'#c3cad8',6,6); cv.restore()
        if 19.7<t<22.0: bubble(cv,430,h[1]-115,'I WANT A $1 MILLION TAX BILL.',(t-19.7)/.15,cl((22.0-t)/.1),-1)
        if 22.2<t<23.6: bubble(cv,560,850,'...OH. OH NO.',(t-22.2)/.15,cl((23.6-t)/.1))
        if 24.4<t<26.2: bubble(cv,800,he[1]-125,'WAIT. NO. NO!',(t-24.4)/.12,cl((26.2-t)/.1),1)
        if 27.0<t<29.1: bubble(cv,h[0]+30,h[1]-110,'WORTH IT.',(t-27.0)/.15,cl((29.1-t)/.1))
        cv.restore()
        if t>5.5:
            f=es((t-5.5)/.3)*(1-pr(t,29.0,29.3)); bal=lambda a,p,m: int(m*es((t-a)/.8)*(1-es((t-s.TX-p)/.7)))
            if f>0: cv.saveLayerAlpha(None,int(255*f)); led(cv,265,500,f'${bal(7.0,0,1000000):,}',66,GR if t<24.3 else '#ff5b4d',390); led(cv,815,500,f'${bal(7.5,.25,2000000):,}',66,GR if t<24.5 else '#ff5b4d',390); cv.restore()
VID={'rewind':Rewind,'steal':Steal,'wish':Wish}
five.VID=VID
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
