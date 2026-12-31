import numpy as np, soundfile as sf, json, sys, re, difflib
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
from story import S
SR=48000; k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin'); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
norm=lambda w:re.sub('[^a-z0-9]','',w.lower())
X={('rm2',4,1):.2,('rm2',5,2):.3,('rm2',8,1):.25,('rm2',8,2):.25,('rm2',11,1):.3,('rm2',13,1):.3,('sh2',0,2):.35,('sh2',2,2):.35,('sh2',3,2):.35,('sh2',5,2):.35,('sh2',9,1):.4,('sh2',11,1):.35,('al2',7,1):.4,('al2',9,2):.4,('al2',5,1):.35,('al2',13,1):.35,('rm',9,1):.3,('rm',2,1):.2,('rm',2,2):.2,('rm',8,2):.25,('rm',11,1):.4,('sh',4,2):.35,('sh',3,1):.35,('sh',8,1):.35,('sh',10,1):.45,('sh',11,1):.4,('al',5,1):.3,('al',5,2):.35,('al',5,3):.45,('al',8,1):.4,('al',9,1):.4,('al',2,1):.3}
def chunks(t): return [x for x in re.split(r'(?<=[.?!])\s+|(?<=says,)\s+|(?<=said,)\s+|(?<=called,)\s+|(?<=types,)\s+',t) if x]
def seg(c,vo,sp0,up):
    best=None
    for sp in(sp0,sp0*.93,sp0*1.07,sp0*.87):
        a,sr=k.create(c,voice=vo,speed=sp,lang='en-us'); z=np.where(np.abs(a)>.012)[0]; a=a[max(z[0]-300,0):z[-1]+1100]; a=resample_poly(a,200,int(100*up)); a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.12; f=400; a[-f:]*=np.linspace(1,0,f)
        hw=[(w.start,w.word.strip()) for s in m.transcribe(np.concatenate([np.zeros(3200),resample_poly(a,1,3),np.zeros(3200)]).astype('float32'),beam_size=5,language='en',word_timestamps=True,initial_prompt="Kai, Jordan, Bri, Nora, Ava, Ellie, Mom.")[0] for w in s.words]
        sw=c.split(); sm=difflib.SequenceMatcher(None,[norm(x) for x in sw],[norm(x[1]) for x in hw],autojunk=False); r=sm.ratio()
        if best is None or r>best[0]+.01: best=(r,a,hw,sm)
        if r>.95: break
    r,a,hw,sm=best; d=len(a)/SR; tt=[None]*len(sw)
    for b in sm.get_matching_blocks():
        for q in range(b.size): tt[b.a+q]=max(0,hw[b.b+q][0]-.2)
    if tt[0] is None or tt[0]<.15: tt[0]=0
    for q in range(len(sw)):
        if tt[q] is None: nx=next((u for u in range(q,len(sw)) if tt[u] is not None),None); e=tt[nx] if nx else d; tt[q]=tt[q-1]+(e-tt[q-1])/((nx or len(sw))-q+1)
    return a,d,list(zip(tt,sw)),None if r>.95 else (c,' '.join(x[1] for x in hw))
for n in sys.argv[1].split(','):
    vo,sp,up,LL=S[n]; T=.04; full=[np.zeros(int(T*SR))]; D=[]; bad=[]
    for i,(t,p) in enumerate(LL):
        t0=T; W=[]
        for j,c in enumerate(chunks(t)):
            if j: g=int(X.get((n,i,j),.22)*SR); full.append(np.zeros(g)); T+=g/SR
            a,d,w,b=seg(c,vo,sp,up)
            if b: bad.append((i,)+b)
            W+=[[round(T+x,3),y] for x,y in w]; full.append(a); T+=len(a)/SR
        D.append(dict(t=round(t0,3),v='n',w=W,s=round(T,3))); g=int(p*SR); full.append(np.zeros(g)); T+=g/SR; D[-1]['e']=round(T,3)
    a=np.concatenate(full); sf.write(f'{n}_vo.wav',a,SR); h=SR//60; e=np.sqrt(np.convolve(a**2,np.ones(h*2)/(h*2),'same')[::h]); e=np.clip(e/np.percentile(e[e>.01],92),0,1)
    json.dump(dict(L=D,END=T,env=[round(float(x),2) for x in e]),open(f'{n}.json','w')); print(n,round(T,1),bad); [print(i,l['t'],l['s'],' '.join(x[1] for x in l['w'])) for i,l in enumerate(D)]
