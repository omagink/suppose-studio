#!/usr/bin/env python
"""Synthesize original horror SFX into assets/sfx (no samples, no copyright):
knock, creak, heartbeat, hit, drone (12 s), static, step, breath, flick."""
import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sfx")
rng = np.random.default_rng(7)


def t(d):
    return np.arange(int(SR * d)) / SR


def bp(x, lo, hi, order=2):
    b, a = butter(order, [lo / (SR / 2), hi / (SR / 2)], btype="band")
    return lfilter(b, a, x)


def lp(x, hi, order=2):
    b, a = butter(order, hi / (SR / 2))
    return lfilter(b, a, x)


def env(n, a, d):
    e = np.ones(n)
    na = max(1, int(a * SR))
    e[:na] = np.linspace(0, 1, na)
    e[na:] = np.exp(-np.arange(n - na) / (d * SR))
    return e


def save(name, x, peak=0.9):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    wavfile.write(os.path.join(OUT, name + ".wav"), SR, (x * 32767).astype(np.int16))


def knock1():
    tt = t(0.25)
    body = sum(np.sin(2 * np.pi * f * tt) * w for f, w in [(110, 1), (190, 0.7), (310, 0.4), (520, 0.2)])
    click = bp(rng.standard_normal(len(tt)), 800, 3000) * 0.6
    return (body + click) * env(len(tt), 0.001, 0.035)


def knock():
    out = np.zeros(int(SR * 1.0))
    for i, s in enumerate([0.0, 0.22, 0.44]):
        k = knock1() * (1.0 - 0.1 * i)
        st = int(s * SR)
        out[st:st + len(k)] += k
    return out


def creak():
    tt = t(1.6)
    f0 = 140 + 60 * np.sin(2 * np.pi * 0.7 * tt) + 25 * np.sin(2 * np.pi * 3.1 * tt)
    ph = 2 * np.pi * np.cumsum(f0) / SR
    saw = (ph / np.pi % 2) - 1
    grain = (rng.random(len(tt)) < 0.02).astype(float)
    grain = np.convolve(grain, np.hanning(200), mode="same")
    x = bp(saw * (0.4 + grain * 3), 300, 2600) * env(len(tt), 0.15, 0.9)
    return x


def heartbeat():
    out = np.zeros(int(SR * 2.4))
    for b in [0.0, 0.8, 1.6]:
        for off, amp in [(0, 1.0), (0.18, 0.7)]:
            tt = t(0.2)
            x = np.sin(2 * np.pi * 52 * tt) * env(len(tt), 0.004, 0.06) * amp
            st = int((b + off) * SR)
            out[st:st + len(x)] += x
    return lp(out, 180)


def hit():
    tt = t(2.2)
    boom = np.sin(2 * np.pi * (60 - 25 * tt) * tt) * env(len(tt), 0.002, 0.6)
    noise = lp(rng.standard_normal(len(tt)), 1800) * env(len(tt), 0.001, 0.25) * 0.8
    metal = bp(rng.standard_normal(len(tt)), 2500, 6000) * env(len(tt), 0.001, 0.4) * 0.15
    return boom + noise + metal


def drone():
    tt = t(14.0)
    x = sum(np.sin(2 * np.pi * f * tt + p) for f, p in [(41.2, 0), (41.9, 1), (61.7, 2), (82.4, 0.5)])
    air = bp(rng.standard_normal(len(tt)), 200, 900) * 0.25 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * tt))
    fade = np.minimum(1, tt / 1.5) * np.minimum(1, (tt[-1] - tt) / 1.5 + 0.0001)
    return (x * 0.5 + air) * fade


def static():
    tt = t(0.6)
    return bp(rng.standard_normal(len(tt)), 1000, 7000) * env(len(tt), 0.002, 0.25)


def step():
    tt = t(0.3)
    return (lp(rng.standard_normal(len(tt)), 600) + np.sin(2 * np.pi * 70 * tt)) * env(len(tt), 0.002, 0.05)


def breath():
    tt = t(2.0)
    x = bp(rng.standard_normal(len(tt)), 400, 2200)
    shape = np.sin(np.pi * np.clip(tt / 0.9, 0, 1)) ** 2 + 0.7 * np.sin(np.pi * np.clip((tt - 1.0) / 0.9, 0, 1)) ** 2
    return x * shape


def flick():
    tt = t(0.12)
    return bp(rng.standard_normal(len(tt)), 2000, 8000) * env(len(tt), 0.0005, 0.02)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn, pk in [("knock", knock, 0.95), ("creak", creak, 0.7), ("heartbeat", heartbeat, 0.95),
                         ("hit", hit, 0.95), ("drone", drone, 0.6), ("static", static, 0.5),
                         ("step", step, 0.8), ("breath", breath, 0.5), ("flick", flick, 0.6)]:
        save(name, fn(), pk)
        print("wrote", name)


def ambience(seconds, seed=1, out=None):
    """Dark horror bed with no melody: sub drone + air/room tone + slow swells + faint high whine."""
    r = np.random.default_rng(seed)
    tt = t(seconds)
    sub = sum(np.sin(2 * np.pi * f * tt + r.random() * 6) for f in (36.7, 37.1, 55.0)) * float(os.environ.get("AMB_SUB", "0.35"))
    room = lp(r.standard_normal(len(tt)), 400) * 0.5
    air = bp(r.standard_normal(len(tt)), 900, 3000) * 0.06
    swell = 0.55 + 0.45 * np.sin(2 * np.pi * 0.07 * tt + r.random() * 6)
    whine = np.sin(2 * np.pi * (2400 + 30 * np.sin(2 * np.pi * 0.2 * tt)) * tt) * 0.012 * np.clip((tt - seconds * 0.5) / (seconds * 0.5), 0, 1)
    x = (sub * swell + room + air + whine)
    fade = np.minimum(1, tt / 0.3) * np.minimum(1, (tt[-1] - tt) / 1.0 + 1e-4)
    x = x * fade
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
    wavfile.write(out, SR, (x * 32767).astype(np.int16))
