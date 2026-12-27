"""python3 short.py sN audio|render|sheet"""
import sys,os,json,wave,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scripts import S
K,CMD=sys.argv[1],sys.argv[2]; W,H,FPS=1080,1920,30; X=S[K]; L=X['L']; N=len(L)
FONT="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
def dur(f): w=wave.open(f); return w.getnframes()/w.getframerate()
T=[];D=[];t=0.05
for i in range(N):
    T.append(t); d=dur(f'{K}/vo/{i:03d}.wav'); D.append(d); t+=d+0.10
DUR=t+0.5; ST=[0.0]+[x-0.05 for x in T[1:]]; EN=ST[1:]+[DUR]
def ease(u): u=min(max(u,0),1); return u*u*(3-2*u)
if CMD=='audio':
    from scipy.signal import resample_poly
    sys.path.insert(0,'/home/claude/suppose-studio/engine/diner'); import music_tools as M
    SR=M.SR; n=int(SR*DUR); vo=np.zeros(n); mus=np.zeros(n); fx=np.zeros(n)
    def add(b,t,s,g=1.):
        i=max(int(t*SR),0); j=min(n,i+len(s))
        if j>i: b[i:j]+=s[:j-i]*g
    for i in range(N):
        w=wave.open(f'{K}/vo/{i:03d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; add(vo,T[i],resample_poly(a,SR,w.getframerate()))
    prog=[[45,52,57,60],[41,48,53,57],[43,50,55,58],[40,47,52,55]]; bar=60/84*4; t=0;k=0
    while t<DUR:
        add(mus,t,M.pad(prog[k%4],bar+.8),.5); add(mus,t,M.bass(prog[k%4][0]-12,bar*.9),.4)
        for b in range(4): add(mus,t+b*bar/4,M.kick(),.32 if b%2==0 else .16)
        t+=bar;k+=1
    boom=M.tone(42,1.5,.5,.002); crack=M.lp(M.noise(.35),.5)*np.exp(-np.arange(int(.35*SR))/SR/.05)
    add(fx,0,boom,1.)
    for i in range(1,N):
        add(fx,ST[i]-.18,M.whoosh(),.35)
        if L[i][2] in('punch','shake'): add(fx,ST[i],boom,.9)
    for i in range(N):
        if L[i][2]=='shake' or L[i][3]=='flash': add(fx,ST[i],crack,.8); add(fx,ST[i],boom,.8)
        if L[i][3]=='flash':
            r=M.lp(M.noise(2.2),.03); add(fx,ST[i]+.1,r/np.abs(r).max()*np.exp(-np.arange(len(r))/SR/.8),.9)
        if L[i][3]=='rain': r=M.lp(M.noise(EN[i]-ST[i]+.2),.35); add(fx,ST[i],r/np.abs(r).max(),.07)
    def save(b,p,pk):
        b=b/(np.abs(b).max()+1e-9)*pk; f=int(.35*SR); b[-f:]*=np.linspace(1,0,f)
        with wave.open(p,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.stack([b,b],1)*32767).astype('<i2').tobytes())
    save(vo,f'{K}/v.wav',.95);save(mus,f'{K}/m.wav',.9);save(fx,f'{K}/f.wav',.85)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{K}/v.wav','-i',f'{K}/m.wav','-i',f'{K}/f.wav','-filter_complex','[1:a]volume=0.2[m];[0:a]asplit=2[v][k];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[d];[2:a]volume=0.45[s];[v][d][s]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[o]','-map','[o]','-ar','48000','-c:a','aac','-b:a','192k',f'{K}/mix.m4a'],check=True); print(K,'audio',round(DUR,1)); sys.exit()
# captions
WD=json.load(open(f'{K}/words.json')); CH=[]
for i in range(N):
    ws=WD[str(i)]; cur=[]
    for j,(a,b,w) in enumerate(ws):
        cur.append((a+T[i],b+T[i],w)); s=' '.join(c[2] for c in cur)
        nx=ws[j+1][2] if j+1<len(ws) else ''
        if len(cur)>=3 or w[-1] in '.,?!' or len(s)+len(nx)>15: CH.append(cur);cur=[]
    if cur: CH.append(cur)
