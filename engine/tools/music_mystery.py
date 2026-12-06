"""Mysterious ambient bed (original, synthesized) -> build/<topic>/music.wav. Usage: python3 tools/music_mystery.py <topic> [bpm]
Dark minor pads, sparse music-box notes, soft low pulse, ticking hat. Slow and spacious."""
import sys, json, os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 44100
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
topic = sys.argv[1]; bpm = float(sys.argv[2]) if len(sys.argv) > 2 else 78.0
tl = json.load(open(os.path.join(root, 'build', topic, 'timeline.json')))
total = tl['durationInFrames'] / tl['fps'] + 1.5; N = int(total * SR)
rng = np.random.default_rng(3)
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), 'high'); return lfilter(b, a, x)
def put(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf): return
    n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n] * g
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
spb = 60 / bpm; bar = spb * 4
# progression (2 bars each): Am  Fmaj7  Dm9  E(sus)
prog = [(45, [57, 60, 64, 71]), (41, [57, 60, 64, 65]), (38, [57, 60, 62, 65]), (40, [56, 59, 64, 69])]
def pad(notes, dur):
    t = np.arange(int(dur * SR)) / SR; x = np.zeros_like(t)
    for m in notes:
        for det in (-0.12, 0.0, 0.11):
            f = mf(m) * 2 ** (det / 12)
            x += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) + 0.25 * np.sin(4 * np.pi * f * t)
    env = np.minimum(1, t / 1.6) * np.minimum(1, (dur - t) / 1.4)
    return lp(x, 1400) * env / (len(notes) * 3)
def bell(m, dur=2.4):
    t = np.arange(int(dur * SR)) / SR; f = mf(m)
    x = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + 0.2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 9)
    return x * np.exp(-t * 2.2) * np.minimum(1, t * 600)
def pulse(m):
    t = np.arange(int(0.6 * SR)) / SR
    return lp(np.sin(2 * np.pi * mf(m) * t), 300) * np.exp(-t * 5) * np.minimum(1, t * 200)
def tick():
    t = np.arange(int(0.03 * SR)) / SR
    return hp(rng.standard_normal(len(t)), 6000) * np.exp(-t * 120) * 0.3
out = np.zeros(N); verb = np.zeros(N)
nb = int(total / bar) + 2
mel = [[76, None, 72, None, 71, None, None, None], [72, None, None, 69, None, 67, None, None], [74, None, 72, None, 69, None, None, 65], [71, None, None, 68, None, 64, None, None]]
for b in range(0, nb, 2):
    t0 = b * bar; ch = prog[(b // 2) % 4]
    put(out, pad(ch[1], bar * 2 + 1.2), t0, 0.9)
    for k in range(8):  # heartbeat-ish low pulse on beats 1 and 3
        if k % 2 == 0: put(out, pulse(ch[0]), t0 + k * spb, 0.55)
    for k, m in enumerate(mel[(b // 2) % 4]):
        if m is not None and t0 > 2.0: put(verb, bell(m), t0 + k * spb, 0.16)
    for k in range(16):
        if t0 > 4.0: put(out, tick(), t0 + k * spb / 2 + (0.02 if k % 2 else 0), 0.5 if k % 4 == 2 else 0.25)
# simple reverb on bells
rv = np.zeros(N)
for d, g in ((0.11, 0.5), (0.23, 0.35), (0.37, 0.25), (0.53, 0.18), (0.71, 0.12)):
    k = int(d * SR); rv[k:] += verb[:-k] * g
out += verb + lp(rv, 3000)
# low air/noise bed
out += lp(rng.standard_normal(N), 500) * 0.012
fade = np.ones(N); k = int(1.5 * SR); fade[:k] = np.linspace(0, 1, k); fade[-k:] = np.linspace(1, 0, k)
out = out * fade; out = out / (np.abs(out).max() + 1e-9) * 0.8
dst = os.path.join(root, 'build', topic, 'music.wav')
wavfile.write(dst, SR, (out * 32767).astype(np.int16)); print('mystery music ->', dst, '%.1fs @ %d bpm' % (N / SR, bpm))
