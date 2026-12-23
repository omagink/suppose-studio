import time, torch, numpy as np, soundfile as sf, perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.tts_turbo import ChatterboxTurboTTS
torch.set_num_threads(2)
t=time.time(); m = ChatterboxTurboTTS.from_pretrained(device="cpu"); print('load',time.time()-t, flush=True)
REF="/home/claude/tts/ref_am_onyx_slow.wav"
for i,txt in enumerate(["Spoiler warning. This is the entire ending of Avengers: Doomsday. If you haven't seen it, leave now. Seriously.",
  "Two planets, from two different universes, drifting toward each other in the sky. Then they hit. And both universes are just gone."]):
    torch.manual_seed(7); t=time.time()
    w=m.generate(txt, audio_prompt_path=REF, temperature=0.8, norm_loudness=False).squeeze().numpy()
    sf.write(f't{i}.wav',w,m.sr); print(i,'gen',round(time.time()-t,1),'audio',round(len(w)/m.sr,1), flush=True)
