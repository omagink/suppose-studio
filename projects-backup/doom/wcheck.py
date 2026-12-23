import json, re, difflib, sys, os, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
L = json.load(open('lines.json'))
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=2)
W = json.load(open('words.json')) if os.path.exists('words.json') else {}
R = json.load(open('ratios.json')) if os.path.exists('ratios.json') else {}
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
for i, x in enumerate(L):
    fn = f'vo/{i:03d}.wav'
    if not os.path.exists(fn) or (str(i) in W and '--redo' not in sys.argv): continue
    a, sr = sf.read(fn, dtype='float32')
    if a.ndim > 1: a = a.mean(1)
    a16 = resample_poly(a, 2, 3) if sr == 24000 else resample_poly(a, 16000, sr)
    segs, _ = m.transcribe(a16, beam_size=5, language='en', word_timestamps=True)
    hw = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    sw = x['t'].split()
    sm = difflib.SequenceMatcher(None, [norm(w) for w in sw], [norm(w[2]) for w in hw], autojunk=False)
    t = [None] * len(sw)
    for b in sm.get_matching_blocks():
        for k in range(b.size): t[b.a + k] = (hw[b.b + k][0], hw[b.b + k][1])
    known = [k for k in range(len(sw)) if t[k]]
    dur = len(a) / sr
    for k in range(len(sw)):
        if t[k]: continue
        prv = max([q for q in known if q < k], default=None); nxt = min([q for q in known if q > k], default=None)
        a0 = t[prv][1] if prv is not None else 0; b0 = t[nxt][0] if nxt is not None else dur
        cnt = (nxt if nxt is not None else len(sw)) - (prv if prv is not None else -1) - 1
        pos = k - (prv if prv is not None else -1) - 1
        st = a0 + (b0 - a0) * pos / max(cnt, 1); t[k] = (st, st + (b0 - a0) / max(cnt, 1))
    W[str(i)] = [[round(a_, 3), round(b_, 3), w] for (a_, b_), w in zip(t, sw)]
    R[str(i)] = round(sm.ratio(), 3)
    print(i, R[str(i)], ' '.join(w[2] for w in hw)[:100], flush=True)
    json.dump(W, open('words.json', 'w')); json.dump(R, open('ratios.json', 'w'))
