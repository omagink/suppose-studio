# Sound design for PICK A DOOR (run from horror/): python doors/mix.py -> doors/mix.wav
import json, numpy as np, soundfile as sf
from scipy.signal import butter, lfilter
SR = 44100
T = json.load(open("src/doors_timeline.json")); dur = T["duration"]; N = int(dur * SR)
rng = np.random.default_rng(11)
def lp(x, f): b, a = butter(2, f / (SR / 2), "low"); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: x = np.interp(np.linspace(0, len(x), int(len(x) * SR / sr), endpoint=False), np.arange(len(x)), x)
    return x
def put(buf, x, t, g=1.0):
    i = max(0, int(t * SR)); j = min(N, i + len(x))
    if i < N: buf[i:j] += x[: j - i] * g
L = {l["id"]: l for l in T["lines"]}
def word(lid, w):
    for q in L[lid]["words"]:
        if "".join(c for c in q["w"].lower() if c.isalnum()) == w: return q["s"]
    return L[lid]["start"]
t = np.arange(N) / SR
sfx = "../assets/sfx/"
thud, pop, tick, whoosh, rise, ding = (load(sfx + n + ".wav") for n in ["thud", "pop", "tick", "whoosh", "rise", "ding"])
mus = np.zeros(N); fx = np.zeros(N)
# drone: drops to almost nothing on "silence", returns on the knocking, swells to the end
ts = word("l3", "silence"); tk = word("l4", "knocking")
drone = 0.5 * np.sin(2*np.pi*41*t) + 0.4 * np.sin(2*np.pi*41.6*t) + 0.2 * np.sin(2*np.pi*82.5*t + np.sin(t*0.8)) + 0.6 * lp(rng.uniform(-1, 1, N), 170)
env = np.interp(t, [0, 0.2, ts - 0.1, ts + 0.15, tk - 0.3, tk, dur - 1.0, dur], [0.9, 0.7, 0.7, 0.04, 0.05, 0.75, 1.0, 0.6])
mus += drone * env * 0.24
mus += np.sin(2*np.pi*1660*t + 3*np.sin(2*np.pi*0.27*t)) * 0.02 * np.interp(t, [0, 1, ts - .1, ts + .1, tk, dur], [0, 1, 1, 0, 1, 1])
# bulb buzz all the way through (also dips in the silence)
fx += (np.sin(2*np.pi*120*t) * 0.25 + hp(rng.uniform(-1, 1, N), 4500) * 0.06) * np.interp(t, [0, ts - .1, ts + .15, tk - .3, tk, dur], [1, 1, 0.1, 0.1, 1, 1]) * 0.18
# frame 1: door 3 BANGS as you stumble in + your running steps
put(fx, thud, 0.03, 1.0); put(fx, lp(rng.uniform(-1, 1, int(0.25*SR)), 900) * np.exp(-np.arange(int(0.25*SR))/SR*14), 0.03, 0.8)
for k in range(4): put(fx, lp(thud, 350), 0.25 + k * 0.28, 0.45 - 0.07 * k)
# whip pans between doors
for lid in ["l2", "l3", "l4", "l5"]: put(fx, whoosh, L[lid]["start"] - 0.35, 0.35)
# door 1: muffled party laugh through the wood
lg = load("doors/laugh_raw.wav"); lg = lp(lg, 900)
put(fx, lg, word("l2", "laughing") - 0.1, 0.55)
put(fx, lp(rng.uniform(-1, 1, int(2.4*SR)), 300) * 0.15, word("l2", "someone"), 0.6)   # thumping muffled bass of a "party"
# door 2 clue: handle creak in the silence
tc = word("l3", "total") - 0.05
n = int(0.45 * SR); cr = np.sin(2*np.pi*np.cumsum(np.interp(np.arange(n), [0, n], [700, 1150]))/SR) * np.sign(np.sin(2*np.pi*31*np.arange(n)/SR))
put(fx, hp(cr, 400) * np.hanning(n), tc, 0.12)
# door 3: three heavy knocks
for k in range(3): put(fx, lp(thud, 500), tk + k * 0.3, 0.95); put(fx, hp(rng.uniform(-1, 1, int(0.03*SR)), 1800) * 0.4, tk + k * 0.3, 1)
# timer: a tick every second from "ten" to the end, getting louder
tt = word("l5", "ten")
k = 0
while tt + k < dur - 0.05:
    put(fx, tick, tt + k, 0.35 + 0.05 * k); k += 1
# choice: pops on each number
for w in ["one", "two", "three"]: put(fx, pop, word("l6", w), 0.6)
# "it picks you": all handles rattle, the bulb cuts, slam, then a rising sting
tp = word("l6", "picks")
for k in range(8): put(fx, hp(rng.uniform(-1, 1, int(0.04*SR)), 1500) * np.exp(-np.arange(int(0.04*SR))/SR*60), tp + k * 0.055, 0.5)
put(fx, thud, tp + 0.24, 1.0); put(fx, rise, dur - 2.2, 0.5)
# door 2 creaks open in the red light (the payoff for the handle clue)
n2 = int(0.9 * SR); cr2 = np.sin(2*np.pi*np.cumsum(np.interp(np.arange(n2), [0, n2], [380, 260]))/SR) * np.sign(np.sin(2*np.pi*23*np.arange(n2)/SR))
put(fx, lp(hp(cr2, 200), 2500) * np.hanning(n2), tp + 0.3, 0.16)
nar = load("doors/narration.wav")[:N]; nar = np.pad(nar, (0, N - len(nar)))
duck = np.convolve((np.abs(nar) > 0.02).astype(float), np.ones(4000) / 4000, "same")
mix = nar * 1.0 + mus * (1 - 0.45 * np.clip(duck * 3, 0, 1)) + fx * 0.85
mix = mix / np.max(np.abs(mix)) * 0.95
sf.write("doors/mix.wav", mix, SR); print("mix", round(len(mix) / SR, 2))
