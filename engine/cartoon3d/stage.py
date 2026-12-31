import bpy,numpy as np,math
from mathutils import Matrix,Vector
from cast import *
D=bpy.data
def reset(w,h,sp):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; r.resolution_x=w; r.resolution_y=h; r.fps=24
    c=sc.cycles; c.device='CPU'; c.samples=sp; c.use_adaptive_sampling=True; c.adaptive_threshold=.06; c.adaptive_min_samples=8; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=2
    sc.view_settings.view_transform='Khronos PBR Neutral'; sc.view_settings.exposure=.1
    w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.74,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35; return sc
def mat(n,col=None,rough=.5,sss=0,rad=(1,.3,.15),sc=.1,coat=0,metal=0,sheen=0,bump=None,emit=0,noise=None,attr=True):
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; I=b.inputs; L=t.links
    if col is None or attr is True and col is None:
        a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'; L.new(a.outputs['Color'],I['Base Color'])
    else: I['Base Color'].default_value=(*col,1)
    I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.06; I['Sheen Weight'].default_value=sheen; I['Sheen Roughness'].default_value=.4
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=rad; I['Subsurface Scale'].default_value=sc
    if emit: I['Emission Color'].default_value=(*col,1); I['Emission Strength'].default_value=emit
    if bump:
        co=t.nodes.new('ShaderNodeTexCoord'); no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=bump[0]; no.inputs['Detail'].default_value=3; bu=t.nodes.new('ShaderNodeBump') if len(bump)>2 else None
        if bu:
            mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.0,1.0,2.6); mp.inputs['Rotation'].default_value=(0,.5,0); n2=t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=bump[2]; n2.inputs['Detail'].default_value=1.5; n2.inputs['Distortion'].default_value=1.2; L.new(co.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n2.inputs['Vector']); bu.inputs['Strength'].default_value=bump[3]; bu.inputs['Distance'].default_value=.22; L.new(n2.outputs['Fac'],bu.inputs['Height'])
        b1=bu; bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump[1]; bu.inputs['Distance'].default_value=.02
        L.new(co.outputs['Object'],no.inputs['Vector']); L.new(no.outputs['Fac'],bu.inputs['Height']); L.new(bu.outputs['Normal'],I['Normal'])
        if b1: L.new(b1.outputs['Normal'],bu.inputs['Normal'])
    return m
