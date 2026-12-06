"""Step 2a – procedural SFX + music (numpy only, no samples, no paid APIs).
usage: python3 tools/synth_audio.py [topic]   -> assets/audio/sfx/*.wav, build/<topic>/music.wav"""
import sys, json, subprocess, os
import numpy as np
from scipy.signal import butter, lfilter, fftconvolve
from scipy.io import wavfile

SR = 44100
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
topic = sys.argv[1] if len(sys.argv) > 1 else 'last-person-on-earth'
rng = np.random.default_rng(7)

def T(d): return np.arange(int(d * SR)) / SR
def env(d, a=0.005, r=None):
    t = T(d); r = r if r is not None else d * 0.6
    e = np.minimum(1, t / max(a, 1e-4)); e *= np.exp(-t / max(r, 1e-3) * 3); return e
def lp(x, f, o=2): b, a = butter(o, f / (SR / 2), 'low'); return lfilter(b, a, x)
def hp(x, f, o=2): b, a = butter(o, f / (SR / 2), 'high'); return lfilter(b, a, x)
def bp(x, f1, f2, o=2): b, a = butter(o, [f1 / (SR / 2), f2 / (SR / 2)], 'band'); return lfilter(b, a, x)
def noise(d): return rng.standard_normal(int(d * SR))
def sweep(f0, f1, d, curve=1.0):
    t = T(d); k = (t / d) ** curve; f = f0 + (f1 - f0) * k
    return np.sin(2 * np.pi * np.cumsum(f) / SR)
def norm(x, p=0.9): m = np.max(np.abs(x)) + 1e-9; return (x / m * p).astype(np.float32)
def fade(x, ms=12):
    n = int(SR * ms / 1000); x = x.copy()
    if len(x) > 2 * n: x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x