CS=[c[0][0] for c in CH]; F={s:ImageFont.truetype(FONT,s) for s in (54,84,92,100)}
CAP={}
def cap(ci,act):
    if (ci,act) in CAP: return CAP[(ci,act)]
    ws=[c[2].upper() for c in CH[ci]]; s=100
    while s>84 and F[s].getlength(' '.join(ws))>900: s-=8
    f=F[s]; sp=f.getlength(' '); rows=[ws]
    if f.getlength(' '.join(ws))>900: rows=[ws[:-1],ws[-1:]]
    im=Image.new('RGBA',(1000,150*len(rows)+30));d=ImageDraw.Draw(im);n=0
    for r,row in enumerate(rows):
        x=500-(sum(f.getlength(w) for w in row)+sp*(len(row)-1))/2
        for w in row:
            d.text((x,15+r*150),w,font=f,fill=(255,214,40) if n==act else (255,255,255),stroke_width=11,stroke_fill=(8,8,16)); x+=f.getlength(w)+sp;n+=1
    CAP[(ci,act)]=np.array(im); return CAP[(ci,act)]
def badge(s):
    f=F[54];w=int(f.getlength(s))+70;im=Image.new('RGBA',(w,96));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,95),26,fill=(10,12,24,215));d.rounded_rectangle((0,0,13,95),6,fill=(255,196,40,255));d.text((40,8),s,font=f,fill=(255,255,255));return np.array(im)
BD={x[4]:badge(x[4]) for x in L if x[4]}
def blend(fr,o,x,y,a=1.):
    h,w=o.shape[:2];x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H);s=o[y0-y:y1-y,x0-x:x1-x];al=s[...,3:].astype(np.float32)/255*a;r=fr[y0:y1,x0:x1];r[:]=(r*(1-al)+s[...,:3]*al).astype(np.uint8)
