import numpy as np, soundfile as sf, json, sys, re, difflib
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
from story import S
V,SP,UP='am_adam',.88,1.4; SR=48000
k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin'); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
norm=lambda w:re.sub('[^a-z0-9]','',w.lower())
# extra beats before a line's chunk: (story,line,chunk)->seconds
X={('btn1b',10,1):.3,('btn1b',13,2):.3,('btn1b',13,3):.25,('btn1b',14,1):.3,('btn1b',15,1):.35,('btn1b',17,1):.4,('btn1b',18,1):.3,('btn1b',18,2):.35,('btn2',0,1):.3,('btn2',2,1):.3,('btn2',2,2):.2,('btn2',8,1):.4,('btn2',8,2):.35,('btn2',11,1):.35,('btn2',11,2):.2,('btn2',13,2):.3,('ny',11,1):.5,('ny',11,2):.5,('ny',2,1):.12,('ny',4,1):.15,('ny',8,1):.2,('ny',9,1):.3,('ny',9,2):.15,('btn1',9,1):.3,('btn1',12,2):.3,('btn1',12,3):.25,('btn1',13,1):.3,('btn1',14,1):.35,('btn1',17,1):.4,('btn1',18,1):.3,('btn1',18,2):.35,('bend',2,2):.35,('bend',10,1):.35,('bend',10,2):.5,('bend',16,2):.35,('bend',17,1):.3,('bend',6,3):.3,('mute',15,1):.12,('mute',10,1):.2,('mute',8,1):.35,('mute',17,1):.35,('mute',20,1):.25,('mute',20,2):.25,('jars',18,1):.3,('jars',18,2):.35,('jars',10,2):.4,('jars',21,2):.35,('jars',22,1):.35,('jars',25,1):.35,('pick',15,2):.35,('pick',23,1):.35,('pick',5,1):.25,('pick',7,1):.25,('lie',10,1):.35,('lie',11,1):.4,('lie',12,1):.4,('lie',17,2):.45,('lie',21,2):.45,('words',6,1):.4,('words',8,1):.3,('words',13,1):.35,('words',16,2):.55,('words',17,1):.4,('words',19,2):.35,('words',25,1):.45,('knock',4,1):.35,('knock',4,2):.45,('knock',9,1):.35,('knock',12,1):.4,('knock',16,2):.35,('knock',22,1):.3,('call',1,1):.3,('call',4,1):.4,('call',7,2):.35,('call',9,1):.42,('call',21,1):.45,('call',21,2):.3,('call',13,1):.35,('cake',4,2):.45,('cake',7,3):.45,('cake',5,1):.35,('cake',20,2):.4,('cake',16,2):.3,('nine',3,1):.45,('nine',4,1):.3,('nine',4,3):.3,('nine',5,1):.4,('nine',6,1):.3,('nine',8,2):.45,('nine',16,2):.35,('nine',17,1):.25}
def chunks(t): 
    p=re.split(r'(?<=[.?!])\s+|(?<=said,)\s+|(?<=\bsay,)\s+|(?<=says,)\s+',t); return [x for x in p if x]
for n in sys.argv[1].split(','):
    T=.05; full=[np.zeros(int(.05*SR))]; D=[]; bad=[]
    for i,(t,p) in enumerate(S[n]):
        W=[]; t0=T; C=chunks(t)
        for j,c in enumerate(C):
            if j: g=X.get((n,i,j),.27 if re.search(r'[.?!]$',C[j-1]) else .15); full.append(np.zeros(int(g*SR))); T+=int(g*SR)/SR
            best=None
            for sp in(SP,SP*.93,SP*1.06):
                a,sr=k.create(c,voice=V,speed=sp,lang='en-us'); z=np.where(np.abs(a)>.012)[0]; a=a[max(z[0]-300,0):z[-1]+900]; a=resample_poly(a,200,int(100*UP)); a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.12; a=np.clip(a,-.98,.98); f=min(len(a),400); a[-f:]*=np.linspace(1,0,f)
                hw=[(w.start,w.word.strip()) for s in m.transcribe(np.concatenate([np.zeros(3200),resample_poly(a,1,3),np.zeros(3200)]).astype('float32'),beam_size=5,language='en',word_timestamps=True,initial_prompt="Eli, Kevin, Mister Lou, Mom, Dad.")[0] for w in s.words]
                sw=c.split(); sm=difflib.SequenceMatcher(None,[norm(x) for x in sw],[norm(x[1]) for x in hw],autojunk=False); r=sm.ratio()
                if best is None or r>best[0]+.01: best=(r,a,hw,sm)
                if r>.95: break
            r,a,hw,sm=best; d=len(a)/SR; tt=[None]*len(sw)
            for b in sm.get_matching_blocks():
                for q in range(b.size): tt[b.a+q]=max(0,hw[b.b+q][0]-.2)
            if tt[0] is None or tt[0]<.15: tt[0]=0
            for q in range(len(sw)):
                if tt[q] is None: nx=next((u for u in range(q,len(sw)) if tt[u] is not None),None); e=tt[nx] if nx else d; tt[q]=tt[q-1]+(e-tt[q-1])/((nx or len(sw))-q+1)
            if r<.9: bad.append((i,c,' '.join(x[1] for x in hw)))
            W+=[[round(T+x,3),y] for x,y in zip(tt,sw)]; full.append(a); T+=d
        e=p*1.3+.06; D.append(dict(t=t0,d=T-t0,e=T+e,w=W)); full.append(np.zeros(int(e*SR))); T+=int(e*SR)/SR
    sf.write(f'{n}_vo.wav',np.concatenate(full),SR); json.dump(dict(L=D,END=T),open(f'{n}.json','w')); print(n,round(T,1),'s',bad)

# loudness envelope at 60 Hz for lip sync
for n in sys.argv[1].split(','):
    a,sr=sf.read(f'{n}_vo.wav'); h=sr//60; e=np.sqrt(np.convolve(a**2,np.ones(h*2)/(h*2),'same')[::h]); e=np.clip(e/np.percentile(e[e>.01],92),0,1); d=json.load(open(f'{n}.json')); d['env']=[round(float(x),2) for x in e]; json.dump(d,open(f'{n}.json','w'))
