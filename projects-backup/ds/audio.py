import sys, wave, numpy as np, subprocess
K = sys.argv[1]; sys.argv = ['x', K, 'none']
import ds as R
sys.path.insert(0, '/home/claude/suppose-studio/engine/diner'); import music_tools as M
from scipy.signal import resample_poly
SR = M.SR; n = int(SR * R.DUR); vo = np.zeros(n); mus = np.zeros(n); sfx = np.zeros(n)
def add(buf, t, sig, g=1.):
    i = int(t * SR); j = min(n, i + len(sig))
    if 0 <= i < n: buf[i:j] += sig[:j - i] * g
for k, i in enumerate(R.IDX):
    wf = wave.open(f'vo/{i:03d}.wav'); sr = wf.getframerate()
    a = np.frombuffer(wf.readframes(wf.getnframes()), '<i2').astype(np.float32) / 32768
    add(vo, R.LST[k], resample_poly(a, SR, sr))
t = np.arange(n) / SR
mus += (np.sin(2 * np.pi * 55 * t) * .5 + np.sin(2 * np.pi * 82.4 * t) * .3) * (.6 + .4 * np.sin(2 * np.pi * t / 6))
add(mus, 0, M.pad([45, 52, 57, 64], R.DUR), .6)
for k in range(1, len(R.IDX)): add(sfx, R.LST[k] - .2, M.whoosh(), .6)
add(sfx, 0, M.tone(45, 1.4, .5, .002), .9)
if K == 'A': add(sfx, R.LST[4] - .1 + 1.6, M.tone(40, 1.6, .7, .002), 1.0)
def save(buf, path, peak):
    buf = buf / (np.max(np.abs(buf)) + 1e-9) * peak; st = np.stack([buf, buf], 1)
    with wave.open(path, 'wb') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st * 32767).astype('<i2').tobytes())
save(vo, f'vo_{K}.wav', .95); save(mus, f'mus_{K}.wav', .9); save(sfx, f'sfx_{K}.wav', .8)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'vo_{K}.wav', '-i', f'mus_{K}.wav', '-i', f'sfx_{K}.wav', '-filter_complex',
 '[1:a]volume=0.2[m];[0:a]asplit=2[v][vk];[m][vk]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=300[md];[2:a]volume=0.5[s];[v][md][s]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]',
 '-map', '[o]', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', f'mix_{K}.m4a'], check=True)
print('ok', K, R.DUR)
