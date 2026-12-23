import json, os, sys, torch, numpy as np, soundfile as sf, perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2)
m = ChatterboxTTS.from_pretrained(device="cpu")
L = json.load(open("lines.json")); REF = "/home/claude/tts/ref_am_onyx_slow.wav"
part, n = int(sys.argv[1]), int(sys.argv[2])
os.makedirs("vo", exist_ok=True)
for i, x in enumerate(L):
    if i % n != part: continue
    fn = f"vo/{i:03d}.wav"
    if os.path.exists(fn): continue
    torch.manual_seed(11 + i)
    w = m.generate(x['t'], audio_prompt_path=REF, exaggeration=.45, cfg_weight=.35).squeeze().numpy()
    nz = np.where(np.abs(w) > 0.012)[0]; w = w[max(nz[0]-2400,0):nz[-1]+1800]
    sf.write(fn+'.tmp.wav', w, m.sr); os.rename(fn+'.tmp.wav', fn); print(i, round(len(w)/m.sr,1), flush=True)
print("VO DONE", flush=True)
