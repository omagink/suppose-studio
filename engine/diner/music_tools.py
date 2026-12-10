"""Shared synth bits for Our Diner audio (lifted from music_day1.py / sfx_day1.py so later days can reuse them)."""
import numpy as np
SR = 48000
rng = np.random.default_rng(3)
BPM = 90; B = 60 / BPM
def env(L, a, d): t = np.arange(L) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def noise(L): return rng.standard_normal(int(L * SR))
def lp(x, k):
    y = np.zeros_like(x)
    for i in range(1, len(x)): y[i] = y[i - 1] + k * (x[i] - y[i - 1])
    return y
def tone(f, L, d=0.3, a=0.004):
    t = np.arange(int(L * SR)) / SR; return np.sin(2 * np.pi * f * t) * env(len(t), a, d)
def epiano(m, L, vel=1.0):
    t = np.arange(int(L * SR)) / SR; f = mtof(m)
    s = np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.3) + 0.12*np.sin(2*np.pi*3*f*t)*np.exp(-t/0.15)
    return s * (1 + 0.15*np.sin(2*np.pi*4.5*t)) * env(len(t), 0.008, 0.9) * vel
def kick(): t = np.arange(int(0.3*SR))/SR; f = 110*np.exp(-t/0.04)+45; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.12)
def hat(): x = np.diff(rng.standard_normal(int(0.05*SR)), prepend=0); return x*env(len(x), 0.001, 0.012)*0.35
def snare():
    x = rng.standard_normal(int(0.2*SR)); t = np.arange(len(x))/SR
    return (x*0.5*np.exp(-t/0.05) + np.sin(2*np.pi*190*t)*np.exp(-t/0.04))*0.5
def bass(m, L): t = np.arange(int(L*SR))/SR; f = mtof(m); return (np.sin(2*np.pi*f*t)+0.2*np.sin(2*np.pi*2*f*t))*env(len(t), 0.01, 0.5)
def pad(ms, L):
    t = np.arange(int(L*SR))/SR; s = sum(np.sin(2*np.pi*mtof(m)*t*(1+0.002*k)) for k, m in enumerate(ms))
    return s*np.minimum(1, t/0.6)*np.minimum(1, (L-t)/0.6)/len(ms)
CH = [[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]]; BS = [41,40,38,36]
def groove(L, drums=True, keys=1.0, warm=False, hats=True):
    out = np.zeros(int(L*SR) + SR)
    def add(t0, sig, g=1.0):
        i = int(t0*SR); j = min(len(out), i+len(sig))
        if i < len(out): out[i:j] += sig[:j-i]*g
    t = 0.0; bar = 0
    while t < L - 0.05:
        for k, m in enumerate(CH[bar % 4]): add(t+k*0.012, epiano(m+12 if warm else m, min(4*B, L-t)+0.5, 0.18*keys))
        add(t, bass(BS[bar % 4], 2*B), 0.35*keys); add(t+2.5*B, bass(BS[bar % 4]+7, 1.2*B), 0.25*keys)
        for b in range(4):
            tb = t + b*B
            if tb >= L - 0.02: break
            if drums:
                if b in (0, 2): add(tb, kick(), 0.55)
                if b in (1, 3): add(tb, snare(), 0.22)
                if hats: add(tb+B/2, hat(), 0.5); add(tb, hat(), 0.3)
        if drums: add(t+2.5*B, kick(), 0.35)
        t += 4*B; bar += 1
    if not drums and warm: out = lp(out, 0.18)*1.8
    return out[:int(L*SR)]
def whoosh(): t = np.arange(int(0.5*SR))/SR; return lp(noise(0.5), 0.08)*np.sin(np.pi*t/0.5)**2
def buzz(L): t = np.arange(int(L*SR))/SR; return (np.sign(np.sin(2*np.pi*120*t))*0.05+np.sin(2*np.pi*240*t)*0.04)*np.exp(-t/0.4)
def womp(L):
    t = np.arange(int(L*SR))/SR; f = 420 - 260*(t/L); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, t/0.02)*np.exp(-t/0.3)
def sting(f1, f2):
    t = np.arange(int(0.9*SR))/SR; return (np.sin(2*np.pi*f1*t)+0.6*np.sin(2*np.pi*f2*t)+0.4*np.sin(2*np.pi*2*f1*t))*np.exp(-t/0.45)
def phone_buzz(): t = np.arange(int(0.25*SR))/SR; return np.sign(np.sin(2*np.pi*170*t))*0.25*np.minimum(1, t/0.01)
