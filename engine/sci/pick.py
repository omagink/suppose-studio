import json, re, difflib, sys, os, shutil, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
D = sys.argv[1]; os.chdir(D); L = json.load(open('lines.json'))
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=2)
def norm(s): return [re.sub(r"[^a-z0-9]", "", w.lower()) for w in s.split()]
def score(fn, i):
    a, sr = sf.read(fn, dtype='float32'); a = a.mean(1) if a.ndim > 1 else a
    segs, _ = m.transcribe(resample_poly(a, 16000, sr), beam_size=5, language='en')
    txt = ' '.join(s.text for s in segs)
    return difflib.SequenceMatcher(None, norm(L[i]['t']), norm(txt)).ratio(), txt
for i in sorted({int(f[:3]) for f in os.listdir('redo') if f.endswith('.wav')}):
    best = max([(score(f'redo/{i:03d}_{sd}.wav', i), sd) for sd in (101, 202)] + [(score(f'vo/{i:03d}.wav', i), 0)])
    (r, txt), sd = best; print(i, sd, round(r, 3), txt, flush=True)
    if sd: shutil.copy(f'vo/{i:03d}.wav', f'redo/{i:03d}_orig.wav'); shutil.copy(f'redo/{i:03d}_{sd}.wav', f'vo/{i:03d}.wav')
