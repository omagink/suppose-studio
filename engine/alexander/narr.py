# resumable narration: one wav + json per spoken chunk, voice 1 (Chatterbox Turbo, fenrir reference)
import re,os,json,sys,difflib,time,numpy as np,soundfile as sf,torch,perth,librosa
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker=perth.DummyWatermarker
_o,_r=librosa.load,librosa.resample
librosa.load=lambda *a,**k:(lambda q:(q[0].astype('float32'),q[1]))(_o(*a,**k)); librosa.resample=lambda *a,**k:_r(*a,**k).astype('float32')
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
os.chdir('/home/claude/alex')
t=open('script.md').read().split('### Cold open')[1]; parts=re.split(r'\n### .*\n',t); C=[]
for pi,p in enumerate(parts):
    for para in [x.strip() for x in p.split('\n\n') if x.strip()]:
        para=para.replace('**','').replace('REHOOK: ',''); S=re.split(r'(?<=[.?!])\s+',para); buf=''
        for i,s in enumerate(S):
            buf=(buf+' '+s).strip()
            if len(buf)>70 or i==len(S)-1: C.append((pi,buf,i==len(S)-1)); buf=''
json.dump(C,open('n/chunks.json','w'),indent=0)
if len(sys.argv)>1: print(len(C)); [print(i,c) for i,c in enumerate(C[:8])]; sys.exit()
ones='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
def norm(s):
    s=s.lower().replace("15,000","fifteen thousand").replace("30,000","thirty thousand").replace("8,000","eight thousand").replace("2,000","two thousand")
    s=re.sub(r'\b\d+(st|nd|rd|th)?\b',lambda m:'#',s); s=re.sub(r"\b(a hundred and fifty|twenty-three|a hundred and twenty|two hundred|thirteen|eighteen|eighty|hundred|332|three thirty two|"+'|'.join(ones)+r")\b",'#',s); s=re.sub('[^a-z# ]','',s); return re.sub(r'(# ?)+','# ',s).split()
say=lambda s:s.replace('332 BC','three thirty-two B.C.').replace('Admetus','Ad-meetus')
torch.set_num_threads(2); m=ChatterboxTurboTTS.from_pretrained(device='cpu'); w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2); T0=time.time()
done=0
for i,(pi,s,_) in enumerate(C):
    f=f'n/{i:03d}'
    if done>=14: print('BATCH',flush=True); os._exit(3)
    if os.path.exists(f+'.json'): continue
    best=None
    for k in range(4):
        torch.manual_seed(500+i*11+k); a=m.generate(say(s),audio_prompt_path='v/ref_am_fenrir.wav').squeeze().numpy(); z=np.where(np.abs(a)>.012)[0]
        if len(z)<10: continue
        a=a[max(z[0]-900,0):z[-1]+1800]; x=np.concatenate([np.zeros(3200),resample_poly(a,2,3),np.zeros(4800)]).astype('f4')
        W=[(round(float(q.start)-.2,3),round(float(q.end)-.2,3),q.word.strip()) for y in w.transcribe(x,language='en',word_timestamps=True,initial_prompt='Alexander, Tyre, Kevin, Admetus, Sidon, Cyprus.')[0] for q in y.words]
        r=difflib.SequenceMatcher(None,norm(s),norm(' '.join(q[2] for q in W)),autojunk=False).ratio(); rate=len(a)/m.sr/max(1,len(s.split())); r2=r-max(0,rate-.52)*.6
        if best is None or r2>best[0]: best=(r2,r,a,W)
        if r2>.93: break
    r2,r,a,W=best; a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.1; sf.write(f+'.wav',np.clip(a,-.97,.97).astype('float32'),m.sr)
    json.dump(dict(p=pi,t=s,r=round(r,3),d=round(len(a)/m.sr,3),w=W),open(f+'.json','w')); done+=1; print(i,len(C),round(r,2),k+1,round(len(a)/m.sr,1),round(time.time()-T0),s[:50],'|' if r>.9 else '| HEARD '+' '.join(q[2] for q in W),flush=True)
print('ALLDONE',flush=True)
