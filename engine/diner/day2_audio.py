"""Our Diner Day 2: music bed + SFX on the NOMINAL day2.py timeline, mapped to VO time through the anchors json.
Usage: python3 day2_audio.py anchors.json outdir   -> outdir/music.wav, outdir/sfx.wav
(no anchors yet? pass 'none:burger' or 'none:sign' to get nominal-time audio for the silent drafts)
Mix like Day 1 (README): VO 1.0, music 0.2 sidechained on the VO, SFX 0.42, loudnorm -14 LUFS."""
import sys, os, json, wave, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import music_tools as M

arg, outdir = sys.argv[1], sys.argv[2]
if arg.startswith('none:'):
    opener = arg.split(':')[1]; DUR = 40.0; to_new = lambda t: t
else:
    A = json.load(open(arg)); opener = A['opener']; DUR = A['dur']
    to_new = lambda t: float(np.interp(t, A['old'], A['new']))
SR = M.SR; n = int(SR * DUR)
mus = np.zeros(n); sfx = np.zeros(n)
def add(buf, t_old, sig, g=1.0):
    i = int(to_new(t_old) * SR); j = min(n, i + len(sig))
    if 0 <= i < n: buf[i:j] += sig[:j - i] * g
def span(a, b): return max(0.1, to_new(b) - to_new(a))

# ---------------- music (nominal beats -> VO time)
def groove(a, b, **kw):
    seg = M.groove(span(a, b), **kw); add(mus, a, seg)
if opener == 'burger':
    add(mus, 0.0, M.pad([50, 57, 62], span(0, 4.9)), 0.25)          # suspense pad while the box opens
    groove(4.9, 6.0, drums=False, keys=1.1, warm=True)               # warm reveal chord on the rip
else:
    groove(0.0, 2.1, drums=False, keys=0.6)                          # quiet before the bonk
    groove(2.15, 6.0, drums=True, keys=1.1, warm=True)               # sign on: beat drops in
groove(6.0, 12.8, drums=True)                                        # walk-in, light lofi
groove(12.8, 17.2, drums=False, keys=1.2, warm=True)                 # menu close-up: warm, no drums
groove(17.2, 19.2, drums=True, keys=1.0)                             # rush
add(mus, 19.2, M.pad([38, 45, 50], span(19.2, 24.6)), 0.28)          # losing money / might lose him: low tension
groove(24.6, 31.0, drums=True, keys=1.0)                             # choice
add(mus, 31.0, M.pad([37, 44, 49, 52], span(31.0, 38.0)), 0.3)       # landlord: drone
for k, m in enumerate([53, 57, 60, 64, 69]): add(mus, 38.0 + k * 0.03, M.epiano(m, 2.0, 0.2))

# ---------------- sfx
w = M.whoosh(); tone = M.tone; noise = M.noise; lp = M.lp; env = M.env
if opener == 'burger':
    add(sfx, 0.0, tone(70, 0.4, 0.12, 0.001) * 0.6)                  # banner slam
    add(sfx, 0.5, tone(1320, 0.2, 0.05) * 0.25)                      # comment pop
    add(sfx, 2.3, lp(noise(0.3), 0.3) * env(int(0.3 * SR), 0.002, 0.08), 0.5)   # lid pop
    add(sfx, 2.6, w, 0.6)
    add(sfx, 4.9, lp(noise(0.35), 0.6) * env(int(0.35 * SR), 0.001, 0.12), 0.7)  # tape rip
    add(sfx, 5.0, tone(1976, 0.8, 0.3) * 0.25 + tone(2637, 0.8, 0.2) * 0.15)     # sparkle
else:
    add(sfx, 0.0, tone(70, 0.4, 0.12, 0.001) * 0.6)
    add(sfx, 2.1, tone(90, 0.4, 0.12, 0.001) * 0.8 + lp(noise(0.3), 0.3) * env(int(0.3 * SR), 0.001, 0.05) * 0.5)  # bonk
    add(sfx, 2.15, M.buzz(0.6), 0.6)                                 # neon hum on
    for k in range(5): add(sfx, 3.2 + k * 0.12, tone(660 + k * 110, 0.15, 0.04) * 0.15)
for k in range(6): add(sfx, 6.0 + k * 0.07, tone(2093 + (k % 2) * 300, 0.5, 0.18) * 0.18)   # door bell
add(sfx, 7.0, tone(880, 0.3, 0.08) * 0.4 + tone(1320, 0.3, 0.06) * 0.2)                       # +1 customer
add(sfx, 8.6, tone(120, 0.2, 0.06, 0.001) * 0.4)                                               # sits
add(sfx, 11.6, tone(660, 0.25, 0.06) * 0.25)                                                   # laugh pop
add(sfx, 12.55, w, 1.0)
add(sfx, 14.4, tone(70, 0.4, 0.12, 0.001) * 0.6)                                               # 1984 stamp
add(sfx, 15.6, tone(1568, 0.3, 0.08) * 0.3)                                                    # 99c ding
add(sfx, 16.95, w, 1.0)
for k in range(5): add(sfx, 18.0 + k * 0.25, lp(noise(0.12), 0.4) * env(int(0.12 * SR), 0.002, 0.04), 0.3)  # plates slide
for k in range(5): add(sfx, 19.2 + k * 0.25, M.womp(0.4), 0.15)                                # -$3
add(sfx, 19.4, tone(70, 0.4, 0.12, 0.001) * 0.7)                                               # LOSING MONEY stamp
add(sfx, 21.35, w, 0.8)
add(sfx, 21.7, tone(1200, 0.15, 0.04) * 0.3); add(sfx, 21.9, tone(1600, 0.15, 0.04) * 0.3)    # price flip
add(sfx, 22.3, M.sting(110, 116), 0.3)                                                         # customer shock
add(sfx, 24.35, w, 1.0)
add(sfx, 24.6, tone(70, 0.4, 0.12, 0.001) * 0.6 + tone(880, 0.4, 0.08) * 0.3)
add(sfx, 26.8, tone(70, 0.4, 0.12, 0.001) * 0.6 + tone(1046, 0.4, 0.08) * 0.3)
add(sfx, 30.8, w, 0.8)
add(sfx, 31.6, M.phone_buzz(), 1.0); add(sfx, 32.05, M.phone_buzz(), 1.0)
add(sfx, 32.4, tone(1568, 0.3, 0.08) * 0.3 + tone(2093, 0.3, 0.06) * 0.2)
add(sfx, 34.2, tone(1200, 0.15, 0.04) * 0.25)
add(sfx, 36.2, M.sting(98, 146.8), 0.4)
add(sfx, 36.25, tone(60, 0.5, 0.18, 0.001) * 0.9)
add(sfx, 38.0, tone(880, 0.3, 0.08) * 0.35 + tone(1320, 0.3, 0.1) * 0.25)

def save(buf, path, peak):
    buf = buf / (np.max(np.abs(buf)) + 1e-9) * peak
    fe = int(1.0 * SR); buf[-fe:] *= np.linspace(1, 0, fe)
    st = np.stack([buf, buf], 1)
    with wave.open(path, 'wb') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st * 32767).astype('<i2').tobytes())
os.makedirs(outdir, exist_ok=True)
save(mus, os.path.join(outdir, 'music.wav'), 0.9); save(sfx, os.path.join(outdir, 'sfx.wav'), 0.85)
print('wrote', outdir, 'opener', opener, 'dur', DUR)
