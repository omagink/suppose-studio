"""Split ONE long voice recording into per-beat wavs (silence candidates + DTW against the placeholder TTS).
Usage: python3 tools/split_voice.py <topic> <recording.mp3> [speed=1.18]
Run `npx tsx tools/narrate.ts <topic>` FIRST (creates the placeholder per-beat wavs used as the alignment reference),
then this script overwrites them with slices of your recording; finally run narrate with --keep.
"""
import sys, re, json, subprocess
import numpy as np
from scipy.signal import stft
from scipy.fft import dct
from scipy.spatial.distance import cdist
topic, rec = sys.argv[1], sys.argv[2]; speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.18
SR = 16000
ids = re.findall(r"\{ id: '([^']+)'", open(f'topics/{topic}/config.ts').read())
nd = f'assets/audio/narration/{topic}'
def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(r, dtype=np.int16).astype(float) / 32768
f = np.linspace(0, SR / 2, 201); m = lambda x: 2595 * np.log10(1 + x / 700); im = lambda x: 700 * (10 ** (x / 2595) - 1)
pts = im(np.linspace(m(80), m(7000), 26)); fb = np.zeros((24, 201))
for i in range(24):
    a, b, c = pts[i:i + 3]; fb[i] = np.clip(np.minimum((f - a) / (b - a), (c - f) / (c - b)), 0, None)
def feat(x):
    _, _, Z = stft(x, SR, nperseg=400, noverlap=240, nfft=400)
    C = dct(np.log(fb @ np.abs(Z) ** 2 + 1e-8), axis=0, norm='ortho')[1:13]
    return ((C - C.mean(1, keepdims=True)) / (C.std(1, keepdims=True) + 1e-6)).T
ref = [load(f'{nd}/{i}.wav') for i in ids]; bounds = np.cumsum([0] + [len(r) / SR for r in ref])
R = feat(np.concatenate(ref)); T = feat(load(rec)); n, mm = len(R), len(T)
Cm = cdist(R, T); A = np.full((n + 1, mm + 1), np.inf); A[0, 0] = 0
for i in range(1, n + 1):
    row = np.full(mm + 1, np.inf); row[1:] = np.minimum(A[i - 1][:-1], A[i - 1][1:]) + Cm[i - 1]
    for j in range(1, mm + 1): row[j] = min(row[j], row[j - 1] + Cm[i - 1, j - 1])
    A[i] = row
i, j = n, mm; path = [(i, j)]
while i > 0 and j > 0:
    _, i, j = min((A[i - 1, j - 1], i - 1, j - 1), (A[i - 1, j], i - 1, j), (A[i, j - 1], i, j - 1)); path.append((i, j))
mp = {}
for a, b in path[::-1]: mp.setdefault(a, []).append(b)
tof = lambda s: np.mean(mp.get(min(n - 1, int(s * 100)) + 1, [0])) / 100
D = mm / 100
out = subprocess.run(f"ffmpeg -hide_banner -i {rec} -af silencedetect=noise=-32dB:d=0.1 -f null - 2>&1", shell=True, capture_output=True, text=True).stdout
sil = list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]))
cuts = []
for k in range(len(ids) - 1):
    t = tof(bounds[k + 1] - 0.01)
    cuts.append(min(sil, key=lambda s: abs((s[0] + s[1]) / 2 - t) - (s[1] - s[0]) * 0.8))
for k, i in enumerate(ids):
    a = 0.0 if k == 0 else cuts[k - 1][1]; b = cuts[k][0] if k < len(cuts) else D
    af = f"silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=stop_periods=-1:stop_duration=0.25:stop_threshold=-38dB:stop_silence=0.1,atempo={speed},aresample=44100"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b + 0.02), '-i', rec, '-af', af, '-ac', '1', '-ar', '44100', f'{nd}/{i}.wav'], check=True)
    print(i, round(a, 2), round(b, 2))
