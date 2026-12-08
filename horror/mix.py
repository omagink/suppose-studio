import json, numpy as np, soundfile as sf
from scipy.signal import butter, lfilter
SR = 44100
T = json.load(open("src/timeline.json"))
dur = T["duration"]; N = int(dur * SR)
rng = np.random.default_rng(7)
def lp(x, f): b, a = butter(2, f / (SR / 2), "low"); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: x = np.interp(np.linspace(0, len(x), int(len(x) * SR / sr), endpoint=False), np.arange(len(x)), x)
    return x
def put(buf, x, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(x))
    if i < N: buf[i:j] += x[: j - i] * g
def word(lid, w):
    l = next(l for l in T["lines"] if l["id"] == lid)
    for q in l["words"]:
        if "".join(c for c in q["w"].lower() if c.isalnum()) == w: return q["s"]
    return l["start"]
t = np.arange(N) / SR
sfx = "/home/claude/suppose-studio/assets/sfx/"
mus = np.zeros(N); fx = np.zeros(N)

# 1. drone: low detuned hum + noise bed, swelling toward the choice
drone = 0.5 * np.sin(2 * np.pi * 43 * t) + 0.4 * np.sin(2 * np.pi * 43.7 * t) + 0.25 * np.sin(2 * np.pi * 86.3 * t + np.sin(t * 0.7))
drone += 0.6 * lp(rng.uniform(-1, 1, N), 180)
env = np.interp(t, [0, 0.3, 2.2, 2.6, 9, 19.6, dur - 2, dur], [0.6, 0.6, 0.8, 0.25, 0.5, 0.7, 1.0, 0.0])
mus += drone * env * 0.22
# high eerie tone after the blackout
eerie = np.sin(2 * np.pi * 1760 * t + 3 * np.sin(2 * np.pi * 0.3 * t)) * 0.025 * np.interp(t, [0, 2.6, 4, dur - 1, dur], [0, 0, 1, 1, 0])
mus += eerie
# 2. fluorescent hum while lights are on (first 2.4 s)
hum = (np.sin(2 * np.pi * 120 * t) * 0.3 + hp(rng.uniform(-1, 1, N), 4000) * 0.1) * np.interp(t, [0, 2.2, 2.4], [1, 1, 0])
fx += hum * 0.25
# 3. each light dies (far -> near): electric snap + thunk, getting louder as they reach you
thud, buzz, pop, ding, rise, whoosh = (load(sfx + n + ".wav") for n in ["thud", "buzz", "pop", "ding", "rise", "whoosh"])
NL = 9
for k in range(NL):
    ft = (4 + k * 7) / 30
    loud = 0.35 + 0.65 * k / (NL - 1)
    snap = hp(rng.uniform(-1, 1, int(0.06 * SR)), 2500) * np.exp(-np.arange(int(0.06 * SR)) / SR * 70)
    put(fx, snap, ft, 0.5 * loud); put(fx, thud, ft, 0.55 * loud)
put(fx, thud, (4 + NL * 7) / 30 - 0.02, 1.0)        # final blackout slam
# 4. phone buzz (vibration pattern) + notification ding, then the second rule
tb = word("l2", "buzzes")
vib = np.sign(np.sin(2 * np.pi * 150 * np.arange(int(0.35 * SR)) / SR)) * 0.25
for k in range(3): put(fx, lp(vib, 400), tb - 0.1 + k * 0.5, 0.7)
put(fx, ding, tb + 0.05, 0.35)
put(fx, ding, T["lines"][4]["start"], 0.35)
# 5. slow footsteps behind you, then the whisper
tf = T["lines"][3]["start"]
for k in range(4): put(fx, lp(thud, 300), tf - 1.6 + k * 0.62, 0.35 + 0.1 * k)
wh = load("wh/whisper.wav")
put(fx, np.stack([wh]).ravel(), word("l4", "whispers") + 0.15, 0.9)
# 6. choice: whoosh + pops on the tags, rising tension to the end
tc = T["lines"][6]["start"]
put(fx, whoosh, tc - 0.2, 0.4)
put(fx, pop, word("l7", "one"), 0.6); put(fx, pop, word("l7", "two"), 0.6)
put(fx, rise, dur - 3.0, 0.5)
# 7. your breathing: shaky breaths under the dark part, faster after the whisper, a sigh after Rule 1
def breath(dur, inhale, gain):
    n = int(dur * SR); x = rng.uniform(-1, 1, n)
    b = hp(lp(x, 2600 if inhale else 1500), 500 if inhale else 300)
    e = np.sin(np.linspace(0, np.pi, n)) ** (1.5 if inhale else 0.8)
    trem = 1 + 0.35 * np.sin(np.linspace(0, dur * 2 * np.pi * (9 if inhale else 6), n))
    return b * e * trem * gain
tw = word("l4", "whispers")
tt = 2.55
while tt < dur - 2.6:
    fast = tt > tw
    cyc = 0.95 if fast else 1.7
    put(fx, breath(cyc * 0.4, True, 0.05), tt)
    put(fx, breath(cyc * 0.55, False, 0.045), tt + cyc * 0.42)
    tt += cyc
l3e = next(l for l in T["lines"] if l["id"] == "l3")["end"]
put(fx, breath(0.75, False, 0.13), l3e + 0.02)                 # shaky sigh after "don't turn around"
sg = load("wh/sigh.wav")
put(fx, sg, T["lines"][6]["end"] + 0.12, 0.85)                 # "*sigh* okay... okay" before the end
# narration
nar = load("narration.wav")[:N]; nar = np.pad(nar, (0, N - len(nar)))
# duck music under narration
duck = np.convolve((np.abs(nar) > 0.02).astype(float), np.ones(4000) / 4000, "same")
mix = nar * 1.0 + mus * (1 - 0.45 * np.clip(duck * 3, 0, 1)) + fx * 0.9
mix = mix / np.max(np.abs(mix)) * 0.95
sf.write("mix.wav", mix, SR)
print("mix", round(len(mix) / SR, 2))
