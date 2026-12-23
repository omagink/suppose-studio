import sys, wave, numpy as np
sys.argv = ['x', 'none']
import bh as R
sys.path.insert(0, '/home/claude/suppose-studio/engine/diner'); import music_tools as M
from scipy.signal import resample_poly
SR = M.SR; n = int(SR * R.TOTAL)
vo = np.zeros(n); mus = np.zeros(n); sfx = np.zeros(n)
def add(buf, t, sig, g=1.):
    i = int(t * SR); j = min(n, i + len(sig))
    if 0 <= i < n: buf[i:j] += sig[:j - i] * g
for i in range(len(R.L)):
    wf = wave.open(f'vo/{i:03d}.wav'); sr = wf.getframerate()
    a = np.frombuffer(wf.readframes(wf.getnframes()), '<i2').astype(np.float32) / 32768
    add(vo, R.LST[i], resample_poly(a, SR, sr))
t = np.arange(n) / SR
mus += (np.sin(2 * np.pi * 55 * t) * .5 + np.sin(2 * np.pi * 82.4 * t) * .3 + np.sin(2 * np.pi * 110 * t * (1 + .002 * np.sin(t))) * .2) * (.6 + .4 * np.sin(2 * np.pi * t / 6))
add(mus, 0, M.pad([45, 52, 57, 64], R.TOTAL), .6)
w = M.whoosh()
for i in range(1, len(R.L)): add(sfx, R.LST[i] - .2, w, .6)
boom = M.tone(45, 1.4, .5, .002)
add(sfx, 0, boom, .9); add(sfx, R.LST[3], M.tone(90, .4, .2) * .5, .8)
def save(buf, path, peak):
    buf = buf / (np.max(np.abs(buf)) + 1e-9) * peak
    st = np.stack([buf, buf], 1)
    with wave.open(path, 'wb') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st * 32767).astype('<i2').tobytes())
save(vo, 'vo_mix.wav', .95); save(mus, 'music.wav', .9); save(sfx, 'sfx.wav', .8); print('ok')
