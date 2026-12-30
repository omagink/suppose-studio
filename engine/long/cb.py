import torch,soundfile as sf,numpy as np,time,re
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel
torch.set_num_threads(2); m=ChatterboxTurboTTS.from_pretrained(device='cpu'); sr=m.sr; w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
L=["You got tall.","Is Ellie here?","Okay. That's smart. But first, ask her where the other half of your blanket is.","So we each took one."]
n=lambda s:re.sub('[^a-z ]','',s.lower()).split()
def f0(x):
    import librosa; y=librosa.yin(x.astype('float32'),fmin=60,fmax=300,sr=sr); return round(float(np.median(y)))
for name,ref in(('onyx','r_am_onyx.wav'),('fenrir','r_am_fenrir.wav'),('eric','r_am_eric.wav')):
    out=[]; t0=time.time(); bad=0; f=[]
    for t in L:
        for seed in(3,7,11,19):
            torch.manual_seed(seed); a=(m.generate(t,audio_prompt_path=ref,norm_loudness=False) if ref else m.generate(t)).squeeze().numpy()
            z=np.where(np.abs(a)>.012)[0]; a=a[max(z[0]-900,0):z[-1]+2000]
            h=' '.join(s.text for s in w.transcribe(np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype('float32'),beam_size=5,language='en')[0])
            if len(set(n(t))-set(n(h)))<=(1 if 'Ellie' in t else 0): break
        else: bad+=1
        f.append(round(len(a)/sr,1)); a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.1; out+=[a,np.zeros(int(.45*sr))]; print('  ',h)
    x=np.concatenate(out); sf.write(f'c_{name}.wav',x,sr); print(name,'bad',bad,f,round(time.time()-t0),'s')
