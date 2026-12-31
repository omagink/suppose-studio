import numpy as np
from sdf import *
SK=(.84,.45,.29); LIP=(.72,.24,.21); IN=(.20,.02,.025)
# expression numbers: open(upper,lower lid) look(x,z) brow(inner,outer height) mouth(W,up,down,smile) jaw cheekL cheekR squash
F0=dict(lu=.62,ll=.50,lx=0,lz=0,bi=.04,bo=0,W=.30,u=.0,d=.0,s=.25,jaw=0,cl=0,cr=0,cs=0,pk=0,pup=1.)
def head(f,skin=SK,wide=1.,fr=True,nose=1.):
    """returns skin solid, eye centres, brow/lash solid, teeth solid, tongue solid"""
    f={**F0,**f}; s=S(); s.c=skin; J=f['jaw']; w=wide
    s.ell((0,.10,.28),(1.0*w,1.02,.98)); s.ell((0,-.30,-.18),(.84*w,.66,.72),k=.25)
    ck=f['cs']
    for q,b in((-1,f['cr']),(1,f['cl'])):
        s.ell((q*(.44+.10*b)*w,-.52-.05*b,-.33+.07*ck),(.38+.10*b,.38+.09*b,.33+.09*b),k=.28)
        s.ell((q*1.0*w,.12,-.06),(.13,.22,.27),R=rot(0,q*12,q*-24),k=.07); s.ell((q*1.10*w,.04,-.05),(.07,.12,.17),R=rot(0,q*12,q*-24),op=1,k=.06,c=tuple(np.multiply(skin,(.92,.68,.62))))
    s.ell((0,-.48,-.66-.16*J),(.42*w,.40,.27),k=.24)
    s.cap((0,.22,-.6),(0,.30,-1.75),.33,.37,k=.16)
    s.cap((0,-.92,.10),(0,-1.04,-.12),.055,.09,k=.14); s.ell((0,-1.07,-.15),(.155*nose,.14*nose,.125*nose),k=.05,c=tuple(np.multiply(skin,(1.0,.84,.80))))
    for q in(-1,1): s.ell((q*.115*nose,-1.0,-.17),(.075,.08,.07),k=.05)
    E=[]; 
    for q in(-1,1): s.ell((q*.375,-.90,.17),(.33,.14,.33),op=1,k=.20)
    base=s.arr().copy()
    for q in(-1,1):
        e=(q*.37,-.565,.15); E.append(e); s.ell(e,.385,k=.13)
    # lips follow the face surface
    b=S(); b.p=list(base); mz=-.50-.05*J; W=f['W']; fr_=lambda x,z:(b.front(x,z) or -.6)
    up=[];lo=[]
    for u in np.linspace(-1,1,9):
        x=u*W; e=np.sqrt(max(0,1-u*u)); zc=mz+f['s']*(x*x-.0*W*W); cl_=.6 if f['u']+f['d']<.02 else 1.; zu=zc+f['u']*e+.028*cl_; zl=zc-f['d']*e-.034*cl_
        pk=f['pk']*.14*(1-u*u); up.append((x,fr_(x,zu)-.0-pk,zu)); lo.append((x,fr_(x,zl)+.0-pk,zl))
    lc=tuple(np.multiply(skin,(.93,.62,.60)))
    ru=[.022+.034*(1-abs(u)**2) for u in np.linspace(-1,1,9)]; rl=[.022+.050*(1-abs(u)**2) for u in np.linspace(-1,1,9)]
    s.chain(up,ru,k=.035,c=lc); s.chain(lo,rl,k=.035,c=lc)
    yc=np.mean([p[1] for p in up[3:6]]+[p[1] for p in lo[3:6]])
    if f['u']+f['d']<.02:
        q=[]
        for u in np.linspace(-1,1,19):
            x=u*W*1.02; z=mz+f['s']*x*x-.004; q.append((x,(s.front(x,z) or yc)-.004,z))
        Y=np.array([p[1] for p in q]); Y[1:-1]=(Y[:-2]+2*Y[1:-1]+Y[2:])/4; s.chain([(p[0],y,p[2]) for p,y in zip(q,Y)],[.006]+[.017]*17+[.006],op=1,k=.014,c=tuple(np.multiply(skin,(.40,.14,.13))))
    else: s.mouth((0,yc+.18,mz),W*.97,f['u']+.007,f['d']+.007,f['s'],.52,k=.022,c=IN)
    for q,e in zip((-1,1),E):
        if f['lu']>.07: s.eye(e,.80,max(f['lu'],.02),max(f['ll'],.02),-.02 if f['lu']>.1 else -.22,q*-.06,k=.035,c=tuple(np.multiply(skin,(.86,.55,.52))))
    # brows + lashes
    B=S()
    for q,e in zip((-1,1),E):
        pts=[]
        for u in np.linspace(0,1,6):
            x=q*(.14+.50*u); z=.53+(f['bi']+.09)*(1-u)+(f['bo']-.06)*u+.13*np.sin(np.pi*(u*.8+.1))-.03; pts.append((x,(b.front(x,z) or -.7)-.02,z))
        B.chain(pts,[.042,.062,.064,.056,.044,.02],k=.03,c=(1,0,0),n=(0,1,0),sq=1.5)
        L=[]
        for a in np.linspace(-1,1,17):
            U=.80*a; V=max(f['lu'],.02)*np.sqrt(max(0,1-a*a))+(-.02 if f['lu']>.1 else -.26+.17*(1-a*a))+q*-.06*U; v=np.array([np.tan(U),-1,np.tan(V)]); v/=np.linalg.norm(v); L.append(np.array(e)+v*.398)
        B.chain(L,[.010]+[.019]*15+[.010],k=.02,c=(0,1,0))
    T=S(); G=S(); T.c=(.97,.95,.90)
    if f['u']+f['d']>.05:
        top=mz+f['u']
        for i in range(-4,5):
            a=i*.105; y=yc+.13+a*a*.75; T.box((a,y,top-.03+f['s']*a*a),(.060,.035,.105-.002*abs(i)),.022,R=rot(0,0,np.degrees(a)*1.3),k=.022)
        T.chain([(-.42,yc+.28,top+.07),(0,yc+.16,top+.07),(.42,yc+.28,top+.07)],[.06]*3,k=.02,c=(.75,.25,.26))
        G.ell((0,yc+.40,mz-f['d']+.03),(.27,.34,.10),R=rot(-8),c=(.80,.28,.29)); G.cap((0,yc+.12,mz-f['d']+.13),(0,yc+.5,mz-f['d']+.12),.018,op=1,k=.05,c=(.7,.2,.22))
    return s,E,B,T,G,b