def put(name,v,f,c=None,m=None,M=None):
    """make or replace a mesh object"""
    me=D.meshes.new(name); n=len(v); k=f.shape[1]; me.vertices.add(n); me.vertices.foreach_set('co',np.asarray(v,'f4').ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',np.asarray(f,'i4').ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype='i4')); me.polygons.foreach_set('loop_total',np.full(len(f),k,'i4')); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if c is not None: a=me.attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.asarray(c,'f4').ravel())
    me.update(calc_edges=True)
    o=D.objects.get(name)
    if o: old=o.data; o.data=me; D.meshes.remove(old)
    else: o=D.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.clear(); me.materials.append(m)
    if M is not None: o.matrix_world=M
    return o
def hide(n,h=True):
    o=D.objects.get(n)
    if o: o.hide_render=h
def eyeball(col=(.10,.42,.20),pup=1.):
    """pole toward -Y; iris painted straight onto the ball"""
    A=np.radians(np.concatenate([np.linspace(0,46,70),np.linspace(48,180,34)])); n=160; ph=np.linspace(0,2*np.pi,n,endpoint=False); a,p=np.meshgrid(A,ph,indexing='ij'); v=np.stack([np.sin(a)*np.cos(p),-np.cos(a),np.sin(a)*np.sin(p)],-1).reshape(-1,3)
    d=np.degrees(a).ravel(); p=p.ravel(); R=np.random.RandomState(1); st=sum(np.sin(p*k+R.rand()*6)*w for k,w in((9,.3),(17,.3),(31,.3),(47,.25))); io=33.; pu=15.*pup
    c=np.ones((len(v),4)); c[:,:3]=(.93,.92,.90); t=np.clip((d-pu)/(io-pu),0,1); lo=np.clip(-np.sin(p)*.5+.5,0,1); base=np.array(col)[None]*(.65+1.5*lo[:,None]**1.3+.30*st[:,None]*(1-abs(2*t[:,None]-1))); base*=(1-.80*np.clip((t-.72)/.28,0,1)**1.4)[:,None]; base+=np.array((.35,.22,.02))*np.exp(-((t-.12)/.16)**2)[:,None]*.6
    mi=np.clip((io+.8-d)/1.6,0,1)[:,None]; c[:,:3]=c[:,:3]*(1-mi)+base*mi; mp=np.clip((pu+.7-d)/1.4,0,1)[:,None]; c[:,:3]=c[:,:3]*(1-mp)+.004*mp
    i,j=np.meshgrid(np.arange(len(A)-1),np.arange(n),indexing='ij'); q=np.stack([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j],-1).reshape(-1,4); return v.astype('f4'),q,c.astype('f4')
def hair(name,solid,M,seed=2,nc=120,per=170,L=.44,line=1.0,back=-.30,lift=.60,curl=1.,rad=.0058):
    R=np.random.RandomState(seed); P=solid.arr(); G=[]
    def surf(d):
        o=np.array((0,.10,.25)); t=.6
        for _ in range(60):
            e=ev(P,*(o+d*t))[0]; t-=e*.8
            if abs(e)<1e-3: break
        return o+d*t
    def nrm(p): e=.03; g=np.array([ev(P,*(p+np.eye(3)[i]*e))[0]-ev(P,*(p-np.eye(3)[i]*e))[0] for i in range(3)]); return g/np.linalg.norm(g)
    i=0; ga=np.pi*(3-5**.5); K=int(nc*2.1)
    for i in range(K):
        z=1-2*(i+.5)/K; r=np.sqrt(1-z*z); d=np.array((r*np.cos(ga*i),r*np.sin(ga*i),z)); p=surf(d); f=np.clip((-p[1]+.1)/1.0,-1,1); hl=(line if f>.45 else np.interp(f,(-1,-.2,.15,.45),(back,-.25,.35,line)))
        if p[2]>hl: G.append((p,nrm(p)))
    pts=[]; cw=np.array((.12,.28,1.22)); tt=np.linspace(0,1,10)
    for p,n in G:
        away=p-cw; away-=n*away.dot(n); away/=np.linalg.norm(away)+1e-6; side=np.cross(n,away); l=L*(.75+.5*R.rand()); sw=R.choice((-1,1))*(.25+.5*R.rand())*curl; lf=lift*(.7+.7*R.rand())
        g=np.stack([p+n*(lf*l*np.sin(t*2.2)*.9)+away*(l*t**1.05*.95)+side*(sw*l*.55*np.sin(t*2.6)*t)-np.array((0,0,.16*l*t*t)) for t in tt])
        a=np.cross(np.gradient(g,axis=0),n[None]); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9
        th=R.rand(per)*2*np.pi; q=np.sqrt(R.rand(per)); w=(.15*(1-tt**1.6)+.012+.035*np.sin(np.pi*tt)); ln=.86+.14*R.rand(per)
        fl=.014*np.sin(tt[None]*(5+5*R.rand(per))[:,None]+R.rand(per)[:,None]*6)*tt[None]
        S_=np.stack([np.interp(tt[None]*ln[:,None],tt,g[:,k]) for k in range(3)],-1); off=(q*np.cos(th))[:,None]*w[None]+fl; o2=(q*np.sin(th))[:,None]*w[None]*.75
        S_=S_+a[None]*off[...,None]+n[None,None]*(o2+.0)[...,None]; pts.append(S_)
    pts=np.concatenate(pts); hc=D.hair_curves.new(name); hc.add_curves([10]*len(pts)); hc.attributes['position'].data.foreach_set('vector',pts.astype('f4').ravel()); ra=hc.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile(rad*(1-.75*tt**2),len(pts)).astype('f4'))
    o=D.objects.new(name,hc); bpy.context.scene.collection.objects.link(o); o.matrix_world=M; return o
