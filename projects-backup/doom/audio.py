import sys, os, wave, numpy as np
sys.argv = ['x', 'none']
import render as R
sys.path.insert(0, '/home/claude/suppose-studio/engine/diner'); import music_tools as M

from scipy.signal import resample_poly
SR = M.SR; n = int(SR * R.TOTAL)
vo = np.zeros(n); mus = np.zeros(n); sfx = np.zeros(n)
def add(buf, t, sig, g=1.0):
    i = int(t * SR); j = min(n, i + len(sig))
    if 0 <= i < n: buf[i:j] += sig[:j - i] * g
for i in range(len(R.L)):
    wf = wave.open(f'vo/{i:03d}.wav'); sr = wf.getframerate(); nch = wf.getnchannels()
    a = np.frombuffer(wf.readframes(wf.getnframes()), '<i2').astype(np.float32) / 32768
    if nch > 1: a = a.reshape(-1, nch).mean(1)
    a = resample_poly(a, 2, 1) if sr == 24000 else resample_poly(a, SR, sr)
    add(vo, R.LST[i], a)
# music: slow dark progression, 76 bpm feel, pads + low pulse
prog = [[50, 57, 62, 65], [46, 53, 58, 62], [41, 48, 53, 57], [48, 55, 60, 64]]
bar = 60 / 76 * 4; t = 0.0; k = 0
while t < R.TOTAL:
    add(mus, t, M.pad(prog[k % 4], bar + .8), .5)
    add(mus, t, M.bass(prog[k % 4][0] - 12, bar * .9), .5)
    for b in range(4):
        tb = t + b * bar / 4
        if t > R.LST[2] - 1 and b in (0, 2): add(mus, tb, M.kick(), .35)
    t += bar; k += 1
# sfx
w = M.whoosh(); boom = M.tone(48, 1.6, .6, .002) * .9
_nz = M.lp(M.noise(1.2), .03) * np.exp(-np.arange(int(1.2 * SR)) / SR / .3) * .6
boom[:len(_nz)] += _nz
for (t0, t1, kind, p, key) in R.SHOTS:
    if key: add(sfx, t0 - .15, w, .5)
    if kind == 'dust': add(sfx, t0 + 2.75, boom, .9)
    if kind == 'collide': add(sfx, t0 + 2.7, boom, 1.0)
    if kind == 'title' and p.get('accent', -1) >= 0: add(sfx, t0 + .3, M.tone(90, .5, .25) * .6, .7)
add(sfx, 0.0, boom, .8)
def save(buf, path, peak):
    buf = buf / (np.max(np.abs(buf)) + 1e-9) * peak
    fe = int(1.5 * SR); buf[-fe:] *= np.linspace(1, 0, fe)
    st = np.stack([buf, buf], 1)
    with wave.open(path, 'wb') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st * 32767).astype('<i2').tobytes())
os.makedirs('aud', exist_ok=True)
save(vo, 'aud/vo.wav', .95); save(mus, 'aud/music.wav', .9); save(sfx, 'aud/sfx.wav', .8)
print('audio ok', R.TOTAL)
