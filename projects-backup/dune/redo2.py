import os, sys, torch, numpy as np, soundfile as sf, perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2)
m = ChatterboxTTS.from_pretrained(device="cpu"); REF = "/home/claude/tts/ref_am_onyx_slow.wav"
JOBS = [(7, "Whoever controls the spice, controls everything.", [101, 202]),
        (33, "One of them is played by Robert Pattinson. Sigh-tail. A Face Dancer. A shapeshifter who can become anyone.", [101, 202])]
for i, txt, seeds in JOBS:
    for sd in seeds:
        torch.manual_seed(sd)
        w = m.generate(txt, audio_prompt_path=REF, exaggeration=.45, cfg_weight=.35).squeeze().numpy()
        nz = np.where(np.abs(w) > 0.012)[0]; w = w[max(nz[0]-2400,0):nz[-1]+1800]
        sf.write(f'redo/{i:03d}_{sd}.wav', w, m.sr); print('done', i, sd, round(len(w)/m.sr,1), flush=True)
