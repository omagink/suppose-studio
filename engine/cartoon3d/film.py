import sys,time; from scene import *
FPS=24; T1=1.72; T=4.5
def frame(w,t):
    k=w.kid; TEAL=(.02,.235,.27)
    one=t<T1
    if one and w.ped!=1:
        pedestal(w.g); w.ped=1; w.cm=mat('velvet',None,.8,sheen=1,bump=(40,.05))
    if one:
        P=RT(.05,2.05,1.80); gr=.17
        z=keys(t,[(0,(0,-.02,.66)),(gr,(0,0,.43)),(.36,(0,0,.39)),(.74,(-.42,.55,.72)),(1.25,(-.46,.70,.78)),(1.72,(-.50,.66,.72))]); tw=keys(t,[(.36,(0,0,0)),(.74,(-14,16,-12)),(1.25,(-16,20,-15))]); c=float(keys(t,[(0,[.9]),(gr,[1.]),(9,[1.])])[0])
        H=RT(*z)@RZ(tw[2])@RY(-tw[1])@RX(tw[0]); s=math.sin
        f=dict(lu=.70,ll=.44,lx=0,lz=-.42,bi=.17,bo=.05,W=.36,u=.02,d=.15,s=.75,cs=.8,jaw=.25)
        if t>.45: e=smooth(t,.45,.62); f.update(lz=-.42+.42*e,lu=.70+.14*e,bi=.17+.03*e,lx=float(keys(t,[(.60,[0]),(.70,[.42]),(.92,[.42]),(1.0,[-.42]),(1.22,[-.42]),(1.32,[0])])[0]),W=.36-.06*e,s=.75-.35*e,d=.15-.07*e)
        if t>1.22: e=smooth(t,1.22,1.42); f.update(W=.30+.10*e,s=.40+.40*e,d=.08+.07*e,cs=.8+.2*e,bi=.20-.02*e,bo=.05+.10*e,lz=.04*e)
        nod=float(keys(t,[(0,[13]),(.36,[17]),(.72,[1]),(1.25,[0])])[0]); yaw=float(keys(t,[(.6,[0]),(.74,[9]),(.92,[9]),(1.02,[-10]),(1.22,[-10]),(1.36,[-2])])[0]); bob=.05*smooth(t,.36,.6)
        HM=P@RT(0,0,bob)@RZ(yaw)@RX(nod); k.pose(f,HM)
        B=P@RT(0,.05,0); wr=B.inverted()@(H@Vector((-.35,1.12,-.28))); w.body('kbody',torso(TEAL,(1.2,.3,-4.6),tuple(wr)),w.cl,B)
        puth('kR',c,H,k.sk,k.ms,(-.35,1.12,-.28)); hold=t>=gr
        w.banana(H if hold else RT(0,0,.43),0,0)
        v,q,cc=cushion(1-smooth(t,.38,.55) if t>gr else 0).mesh((-1.3,-1.1,-.4),(1.3,1.1,.45),.02); put('cush',v,q,cc,w.cm)
        w.guard(RT(3.7,7.2,2.3)@RZ(-14),dict(lu=.6+.3*smooth(t,.5,.7),ll=.5,lx=-.3,lz=-.2,bi=.12,bo=.1,W=.2,u=.02+.1*smooth(t,.6,.8),d=.02+.2*smooth(t,.6,.8),s=-.3,jaw=.8*smooth(t,.6,.8)))
        sh=.05*math.exp(-9*max(0,t-gr))*(t>gr); e=smooth(t,0,1.72); cam((.75-.25*e+sh*s(t*95),-6.3+.7*e,.25+sh*s(t*120)),(0,.6,.60+.14*e),46,focus=tuple(z+np.array((0,-.1,0))) if t<.45 else tuple(np.array(z)*(1-smooth(t,.45,.7))+np.array((0,1.0,1.4))*smooth(t,.45,.7)),f=1.6)
        return
    t-=T1
    if w.ped!=2:
        for o in list(D.objects):
            if o.name in('slab','slab2','col','plq','plq2','tx','cush'): o.hide_render=True
        w.ped=2
    bt=.34; far=np.array((-.42,-1.55,-1.42)); nr=np.array((0,-.78,-.50)); pre=np.array((-.06,-1.22,-.70)); g=float(keys(t,[(0,[.1]),(.10,[0]),(.28,[1]),(bt+.05,[1])])[0]); p=pre+(nr-pre)*g
    if t>bt+.04: e=smooth(t,bt+.04,bt+.34); p=nr+(np.array((-.38,-1.40,-1.28))-nr)*e; tl=e
    else: tl=0
    ax=np.array((.10-.0*tl,.46-.16*tl,.88)); ax/=np.linalg.norm(ax); zl=np.array((-.12,-.88,.42)); zl-=ax*zl.dot(ax); zl/=np.linalg.norm(zl); yl=np.cross(zl,ax); R=Matrix([[ax[i],yl[i],zl[i]] for i in range(3)]).to_4x4()
    bite=t>=bt; BM=RT(.32,0,0)@RX(180); tip=(R@BM)@Vector(arc(.80 if bite else .93)); H=RT(*(p-np.array(tip)))@R
    ch=math.sin((t-.60)*2*math.pi*2.35) if t>.52 else 0; am=smooth(t,.52,.7)*(1-smooth(t,1.98,2.18)); full=smooth(t,bt,bt+.12)*(1-.75*smooth(t,1.95,2.18)); sm=smooth(t,2.02,2.24)
    if t<bt: o=float(keys(t,[(0,[.75]),(.14,[1]),(.26,[1]),(bt,[.35])])[0]); f=dict(lu=.74,ll=.46,lz=-.30,bi=.16*o,bo=.12*o,W=.30,u=.20*o,d=.30*o,s=-.05,jaw=o,cs=.35)
    else:
        wg=max(0,math.sin((t-2.28)*2*math.pi*2.6)) if 2.28<t<2.67 else 0; jy=float(smooth(t,.55,.75)*(1-smooth(t,1.45,1.6))); f=dict(lu=(.60-.12*sm+.10*wg)*(1-jy)+.04*jy if jy<.93 else .03,ll=.46*(1-jy)+.04*jy,lx=.0,lz=.02,bi=.10+.08*jy+.03*ch*am+.13*wg,bo=.06+.13*wg,W=.25+.02*ch*am+.09*sm,u=0,d=0,s=.35+.30*sm+.3*jy,jaw=(.45+.55*ch)*am,cl=full*(.95+.18*ch*am),cr=full*(.60-.25*ch*am),cs=.6*jy+.5*sm,pk=.25*am)
    HM=RT(.015*ch*am,0,.018*ch*am)@RZ(float(keys(t,[(0,[4]),(.34,[-2]),(.7,[-7]),(1.5,[-5]),(2.2,[3])])[0]))@RX(float(keys(t,[(0,[-9]),(.26,[-6]),(.42,[7]),(.62,[-2]),(2.0,[-2]),(2.2,[3])])[0]))@RY(float(keys(t,[(.5,[0]),(.9,[5]),(1.6,[-3]),(2.2,[5])])[0])); k.pose(f,HM)
    wr=H@Vector((-.62,.95,.05)); B=RT(0,.05,0); w.body('kbody',torso(TEAL,(1.12,.05,-4.7),tuple(B.inverted()@wr)),w.cl,B); puth('kR',1.,H,k.sk,k.ms,(-.62,.95,.05)); w.banana(H@BM,1,bite,math.exp(-3*max(0,t-bt))*math.sin(t*16)*(1 if t>bt else .4))
    sc=float(keys(t,[(0,[.7]),(.25,[1]),(2.8,[1])])[0]); sk=.05*math.sin(t*60)*sc; w.guard(RT(3.15+sk,7.2,1.75)@RZ(-14),dict(lu=.95,ll=.72,lx=-.15,lz=-.15,bi=.22,bo=.06,W=.32,u=.22*sc,d=.50*sc+.03*math.sin(t*50),s=-.12,jaw=1.7*sc,pup=.6),RX(-6)@RY(sk*60))
    e=smooth(t,0,2.8); pn=.35*math.exp(-14*max(0,t-bt))*(t>bt); cam((-.25+.1*e,-7.3+.75*e+pn*.6,-.45),(.42,0,-.62+.05*e),42,focus=(0,-.85,0),f=1.7)
if __name__=='__main__':
    W,H,sp=map(int,sys.argv[1].split(',')); out=sys.argv[2]; L=sys.argv[3]
    fr=[int(float(x)*FPS+.5) for x in L.split(',')] if '.' in L else list(range(*map(int,L.split(':')))); w=World(W,H,sp)
    import os
    for i in fr:
        p=f'{out}{i:04d}.png'
        if os.path.exists(p) and '.' not in L: continue
        t=time.time(); frame(w,i/FPS); a=time.time(); shot(p); print('F',i,round(a-t,1),round(time.time()-a,1),flush=True)
