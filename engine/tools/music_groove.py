"""Upbeat lo-fi groove bed (original, synthesized) -> build/<topic>/music.wav.  Usage: python3 tools/music_groove.py <topic> [bpm]
Drums (kick/clap/hat) + bass + pluck chords + light melody. Intensity follows each beat's `mood`."""
import sys, json, os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 44100
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
topic = sys.argv[1]; bpm = float(sys.argv[2]) if len(sys.argv) > 2 else 96.0
tl = json.load(open(os.path.join(root, 'build', topic, 'timeline.json')))
total_s = tl['durationInFrames'] / tl['fps'] + 1.5
N = int(total_s * SR)
rng = np.random.default_rng(7)
def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); return lfilter(b, a, x)
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), 'high'); return lfilter(b, a, x)
def put(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf): return
    n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n] * g
def kick():
    t = np.arange(int(0.28 * SR)) / SR; f = 45 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)
def clap():
    t = np.arange(int(0.22 * SR)) / SR; n = bp(rng.standard_normal(len(t)), 1100, 3800)
    env = np.exp(-t * 22) + 0.7 * np.exp(-((t - 0.012) ** 2) / 2e-5) + 0.5 * np.exp(-((t - 0.026) ** 2) / 2e-5)
    return n * env * 0.9
def hat(open_=False):
    t = np.arange(int((0.16 if open_ else 0.045) * SR)) / SR
    return hp(rng.standard_normal(len(t)), 7500) * np.exp(-t * (18 if open_ else 70)) * 0.5
def pluck(f, dur=0.5, bright=1.0):
    t = np.arange(int(dur * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in ((1, 1), (2, 0.35 * bright), (3, 0.15 * bright), (4, 0.06)))
    return x * np.exp(-t * 6.5) * np.minimum(1, t * 400)
def bass(f, dur=0.34):
    t = np.arange(int(dur * SR)) / SR
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t)
    return lp(x, 400) * np.exp(-t * 4.5) * np.minimum(1, t * 300)
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
# chords (midi): C  Am  F  G  (bright/major feel); minor-ish: Am F C G for tense
prog_major = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [59, 62, 67])]
prog_minor = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
mel_major = [72, 74, 76, 79, 76, 74, 72, 67]; mel_minor = [69, 72, 76, 72, 69, 67, 65, 64]
# per-beat intensity from mood: (drums 0..1, minor?, melody?)
M = {'party': (1.0, False, True), 'uplift': (1.0, False, True), 'hopeful': (0.8, False, True), 'wonder': (0.55, False, True),
     'tense': (0.75, True, False), 'mystery': (0.5, True, False), 'quiet': (0.3, False, False), 'lonely': (0.15, True, False)}
beats = tl['beats']
def state(t):
    for b in beats:
        s = b['startFrame'] / tl['fps']
        if s <= t < s + b['durFrames'] / tl['fps']: return M.get(b.get('mood', 'party'), (0.8, False, True))
    return (0.2, False, False)
spb = 60.0 / bpm; sixt = spb / 4
out = np.zeros(N)
kk, cc, hh, ho = kick(), clap(), hat(), hat(True)
nbars = int(total_s / (spb * 4)) + 1
for bar in range(nbars):
    t0 = bar * spb * 4
    dr, minor, mel = state(t0 + spb * 2)
    root_m, chord = (prog_minor if minor else prog_major)[bar % 4]
    # drums
    if dr > 0.2:
        for beat in range(4):
            tb = t0 + beat * spb
            if beat in (0, 2) or (beat == 3 and bar % 2 and dr > 0.7): put(out, kk, tb + (0.0 if beat != 3 else sixt * 2), 0.9 * dr)
            if beat in (1, 3) and dr > 0.4: put(out, cc, tb, 0.55 * dr)
        if dr > 0.5:
            for e in range(8):
                swing = sixt * 0.5 if e % 2 else 0
                put(out, hh if e % 4 != 3 else ho, t0 + e * spb / 2 + swing, 0.32 * dr)
    # bass: root-fifth groove
    pat = [(0, 0), (1.5, 0), (2, 7), (3, 0), (3.5, 12)] if not minor else [(0, 0), (1.5, 0), (2.5, 7), (3, 5)]
    for pos, off in pat: put(out, bass(mf(root_m + off)), t0 + pos * spb, 0.5 * (0.6 + 0.4 * dr))
    # chord plucks (offbeat stabs)
    for pos in (0.5, 1.5, 2.5, 3.5) if dr > 0.4 else (0, 2):
        for m in chord: put(out, pluck(mf(m + 12 if not minor else m + 12), 0.4, 0.8), t0 + pos * spb, 0.12)
    # melody: pentatonic hook, 8th notes, sparse
    if mel:
        notes = mel_minor if minor else mel_major
        for i in range(8):
            if (i + bar) % 3 == 2: continue
            put(out, pluck(mf(notes[(i + bar * 2) % 8] ), 0.45, 1.2), t0 + i * spb / 2, 0.10)
# soft glue: gentle lowpass + tape-ish saturation, short room echo, fades
out = lp(out, 9000)
out = np.tanh(out * 1.4) / 1.4
e = np.zeros_like(out); d = int(0.19 * SR); e[d:] = out[:-d] * 0.18; out = out + e
fade = int(2.0 * SR); out[-fade:] *= np.linspace(1, 0, fade); out[:int(0.03 * SR)] *= np.linspace(0, 1, int(0.03 * SR))
out = out / (np.sqrt((out ** 2).mean()) + 1e-9) * 0.16   # ~ -16 dB RMS
out = np.clip(out, -1, 1)
dst = os.path.join(root, 'build', topic, 'music.wav')
wavfile.write(dst, SR, (out * 32767).astype(np.int16)); print('groove music ->', dst, '%.1fs @ %d bpm' % (N / SR, bpm))
