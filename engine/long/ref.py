import soundfile as sf,numpy as np
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin')
L=["You got tall.","Is Ellie here?","Okay. That's smart. But first, ask her where the other half of your blanket is.","So, we each took one."]
for v,sp in(('am_fenrir',.92),('am_onyx',.9),('bm_george',.95),('am_eric',.92)):
    out=[]
    for t in L: a,sr=k.create(t,voice=v,speed=sp,lang='en-us'); out+=[a,np.zeros(int(sr*.45))]
    sf.write(f'k_{v}.wav',np.concatenate(out),sr)
    a,sr=k.create("I used to come here every year. I would stand right over there, by the fence, and I would just watch. I never said anything. I thought that was the right thing to do. Now I am not so sure.",voice=v,speed=.95,lang='en-us'); sf.write(f'r_{v}.wav',a,sr)
