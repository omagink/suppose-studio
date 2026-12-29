import re,numpy as np
from scipy.signal import resample_poly,butter,sosfilt
import soundfile as sf
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin'); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
print([v for v in k.get_voices() if v[0] in 'ab'])
for v in('af_bella','af_nicole','af_sarah','am_puck','bf_emma','af_heart','am_liam'):
  for t in("Zoe? It's me. Let me in.","Zoe, it's me. Let me in!"):
    for sp,up in((.8,1.2),):
      a,sr=k.create(t,voice=v,speed=sp,lang='en-us'); a=resample_poly(a,200,int(100*up)); a=a/np.abs(a).max()*.8; a=sosfilt(butter(2,2600,'low',fs=48000,output='sos'),a)
      s=' '.join(x.text for x in m.transcribe(np.concatenate([np.zeros(4800),resample_poly(a,1,3),np.zeros(4800)]).astype('float32'),beam_size=5,language='en')[0]); print(v,t[3],round(len(a)/48000,2),'|',s)