def tint(v,c,skin,fr=True,seed=4):
    """cheek and nose blush, freckles"""
    x,y,z=v.T; m=np.clip((c[:,1]/(c[:,0]+1e-6)-.42)/.12,0,1)
    a=.50*np.exp(-(((np.abs(x)-.55)/.24)**2+((z+.24)/.19)**2))*(y<-.1)+.25*np.exp(-((x/.2)**2+((z+.14)/.16)**2))*(y<-.8); a+=.3*(np.abs(x)>.95)
    t=np.array((.90,.27,.22)); a=(a*m)[:,None]; c[:,:3]=c[:,:3]*(1-a)+t*a
    if fr:
        R=np.random.RandomState(seed)
        for i in range(30):
            q=R.choice((-1,1)); fx=q*(.12+.52*R.rand()); fz=-.20+R.randn()*.085; r=.014+.010*R.rand(); g=.55*np.exp(-(((x-fx)**2+(z-fz)**2)/r**2)**1.5)*(y<-.3)*m; c[:,:3]=c[:,:3]*(1-g[:,None])+np.array((.50,.20,.10))*g[:,None]
    return c
def hand(c=1.,R=.20,skin=SK,arm=(.05,1.25,-.35)):
    """right hand wrapped round the local X axis; c=1 closed grip, 0 open"""
    s=S(); s.c=skin; tip=tuple(np.multiply(skin,(1.02,.80,.76)))
    s.ell((0,.44,.02),(.37,.17,.27),k=.08); s.ell((.20,.40,-.12),(.20,.17,.19),k=.10); s.cap((0,.55,0),arm,.215,.20,k=.18)
    for i,(x,l,r) in enumerate(((.285,.95,.098),(.095,1.04,.102),(-.095,1.0,.098),(-.275,.86,.088))):
        rr=R+r*.93; o=1-c; p=[]
        for j,a in enumerate((38,100,160,212)):
            an=np.radians(38+(a-38)*l*(1-.62*o)); q=rr*(1+o*(.25+.55*j/3)); p.append((x*(1+.25*o),q*np.cos(an)+(.10 if j==0 else 0),q*np.sin(an)+.05*o*j+(.03 if j==0 else 0)))
        s.chain(p,[r*1.06,r*1.02,r*.97,r*.90],k=.022)
        a,b=np.array(p[2]),np.array(p[3]); s.ell(tuple(b),r*.93,k=.03,c=tip)
    o=1-c; rr=R+.105
    p=[(.27,.42,-.16)]+[(.36+.04*o,(rr*(1+o*.7))*np.cos(np.radians(a)),(rr*(1+o*.7))*np.sin(np.radians(a))) for a in(-62,-118,-160)]
    s.chain(p,[.135,.12,.112,.10],k=.04); s.ell(p[-1],.10,k=.03,c=tip); return s
