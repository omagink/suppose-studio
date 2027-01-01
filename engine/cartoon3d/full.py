import sys,time,os; import film as A; from scene import *
FPS=24; S_=Matrix.Diagonal((-1,1,1,1)); TEAL=(.02,.235,.27); NAVY=(.018,.035,.10); BUR=(.26,.012,.035); sin=math.sin
CUT=dict(C=4.17,D=5.10,E=7.37,F=10.72,G=14.42,H=17.22,I=21.53,J=23.83,Z=27.67)
k1=lambda t,ks:float(keys(t,[(a,[b]) for a,b in ks])[0])
def basis(ax,zl):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); zl=np.array(zl,float); zl-=ax*zl.dot(ax); zl/=np.linalg.norm(zl); yl=np.cross(zl,ax); return Matrix([[ax[i],yl[i],zl[i]] for i in range(3)]).to_4x4()
UP=basis((.10,.30,.88),(-.12,-.88,.42))      # fist round something upright, knuckles to camera
def lagm(fn,t,g=.45):
    a,b=fn(t).to_3x3().to_euler(),fn(t-.07).to_3x3().to_euler(); z=fn(t).translation-fn(t-.07).translation; L=lambda v:max(-.09,min(.09,v)); return Matrix.Rotation(L((b.x-a.x)*g+z.z*.35),4,'X')@Matrix.Rotation(L((b.z-a.z)*g),4,'Z')@Matrix.Rotation(L((b.y-a.y)*g-z.x*.3),4,'Y')
GR={'kid':('kid','kbody','kR','kL'),'grd':('grd','gbody','gcap','gmus','gR','gL'),'own':('own','obody','oR','oL','ogls','omus'),'ped':('slab','slab2','col','plq','plq2','tx','cush'),'ban':('ban','fl','peel'),'nb':('nban','nfl','npeel'),'gb':('gban','gfl','gpeel'),'pap':('pap',),'sl':('sleeve',),'oh':('oR',)}
def vis(on):
    al=[p for ps in GR.values() for p in ps]; ok=[p for g in on for p in GR[g]]; m=lambda n,L:any(n==p or (p in('kid','grd','own','pap') and n.startswith(p)) for p in L)
    for o in D.objects:
        if m(o.name,al): o.hide_render=not m(o.name,ok)
