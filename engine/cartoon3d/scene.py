from stage import *
RT=lambda x=0,y=0,z=0:Matrix.Translation((x,y,z))
RX=lambda a:Matrix.Rotation(math.radians(a),4,'X'); RY=lambda a:Matrix.Rotation(math.radians(a),4,'Y'); RZ=lambda a:Matrix.Rotation(math.radians(a),4,'Z')
def img(n,seed):
    R=np.random.RandomState(seed); h,w=256,200; y,x=np.mgrid[0:h,0:w]/float(w); pal=np.array([(.85,.20,.12),(.95,.66,.12),(.08,.34,.52),(.93,.86,.72),(.12,.45,.38),(.55,.16,.34)]); R.shuffle(pal); a=np.ones((h,w,4),'f4'); a[...,:3]=pal[0]
    for i in range(9):
        c=pal[R.randint(1,6)]; cx,cy,r=R.rand(),R.rand()*1.28,.08+.28*R.rand(); m=((x-cx)**2+(y-cy)**2<r*r) if i%3 else (np.abs((x-cx)*np.cos(i)+(y-cy)*np.sin(i))<r*.3); a[m,:3]=c
    I=D.images.new(n,w,h); I.pixels.foreach_set(a.ravel()); return I
def painting(n,x,z,y,w,h,seed,gold):
    bx(n+'f',(x,y,z),(w+.28,.10,h+.28),gold,.06); m=mat(n,(1,1,1),.6); t=m.node_tree; T=t.nodes.new('ShaderNodeTexImage'); T.image=img(n,seed); t.links.new(T.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    bpy.ops.mesh.primitive_plane_add(size=2,location=(x,y-.13,z),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.scale=(w,h,1); o.data.materials.append(m)
def set_(wy=11.,fl=-5.2):
    g=mat('gold',(.90,.55,.16),.22,metal=1); wall=mat('wall',(.80,.66,.47),.85,bump=(6,.05)); wood=mat('wood',(.34,.15,.065),.32,coat=.3); dark=mat('dw',(.20,.085,.04),.4,coat=.2)
    bx('wall',(0,wy+.2,2),(16,.2,9),wall,0); bx('wains',(0,wy-.05,fl+1.5),(16,.12,1.5),dark,0); bx('rail',(0,wy-.12,fl+3.05),(16,.16,.10),g,.04)
    for i in range(26): bx(f'pl{i}',(-13+i*1.04,3,fl-.1),(.505,11,.1),wood,.015)
    painting('p1',-3.6,2.6,wy-.05,1.5,1.9,3,g); painting('p2',1.0,3.0,wy-.05,1.3,1.6,8,g); painting('p3',5.2,2.6,wy-.05,1.5,1.9,5,g)
    for x in(-3.6,1.0,5.2): area(f'pic{x}',(x,wy-1.6,6.2),(x,wy,2.4),1.2,260,(1,.80,.52))
    return g
def cushion(squash=0):
    s=S(); s.c=(.52,.012,.03); s.ell((0,0,.02),(1.02,.86,.24-.03*squash),k=.05); s.box((0,0,-.02),(.92,.76,.12),.10,k=.12)
    for a in(-1,1):
        for b in(-1,1): s.cap((a*.8,b*.64,-.02),(a*1.02,b*.84,-.02),.12,.05,k=.12); s.ell((a*1.05,b*.87,-.03),.075,k=.01,c=(.90,.52,.10))
    s.ell((0,0,.30),(.95,.24,.12),op=1,k=.12); return s
def pedestal(g,gz=0):
    m=mat('marble',(.86,.84,.80),.25,.1,(1,1,1),.1,coat=.3); bx('slab',(0,0,-.28),(1.18,1.0,.11),m,.05); bx('slab2',(0,0,-.43),(1.08,.90,.05),g,.03); bx('col',(0,0,-2.9),(.98,.80,2.45),m,.05)
    bx('plq',(0,-.83,-.80),(.90,.05,.27),g,.03); bx('plq2',(0,-.885,-.80),(.84,.012,.215),mat('blk',(.012,.010,.012),.25,coat=.5),.01); f=D.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf'); t=D.curves.new('tx','FONT'); t.body='$6,000,000'; t.font=f; t.size=.36; t.align_x='CENTER'; t.align_y='CENTER'; t.extrude=.018; o=D.objects.new('tx',t); bpy.context.scene.collection.objects.link(o); o.location=(0,-.90,-.80); o.rotation_euler=(math.pi/2,0,0); t.materials.append(mat('ink',(1,.72,.22),.4,emit=.75))
    return m
def cloth(n,col): return mat(n,col,.85,sheen=.5,bump=(26,.16,.85,.55))
def torso(col,wrL,wrR,elL=None,elR=None,hood=True,w=1.,string=False):
    """in kid space (head centre = 0). wr* = wrist points; returns cloth solid"""
    s=S(); s.c=col; s.ell((0,.38,-2.75),(.92*w,.62,1.15),k=.2); s.cap((0,.38,-3.1),(0,.38,-7.2),.70*w,.62*w,k=.4); s.cap((-.62*w,.36,-1.92),(.62*w,.36,-1.92),.36,k=.25)
    if hood:
        P=[(.60*np.sin(a),.26-.50*np.cos(a),-1.40+.16*-np.cos(a)) for a in np.linspace(0,2*np.pi,15)]; s.chain(P,[.17]*15,k=.05); s.ell((0,.95,-1.55),(.60,.34,.44),k=.12)
    for q,W,E in((-1,wrR,elR),(1,wrL,elL)):
        sh=np.array((q*.80*w,.36,-2.0)); W=np.array(W,float); m=(sh+W)/2; ln=np.linalg.norm(W-sh); E=np.array(E) if E is not None else m+np.array((q*.45,.1,-.55))*max(0,1.-(ln/2.9)**2)
        s.chain([sh,E,W],[.37,.31,.27],k=.12); d=(W-E)/np.linalg.norm(W-E); s.cap(W-d*.10,W+d*.10,.285,k=.03,c=tuple(np.multiply(col,.72)))
        for u in(.35,.62,.85): p=E+(W-E)*u; s.cap(p-np.array((.2,0,.03)),p+np.array((.2,0,.05)),.27,.27,k=.10)
    if string and hood:
        for q in(-1,1): s.chain([(q*.17,-.36,-1.55),(q*.20,-.42,-1.9),(q*.17,-.40,-2.25)],[.028]*3,k=.01,c=(.92,.90,.85)); s.ell((q*.17,-.40,-2.29),(.04,.04,.07),k=.01,c=(.92,.90,.85))
    return s
HB=((-.95,-.7,-1.0),(.9,1.6,.75))
def puth(n,c,H,sk,m,arm,R=.20,mir=False):
    v,f,cc=hand(c,R,sk,arm).mesh((-.75,-.75,-1.3),(.95,1.75,.75),.0165)
    if mir: v=v*np.array((-1,1,1),'f4'); f=f[:,::-1]
    put(n,v,f,cc,m,H)
class World:
    def __init__(s,w,h,sp):
        s.sc=reset(w,h,sp); s.g=set_(); s.kid=Kid('kid'); s.cl=cloth('hood',None); s.bm=mat('ban',None,.36,.12,(1,.7,.1),.08,coat=.25,bump=(9,.06)); s.fm=mat('flesh',None,.5,.35,(1,.8,.4),.12)
        s.gd=Kid('grd',(.62,.31,.19),1.10,(.20,.09,.03),False,1.35,(.035,.018,.010),(.035,.02,.015),dict(nc=70,per=60,L=.26,line=.85,lift=.35,seed=5,rad=.011),h=.03); s.ucl=cloth('uni',None)
        s.key=area('key',(-5.2,-5.5,6.5),(0,.5,0),3.4,1250,(1,.88,.70)); area('fill',(6,-5.5,1),(0,0,0),5,260,(.72,.85,1)); area('rim',(3.4,5.4,5),(0,1.0,.6),2.4,1100,(1,.80,.55)); area('rim2',(-4.4,4.4,2.5),(0,1,.5),2,420,(.70,.85,1))
        s.ped=None
    def banana(s,M,pl,bite,sway=0,n='',flesh=True):
        b,f=banana(pl,bite); v,q,c=b.mesh((-1.6,-1.3,-1.3),(1.5,1.3,1.5),.0125); put(n+'ban',v,q,c,s.bm,M)
        if f: v,q,c=f.mesh((-.6,-.4,-.4),(1.5,.4,.9),.014); put(n+'fl',v,q,c,s.fm,M)
        if f: v,q,c=peel(0,sway); put(n+'peel',v,q,c,s.bm,M)
        hide(n+'fl',not(f and flesh)); hide(n+'peel',not f); hide(n+'ban',False)
    def body(s,n,sld,m,M,h=.028,lo=-5.): v,q,c=sld.mesh((-2.9,-2.6,lo),(2.9,2.6,1.6),h); put(n,v,q,c,m,M)
    def guard(s,M,f,HM=None):
        s.gd.pose(f,M@(HM or Matrix())); u=(.018,.035,.10)
        b=torso(u,(1.28,-.10,.10),(-1.28,-.10,.10),(1.95,.1,-1.15),(-1.95,.1,-1.15),hood=False,w=1.25); b.chain([(-.30,-.28,-1.62),(0,-.42,-1.95),(.30,-.28,-1.62)],[.08]*3,k=.02,c=(.85,.86,.9)); b.cap((0,-.46,-1.95),(0,-.42,-2.8),.07,.11,k=.02,c=(.5,.02,.03)); b.ell((.45,-.36,-2.35),(.12,.06,.14),k=.01,c=(.95,.62,.12)); b.ell((-.42,-.05,-6.92),(.40,.72,.26),k=.05,c=(.012,.01,.012)); b.ell((.42,-.05,-6.92),(.40,.72,.26),k=.05,c=(.012,.01,.012)); b.box((0,.38,-6.0),(.07,1.5,1.5),.05,op=1,k=.10); b.cap((0,.38,-3.55),(0,.38,-3.62),.86,k=.02,c=(.02,.015,.012)); s.body('gbody',b,s.ucl,M,.045,-7.1)
        c=S(); c.c=u; c.ell((0,.05,1.12),(1.16,1.16,.34),k=.1); c.ell((0,.0,.88),(1.10,1.10,.17),k=.08,c=(.01,.012,.03)); c.ell((0,-.98,.80),(.62,.42,.07),R=rot(14),k=.03,c=(.01,.01,.015)); c.ell((0,-1.08,1.10),(.13,.07,.15),k=.01,c=(.95,.62,.12)); v,q,cc=c.mesh((-1.4,-1.7,.4),(1.4,1.4,1.7),.03); put('gcap',v,q,cc,s.ucl,M@(HM or Matrix()))
        k=S(); mz=-.40; k.chain([(-.36,-.90,mz-.03),(-.16,-1.04,mz+.05),(0,-1.06,mz+.03),(.16,-1.04,mz+.05),(.36,-.90,mz-.03)],[.03,.085,.07,.085,.03],k=.03); v,q,cc=k.mesh((-.6,-1.3,-.7),(.6,-.6,-.1),.02); put('gmus',v,q,None,s.gd.mb,M@(HM or Matrix()))
        for q,nm in((-1,'gR'),(1,'gL')): puth(nm,.62,M@(HM or Matrix())@RT(q*1.24,-.18,.12)@(RY(q*8))@RX(-62)@RZ(q*-34),s.gd.sk,s.gd.ms,(q*-.0,1.0,.05),.30,q<0)
