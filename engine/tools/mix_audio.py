"""Step 2b – mix narration + SFX + music (ducked) -> build/<topic>/mix.wav (loudness-normalised)."""
import sys, json, os, subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 44100
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
topic = sys.argv[1] if len(sys.argv) > 1 else 'last-person-on-earth'
tl = json.load(open(os.path.join(root, 'build', topic, 'timeline.json')))
total = int((tl['durationInFrames'] / tl['fps'] + 0.3) * SR)
def load(p):
    sr, x = wavfile.read(p); x = x.astype(np.float32)
    if x.ndim > 1: x = x.mean(1)
    if x.dtype != np.float32 or np.abs(x).max() > 1.5: x = x / 32768
    return x
def lp(x, f): b, a = butter(1, f / (SR / 2), 'low'); return lfilter(b, a, x)
narr = np.zeros(total); sfx = np.zeros((total, 2)); mask = np.zeros(total)
for b in tl['beats']:
    x = load(os.path.join(root, b['audioFile'])); x = x / (np.abs(x).max() + 1e-9) * 0.95
    s0 = int(b['audioStart'] * SR); e = min(len(x), total - s0); narr[s0:s0 + e] += x[:e]; mask[s0:s0 + e] = 1
for i, e in enumerate(tl['sfx']):
    p = os.path.join(root, 'assets/audio/sfx', e['name'] + '.wav')
    if not os.path.exists(p): print('missing sfx', e['name']); continue
    x = load(p)
    if e.get('dur'):
        n = int(e['dur'] * SR); x = x[:n].copy(); k = min(len(x), int(0.04 * SR)); x[-k:] *= np.linspace(1, 0, k)
    s0 = int(e['t'] * SR); n = min(len(x), total - s0)
    if n <= 0: continue
    pan = [0.6, 0.4][i % 2]
    sfx[s0:s0 + n, 0] += x[:n] * e['vol'] * (1 - pan) * 1.6; sfx[s0:s0 + n, 1] += x[:n] * e['vol'] * pan * 1.6
music = load(os.path.join(root, 'build', topic, 'music.wav')); music = np.pad(music, (0, max(0, total - len(music))))[:total]
duck = 1 - 0.50 * lp(mask, 6.0)  # music dips ~5 dB under speech, eases back in between lines
duck = np.clip(duck, 0.5, 1)
mus = np.stack([music * duck, np.roll(music, int(0.012 * SR)) * duck], 1) * float(os.environ.get('MUSIC_GAIN', '0.62'))
mix = np.stack([narr, narr], 1) * 0.95 + sfx * 0.55 + mus
mix = np.tanh(mix * 0.9) / np.tanh(0.9)
tmp = os.path.join(root, 'build', topic, 'mix_raw.wav')
wavfile.write(tmp, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
out = os.path.join(root, 'build', topic, 'mix.wav')
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '44100', out], check=True)
print('mix ->', out, '%.1fs' % (total / SR))
