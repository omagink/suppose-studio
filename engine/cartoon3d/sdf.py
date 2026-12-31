# Soft clay-like modelling: characters are built from blended shapes and re-meshed every frame, so faces and hands bend smoothly.
import numpy as np
from numba import njit,prange
from skimage.measure import marching_cubes
N=34
@njit(cache=True,fastmath=True)
def ev(P,x,y,z):
    d=1e3; r=g=b=0.
    for i in range(P.shape[0]):
        q=P[i]; ax=x-q[21]; ay=y-q[22]; az=z-q[23]; t=q[0]
        if t==1:
            bx,by,bz=q[6],q[7],q[8]; L=bx*bx+by*by+bz*bz+1e-12; h=(ax*bx+ay*by+az*bz)/L; h=0. if h<0 else (1. if h>1 else h)
            cx=ax-bx*h; cy=ay-by*h; cz=az-bz*h; s=q[14]
            if s>1: m=(cx*q[11]+cy*q[12]+cz*q[13])*(s-1); cx+=m*q[11]; cy+=m*q[12]; cz+=m*q[13]
            e=np.sqrt(cx*cx+cy*cy+cz*cz)-(q[9]+(q[10]-q[9])*h)
            if s>1: e/=1+(s-1)*.5
        else:
            lx=q[24]*ax+q[25]*ay+q[26]*az; ly=q[27]*ax+q[28]*ay+q[29]*az; lz=q[30]*ax+q[31]*ay+q[32]*az
            if t==0:
                a1=lx/q[6]; a2=ly/q[7]; a3=lz/q[8]; k0=np.sqrt(a1*a1+a2*a2+a3*a3); a1/=q[6]; a2/=q[7]; a3/=q[8]; k1=np.sqrt(a1*a1+a2*a2+a3*a3)+1e-9; e=k0*(k0-1)/k1
                if k0<1e-3: e=-min(q[6],q[7],q[8])
            elif t==2:
                rr=q[9]; a1=abs(lx)-q[6]+rr; a2=abs(ly)-q[7]+rr; a3=abs(lz)-q[8]+rr
                e=np.sqrt(max(a1,0.)**2+max(a2,0.)**2+max(a3,0.)**2)+min(max(a1,a2,a3),0.)-rr
            elif t==3:
                ln=np.sqrt(lx*lx+ly*ly+lz*lz)+1e-9; f=max(-ly,1e-3); u=np.arctan(lx/f); v=np.arctan(lz/f)-q[8]-q[9]*u
                V=q[7] if v>0 else q[10]
                e=(np.sqrt((u/q[6])**2+(v/V)**2)-1)*min(q[6],V)*ln; e=max(e,ly+.12)
            else:
                zz=lz-q[8]*lx*lx; H=q[7] if zz>0 else q[10]
                a1=lx/q[6]; a2=zz/H; k0=np.sqrt(a1*a1+a2*a2)+1e-9; a1/=q[6]; a2/=H; e=k0*(k0-1)/(np.sqrt(a1*a1+a2*a2)+1e-9); e=max(e,abs(ly)-q[9])
        k=q[2]; o=q[1]
        if o==0: h=.5+.5*(d-e)/k; h=0. if h<0 else (1. if h>1 else h); d=d*(1-h)+e*h-k*h*(1-h)
        elif o==1: h=.5-.5*(d+e)/k; h=0. if h<0 else (1. if h>1 else h); d=d*(1-h)-e*h+k*h*(1-h)
        else: h=.5-.5*(d-e)/k; h=0. if h<0 else (1. if h>1 else h); d=e*(1-h)+d*h+k*h*(1-h); h=1-h
        r+=(q[3]-r)*h; g+=(q[4]-g)*h; b+=(q[5]-b)*h
    return d,r,g,b