YEL=(.96,.66,.045); FL=(.98,.90,.62)
def arc(u,L=2.1,bend=.52): x=(u-.5)*L; return np.array((x,0,bend*((2*u-1)**2)*.9-.0))
def banana(peel=0.,bite=0.):
    """axis = local X (stem at -X, eating end +X), resting curve up. peel=1 opened at +X end"""
    s=S(); s.c=YEL; e=1.0 if not peel else .60
    us=np.linspace(.06,e*.97 if not peel else e,12); rad=lambda u:.205*np.clip(1-abs(2*u-1)**5.5,.0,1)**.5+.045
    s.chain([arc(u) for u in us],[rad(u) for u in us],k=.05)
    for a in range(5):   # soft ridges
        an=np.radians(a*72+20); s.chain([arc(u)+np.array((0,np.cos(an),np.sin(an)))*rad(u)*.80 for u in us[1:-1]],[.062]*10,k=.05)
    a=arc(.06); s.cap(a,a+np.array((-.26,0,.13)),.085,.062,k=.10,c=(.80,.62,.10)); s.ell(a+np.array((-.28,0,.14)),(.05,.075,.075),R=rot(0,28),k=.02,c=(.16,.09,.03))
    if not peel: s.ell(arc(.985),.052,k=.05,c=(.14,.08,.03))
    f=None
    if peel:
        f=S(); f.c=FL; us=np.linspace(.40,.95,10); f.chain([arc(u) for u in us],[rad(u)*.84 for u in us],k=.03)
        if bite:
            for q in((.0,.11,.05),(.05,-.12,.09),(.02,.02,-.13),(.07,.0,.14)): f.ell(arc(.86)+np.array(q)+np.array((.12,0,.05)),.165,op=1,k=.012,c=(.95,.84,.52))
            f.box(arc(1.0)+np.array((.165,0,.2)),(.30,.6,.6),.02,op=1,k=.02,c=(.94,.82,.50))
    return s,f

def peel(seed=0,sway=0.):
    """four smooth strips swept as curved sheets with real thickness; returns verts, quads, colours"""
    V=[];Q=[];C=[];off=0; nu,nv=30,13; base=arc(.565)
    for i,(an,L,w0) in enumerate(((95,1.0,.90),(200,.92,.78),(275,.70,.55),(345,1.06,.92))):
        a0=np.radians(an); n=np.array((0,np.cos(a0),np.sin(a0))); sd=np.array((0,-np.sin(a0),np.cos(a0))); P=[base+n*.185]; TH=[]
        for j in range(nu):
            t=j/(nu-1); th=np.radians(6+150*smooth(t,0,.62)+34*t*t+sway*20*t*np.sin(i*2+1)); TH.append(th); P.append(P[-1]+(np.array((np.cos(th),0,0))+n*np.sin(th))*.98*L/nu)
        for side in(1,-1):
            for j in range(nu):
                t=j/(nu-1); th=TH[j]; tn=np.array((np.cos(th),0,0))+n*np.sin(th); nn=n*np.cos(th)-np.array((np.sin(th),0,0)); hw=.205*w0*(1-t**2.6)**.7*(1-.18*t)+.006; bend=(.55-.75*smooth(t,.15,.7))
                for q in range(nv):
                    u=2*q/(nv-1)-1; e=1-abs(u)**4; p=P[j]+sd*(u*hw)-nn*(u*u*hw*bend)+nn*side*(.021*e*(1-t**6)+.001)+tn*.012*np.sin(u*7+i)*t; V.append(p)
                    if side>0: k=np.array((.95,.63,.04))*(1-.10*np.cos(u*9)*(1-t)); k=k*(1-t**7)+np.array((.45,.28,.05))*t**7
                    else: k=np.array((.97,.88,.56))*(1-.07*np.cos(u*24))
                    C.append((*k,1))
        idx=lambda s,j,q:off+s*nu*nv+j*nv+q
        for s in(0,1):
            for j in range(nu-1):
                for q in range(nv-1): f=(idx(s,j,q),idx(s,j+1,q),idx(s,j+1,q+1),idx(s,j,q+1)); Q.append(f if s==0 else f[::-1])
        for j in range(nu-1):
            for q in(0,nv-1): f=(idx(0,j,q),idx(1,j,q),idx(1,j+1,q),idx(0,j+1,q)); Q.append(f if q==0 else f[::-1])
        off+=2*nu*nv
    return np.array(V,'f4'),np.array(Q,'i4'),np.array(C,'f4')