class W2(World):
    def __init__(s,*a):
        super().__init__(*a); s.ow=Kid('own',(.27,.115,.055),1.02,(.16,.07,.025),False,1.15,(.74,.72,.69),(.70,.68,.65),dict(nc=95,per=130,L=.50,line=.98,lift=.42,curl=.35,seed=9),h=.02); s.ocl=cloth('suit',None); s.red=area('red',(0,2,8),(0,1,0),5,0,(1,.02,.01)); s.K=s.key.data.energy; s.mw=mat('owbrow',(.74,.72,.69),.6,sheen=.4)
        s.others={o.name:o.data.energy for o in D.objects if o.type=='LIGHT' and o.name!='red'}; s.sh=None
        # certificate
        pm=mat('papm',(.93,.89,.78),.7); ik=mat('papi',(.10,.05,.03),.6); F=D.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf'); s.pp=D.objects.new('papR',None); s.sc.collection.objects.link(s.pp)
        def ch(o): o.parent=s.pp
        ch(bx('papS',(0,0,0),(1.12,.012,.80),pm,.008))
        for n,c,h in(('a',(0,-.016,.70),(1.02,.004,.014)),('b',(0,-.016,-.70),(1.02,.004,.014)),('c',(-1.01,-.016,0),(.014,.004,.70)),('d',(1.01,-.016,0),(.014,.004,.70))): ch(bx('papb'+n,c,h,s.g,0))
        for tx,z,sz in(('THIS BANANA',.36,.27),('IS ART',-.10,.50)):
            q=D.curves.new('papt'+tx,'FONT'); q.body=tx; q.font=F; q.size=sz; q.align_x='CENTER'; q.align_y='CENTER'; q.extrude=.004; o=D.objects.new('papt'+tx,q); s.sc.collection.objects.link(o); o.location=(0,-.02,z); o.rotation_euler=(math.pi/2,0,0); q.materials.append(ik); ch(o)
        z=S(); z.c=(.75,.03,.04)
        for i in range(14): a=i*math.pi/7; z.ell((.17*math.cos(a),0,.17*math.sin(a)),.055,k=.02)
        z.ell((0,0,0),(.18,.05,.18),k=.03); z.ell((0,-.05,0),(.10,.03,.10),k=.01,c=(.95,.62,.15)); v,q,c=z.mesh((-.3,-.15,-.3),(.3,.15,.3),.01); o=put('papseal',v+np.array((.60,-.03,-.50),'f4'),q,c,mat('papsl',None,.45,coat=.3)); ch(o)
        # pedestal with a sign that can flip
        pedestal(s.g); s.cm=mat('velvet',None,.8,sheen=1,bump=(40,.05)); s.ped=1; s.fl=D.objects.new('flip',None); s.sc.collection.objects.link(s.fl); s.fl.location=(0,-.86,-.80); bpy.context.view_layer.update()
        t=D.curves.new('tx2','FONT'); t.body='35¢'; t.font=F; t.size=.44; t.align_x='CENTER'; t.align_y='CENTER'; t.extrude=.018; o=D.objects.new('tx2',t); s.sc.collection.objects.link(o); t.materials.append(D.materials['ink']); o.location=(0,.115,0); o.rotation_euler=(-math.pi/2,0,0); o.scale=(1,1,1)
        bx('plq3',(0,.092,0),(.84,.012,.215),D.materials['blk'],.01)
        for n in('plq','plq2','tx'): q=D.objects[n]; q.parent=s.fl; q.matrix_parent_inverse=s.fl.matrix_world.inverted()
        for n in('tx2','plq3'): D.objects[n].parent=s.fl
        GR['ped']+=('tx2','plq3')
    def light(s,r=0.,dim=0.):
        s.red.data.energy=r
        for n,e in s.others.items(): D.objects[n].data.energy=e*(1-dim)
    def owner(s,M,f,HM,wL,wR,lag=None,eL=None,eR=None,low=False):
        s.ow.pose(f,M@HM,lag); b=torso(BUR,wL,wR,eL,eR,hood=False,w=1.18); W=(.88,.87,.84)
        b.chain([(-.34,-.24,-1.60),(0,-.40,-2.55),(.34,-.24,-1.60)],[.13,.10,.13],k=.03,c=W); b.cap((0,-.30,-1.6),(0,-.38,-2.4),.24,.08,k=.03,c=W); DK=(.012,.008,.012)
        for q in(-1,1): b.chain([(q*.46,-.22,-1.62),(q*.44,-.42,-2.05),(q*.06,-.50,-2.75)],[.09,.13,.04],k=.02,c=(.10,.004,.012)); b.ell((q*.17,-.52,-1.70),(.17,.07,.11),R=rot(0,q*-14),k=.015,c=DK); 
        b.ell((0,-.55,-1.70),(.06,.06,.06),k=.01,c=DK); b.cap((0,.1,-1.5),(0,.1,-1.75),.44,.50,k=.05,c=W); s.body('obody',b,s.ocl,M,.03,-7.3 if low else -5.)
        g=S()
        for q in(-1,1):
            P=[(q*.385+.40*math.cos(a),-1.055+.10*abs(math.cos(a))*(1 if q*math.cos(a)>0 else .2),.15+.40*math.sin(a)) for a in np.linspace(0,2*np.pi,25)]; g.chain(P,[.026]*25,k=.006); g.cap((q*.80,-.95,.18),(q*1.06,.0,.10),.022,k=.01)
        g.cap((-.06,-1.08,.17),(.06,-1.08,.17),.024,k=.01); v,q,c=g.mesh((-1.2,-1.3,-.4),(1.2,.15,.7),.016); put('ogls',v,q,None,s.g,M@HM)
        mz=-.385; o=1.+.0*f.get('u',0); k=S(); k.chain([(-.58,-.78,mz+.10),(-.42,-.90,mz-.05),(-.18,-1.05,mz+.035),(0,-1.07,mz+.02),(.18,-1.05,mz+.035),(.42,-.90,mz-.05),(.58,-.78,mz+.10)],[.022,.07,.105,.08,.105,.07,.022],k=.03); v,q,c=k.mesh((-.8,-1.3,-.7),(.8,-.5,-.05),.018); put('omus',v,q,None,s.mw,M@HM)
    def lay(s,c=0): v,q,cc=cushion(c).mesh((-1.3,-1.1,-.4),(1.3,1.1,.45),.02); put('cush',v,q,cc,s.cm)