def make_sfx():
    S = {}
    # breathing snore
    t = T(2.2); br = np.sin(np.pi * ((t / 1.1) % 1)) ** 2
    S['snore'] = lp(noise(2.2), 380) * br * 1.2 + 0.4 * np.sin(2 * np.pi * 85 * t) * br
    # chirps
    c = np.zeros(int(0.9 * SR))
    for i, st in enumerate([0.05, 0.2, 0.45, 0.6]):
        d = 0.09; seg = sweep(2400 + i * 200, 3600, d) * env(d, 0.005, 0.05); c[int(st * SR):int(st * SR) + len(seg)] += seg
    S['chirp'] = c
    t = T(0.55); S['whoosh'] = bp(noise(0.55), 500, 5000) * np.sin(np.pi * t / 0.55) ** 2
    t = T(0.45); S['stamp'] = sweep(140, 45, 0.45, 0.5) * env(0.45, 0.002, 0.18) + lp(noise(0.45), 1800) * env(0.45, 0.001, 0.05) * 0.6
    t = T(1.6); on = (np.floor(t * 9) % 2 == 0).astype(float); S['alarm'] = lp(np.sign(np.sin(2 * np.pi * 1900 * t)) * on * 0.5, 6000)
    S['thud'] = sweep(120, 38, 0.3, 0.6) * env(0.3, 0.002, 0.1) + lp(noise(0.3), 500) * env(0.3, 0.001, 0.04) * 0.5
    t = T(0.8); pul = (np.floor(t * 5) % 2 == 0) * 1.0; S['buzz'] = lp(2 * ((150 * t) % 1) - 1, 900) * pul * (0.7 + 0.3 * np.sin(2 * np.pi * 30 * t))
    S['pop'] = sweep(900, 220, 0.14, 0.7) * env(0.14, 0.001, 0.05)
    S['slide_down'] = sweep(1100, 180, 0.5, 0.8) * env(0.5, 0.01, 0.4)
    # cheer = party horn + confetti pop + shimmer
    t = T(0.9); horn = np.sign(np.sin(2 * np.pi * np.cumsum(500 + 700 * np.minimum(1, t / 0.3)) / SR)) * 0.25
    S['cheer'] = lp(horn, 3500) * env(0.9, 0.01, 0.5) + hp(noise(0.9), 3000) * env(0.9, 0.001, 0.25) * 0.5 + sweep(300, 80, 0.9, 0.2) * env(0.9, 0.001, 0.04) * 0.5
    t = T(3.4); eng = (2 * ((62 * (1 + 0.02 * np.sin(2 * np.pi * 7 * t)) * t) % 1) - 1) + 0.5 * np.sin(2 * np.pi * 124 * t); S['engine'] = lp(eng, 700) * (0.8 + 0.2 * np.sin(2 * np.pi * 11 * t))
    t = T(0.38); S['honk'] = lp(np.sign(np.sin(2 * np.pi * 392 * t)) + np.sign(np.sin(2 * np.pi * 494 * t)), 2500) * env(0.38, 0.01, 0.5) * 0.4
    t = T(0.4); S['clink'] = (np.sin(2 * np.pi * 3100 * t) + 0.6 * np.sin(2 * np.pi * 4700 * t)) * env(0.4, 0.001, 0.08)
    S['gulp'] = sweep(260, 70, 0.22, 0.7) * env(0.22, 0.005, 0.12) + lp(noise(0.22), 400) * 0.2
    t = T(0.5); S['boing'] = np.sin(2 * np.pi * np.cumsum(260 + 220 * np.sin(2 * np.pi * 7 * t) * np.exp(-t * 4)) / SR) * env(0.5, 0.003, 0.25)
    t = T(3.2); cr = np.zeros_like(t)
    for g in range(3):
        for k in range(5):
            s0 = int((0.1 + g * 1.0 + k * 0.07) * SR); n = int(0.045 * SR); tt = np.arange(n) / SR
            cr[s0:s0 + n] += np.sin(2 * np.pi * 4300 * tt) * np.sin(np.pi * tt / 0.045)
    S['cricket'] = cr * 0.6
    notes = [233, 220, 208, 196]; durs = [0.3, 0.3, 0.3, 0.9]; out = []
    for i, (fq, d) in enumerate(zip(notes, durs)):
        t = T(d); fr = fq * (1 - 0.06 * (t / d) ** 2 * (1 if i == 3 else 0)) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t) * (1 if i == 3 else 0))
        w = lp(2 * ((np.cumsum(fr) / SR) % 1) - 1, 900) * env(d, 0.02, d * 0.9); out.append(w)
    S['sad'] = np.concatenate(out)
    t = T(0.6); cr2 = hp(noise(0.6), 2500) * (rng.random(len(t)) > 0.995) * 12 + hp(noise(0.6), 4000) * env(0.6, 0.001, 0.1) * 0.25
    S['spark'] = lp(cr2, 9000)
    t = T(1.4); S['powerdown'] = sweep(900, 35, 1.4, 0.55) * env(1.4, 0.01, 1.0) * 0.8 + lp(noise(1.4), 300) * env(1.4, 0.01, 0.5) * 0.6
    S['tick'] = np.concatenate([np.pad(hp(noise(0.012), 1200) * np.hanning(int(0.012 * SR)), (0, int(0.11 * SR))) for _ in range(14)])[:int(1.6 * SR)]
    t = T(1.2); S['fly'] = lp(np.sin(2 * np.pi * np.cumsum(230 + 60 * np.sin(2 * np.pi * 3.1 * t) + 40 * lp(noise(1.2), 20, 1)) / SR) * 0.6 * (0.6 + 0.4 * np.sin(2 * np.pi * 60 * t)), 1800)
    S['drip'] = sweep(1700, 700, 0.16, 0.5) * env(0.16, 0.001, 0.05) + 0.3 * np.sin(2 * np.pi * 2800 * T(0.16)) * env(0.16, 0.001, 0.02)
    t = T(2.5); S['rumble'] = lp(noise(2.5), 110) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * t)) * np.minimum(1, t / 0.5) * 2
    sp = bp(noise(0.7), 600, 6000) * env(0.7, 0.004, 0.22); lo = sweep(300, 90, 0.4) * env(0.4, 0.003, 0.1) * 0.4; sp[:len(lo)] += lo; S['splash'] = sp
    t = T(0.55); f0 = 560 + 520 * np.sin(np.pi * t / 0.55) ** 1.2 - 100 * t; ph = np.cumsum(f0) / SR
    m = sum(np.sin(2 * np.pi * ph * k) / k for k in (1, 2, 3, 4)); S['meow'] = lp(m, 3000) * np.sin(np.pi * np.minimum(1, t / 0.55)) ** 0.6 * 0.5
    S['rain'] = hp(noise(2.2), 1800) * np.minimum(1, T(2.2) / 0.3) * 0.6
    tw = np.zeros(int(1.2 * SR))
    for i, fq in enumerate([1318, 1568, 1760, 2093, 2637, 3136]):
        tt = T(0.5); w = (np.sin(2 * np.pi * fq * tt) + 0.3 * np.sin(2 * np.pi * fq * 2 * tt)) * env(0.5, 0.002, 0.18); s0 = int(i * 0.09 * SR); tw[s0:s0 + len(w)] += w
    S['twinkle'] = tw
    t = T(1.1); S['ding'] = (np.sin(2 * np.pi * 988 * t) + 0.5 * np.sin(2 * np.pi * 2490 * t) + 0.25 * np.sin(2 * np.pi * 4200 * t)) * env(1.1, 0.002, 0.35)
    # "hello" via the offline voice, with a decaying echo
    try:
        os.makedirs(os.path.join(root, 'build'), exist_ok=True)
        tmp = os.path.join(root, 'build', 'hello.wav')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'flite=text=Hello:voice=rms', '-af', 'atempo=0.85,volume=2', '-ar', str(SR), '-ac', '1', tmp], check=True)
        sr, h = wavfile.read(tmp); h = h.astype(np.float32) / 32768
        out = np.zeros(int(2.8 * SR))
        for k in range(5):
            g = 0.62 ** k; hh = lp(h, 4500 - k * 700) * g; s0 = int(k * 0.5 * SR); out[s0:s0 + len(hh)] += hh[:len(out) - s0]
        S['hello_echo'] = out
    except Exception as e:
        print('hello fallback', e); S['hello_echo'] = S['pop']
    d = os.path.join(root, 'assets/audio/sfx'); os.makedirs(d, exist_ok=True)
    for k, v in S.items():
        wavfile.write(os.path.join(d, k + '.wav'), SR, fade(norm(v)))
    print('sfx:', ', '.join(S))

