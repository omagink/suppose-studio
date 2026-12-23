import json, os, torch, numpy as np, soundfile as sf, perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2)
m = ChatterboxTTS.from_pretrained(device="cpu"); REF = "/home/claude/tts/ref_am_onyx_slow.wav"; L = json.load(open('lines.json'))
JOBS = {24: "Their son, Paul.", 56: "So Paul goes all in.", 36: None, 15: None}
for i, txt in JOBS.items():
    for sd in (101, 202):
        torch.manual_seed(sd)
        w = m.generate(txt or L[i]['t'], audio_prompt_path=REF, exaggeration=L[i]['ex'], cfg_weight=.3).squeeze().numpy()
        nz = np.where(np.abs(w) > 0.012)[0]; w = w[max(nz[0]-1800,0):nz[-1]+1500]
        fn = f'redo/{i:03d}_{sd}'; sf.write(fn + '.raw.wav', w, m.sr)
        os.system(f"ffmpeg -v error -y -i {fn}.raw.wav -af atempo=1.06 -ar {m.sr} -ac 1 {fn}.wav && rm {fn}.raw.wav"); print('done', i, sd, flush=True)