W_=[(.0,1.0),(.33,1.0)]
CH=lambda t,a=2.35:sin(t*2*math.pi*a)
def scene(w,T):
    if T<CUT['C']:
        w.light(); vis({'kid','grd','ban','ped'} if T<A.T1 else {'kid','grd','ban'}); A.frame(w,T); 
        if T<A.T1: hide('kL')
        return
    c=[x for x in 'CDEFGHIJ' if T>=CUT[x]-1e-6][-1]; t=T-CUT[c]; dur=dict(zip('CDEFGHIJ',list(CUT.values())[1:]))[c]-CUT[c]
    if w.sh!=c: w.sh=c; vis(dict(C={'grd'},D={'kid','grd','ban'},E={'own','grd','ban'},F={'kid','own','ped','nb'},G={'ped','nb'},H={'own','pap'},I={'kid','nb','oh','sl'},J={'kid','grd','nb','gb'})[c]); w.light()
    if c=='C':
        e=smooth(t,0,.16); f=dict(lu=.95,ll=.78,lz=-.05,bi=.24,bo=.08,W=.34,u=.10+.14*e,d=.12+.31*e+.02*sin(t*70),s=-.10,jaw=.7+1.25*e,pup=.55); M=RT(3.15,7.2,1.75); hm=lambda t:RX(-10*smooth(t,0,.2))@RY(3.2*sin(t*48))@RZ(5*sin(t*31))
        w.guard(M@RT(.03*sin(t*55),0,0),f,hm(t)); r=.5+.5*sin(t*13); w.light(2600*r,.35*r); a=3.15; cam((a-.5,-.6+1.1*smooth(t,0,.9),1.0),(a+.02,7.0,1.35),47,roll=3*sin(t*3),focus=(a,6.2,1.8),f=2.2); return
    if c=='D':
        hm=lambda t:RT(0,0,.0)@RZ(k1(t,[(0,-2),(.75,-2),(.95,9),(1.35,9),(1.55,-11),(2.2,-11)]))@RX(2); lx=k1(t,[(0,0),(.62,0),(.74,.40),(1.32,.40),(1.45,-.42)]); ch=CH(t-1.62,2.6) if t>1.62 else 0
        w.kid.pose(dict(lu=.84,ll=.62,lx=lx,lz=.02,bi=.20,bo=.12,W=.20,u=0,d=0,s=.05,jaw=.25+.35*ch,cl=1.05+.1*ch,cr=.95-.1*ch,cs=.1,pk=.35,pup=.8),hm(t),lagm(hm,t))
        ax=np.array((.10,.30,.88)); R=UP; H=RT(-.42,-1.55,-2.10)@R; BM=RT(.32,0,0)@RX(180); wr=H@Vector((-.62,.95,.05)); B=RT(0,.05,0); w.body('kbody',torso(TEAL,(1.12,.05,-4.7),tuple(B.inverted()@wr)),w.cl,B); puth('kR',1.,H,w.kid.sk,w.kid.ms,(-.62,.95,.05)); w.banana(H@BM,1,1)
        w.guard(RT(3.15+.04*sin(t*50),7.2,1.75)@RZ(-14),dict(lu=.95,ll=.72,lx=-.15,lz=-.15,bi=.22,bo=.06,W=.32,u=.22,d=.48+.05*sin(t*50),s=-.12,jaw=1.6,pup=.6),RX(-6)@RY(3*sin(t*44)))
        r=max(0,sin(t*2*math.pi*1.55+.5)); w.light(3300*r,.18+.42*r); cam((-.15+.25*t/2.3,-6.9+.5*t/2.3,-.45),(.42,0,-.58),42,focus=(0,-.85,0),f=1.7); return
    if c=='E':
        en=smooth(t,0,.72); la=smooth(t,2.02,2.25); B=RT(3.6*(1-en),0,.09*abs(sin(t*9.5))*(1-smooth(t,.6,.8))); b=.07*abs(sin((t-2.0)*2*math.pi*2.3))*la
        dn=smooth(t,.85,1.05)*(1-la); hm=lambda t:RT(0,0,.07*abs(sin((t-2.0)*2*math.pi*2.3))*smooth(t,2.02,2.25))@RZ(k1(t,[(0,-22),(.6,-14),(.85,-6),(1.05,10),(2.0,10),(2.25,0)]))@RX(k1(t,[(0,0),(.85,0),(1.08,16),(1.95,18),(2.3,-13)])+4*la*sin(t*2*math.pi*4.6))@RY(k1(t,[(.8,0),(1.1,6),(2,6),(2.4,-4)]))
        lf=la; f=dict(lu=.60+.16*dn*smooth(t,1.35,1.55)-.57*lf,ll=.46*(1-lf)+.04,lx=-.30*(1-smooth(t,.6,.9))-.22*dn,lz=-.42*dn,bi=.06+.18*smooth(t,1.3,1.5),bo=.04+.12*smooth(t,1.3,1.5),W=.24+.18*lf,u=.02+.05*lf if lf>.05 else 0,d=(.05+.34*lf*(.75+.25*sin(t*2*math.pi*4.6))) if lf>.05 else 0,s=.25+.45*lf,jaw=.9*lf,cs=.8*lf)
        w.owner(B,f,hm(t),(1.75,.1,-3.6),tuple((RT(-.50,-1.50,-1.95+.35*dn+.3*la)@UP)@Vector((-.62,.95,.05))),lagm(hm,t)); H=B@RT(-.50,-1.50,-1.95+.35*dn+.3*la)@UP@RX(6*sin(t*11)*la); puth('oR',1.,H,w.ow.sk,w.ow.ms,(-.62,.95,.05)); hide('oL'); w.banana(H@RT(.32,0,0)@RX(180),1,1,.8*sin(t*13)*(1-en)+.7*la*sin(t*14),flesh=False)
        w.guard(RT(-2.35,7.2,1.75)@RZ(16),dict(lu=.9,ll=.7,lx=.25,bi=.2,bo=.05,W=.26,u=.05+.1*(1-la),d=.10+.22*(1-la),s=-.25,jaw=.8,pup=.7),RY(2*sin(t*6)))
        cam((.15-.2*t/3.3,-7.6+.75*smooth(t,0,3.3),-.35),(-.05,0,-.50),42,focus=(0,-.85,0),f=1.7); return
    if c=='F':
        KP=RT(-1.22,2.2,1.42); OP=RT(1.12,2.9,2.72); zz=[(0,(.55,1.15,-.55)),(.30,(.55,1.15,-.45)),(.80,(.34,.35,1.22)),(1.50,(.32,.30,1.30)),(1.95,(.22,.10,1.18)),(2.45,(0,0,.47)),(3.0,(0,0,.43))]; g=k1(t,[(2.95,1),(3.12,.35)]); P=keys(t,zz); up=smooth(t,3.08,3.5); wob=k1(t,[(.8,0),(1.0,1),(1.35,-1),(1.6,0)])
        BMh=RT(*P)@RY(9*wob)@RX(-8*(1-smooth(t,2.1,2.5))); H=BMh if t<3.0 else RT(P[0]+.25*up,P[1]+.45*up,P[2]+.55*up)
        w.banana(BMh if t<3.0 else RT(0,0,.43),0,0,n='n'); w.lay(math.exp(-5*max(0,t-2.45))*(t>2.45))
        ob=lambda t:keys(t,zz) if t<3.0 else keys(3.,zz)
        def look(h,p): d=np.array(p)-np.array(h); return math.degrees(math.atan2(d[0],-d[1])),math.degrees(math.atan2(d[2],-d[1]))
        bp=ob(t)+np.array((0,-1.2,0)); 
        def hk(t): b=ob(t-.06)+np.array((0,-1.6,0)); y,p=look((-1.22,2.2,1.42),b); return RZ(max(-24,min(24,y*.5)))@RX(max(-16,min(16,-p*.40)))
        def ho(t):
            b=ob(t)+np.array((0,-1.6,0)); y,p=look((1.12,2.9,2.72),b); e=smooth(t,3.05,3.3); return RZ(max(-24,min(24,y*.45))*(1-e)+-8*e)@RX(max(-20,min(20,-p*.5))*(1-e)+2*e)
        y,p=look((-1.22,2.2,1.42),bp); wow=smooth(t,.55,.8); w.kid.pose(dict(lu=.70+.18*wow,ll=.52,lx=math.radians(max(-26,min(26,y*.5))),lz=math.radians(max(-24,min(24,p*.6))),bi=.10+.12*wow,bo=.06+.08*wow,W=.24,u=.02+.09*wow,d=.05+.18*wow,s=.1+.2*smooth(t,3,3.3),jaw=.2+.4*wow,cs=.3),KP@hk(t),lagm(hk,t))
        B=KP@RT(0,.05,0); w.body('kbody',torso(TEAL,(1.12,.3,-4.6),(-1.2,.3,-4.6)),w.cl,B); hide('kR'); hide('kL')
        y,p=look((1.12,2.9,2.72),bp); sm=smooth(t,3.0,3.25); w.owner(OP,dict(lu=.58-.10*sm,ll=.42,lx=math.radians(max(-26,min(26,y*.5)))*(1-sm),lz=math.radians(max(-26,min(24,p*.55)))*(1-sm),bi=.06+.1*sm,bo=.06+.12*sm,W=.34+.08*sm,u=.02+.02*sm,d=.08+.18*sm,s=.65+.15*sm,jaw=.2+.4*sm,cs=.8+.3*sm),ho(t),(1.7,.1,-3.9),tuple(OP.inverted()@(H@Vector((-.10,1.12,.35)))),lagm(ho,t),low=True); puth('oR',g if t>2.9 else 1.,H,w.ow.sk,w.ow.ms,(-.10,1.12,.35)); hide('oL')
        e=smooth(t,0,3.7); cam((.35-.3*e,-8.6+.6*e,.55),(.02,.6,1.05-.05*e),43,focus=(0,.9,1.3),f=1.9); w.fl.rotation_euler=(0,0,0); w.fl.location=(0,-.86,-.80); return
    if c=='G':
        w.banana(RT(0,0,.43)@RY(2.2*math.exp(-3*t)*sin(t*16)),0,0,n='n'); w.lay(); a=smooth(t,1.42,1.72); ov=8*math.exp(-9*max(0,t-1.72))*sin((t-1.72)*34)*(t>1.72); w.fl.rotation_euler=(math.radians(180*a+ov),0,0); w.fl.location=(0,-.86-.42*sin(math.pi*a)-.09*a,-.80)
        e=smooth(t,0,2.8); pu=smooth(t,1.35,1.75); cam((.7-.75*e,-6.7+.75*pu+.2*e,.75-.35*pu),(0,0,-.12-.25*pu),44,focus=(0,-.5,.3) if t<1.3 else (0,-.95,-.5),f=2.4); return
    if c=='H':
        ra=smooth(t,1.15,1.72); bo=k1(t,[(3.0,0),(3.15,1),(3.3,0),(3.45,.0)]); fw=smooth(t,2.95,3.2)
        hm=lambda t:RT(0,0,.03*sin(t*3))@RZ(k1(t,[(0,-9),(.9,-5),(1.7,7),(2.9,5),(3.2,-3)]))@RX(k1(t,[(0,2),(.5,-3),(1.0,3),(1.4,9),(1.8,2),(3.0,-2),(3.2,5),(3.5,0)]))@RY(k1(t,[(0,-4),(1.6,5),(3.1,-5),(4,-3)]))
        dn=smooth(t,1.25,1.45)*(1-smooth(t,1.95,2.2)); f=dict(lu=.56+.14*bo+.10*dn,ll=.42,lx=.08*dn,lz=-.38*dn,bi=.06+.16*bo+.05*ra,bo=.08+.16*bo+.04*ra,W=.34+.06*ra,u=.02+.03*bo,d=.07+.13*ra+.10*bo,s=.6+.15*ra,jaw=.2+.3*ra+.4*bo,cs=.7+.4*ra)
        z=-3.9+2.02*ra; P=RT(0,-1.35-.22*fw,z+.05*bo)@RZ(2*sin(t*2.2))@RY(3.5*sin(t*5)*(1-ra)+2.5*bo)@RX(-7); w.pp.matrix_world=P; HB_=RT(-1.10,-.02,-.30)@basis((0,0,1),(0,-1,0)); ar=(-.80,.80,.10); H=P@HB_; H2=P@S_@HB_@S_
        puth('oR',1.,H,w.ow.sk,w.ow.ms,ar,.085); puth('oL',1.,H2,w.ow.sk,w.ow.ms,ar,.085,True); wR=H@Vector(ar); wL=P@S_@HB_@Vector(ar); w.owner(RT(),f,hm(t),tuple(wL),tuple(wR),lagm(hm,t),(1.75,.25,-3.2),(-1.75,.25,-3.2))
        e=smooth(t,0,4.3); cam((.25-.35*e,-7.9+.7*e,-.55),(0,0,-.72),42,focus=(0,-1.0,-.2),f=2.2); return
    if c=='I':
        inn=smooth(t,.12,.62); gb=smooth(t,1.25,1.6); Bp=np.array((2.6,-1.55,-1.55))*(1-inn)+np.array((.66,-1.62,-1.85))*inn; HB_=basis((-.12,.10,.95),(.1,-.95,.1)); H=RT(*Bp)@HB_; Hm=RT(*Bp)@S_@HB_@S_
        lx=k1(t,[(0,.1),(.18,.40),(.6,.24),(1.5,.20),(1.75,0)]); joy=smooth(t,.45,.75); big=smooth(t,1.55,1.8)
        hm=lambda t:RT(0,0,.05*abs(sin((t-1.6)*8))*(t>1.6))@RZ(k1(t,[(0,0),(.25,13),(1.4,9),(1.75,-3)]))@RX(k1(t,[(0,0),(.6,8),(1.4,6),(1.75,-4)]))@RY(k1(t,[(1.5,0),(1.8,6),(2.3,3)]))
        w.kid.pose(dict(lu=(.66+.20*joy)*(1-big)+.03*big if big<.9 else .03,ll=.50*(1-big)+.04,lx=lx,lz=-.20*(1-big)*inn,bi=.10+.14*joy,bo=.06+.12*joy,W=.22+.20*joy,u=.015+.055*joy,d=.03+.14*joy+.12*big,s=.2+.5*joy,jaw=.25*joy+.3*big,cs=.3+.6*joy,pup=1+.18*joy),hm(t),lagm(hm,t))
        ar=(-.80,.80,.10); puth('oR',1.,Hm,w.ow.sk,w.ow.ms,ar,.2,True); bM=Hm@RT(-.12,0,0)@RX(180)@RY(180) if False else H@RT(-.12,0,0)@RX(180); w.banana(bM,0,0,n='n'); wr=RT(*Bp)@S_@HB_@Vector(ar); el=np.array(wr)+np.array((1.6,.9,-.5)); q=S(); q.c=BUR; q.cap(tuple(np.array(wr)-(el-np.array(wr))*.06),tuple(el),.29,.40,k=.05); q.cap(tuple(np.array(wr)-(el-np.array(wr))*.10),tuple(np.array(wr)+(el-np.array(wr))*.02),.27,k=.02,c=(.88,.87,.84)); v,qf,cc=q.mesh((-.6,-2.6,-3.4),(4.4,1.2,0),.025); put('sleeve',v,qf,cc,w.ocl)
        hp=np.array((-1.25,-1.15,-3.3))*(1-gb)+np.array(bM@Vector(arc(.13)))*gb; Hk=RT(*hp)@basis((.45*(1-gb)+.05,.05,.9),(0,-1,.1)); wa=(-.45,1.0,-.1); wrk=Hk@Vector(wa); B=RT(0,.05,0); w.body('kbody',torso(TEAL,(1.12,.05,-4.7),tuple(B.inverted()@wrk)),w.cl,B); puth('kR',.55+.45*gb,Hk,w.kid.sk,w.kid.ms,wa); hide('kL')
        e=smooth(t,0,2.3); cam((-.05,-7.3+.5*e,-.5),(.18,0,-.62),42,focus=(0,-.9,0),f=2.0); return
    if c=='J':
        lk=k1(t,[(0,0),(1.55,0),(1.72,1),(2.75,1),(2.92,0)]); hm=lambda t:RT(0,0,.015*sin(t*4))@RZ(k1(t,[(0,-3),(1.55,-3),(1.85,24),(2.75,22),(3.0,-4)]))@RX(k1(t,[(0,0),(1.8,3),(3.,2),(3.2,-3)]))@RY(k1(t,[(2.8,0),(3.1,6)])); en=smooth(t,2.95,3.2); ch=CH(t,2.1)*(1-smooth(t,1.45,1.6))
        w.kid.pose(dict(lu=.60+.12*lk-.10*en,ll=.46,lx=.42*lk,lz=.10*lk,bi=.08+.12*lk+.08*en,bo=.06+.08*lk+.16*en,W=.25+.10*en,u=0,d=0,s=.35+.45*en,jaw=(.3+.35*ch)*(1-lk),cl=.55*(1-en),cr=.4*(1-en)-.12*ch,cs=.3+.4*en),hm(t),lagm(hm,t))
        H=RT(-.42,-1.55,-2.05)@UP; wa=(-.62,.95,.05); B=RT(0,.05,0); w.body('kbody',torso(TEAL,(1.12,.05,-4.7),tuple(B.inverted()@(H@Vector(wa)))),w.cl,B); puth('kR',1.,H,w.kid.sk,w.kid.ms,wa); hide('kL'); w.banana(H@RT(.32,0,0)@RX(180),1,1 if t>-1 else 0,.3*sin(t*5),n='n')
        # guard sneaks a bite, then freezes when caught
        M=RT(3.75,7.2,1.75)@RZ(-14); bt=.78; g=k1(t,[(0,0),(.12,0),(.55,1),(bt+.06,1),(1.15,.25)]); lo=np.array((-.35,-1.55,-1.75)); ax=np.array((.10,.46,.88)); R=basis(ax,(-.12,-.88,.42)); BM=RT(.32,0,0)@RX(180); bi=t>=bt; tip=(R@BM)@Vector(arc(.80 if bi else .93)); p=lo+(np.array((0,-.80,-.46))-lo)*g; HG=RT(*(p-np.array(tip)*(1 if g>.0 else 1)))@R; caught=smooth(t,1.78,1.9)
        op=k1(t,[(.15,0),(.45,1),(.66,1),(bt,.25)]) if t<bt else 0; cg=CH(t-.9,2.6)*(t>.95)*(1-caught)
        f=dict(lu=.55+.38*caught,ll=.42+.3*caught,lx=(-.38 if t<.5 else .30)*(1-caught) if t<bt else -.34*caught,lz=0 if t<bt else -.08*caught,bi=.05+.2*caught,bo=.03+.12*caught,W=.26 if t<bt else .19,u=.18*op,d=.30*op,s=-.05,jaw=op if t<bt else .3+.3*cg,cl=(t>=bt)*(.95+.12*cg),cr=(t>=bt)*(.8-.12*cg),pk=.2*(t>=bt),pup=1-.45*caught)
        gu=lambda t:RX(0)@RZ(k1(t,[(0,-14),(.4,12),(.7,0),(1.8,0),(1.95,-6)])); w.gsneak(M,f,gu(t),HG,wa); w.banana(M@HG@BM,1,int(bi),.3*sin(t*9),n='g')
        e=smooth(t,0,3.8); rk=smooth(t,1.55,1.95)*(1-smooth(t,2.75,3.0)); d=np.array((0,-.85,0))*(1-rk)+np.array((3.4,6.3,1.6))*rk; cam((-.15,-7.2+.35*e,-.40),(.80,0,-.50),40,focus=tuple(d),f=1.8); return
