import json, os, sys, torch, numpy as np, soundfile as sf, perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2)
m = ChatterboxTTS.from_pretrained(device="cpu")
L = json.load(open("lines.json")); REF = "/home/claude/tts/ref_am_onyx_slow.wav"
for arg in sys.argv[1:]:
    i, seed = map(int, arg.split(':'))
    torch.manual_seed(seed)
    w = m.generate(L[i]['t'], audio_prompt_path=REF, exaggeration=.45, cfg_weight=.35).squeeze().numpy()
    nz = np.where(np.abs(w) > 0.012)[0]; w = w[max(nz[0]-2400,0):nz[-1]+1800]
    sf.write(f'redo/{i:03d}_{seed}.wav', w, m.sr); print('done', i, seed, len(w)/m.sr, flush=True)