@njit(cache=True,parallel=True,fastmath=True)
def fill(P,lo,h,n):
    B=6; m=(n+B-1)//B; G=np.empty((n[0],n[1],n[2]),np.float32)
    for bi in prange(m[0]):
        for bj in range(m[1]):
            for bk in range(m[2]):
                c=ev(P,lo[0]+(bi*B+2.5)*h,lo[1]+(bj*B+2.5)*h,lo[2]+(bk*B+2.5)*h)[0]; near=abs(c)<h*B*2.2
                for i in range(bi*B,min(n[0],bi*B+B)):
                    for j in range(bj*B,min(n[1],bj*B+B)):
                        for k in range(bk*B,min(n[2],bk*B+B)): G[i,j,k]=ev(P,lo[0]+i*h,lo[1]+j*h,lo[2]+k*h)[0] if near else c
    return G
@njit(cache=True,parallel=True)
def cols(P,V):
    C=np.empty((len(V),4),np.float32)
    for i in prange(len(V)): d,C[i,0],C[i,1],C[i,2]=ev(P,V[i,0],V[i,1],V[i,2]); C[i,3]=1
    return C
def rot(rx=0,ry=0,rz=0):
    a,b,c=np.radians([rx,ry,rz]); X=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]); Y=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]); Z=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]); return Z@Y@X
class S:
    def __init__(s): s.p=[]; s.c=(.8,.8,.8); s.k=.05
    def _a(s,t,pos,par,op,k,c,R=None):
        q=np.zeros(N); q[0]=t; q[1]=op; q[2]=max(k if k is not None else s.k,1e-4); q[3:6]=c or s.c; q[6:6+len(par)]=par; q[21:24]=pos; q[24:33]=(np.eye(3) if R is None else np.asarray(R).T).ravel(); s.p.append(q); return s
    def ell(s,pos,r,R=None,op=0,k=None,c=None): return s._a(0,pos,(r,)*3 if np.isscalar(r) else r,op,k,c,R)
    def cap(s,a,b,r1,r2=None,op=0,k=None,c=None,n=None,sq=1): a=np.asarray(a,float); return s._a(1,a,[*(np.asarray(b)-a),r1,r1 if r2 is None else r2,*(n if n is not None else (0,0,1)),sq],op,k,c)
    def chain(s,pts,rs,**w):
        for i in range(len(pts)-1): s.cap(pts[i],pts[i+1],rs[i],rs[i+1],**w)
        return s
    def box(s,pos,h,r=.03,R=None,op=0,k=None,c=None): return s._a(2,pos,[*h,r],op,k,c,R)
    def eye(s,pos,U,Vu,Vl,vc=0,tilt=0,k=.03,c=None,R=None): return s._a(3,pos,[U,Vu,vc,tilt,Vl],1,k,c,R)
    def mouth(s,pos,W,Hu,Hl,sm,dep,k=.03,c=None,R=None): return s._a(4,pos,[W,Hu,sm,dep,Hl],1,k,c,R)
    def arr(s): return np.array(s.p)
    def d(s,p): return ev(s.arr(),*map(float,p))[0]
    def front(s,x,z,y0=-3.):
        P=s.arr(); y=y0
        for _ in range(90):
            e=ev(P,x,y,z)[0]; y+=e*.8
            if e<1e-3: break
            if y>1.5: return None
        return y
    def mesh(s,lo,hi,h):
        P=s.arr(); lo=np.array(lo,float); n=np.ceil((np.array(hi)-lo)/h).astype(np.int64); G=fill(P,lo,h,n)
        v,f,_,_=marching_cubes(G,0.,allow_degenerate=False); v=v*h+lo; return v.astype('f4'),f[:,::-1].astype('i4'),cols(P,v)
def smooth(t,a=0,b=1): t=np.clip((t-a)/(b-a),0,1); return t*t*(3-2*t)
def keys(t,ks):
    ts=[k[0] for k in ks]
    if t<=ts[0]: return np.array(ks[0][1],float)
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<b: e=smooth((t-a)/(b-a)); return np.array(u,float)*(1-e)+np.array(v,float)*e
    return np.array(ks[-1][1],float)
