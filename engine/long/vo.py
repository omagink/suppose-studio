import numpy as np, soundfile as sf, json, re, difflib, os, hashlib
from scipy.signal import resample_poly,butter,sosfilt
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
from story import S
SR=48000; k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin'); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2); os.makedirs('cache',exist_ok=True)
V={'n':('af_bella',1.0,1.04),'mia':('af_bella',1.02,1.06),'mom':('af_sarah',.92,.97),'ellie':('af_heart',.98,1.09)}
norm=lambda w:re.sub('[^a-z0-9]','',w.lower())
GAP={('a10',1):.3,('b6',1):.25,('b1',1):.4,('b13',1):.35,('b15',1):.3,('c11',1):.35,('c15',1):.4,('d3',1):.35,('d9',1):.3,('d11',1):.4,('e5',1):.35,('f7',1):.35,('f7',2):.4,('f8',1):.5,('g5',1):.35,('h5',1):.45,('g1',1):.45,('h3',1):.3}
def hear(a): return [(w.start-.2,w.word.strip()) for s in m.transcribe(np.concatenate([np.zeros(3200),resample_poly(a,1,3),np.zeros(3200)]).astype('float32'),beam_size=5,language='en',word_timestamps=True,initial_prompt="Ellie, Eleanor, Mia, Mom.")[0] for w in s.words]
def align(c,a,hw):
    d=len(a)/SR; sw=c.split(); sm=difflib.SequenceMatcher(None,[norm(x) for x in sw],[norm(x[1]) for x in hw],autojunk=False); tt=[None]*len(sw)
    for b in sm.get_matching_blocks():
        for q in range(b.size): tt[b.a+q]=max(0,hw[b.b+q][0])
    if tt[0] is None or tt[0]<.15: tt[0]=0
    for q in range(len(sw)):
        if tt[q] is None: nx=next((u for u in range(q,len(sw)) if tt[u] is not None),None); e=tt[nx] if nx else d; tt[q]=tt[q-1]+(e-tt[q-1])/((nx or len(sw))-q+1)
    return sm.ratio(),[(round(x,3),y) for x,y in zip(tt,sw)]
def lvl(a): return a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.12
def seg(c,v):
    f=f"cache/{hashlib.md5((c+str(V[v])+('2' if 'Eleanor' in c else '')).encode()).hexdigest()}"
    if os.path.exists(f+'.npy'): r,tt,h=json.load(open(f+'.json')); return np.load(f+'.npy'),tt,r,h
    vo,sp0,up=V[v]; best=None
    for sp in(sp0,sp0*.93,sp0*1.07,sp0*.86):
        a,sr=k.create(c.replace('Eleanor','Ellen-or'),voice=vo,speed=sp,lang='en-us'); z=np.where(np.abs(a)>.012)[0]; a=a[max(z[0]-300,0):z[-1]+1100]; a=lvl(resample_poly(a,200,int(100*up))); a[-400:]*=np.linspace(1,0,400); hw=hear(a); r,tt=align(c,a,hw)
        if best is None or r>best[2]+.01: best=(a,tt,r,' '.join(x[1] for x in hw))
        if r>.95: break
    np.save(f+'.npy',best[0]); json.dump([best[2],best[1],best[3]],open(f+'.json','w')); return best
T=.03; full=[np.zeros(int(T*SR))]; D=[]
for i,v,t,p in S:
    t0=T; W=[]
    ch=[t] if v=='dad' else [x for x in re.split(r'(?<=[.?!])\s+|(?<=called,)\s+|(?<=wrote,)\s+',t) if x]
    for j,c in enumerate(ch):
        if j: g=int(GAP.get((i,j),.2)*SR); full.append(np.zeros(g)); T+=g/SR
        if v=='dad': a,sr=sf.read(f'dad/{i}.wav'); a=lvl(resample_poly(a,SR//1000,sr//1000)); a=sosfilt(butter(2,70,'high',fs=SR,output='sos'),a); a[-600:]*=np.linspace(1,0,600); hw=hear(a); r,tt=align(c,a,hw); h=' '.join(x[1] for x in hw)
        else: a,tt,r,h=seg(c,v)
        if r<=.95: print('  ?',i,c,'|',h)
        a=np.asarray(a).copy()
        if v=='ellie' and i[0] in 'ef': a=sosfilt(butter(2,[320,3600],'band',fs=SR,output='sos'),a)*1.5
        W+=[[round(T+x,3),y] for x,y in tt]; full.append(a); T+=len(a)/SR
    D.append(dict(id=i,t=round(t0,3),v=v,w=W,s=round(T,3))); g=int(p*SR); full.append(np.zeros(g)); T+=g/SR; D[-1]['e']=round(T,3)
a=np.concatenate(full); sf.write('long_vo.wav',a,SR); h=SR//60; e=np.sqrt(np.convolve(a**2,np.ones(h*2)/(h*2),'same')[::h]); e=np.clip(e/np.percentile(e[e>.01],92),0,1)
json.dump(dict(L=D,END=T,env=[round(float(x),2) for x in e]),open('long.json','w')); print('total',round(T,1),'s'); [print(l['id'],l['t']) for l in D if l['id'][1:]=='1']
