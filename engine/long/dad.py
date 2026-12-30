# Dad's lines with Chatterbox. python dad.py <ref.wav|none>
import sys,torch,soundfile as sf,numpy as np,re,os
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel
from story import S
ref=None if sys.argv[1]=='none' else sys.argv[1]; torch.set_num_threads(2); m=ChatterboxTurboTTS.from_pretrained(device='cpu'); sr=m.sr; w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2); os.makedirs('dad',exist_ok=True)
n=lambda s:re.sub('[^a-z ]','',s.lower()).split()
for i,v,t,p in S:
    if v!='dad': continue
    best=None
    for seed in(3,7,11,19,23):
        torch.manual_seed(seed); a=(m.generate(t,audio_prompt_path=ref,norm_loudness=False) if ref else m.generate(t)).squeeze().numpy(); z=np.where(np.abs(a)>.012)[0]; a=a[max(z[0]-500,0):z[-1]+1800]
        h=' '.join(s.text for s in w.transcribe(np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype('float32'),beam_size=5,language='en',initial_prompt='Ellie, Eleanor.')[0]); miss=len(set(n(t))-set(n(h)))+abs(len(n(h))-len(n(t)))
        if best is None or miss<best[0]: best=(miss,a,h)
        if miss==0: break
    sf.write(f'dad/{i}.wav',best[1],sr); print(i,best[0],round(len(best[1])/sr,2),best[2])
