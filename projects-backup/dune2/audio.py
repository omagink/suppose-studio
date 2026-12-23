import sys, wave, numpy as np, subprocess
sys.argv = ['x', 'none']
import dune2 as R
sys.path.insert(0, '/home/claude/suppose-studio/engine/diner'); import music_tools as M
from scipy.signal import resample_poly
SR = M.SR; n = int(SR * R.DUR); vo = np.zeros(n); mus = np.zeros(n); sfx = np.zeros(n)
def add(buf, t, sig, g=1.):
    i = int(t * SR); j = min(n, i + len(sig))
    if 0 <= i < n: buf[i:j] += sig[:j - i] * g
for i in range(len(R.L)):
    wf = wave.open(f'vo/{i:03d}.wav'); sr = wf.getframerate(); ch = wf.getnchannels()
    a = np.frombuffer(wf.readframes(wf.getnframes()), '<i2').astype(np.float32) / 32768
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    add(vo, R.LST[i], resample_poly(a, SR, sr))
prog = [[50, 57, 62, 65], [46, 53, 58, 62], [48, 55, 60, 63], [45, 52, 57, 61]]
bar = 60 / 72 * 4; t = 0.0; k = 0
while t < R.DUR:
    add(mus, t, M.pad(prog[k % 4], bar + .8), .5); add(mus, t, M.bass(prog[k % 4][0] - 12, bar * .9), .45)
    for b in (0, 2): add(mus, t + b * bar / 4, M.kick(), .3)
    t += bar; k += 1
for i in range(1, len(R.L)): add(sfx, R.LST[i] - .2, M.whoosh(), .45)
boom = M.tone(45, 1.4, .5, .002)
for i in (0, 11, 18, 31, 55, 60, 65, 71, 81): add(sfx, R.LST[i] + R.D[i] * .5, boom, .8)
def save(buf, path, peak):
    buf = buf / (np.max(np.abs(buf)) + 1e-9) * peak; fe = int(1.2 * SR); buf[-fe:] *= np.linspace(1, 0, fe); st = np.stack([buf, buf], 1)
    with wave.open(path, 'wb') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st * 32767).astype('<i2').tobytes())
save(vo, 'a_vo.wav', .95); save(mus, 'a_mus.wav', .9); save(sfx, 'a_sfx.wav', .8)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'a_vo.wav', '-i', 'a_mus.wav', '-i', 'a_sfx.wav', '-filter_complex',
 '[1:a]volume=0.2[m];[0:a]asplit=2[v][vk];[m][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[2:a]volume=0.45[s];[v][md][s]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]',
 '-map', '[o]', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', 'mix.m4a'], check=True)
print('audio ok')
