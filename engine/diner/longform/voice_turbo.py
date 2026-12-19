import json, os, sys, torch, numpy as np, soundfile as sf, perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.tts_turbo import ChatterboxTurboTTS
torch.set_num_threads(2)
m = ChatterboxTurboTTS.from_pretrained(device="cpu"); REF = "/home/claude/tts/ref_am_onyx_slow.wav"
m.prepare_conditionals(REF, norm_loudness=False)
CNT = 0
for D in sys.argv[1:]:
    L = json.load(open(f"{D}/lines.json")); os.makedirs(f"{D}/vo", exist_ok=True)
    for i, x in enumerate(L):
        fn = f"{D}/vo/{i:03d}.wav"
        if os.path.exists(fn): continue
        torch.manual_seed(7 + i)
        w = m.generate(x['t'], temperature=0.8, norm_loudness=False).squeeze().numpy()
        nz = np.where(np.abs(w) > 0.01)[0]; w = w[max(nz[0]-1800,0):nz[-1]+1500]
        w = w * (0.09 / max(np.sqrt(np.mean(w**2)), 1e-4)); w = np.clip(w, -0.98, 0.98)
        sf.write(fn+'.raw.wav', w, m.sr)
        os.system(f"ffmpeg -v error -y -i {fn}.raw.wav -af atempo=1.1 -ar {m.sr} -ac 1 {fn}.tmp.wav && mv {fn}.tmp.wav {fn} && rm {fn}.raw.wav")
        print(D, i, flush=True); CNT += 1
        if CNT >= 15: sys.exit(3)
    print("DONE", D, flush=True)
