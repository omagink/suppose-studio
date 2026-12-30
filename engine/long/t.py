import numpy as np
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin'); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
print(k.tokenizer.phonemize('He calls her Eleanor. Eleanor Rose.','en-us'))
for v,sp,T in(('af_sarah',.92,'He calls her %s.'),('af_bella',1.0,'%s Rose.')):
  for n in('Eleanor','Ellenor','Ellanor','Elanore','Ella-nor','Ellen-or'):
    a,sr=k.create(T%n,voice=v,speed=sp,lang='en-us'); print(v,n,k.tokenizer.phonemize(T%n,'en-us'),'|',' '.join(s.text for s in m.transcribe(resample_poly(a,2,3).astype('float32'),beam_size=5,language='en')[0]))
