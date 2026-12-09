# Sound for UNKNOWN NUMBER Part 2 (run from horror/): python h2/mix.py -> h2/{h2a,h2b,h2body}_mix.wav
import json, numpy as np, soundfile as sf
from scipy.signal import butter, lfilter
SR = 44100
rng = np.random.default_rng(5)
def lp(x, f): b, a = butter(2, f / (SR / 2), "low"); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: x = np.interp(np.linspace(0, len(x), int(len(x) * SR / sr), endpoint=False), np.arange(len(x)), x)
    return x
sfx = "../assets/sfx/"
thud, pop, whoosh, rise, ding, tick = (load(sfx + n + ".wav") for n in ["thud", "pop", "whoosh", "rise", "ding", "tick"])
wh = load("wh/whisper.wav"); sigh = load("wh/sigh.wav")
def render(name, build):
    T = json.load(open(f"src/{name}_timeline.json")); dur = T["duration"]; N = int(dur * SR); t = np.arange(N) / SR
    L = {l["id"]: l for l in T["lines"]}
    def word(lid, w, nth=0):
        xs = [q["s"] for q in L[lid]["words"] if "".join(c for c in q["w"].lower() if c.isalnum()) == w]
        return xs[nth] if len(xs) > nth else (xs[0] if xs else L[lid]["start"])
    mus = np.zeros(N); fx = np.zeros(N)
    def put(buf, x, at, g=1.0):
        i = max(0, int(at * SR)); j = min(N, i + len(x))
        if i < N: buf[i:j] += x[: j - i] * g
    drone = 0.5 * np.sin(2*np.pi*43*t) + 0.4 * np.sin(2*np.pi*43.7*t) + 0.25 * np.sin(2*np.pi*86.3*t + np.sin(t*0.7)) + 0.6 * lp(rng.uniform(-1, 1, N), 180)
    mus += drone * 0.22 * np.interp(t, [0, dur - 1.5, dur], [0.8, 1.0, 0.5])
    mus += np.sin(2*np.pi*1760*t + 3*np.sin(2*np.pi*0.3*t)) * 0.022
    build(dict(t=t, N=N, dur=dur, L=L, word=word, put=put, fx=fx, mus=mus))
    nar = load(f"h2/{name}_narration.wav")[:N]; nar = np.pad(nar, (0, N - len(nar)))
    duck = np.convolve((np.abs(nar) > 0.02).astype(float), np.ones(4000) / 4000, "same")
    mix = nar + mus * (1 - 0.45 * np.clip(duck * 3, 0, 1)) + fx * 0.85
    sf.write(f"h2/{name}_mix.wav", mix / np.max(np.abs(mix)) * 0.95, SR); print(name, round(dur, 2))
def breath(d, inhale, g):
    n = int(d * SR); x = rng.uniform(-1, 1, n)
    b = hp(lp(x, 2600 if inhale else 1500), 500 if inhale else 300)
    return b * np.sin(np.linspace(0, np.pi, n)) ** (1.5 if inhale else 0.8) * (1 + 0.35 * np.sin(np.linspace(0, d * 2*np.pi * 8, n))) * g
def run(c):
    put, fx, word = c["put"], c["fx"], c["word"]
    ch = word("ra", "chained")
    put(fx, thud, 0.0, 1.1); put(fx, lp(thud, 160), 0.0, 1.0)   # 12-09 hook fix: sound hit on frame 0
    for k in range(int((ch - 0.2) / 0.27)): put(fx, lp(thud, 420), 0.02 + k * 0.27, 0.5)       # sprinting footsteps
    for k in range(6): put(fx, breath(0.22, k % 2 == 0, 0.12), 0.1 + k * 0.4)
    put(fx, thud, ch - 0.2, 1.0)                                                              # slam into the bar
    for k in range(10): put(fx, hp(rng.uniform(-1, 1, int(0.05*SR)), 2200) * np.exp(-np.arange(int(0.05*SR))/SR*50), ch - 0.15 + k * 0.07, 0.55)   # chain rattle
    end = c["L"]["ra"]["end"]
    put(fx, whoosh, end + 0.15, 0.5); put(fx, wh, end + 0.75, 0.8); put(fx, rise, c["dur"] - 1.6, 0.45)
def hide(c):
    put, fx, word = c["put"], c["fx"], c["word"]
    st = word("rb", "stopped")
    for k in range(int(st / 0.75)): put(fx, lp(thud, 300), 0.05 + k * 0.75, 0.45)            # slow footsteps passing
    tt = 0.1
    while tt < c["dur"] - 0.3: put(fx, breath(0.5, True, 0.035), tt); put(fx, breath(0.7, False, 0.03), tt + 0.55); tt += 1.4
    put(fx, thud, st, 0.25); put(fx, lp(rng.uniform(-1, 1, int(0.3*SR)), 600) * np.hanning(int(0.3*SR)) * 0.3, st + 0.1)  # it stops; a creak of its weight
    put(fx, wh, st + 0.7, 0.7); put(fx, rise, c["dur"] - 1.5, 0.45)
def body(c):
    put, fx, word, L = c["put"], c["fx"], c["word"], c["L"]
    tb = word("b1", "buzzes")
    vib = lp(np.sign(np.sin(2*np.pi*150*np.arange(int(0.35*SR))/SR)) * 0.25, 400)
    put(fx, thud, 0.02, 0.5); put(fx, vib, 0.02, 0.6)                                       # frame 1: the phone punches in, buzzing
    for k in range(3): put(fx, vib, tb - 0.05 + k * 0.45, 0.75)
    put(fx, ding, tb + 0.1, 0.35)
    put(fx, ding, L["b2"]["start"], 0.35); put(fx, thud, L["b2"]["start"], 0.35)
    # screen hum during "the only light"
    n = int(2.4 * SR); put(fx, (np.sin(2*np.pi*60*np.arange(n)/SR) * 0.2 + hp(rng.uniform(-1, 1, n), 5000) * 0.05) * np.hanning(n), L["b3"]["start"], 0.5)
    put(fx, wh, word("b4", "dark") - 0.1, 0.6)
    tu = word("b4", "turns")
    put(fx, lp(rng.uniform(-1, 1, int(0.5*SR)), 500) * np.hanning(int(0.5*SR)), tu, 0.5)   # it turns: a low creak
    for k in range(4): put(fx, lp(thud, 300), tu + 0.6 + k * 0.55, 0.3 + 0.12 * k)        # footsteps, closer each time
    put(fx, whoosh, L["b5"]["start"] - 0.2, 0.35)
    for w in ["one", "two"]: put(fx, pop, word("b5", w), 0.6)
    put(fx, rise, c["dur"] - 2.6, 0.55)
    tt = 0.3
    while tt < c["dur"] - 0.3: put(fx, breath(0.45, True, 0.03), tt); put(fx, breath(0.6, False, 0.028), tt + 0.5); tt += 1.25 if tt < tu else 0.8
render("h2a", run); render("h2b", hide); render("h2body", body)
