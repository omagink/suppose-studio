import json, os, sys, torch, numpy as np, soundfile as sf, perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.tts_turbo import ChatterboxTurboTTS
torch.set_num_threads(2)
D = sys.argv[1]; IDX = [int(x) for x in sys.argv[2].split(',')]
m = ChatterboxTurboTTS.from_pretrained(device="cpu"); m.prepare_conditionals("/home/claude/tts/ref_am_onyx_slow.wav", norm_loudness=False)
L = json.load(open(f"{D}/lines.json")); os.makedirs(f"{D}/redo", exist_ok=True)
for i in IDX:
    for sd in (101, 202):
        torch.manual_seed(sd); w = m.generate(L[i]['t'], temperature=0.7, norm_loudness=False).squeeze().numpy()
        nz = np.where(np.abs(w) > 0.01)[0]; w = w[max(nz[0]-1800,0):nz[-1]+1500]
        w = w * (0.09 / max(np.sqrt(np.mean(w**2)), 1e-4)); w = np.clip(w, -0.98, 0.98)
        fn = f"{D}/redo/{i:03d}_{sd}"; sf.write(fn + '.raw.wav', w, m.sr)
        os.system(f"ffmpeg -v error -y -i {fn}.raw.wav -af atempo=1.1 -ar {m.sr} -ac 1 {fn}.wav && rm {fn}.raw.wav"); print('done', i, sd, flush=True)