def hairmat(n,col,rough=.38):
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; h=t.nodes.new('ShaderNodeHairInfo'); r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(*np.multiply(col,.55),1); e[1].color=(*np.multiply(col,1.45),1)
    mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(*np.clip(np.multiply(col,1.9),0,1),1); t.links.new(h.outputs['Random'],r.inputs[0]); t.links.new(r.outputs[0],mx.inputs[6]); p=t.nodes.new('ShaderNodeMath'); p.operation='MULTIPLY'; p.inputs[1].default_value=.5; t.links.new(h.outputs['Intercept'],p.inputs[0]); t.links.new(p.outputs[0],mx.inputs[0]); t.links.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.6; b.inputs['Sheen Weight'].default_value=.25; return m
def area(n,loc,to,size,power,col=(1,1,1),sy=None,cam=False):
    l=D.lights.new(n,'AREA'); l.size=size; l.energy=power; l.color=col
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=D.objects.new(n,l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
def cam(loc,to,lens,roll=0,focus=None,f=2.8):
    sc=bpy.context.scene; o=sc.camera
    if not o: c=D.cameras.new('c'); o=D.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o
    c=o.data; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=lens; o.location=loc; o.rotation_euler=((Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(roll),3,'Z')).to_euler()
    c.dof.use_dof=focus is not None
    if focus is not None: c.dof.focus_distance=(Vector(focus)-Vector(loc)).length; c.dof.aperture_fstop=f
    return o
def bx(n,c,h,m,r=.02,M=None):
    s=S(); 
    bpy.ops.mesh.primitive_cube_add(size=2,location=c); o=bpy.context.object; o.name=n; o.scale=h; bpy.ops.object.transform_apply(location=False,scale=True)
    if r: b=o.modifiers.new('b','BEVEL'); b.width=r; b.segments=3
    o.data.materials.append(m); [setattr(p,'use_smooth',True) for p in o.data.polygons] if r else 0; return o
class Kid:
    def __init__(s,n,skin=SK,wide=1.,iris=(.10,.42,.20),fr=True,nose=1.,hc=(.52,.125,.018),bc=(.30,.075,.015),hk={},h=.017,hairy=True):
        s.n=n; s.sk=skin; s.w=wide; s.fr=fr; s.no=nose; s.h=h; s.iris=iris
        s.ms=mat(n+'skin',None,.44,.22,(1,.32,.16),.16,coat=.06,bump=(38,.05)); s.me=mat(n+'eye',None,.10,coat=1); s.mb=mat(n+'brow',bc,.6,sheen=.3); s.ml=mat(n+'lash',(.03,.015,.01),.5); s.mt=mat(n+'teeth',None,.18,.1,(1,.8,.6),.05,coat=.4)
        s.hm=hairmat(n+'hair',hc); s.hair=None
        if hairy: s.hair=hair(n+'Hair',head({},skin,wide,fr,nose)[5],Matrix(),**hk); s.hair.data.materials.append(s.hm)
    def pose(s,f,M,lag=None):
        n=s.n; a,E,B,T,G,b=head(f,s.sk,s.w,s.fr,s.no); f={**F0,**f}; w=s.w; v,q,c=a.mesh((-1.35*w,-1.55,-1.9),(1.35*w,1.3,1.42),s.h); put(n+'Head',v,q,tint(v,c,s.sk,s.fr),s.ms,M)
        ev_,eq,ec=eyeball(s.iris,f['pup'])
        for i,e in enumerate(E): put(n+f'Eye{i}',ev_*.352,eq,ec,s.me,M@Matrix.Translation(e)@Matrix.Rotation(f['lx']+(-1,1)[i]*-.05,4,'Z')@Matrix.Rotation(-f['lz'],4,'X'))
        v,q,c=B.mesh((-1,-1.5,-.4),(1,-.3,1.),.0125); br=c[q[:,0],0]>c[q[:,0],1]; put(n+'Brow',v,q[br],None,s.mb,M); put(n+'Lash',v,q[~br],None,s.ml,M)
        ok=len(T.p)>0
        if ok: v,q,c=T.mesh((-.6,-1.3,-1.0),(.6,.1,-.1),.0125); put(n+'Teeth',v,q,c,s.mt,M); v,q,c=G.mesh((-.5,-1.3,-1.4),(.5,.4,-.2),.02); put(n+'Tongue',v,q,c,s.mt,M)
        hide(n+'Teeth',not ok); hide(n+'Tongue',not ok)
        if s.hair: s.hair.matrix_world=M@(lag or Matrix())
def shot(p): bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True)
