import torch,numpy as np,soundfile as sf,perth,subprocess,time
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker=perth.DummyWatermarker
from chatterbox.tts_turbo import ChatterboxTurboTTS as ChatterboxTTS
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
import librosa as _l
_o=_l.load
_r=_l.resample
_l.load=lambda *a,**k:(lambda q:(q[0].astype('float32'),q[1]))(_o(*a,**k))
_l.resample=lambda *a,**k:_r(*a,**k).astype('float32')
torch.set_num_threads(2);m=ChatterboxTTS.from_pretrained(device='cpu');wh=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
T=[("This city used to be an island.",.45,.4,.35),
("Half a mile of open water. Walls as tall as a fifteen story building. No army could touch it.",.5,.4,.4),
("Then a twenty three year old king showed up... with almost no ships.",.6,.35,.45),
("And he looked at the sea, and he basically said: Okay. Then we'll walk.",.75,.3,.5),
("This is Kevin. Kevin isn't real. But everything that's about to happen to him is.",.65,.35,.4),
("And he is going to have a terrible seven months.",.7,.3,.2)]
import re,difflib
n=lambda s:re.sub('[^a-z0-9 ]','',s.lower()).split()
for name,ref in(('B','ref_am_fenrir'),('A','ref_bm_george'),('C','ref_am_onyx_slow')):
    out=[];t0=time.time()
    for i,(t,ex,cfg,p) in enumerate(T):
        best=None
        for k in range(2):
            torch.manual_seed(20+i*7+k);w=m.generate(t,audio_prompt_path=f'/home/claude/alex/v/{ref}.wav').squeeze().numpy()
            z=np.where(np.abs(w)>.012)[0];w=w[max(z[0]-1200,0):z[-1]+1800];x=resample_poly(w,2,3).astype('f4')
            h=' '.join(s.text for s in wh.transcribe(x,language='en')[0]);r=difflib.SequenceMatcher(None,n(t),n(h)).ratio()-max(0,len(w)/m.sr/len(n(t))-.55)
            if best is None or r>best[0]:best=(r,w,h)
            if r>.84:break
        w=best[1];w=w/np.sqrt((w[np.abs(w)>.02]**2).mean())*.1;out+=[np.clip(w,-.97,.97),np.zeros(int(m.sr*p))];print(name,i,round(best[0],2),round(len(w)/m.sr,2),best[2],flush=True)
    sf.write(f'{name}.wav',np.concatenate(out),m.sr);print(name,'time',round(time.time()-t0),flush=True)