# ---------------- music ----------------
MIDI = lambda n: 440 * 2 ** ((n - 69) / 12)
def render_notes(buf, notes, kind, gain=1.0):
    for (st, dur, fq, vel) in notes:
        s0 = int(st * SR)
        if s0 >= len(buf): continue
        d = dur + (0.6 if kind == 'pad' else 0.0)
        t = T(d)
        if kind == 'pluck':
            w = (np.sin(2 * np.pi * fq * t) + 0.35 * np.sin(2 * np.pi * 2 * fq * t) * np.exp(-t * 14) + 0.12 * np.sin(2 * np.pi * 3 * fq * t)) * np.exp(-t * 7.5)
        elif kind == 'mallet':
            w = (np.sin(2 * np.pi * fq * t) + 0.5 * np.sin(2 * np.pi * 4 * fq * t) * np.exp(-t * 30)) * np.exp(-t * 5.5)
        elif kind == 'bell':
            w = (np.sin(2 * np.pi * fq * t) + 0.4 * np.sin(2 * np.pi * 2.76 * fq * t) * np.exp(-t * 6)) * np.exp(-t * 2.4)
        elif kind == 'bass':
            w = lp(2 * ((fq * t) % 1) - 1, 380) * np.exp(-t * 3.2) * 1.6
        elif kind == 'pad':
            a = np.minimum(1, t / 0.9) * np.minimum(1, (d - t) / 0.6)
            w = sum(np.sin(2 * np.pi * fq * (1 + dt) * t + i) for i, dt in enumerate((-0.004, 0.0, 0.004))) / 3 * a * (0.85 + 0.15 * np.sin(2 * np.pi * 0.3 * t))
        elif kind == 'kick':
            w = sweep(150, 45, d, 0.4) * np.exp(-t * 14)
        elif kind == 'hat':
            w = hp(noise(d), 6000) * np.exp(-t * 40)
        elif kind == 'clap':
            w = bp(noise(d), 1200, 3500) * np.exp(-t * 18)
        else:
            continue
        e = min(len(w), len(buf) - s0); buf[s0:s0 + e] += w[:e] * vel * gain

