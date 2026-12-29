import sys,json,re,subprocess,wave,numpy as np
K=sys.argv[1]; J=json.load(open(K+'.json')); S=1.08; FPS=30
DROP={'knock':[4,8,10,20],'call':[3,5,10,16,20],'cake':[2,4,12],'nine':[2,4,7]}[K]
CUTW={'call':[(14,0,5)],'nine':[]}.get(K,[])   # (line, from word, to word) removed
# pause after a line (new seconds, before speed-up); default .13
P={'knock':{0:.2,5:.35,9:.3,12:.35,15:.25,16:.3,19:.35,21:.5,22:.4,23:.35,24:1.6},'call':{4:.35,7:.25,8:.3,9:.5,13:.25,14:.45,15:.3,19:.45,21:.35,22:.35,23:.5,24:.55,25:1.7},'cake':{5:.3,7:.3,11:.35,13:.3,14:.4,15:.65,16:.35,18:.5,20:.3,21:.45,22:.3,23:1.7},'nine':{0:.2,3:.25,6:.45,8:.45,9:.35,11:.5,14:.5,16:.25,17:.45,18:.35,19:.4,20:.5,21:1.7}}[K]
w=wave.open(K+'_vo.wav'); SR=w.getframerate(); v=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.
hop=SR//200; e=np.sqrt(np.convolve(v**2,np.ones(hop*3)/(hop*3),'same')[::hop]); on=e>.012
def runs(a,b):
    i=int(a*200); j=min(len(on),int(b*200)); R=[]; k=i
    while k<j:
        if on[k]:
            m=k
            while m<j and on[m:m+16].any(): m+=1
            R.append([max(a,k/200-.02),min(b,m/200+.03)]); k=m
        else: k+=1
    return R
segs=[] # old0, old1(voiced end), pause
for i,l in enumerate(J['L']):
    if i in DROP: continue
    a,b=l['t'],l['e']
    for (li,x,y) in CUTW:
        if li==i: a=l['w'][y][0]-.03
    R=runs(a,min(b,l['t']+l['d']+.06))
    for q,(x,y) in enumerate(R):
        last=q==len(R)-1; gap=(R[q+1][0]-y) if not last else 0
        segs.append([x,y,(P.get(i,.13) if last else (min(gap,.30) if gap>.38 else min(gap,.13))),R[q+1][0] if not last else l['e'],i])
# timeline: each seg -> voiced part at speed S, then its pause filled by the footage that followed it
T=0; M=[]; vo=[]
for x,y,p,nx,i in segs:
    vo.append(v[int(x*SR):int(y*SR)]); vo.append(np.zeros(int(p*SR)))
    M.append((T,T+(y-x)/S,x,y)); T+=(y-x)/S
    if p>0: M.append((T,T+p/S,y,max(y+.01,nx-.02))); T+=p/S
END=T
def old(t):
    for a,b,x,y in M:
        if t<b: return x+(y-x)*max(0,t-a)/(b-a)
    return M[-1][3]
def new(o):
    best=None
    for a,b,x,y in M:
        if x-1e-6<=o<=y+.06: return a+(b-a)*min(1,max(0,(o-x)/(y-x)))
        if x>o: return a
    return END
vo=np.concatenate(vo); 
with wave.open('_vt.wav','wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(vo,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','_vt.wav','-af',f'atempo={S}',f'{K}_t_vo.wav'],check=True)
L2=[]
for i,l in enumerate(J['L']):
    cut=set(range(*[c for c in CUTW if c[0]==i][0][1:])) if any(c[0]==i for c in CUTW) else set()
    L2.append(dict(t=new(l['t']),e=new(l['e']-.03),d=l['d']/S,w=[[new(a),b] for a,b in l['w']],drop=i in DROP,cut=sorted(cut)))
json.dump(dict(L=L2,END=END),open(K+'_t.json','w'))
print(K,'was',round(J['END'],1),'now',round(END,1))
if len(sys.argv)>2:
    # patches: name_p1.mp4 start_frame ...
    pt=json.load(open(K+'_patch.json')) if __import__('os').path.exists(K+'_patch.json') else []
    rd=lambda f,ss=0:subprocess.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
    fs=1080*1920*3//2; patch={}
    for f,s0 in pt:
        p=rd(f); k=0
        while True:
            b=p.stdout.read(fs)
            if len(b)<fs: break
            patch[s0+k]=b; k+=1
    src=rd(K+'_final.mp4'); cur=-1; buf=None
    out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',K+'_t_v.mp4'],stdin=subprocess.PIPE)
    for f in range(int(END*FPS)):
        o=int(round(old(f/FPS)*FPS)); 
        while cur<o:
            b=src.stdout.read(fs)
            if len(b)<fs: break
            buf=b; cur+=1
        out.stdin.write(patch.get(o,buf))
    out.stdin.close(); out.wait(); print('video ok')