def gsneak(s,M,f,HM,HG,wa):
    g0=globals()['puth']; s.guard.__func__; import scene as sc
    orig=sc.torso; op=sc.puth
    def t2(col,wL,wR,eL=None,eR=None,hood=True,w=1.,string=False): return orig(col,(1.45,.15,-3.7),tuple(HG@Vector(wa)),None,None,hood,w)
    sc.torso=t2; sc.puth=lambda *a,**k:None
    try: s.guard(M,f,HM)
    finally: sc.torso=orig; sc.puth=op
    puth('gR',1.,M@HG,s.gd.sk,s.gd.ms,wa); hide('gL')
W2.gsneak=gsneak
if __name__=='__main__':
    Wd,Hd,sp=map(int,sys.argv[1].split(',')); out=sys.argv[2]; L=sys.argv[3]; still='.' in L
    fr=[round(float(x)*FPS) for x in L.split(',')] if still else [i for r in L.split(',') for i in range(*map(int,r.split(':')))]; w=W2(Wd,Hd,sp)
    for i in fr:
        p=f'{out}{i:04d}.png'
        if os.path.exists(p) and not still: continue
        t=time.time(); scene(w,i/FPS+1e-4); a=time.time(); shot(out+f'tmp_{i:04d}.png'); os.replace(out+f'tmp_{i:04d}.png',p); print('F',i,round(a-t,1),round(time.time()-a,1),flush=True)
