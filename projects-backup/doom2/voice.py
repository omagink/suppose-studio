import json, os, sys, torch, numpy as np, soundfile as sf, perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2)
m = ChatterboxTTS.from_pretrained(device="cpu")
L = json.load(open("lines.json")); REF = "/home/claude/tts/ref_am_onyx_slow.wav"
os.makedirs("vo", exist_ok=True)
for i, x in enumerate(L):
    fn = f"vo/{i:03d}.wav"
    if os.path.exists(fn): continue
    torch.manual_seed(7 + i)
    w = m.generate(x['t'], audio_prompt_path=REF, exaggeration=x['ex'], cfg_weight=.3).squeeze().numpy()
    nz = np.where(np.abs(w) > 0.012)[0]; w = w[max(nz[0]-1800,0):nz[-1]+1500]
    sf.write(fn+'.raw.wav', w, m.sr)
    os.system(f"ffmpeg -v error -y -i {fn}.raw.wav -af atempo=1.06 -ar {m.sr} -ac 1 {fn}.tmp.wav && mv {fn}.tmp.wav {fn} && rm {fn}.raw.wav")
    print(i, flush=True)
print("VO DONE", flush=True)