def mood_layer(mood, total):
    buf = np.zeros(int(total * SR)); bpm = 100; b = 60 / bpm; nb = int(total / b) + 2
    A, C, D, E, F, G = 57, 60, 62, 64, 65, 67
    if mood == 'mystery':
        render_notes(buf, [(0, total, MIDI(45), 0.5), (0, total, MIDI(52), 0.35)], 'pad')
        render_notes(buf, [(i * b * 2, 1, MIDI(81 if i % 3 else 76), 0.3) for i in range(nb // 2)], 'bell')
        render_notes(buf, [(i * b * 2, 0.3, 0, 0.0) for i in range(1)], 'kick')
    elif mood == 'quiet':
        sc = [69, 72, 74, 76, 79]; rr = np.random.default_rng(3)
        render_notes(buf, [(i * b, 1, MIDI(sc[rr.integers(0, 5)]), 0.35) for i in range(nb) if i % 2 == 0], 'mallet')
        render_notes(buf, [(0, total, MIDI(48), 0.4), (0, total, MIDI(55), 0.3)], 'pad')
    elif mood == 'party':
        ch = [(48, 55), (53, 60), (55, 62), (48, 55)]; sc = [72, 76, 79, 81, 84]; rr = np.random.default_rng(5)
        render_notes(buf, [(i * b, b * 0.9, MIDI(ch[(i // 4) % 4][0] - 12 + (0 if i % 2 == 0 else 12)), 0.7) for i in range(nb)], 'bass')
        render_notes(buf, [(i * b / 2, 0.4, MIDI(sc[rr.integers(0, 5)]), 0.35) for i in range(nb * 2)], 'pluck')
        render_notes(buf, [(i * b, 0.3, 0, 0.9) for i in range(nb)], 'kick'); render_notes(buf, [(i * b / 2 + b / 4, 0.1, 0, 0.35) for i in range(nb * 2)], 'hat')
    elif mood == 'lonely':
        sc = [57, 60, 64, 67]; rr = np.random.default_rng(9)
        render_notes(buf, [(i * b * 2, 1.5, MIDI(sc[rr.integers(0, 4)] + 12), 0.4) for i in range(nb // 2)], 'bell')
        render_notes(buf, [(0, total, MIDI(45), 0.45), (0, total, MIDI(48), 0.3)], 'pad')
    elif mood == 'tense':
        render_notes(buf, [(0, total, MIDI(33), 0.7), (0, total, MIDI(34), 0.3), (0, total, MIDI(46), 0.2)], 'pad')
        render_notes(buf, [(i * b / 2, 0.1, 0, 0.5) for i in range(nb * 2)], 'hat')
        render_notes(buf, [(i * b * 2, 0.5, MIDI(33), 0.8) for i in range(nb // 2)], 'bass')
        render_notes(buf, [(i * b, 0.5, MIDI(69 if i % 4 else 70), 0.18) for i in range(nb)], 'pluck')
    elif mood == 'hopeful':
        ch = [[60, 64, 67], [67, 71, 74], [57, 60, 64], [65, 69, 72]]
        notes = []
        for i in range(nb * 2):
            c = ch[(i // 8) % 4]; notes.append((i * b / 2, 0.5, MIDI(c[i % 3] + 12), 0.38))
        render_notes(buf, notes, 'mallet')
        render_notes(buf, [(i * b * 4, b * 4, MIDI(ch[i % 4][0] - 12), 0.5) for i in range(nb // 4 + 1)], 'pad')
        render_notes(buf, [(i * b * 2, 0.8, MIDI(ch[(i // 2) % 4][0] - 24), 0.6) for i in range(nb // 2)], 'bass')
    elif mood == 'wonder':
        ch = [[53, 57, 60, 64], [55, 59, 62, 66], [57, 60, 64, 67]]
        for i in range(nb // 4 + 1):
            for n in ch[i % 3]: render_notes(buf, [(i * b * 4, b * 4, MIDI(n), 0.3)], 'pad')
        render_notes(buf, [(i * b * 1.5, 1.2, MIDI(ch[(i // 3) % 3][i % 4] + 24), 0.3) for i in range(nb)], 'bell')
    elif mood == 'uplift':
        ch = [(48, 55), (55, 62), (57, 64), (53, 60)]; sc = [72, 76, 79, 81, 84, 88]; rr = np.random.default_rng(11)
        render_notes(buf, [(i * b, b * 0.9, MIDI(ch[(i // 4) % 4][0] - 12), 0.7) for i in range(nb)], 'bass')
        render_notes(buf, [(i * b / 2, 0.4, MIDI(sc[rr.integers(0, 6)]), 0.38) for i in range(nb * 2)], 'pluck')
        render_notes(buf, [(i * b * 2 + b, 0.2, 0, 0.5) for i in range(nb // 2)], 'clap'); render_notes(buf, [(i * b, 0.3, 0, 0.8) for i in range(nb)], 'kick')
    return buf

def make_music(tl):
    total = tl['durationInFrames'] / tl['fps']; out = np.zeros(int(total * SR)); layers = {}
    for b in tl['beats']:
        m = b.get('mood', 'quiet')
        if m not in layers: layers[m] = mood_layer(m, total)
    mask = {m: np.zeros(len(out)) for m in layers}
    for b in tl['beats']:
        s0 = int(b['startFrame'] / tl['fps'] * SR); s1 = int((b['startFrame'] + b['durFrames']) / tl['fps'] * SR)
        mask[b.get('mood', 'quiet')][s0:s1] = 1
    for m, buf in layers.items():
        k = lp(mask[m], 3.0, 1)  # ~0.3s crossfade
        out += buf * np.clip(k, 0, 1)
    ir = noise(1.6) * np.exp(-T(1.6) * 3.2); ir[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
    wet = fftconvolve(out, ir)[:len(out)] * 0.045
    out = out + wet
    fo = int(2.0 * SR); out[-fo:] *= np.linspace(1, 0, fo)
    return norm(out, 0.9)

if __name__ == '__main__':
    make_sfx()
    tl = json.load(open(os.path.join(root, 'build', topic, 'timeline.json')))
    m = make_music(tl)
    wavfile.write(os.path.join(root, 'build', topic, 'music.wav'), SR, m)
    print('music: %.1fs' % (len(m) / SR))