IM={}
HAIR={0:(285,455,205,1.95,120,70),1:(314,200,84,1.95,60,30),2:(330,322,92,1.9,70,36)} if K=='s3' else {}
HS=np.random.default_rng(8).random((95,6)).tolist()
def stretch(im,i,g,t):
    cx,yr,rx,G,l1,_=HAIR[i];h,w=im.shape[:2];Q=w/512;yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    wt=np.clip(1.25-np.abs(xx/Q-cx)/rx,0,1);wt=wt*wt*(3-2*wt);k=1+(G-1)*g*wt;up=np.maximum(yr*Q-yy,0)
    sy=np.where(yy<yr*Q,yr*Q-up/k,yy);sx=xx+g*up*.02*np.sin(t*6+yy/Q*.03)+(xx-cx*Q)*g*up/(yr*Q)*.10
    return cv2.remap(im,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
TOP={}
def hair(im,i,g,t):
    cx,yr,rx,G,l1,_=HAIR[i];Q=W/512;o=stretch(im,i,g,t).copy()
    if i not in TOP:
        full=stretch(im,i,1.,0.);TOP[i]=[]
        for a,b,c,e,p,q in HS:
            x=int((cx+(a-.5)*2*rx*.80)*Q);col=full[:int(yr*Q),x].astype(int);hr=np.where((col[:,0]>col[:,2]+18)&(col[:,0]>col[:,1]+22)&(np.arange(len(col))>Q*20))[0]
            hr=hr[np.array([(hr>=v).sum()>0 and np.isin(np.arange(v,v+24),hr).all() for v in hr],bool)] if len(hr) else hr
            if len(hr): y=int(hr[0]);TOP[i].append((x/Q-cx,y,full[min(y+16,len(col)-1),x].tolist(),b,c,e,p))
    for dx,y,c0,b,c,e,p in TOP[i]:
        yb=yr*Q-(yr*Q-y)*(1+(G-1)*g)/G+26;ln=l1*Q*(.35+.65*b)*g
        if ln<6: continue
        tt=np.linspace(0,1,10);x=(cx+dx)*Q+(dx/rx*.35+(e-.5)*.3+.05*np.sin(t*8+p*6.3))*ln*tt**1.4;yv=yb-ln*tt
        wd=(1.6+2.6*c)*(1-tt)**.6*max(rx/205,.55);P_=np.concatenate([np.stack([x-wd,yv],1),np.stack([x+wd,yv],1)[::-1]])
        cv2.fillPoly(o,[np.int32(P_*16)],[min(v,m_)*.55+m_*.45*(.7+.6*c) for v,m_ in zip(c0,((150,82,78) if i==0 else (112,70,44)))],cv2.LINE_AA,4)
    return o
def load(i):
    if i in IM: return IM[i]
    if len(IM)>2: IM.pop(min(IM))
    im=cv2.cvtColor(cv2.imread(f'{K}/art/{i:02d}.png'),cv2.COLOR_BGR2RGB); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4)
    im=cv2.addWeighted(im,1.5,cv2.GaussianBlur(im,(0,0),2.4),-.5,0)
    h=cv2.cvtColor(im,cv2.COLOR_RGB2HSV);h[...,1]=cv2.convertScaleAbs(h[...,1],alpha=1.12);im=cv2.cvtColor(h,cv2.COLOR_HSV2RGB)
    d=cv2.imread(f'{K}/art/{i:02d}_d.jpg',0);d=cv2.resize(d,(W//4,H//4)).astype(np.float32);d=(d-d.min())/(np.ptp(d)+1e-6);d=cv2.GaussianBlur(cv2.dilate(d,np.ones((5,5))),(0,0),2.5)
    if i in HAIR: d=stretch(d,i,1.,0.)
    IM[i]=(im,d);return IM[i]
gy,gx=np.mgrid[0:H//4,0:W//4].astype(np.float32);gx=gx*4+1.5;gy=gy*4+1.5
vy,vx=np.mgrid[0:H,0:W].astype(np.float32);r=np.sqrt(((vx-W/2)/W*2)**2+((vy-H/2)/H*2)**2);VIG=cv2.merge([(np.clip(1-.42*np.clip(r-.6,0,1)**1.5,0,1)*255).astype(np.uint8)]*3)
rg=np.random.default_rng(3);P=rg.random((90,5))
def shot(i,t):
    im,d=load(i);mv=L[i][2]
    if i in HAIR:
        g=1.
        if i==0: v=min(max((t-.12)/.75,0),1);g=1-(1-v)**3*np.cos(v*9)
        im=hair(im,i,max(g,0),t)
    u=min(max((t-ST[i])/(EN[i]-ST[i]+.2),0),1);z0=1.05;q=u-.5;ox=oy=0
    if mv in('in','shake'): z0+=.10*u;k=.10*u
    elif mv=='out': z0+=.10*(1-u);k=.10*(1-u)
    elif mv=='punch': e=1-(1-min((t-ST[i])/.22,1))**3;z0+=.12*(1-e)+.05*u;k=.12*(1-e)+.07*u
    else: k=.05;ox={'left':-1,'right':1}.get(mv,0)*q*70;oy={'up':-1,'down':1}.get(mv,0)*q*80
    if mv not in('left','right'): ox+=16*np.sin(t*.9+i)
    if mv=='shake': a=16*np.exp(-(t-ST[i])*2)+4;ox+=a*np.sin(t*41);oy+=a*np.cos(t*37)
    z=z0+k*(d-.3); mx=W/2+(gx-W/2)/z+ox*(d-.35);my=H/2+(gy-H/2)/z+oy*(d-.35)
    mx=mx.astype(np.float32);my=my.astype(np.float32);mx=cv2.resize(mx,(W,H),interpolation=cv2.INTER_LINEAR);my=cv2.resize(my,(W,H),interpolation=cv2.INTER_LINEAR)
    fr=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);fx=L[i][3];ov=np.zeros((H//2,W//2,3),np.uint8);w,h=W//2,H//2
    for a,b,c,s,p in P:
        tw=.5+.5*np.sin(t*2+p*6.3)
        if fx=='rain' or fx=='flash':
            y=(b*h+t*1500*(.7+.6*c))%(h+80)-40;x=(a*w-y*.12)%w;cv2.line(ov,(int(x),int(y)),(int(x-4),int(y+30+20*c)),(95,105,125),1,cv2.LINE_AA)
        elif fx=='snow': cv2.circle(ov,(int((a*w+12*np.sin(t+p*6))%w),int((b*h+t*28*(.4+c))%h)),int(1+2*s),(int(120*(.4+.6*c)),)*3,-1,cv2.LINE_AA)
        elif fx=='sparks':
            y=(b*h-t*500*(.5+c))%h;cv2.line(ov,(int(a*w),int(y)),(int(a*w+5*np.sin(p*9)),int(y+14)),(60,130,210),1,cv2.LINE_AA)
        elif fx=='stars': cv2.circle(ov,(int(a*w),int((b*h-t*10*c)%h)),1,(int(110*tw),)*3,-1,cv2.LINE_AA)
        elif fx in('dust','motes','fog') and s<.55:
            c0=(int(110*tw),int(95*tw),int(65*tw)) if fx!='motes' else (int(60*tw),int(150*tw),int(110*tw));cv2.circle(ov,(int((a*w+t*9*(c-.3))%w),int((b*h-t*12*c)%h)),int(1+2*c),c0,-1,cv2.LINE_AA)
    if K=='s5' and i==0:
        gv=np.zeros((H//4,W//4),np.uint8)
        for a,b,c,s,p in P[:60]:
            q_=(t*1.7+a)%1;cv2.circle(gv,(int(W/4*.33+(-1)*q_*(70+50*b)+(c-.5)*60*q_),int(H/4*.40-q_*(50+90*s)+(b-.5)*70*q_)),int(4+20*q_),int(105*(1-q_)),-1)
        gv=cv2.GaussianBlur(gv,(0,0),5);fr=cv2.add(fr,cv2.cvtColor(cv2.resize(gv,(W,H)),cv2.COLOR_GRAY2RGB))
    fr=cv2.add(fr,cv2.resize(ov,(W,H),interpolation=cv2.INTER_LINEAR))
    if fx=='flash':
        dt=t-ST[i];g=max(0,1-dt/.18)*.8+max(0,1-abs(dt-.38)/.1)*.45
        if g>0: fr=cv2.addWeighted(fr,1-g*.75,np.full_like(fr,255),g*.75,0)
    return fr
def frame(t):
    i=max(j for j in range(N) if ST[j]<=t);fr=shot(i,t)
    if t-ST[i]<.12 and i and L[i][2] not in('punch','shake') and L[i][3]!='flash': fr=cv2.addWeighted(shot(i-1,t),1-(t-ST[i])/.12,fr,(t-ST[i])/.12,0)
    fr=cv2.multiply(fr,VIG,scale=1/255)
    if L[i][4]:
        s=L[i][4]
        blend(fr,BD[s],70,250)
    ci=[j for j in range(len(CH)) if CS[j]-.04<=t]
    if ci:
        ci=ci[-1];c=CH[ci];end=CS[ci+1]-.04 if ci+1<len(CH) else DUR
        if t<min(end,c[-1][1]+.7):
            act=max([k for k in range(len(c)) if c[k][0]<=t+.03],default=0);o=cap(ci,act);sc=.86+.14*ease((t-CS[ci]+.04)/.1)
            if sc<.999:o=cv2.resize(o,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
            blend(fr,o,W//2-o.shape[1]//2,1440-o.shape[0]//2)
    return fr
if CMD=='sheet':
    g=Image.new('RGB',(270*N//2,480*2))
    for i in range(N): g.paste(Image.fromarray(frame(ST[i]+(EN[i]-ST[i])*.6)).resize((270,480)),((i%(N//2))*270,i//(N//2)*480))
    g.save(f'{K}/sheet.jpg',quality=88)
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{K}/mix.m4a','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','copy','-shortest','-movflags','+faststart',f'{K}/o.mp4'],stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)): p.stdin.write(frame(f/FPS).tobytes())
    p.stdin.close();print(K,'render',p.wait(),round(DUR,1))
