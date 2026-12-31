# Voice 1 for the town shorts: Chatterbox Turbo + fenrir ref, several takes per chunk, pitch and word checks
import re,os,json,sys,difflib,numpy as np,soundfile as sf,torch,perth,librosa,subprocess,tempfile
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker=perth.DummyWatermarker
_o,_r=librosa.load,librosa.resample
librosa.load=lambda *a,**k:(lambda q:(q[0].astype('float32'),q[1]))(_o(*a,**k)); librosa.resample=lambda *a,**k:_r(*a,**k).astype('float32')
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
from story import S
SR=48000; UP=1.10
torch.set_num_threads(2); m=ChatterboxTurboTTS.from_pretrained(device='cpu'); w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
num={'6':'six','6000000':'six million','one percent':'1 percent','three percent':'3 percent','one':'1','three':'3','five':'5','nine':'9','eleven':'11'}
def nz(x): x=x.lower().replace('%',' percent').replace('5:00','five').replace('o clock',''); x=re.sub(r"[^a-z0-9 ]",'',x); return [ {v:k for k,v in num.items() if ' ' not in k}.get(q,q) for q in x.split()]
for n in sys.argv[1].split(','):
    T=.05; full=[np.zeros(int(.05*SR))]; D=[]
    for i,(t,p) in enumerate(S[n]):
        parts=[x for x in re.split(r'(?<=[.?!])\s+',t) if x]; C=[]
        for q in parts:
            if C and len(C[-1])<28: C[-1]+=' '+q
            else: C.append(q)
        W=[]; t0=T
        for j,c in enumerate(C):
            if j: g=.2; full.append(np.zeros(int(g*SR))); T+=int(g*SR)/SR
            best=None
            for k in range(5):
                torch.manual_seed(700+i*31+j*7+k); a=m.generate(c,audio_prompt_path='/home/claude/alex/v/ref_am_fenrir.wav').squeeze().numpy(); z=np.where(np.abs(a)>.012)[0]; a=a[max(z[0]-500,0):z[-1]+1400]
                x=np.concatenate([np.zeros(3200),resample_poly(a,2,3),np.zeros(4800)]).astype('f4'); hw=[(float(q.start)-.2,q.word.strip()) for s in w.transcribe(x,language='en',word_timestamps=True)[0] for q in s.words]
                sw=c.split(); sm=difflib.SequenceMatcher(None,[' '.join(nz(q)) for q in sw],[' '.join(nz(q[1])) for q in hw],autojunk=False); r=sm.ratio()
                f0=librosa.yin(a.astype('f4'),fmin=65,fmax=320,sr=m.sr); e=librosa.feature.rms(y=a.astype('f4'),frame_length=2048,hop_length=512)[0][:len(f0)]; f=float(np.median(f0[:len(e)][e>.25*e.max()])); rate=len(a)/m.sr/len(sw)
                sc=r-abs(12*np.log2(f/129))*.03-max(0,rate-.42)*.8
                if best is None or sc>best[0]: best=(sc,r,f,a,hw,sm)
                if sc>.93: break
            sc,r,f,a,hw,sm=best
            with tempfile.TemporaryDirectory() as d: sf.write(d+'/a.wav',a,m.sr); subprocess.run(['ffmpeg','-v','error','-y','-i',d+'/a.wav','-af',f'atempo={UP}','-ar',str(SR),d+'/b.wav'],check=True); b=sf.read(d+'/b.wav')[0]
            b=b/np.sqrt((b[np.abs(b)>.02]**2).mean())*.12; b=np.clip(b,-.98,.98); b[-400:]*=np.linspace(1,0,400); d=len(b)/SR; sw=c.split(); tt=[None]*len(sw)
            for q in sm.get_matching_blocks():
                for u in range(q.size): tt[q.a+u]=max(0,hw[q.b+u][0]/UP)
            if tt[0] is None or tt[0]<.15: tt[0]=0
            for q in range(len(sw)):
                if tt[q] is None: nx=next((u for u in range(q,len(sw)) if tt[u] is not None),None); e=tt[nx] if nx else d; tt[q]=tt[q-1]+(e-tt[q-1])/((nx or len(sw))-q+1)
            W+=[[round(T+x,3),y] for x,y in zip(tt,sw)]; full.append(b); T+=d; print(n,i,j,round(r,2),round(f),round(d,2),c if r>.93 else c+'  >> '+' '.join(q[1] for q in hw),flush=True)
        D.append(dict(t=t0,d=T-t0,e=T+p,w=W)); full.append(np.zeros(int(p*SR))); T+=int(p*SR)/SR
    y=np.concatenate(full); sf.write(f'{n}_vo.wav',y,SR); h=800; e=np.sqrt(np.convolve(y**2,np.ones(1600)/1600,'same')[::h]); e=np.clip(e/np.percentile(e[e>.01],92),0,1); json.dump(dict(L=D,END=T,env=[round(float(x),2) for x in e]),open(f'{n}.json','w')); print('OK',n,round(T,1),flush=True)
