import numpy as np, soundfile as sf, json, sys, re, difflib
from scipy.signal import resample_poly,butter,sosfilt
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
from story import S
SR=48000; k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin'); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
norm=lambda w:re.sub('[^a-z0-9]','',w.lower())
CF={'n':('af_heart',1.02,1.05),'t':('af_sky',.86,1.2)}
X={('dot1',2,1):.2,('dot1',7,1):.35,('dot1',14,1):.45,('dot1',14,2):.5,('dot1',10,1):.4,('dot1',10,2):.45,('dot1',17,1):.5,('dot1',17,2):.35,('dot2',5,2):.5,('dot2',11,2):.45,('dot2',11,1):.3}
def chunks(t): return [x for x in re.split(r'(?<=[.?!])\s+|(?<=says,)\s+',t) if x]
def seg(c,v):
    vo,sp0,up=CF[v]; best=None
    for sp in(sp0,sp0*.93,sp0*1.07):
        a,sr=k.create(c,voice=vo,speed=sp,lang='en-us'); z=np.where(np.abs(a)>.012)[0]; a=a[max(z[0]-300,0):z[-1]+1100]; a=resample_poly(a,200,int(100*up)); a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.12; f=400; a[-f:]*=np.linspace(1,0,f)
        hw=[(w.start,w.word.strip()) for s in m.transcribe(np.concatenate([np.zeros(3200),resample_poly(a,1,3),np.zeros(3200)]).astype('float32'),beam_size=5,language='en',word_timestamps=True,initial_prompt="Zoe, Theo, Mom, Dad.")[0] for w in s.words]
        sw=c.split(); sm=difflib.SequenceMatcher(None,[norm(x) for x in sw],[norm(x[1]) for x in hw],autojunk=False); r=sm.ratio()
        if best is None or r>best[0]+.01: best=(r,a,hw,sm)
        if r>.95: break
    r,a,hw,sm=best; d=len(a)/SR; tt=[None]*len(sw)
    for b in sm.get_matching_blocks():
        for q in range(b.size): tt[b.a+q]=max(0,hw[b.b+q][0]-.2)
    if tt[0] is None or tt[0]<.15: tt[0]=0
    for q in range(len(sw)):
        if tt[q] is None: nx=next((u for u in range(q,len(sw)) if tt[u] is not None),None); e=tt[nx] if nx else d; tt[q]=tt[q-1]+(e-tt[q-1])/((nx or len(sw))-q+1)
    if v=='t': a=sosfilt(butter(3,1500,'low',fs=SR,output='sos'),a)*1.25; e=np.zeros(len(a)+int(.3*SR)); e[:len(a)]=a; [e.__setitem__(slice(int(q*SR),int(q*SR)+len(a)),e[int(q*SR):int(q*SR)+len(a)]+a*g) for q,g in((.055,.25),(.11,.14))]; a=e; d=len(a)/SR
    return a,d,list(zip(tt,sw)),None if r>.95 else (c,' '.join(x[1] for x in hw))
for n in sys.argv[1].split(','):
    T=.04; full=[np.zeros(int(T*SR))]; D=[]; bad=[]
    for i,(v,t,p) in enumerate(S[n]):
        t0=T; W=[]
        for j,c in enumerate(chunks(t)):
            if j: g=int(X.get((n,i,j),.24)*SR); full.append(np.zeros(g)); T+=g/SR
            a,d,w,b=seg(c,v); 
            if b: bad.append((i,)+b)
            W+=[[round(T+x,3),y] for x,y in w]; full.append(a); T+=len(a)/SR
        D.append(dict(t=round(t0,3),v=v,w=W,s=round(T,3))); g=int(p*SR); full.append(np.zeros(g)); T+=g/SR; D[-1]['e']=round(T,3)
    a=np.concatenate(full); sf.write(f'{n}_vo.wav',a,SR); h=SR//60; e=np.sqrt(np.convolve(a**2,np.ones(h*2)/(h*2),'same')[::h]); e=np.clip(e/np.percentile(e[e>.01],92),0,1)
    json.dump(dict(L=D,END=T,env=[round(float(x),2) for x in e]),open(f'{n}.json','w')); print(n,round(T,1),bad); [print(i,l['t'],l['s'],l['e'],' '.join(x[1] for x in l['w'])) for i,l in enumerate(D)]
