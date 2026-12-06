#!/usr/bin/env python
"""Tagged script -> narration audio + line timings.

Script format (one spoken line per row, blank lines ignored):

    {speed=0.92 vol=0.85} Her last text said... haha. [sigh]
    [beat 0.6]
    {speed=1.25} She's typing again!

- {speed=X vol=Y}  optional per-line direction (speed 0.7-1.4, vol 0.5-1.3)
- [beat N]         a standalone row = N seconds of silence
- [sigh] [laugh] [chuckle] [gasp] [groan] [sniff] [cough] [clear throat] [shush]
                   Chatterbox Turbo paralinguistic tags, passed through as-is
- Lines default to a 0.25 s gap after them.

Usage: python voice.py script.txt out.wav [--ref assets/voice/michael_ref.wav]
Writes out.wav (24 kHz, mic-style polish) and out.json (start/end per line).
"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REF = os.path.join(HERE, "..", "assets", "voice", "michael_ref.wav")
DIR_RE = re.compile(r"^\{([^}]*)\}\s*")
BEAT_RE = re.compile(r"^\[beat\s+([0-9.]+)\]$", re.I)


def parse(path):
    rows = []
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = BEAT_RE.match(line)
        if m:
            rows.append({"beat": float(m.group(1))})
            continue
        opts = {"speed": 1.0, "vol": 1.0, "gap": 0.25}
        m = DIR_RE.match(line)
        if m:
            for kv in m.group(1).split():
                k, _, v = kv.partition("=")
                opts[k] = float(v)
            line = line[m.end():]
        rows.append({"text": line, **opts})
    return rows


def tempo(audio, sr, speed):
    if abs(speed - 1.0) < 0.01:
        return audio
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, "a.wav"), os.path.join(d, "b.wav")
        sf.write(a, audio, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af", f"atempo={speed}", b], check=True)
        return sf.read(b)[0]


def trim(w, sr):
    nz = np.where(np.abs(w) > 0.01)[0]
    if len(nz) == 0:
        return w
    return w[max(nz[0] - int(0.05 * sr), 0): nz[-1] + int(0.1 * sr)]


POLISH = ("[0]highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.5:g=1.5,"
          "equalizer=f=7500:t=q:w=2:g=-2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,"
          "aecho=0.8:0.6:18|31:0.12|0.07[v];[1]lowpass=f=900[n];"
          "[v][n]amix=inputs=2:duration=first:weights=1 1,alimiter=limit=0.9")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("out")
    ap.add_argument("--ref", default=DEFAULT_REF)
    ap.add_argument("--seed", type=int, default=3)
    a = ap.parse_args()

    import torch
    from chatterbox.tts_turbo import ChatterboxTurboTTS
    torch.set_num_threads(os.cpu_count() or 2)
    torch.manual_seed(a.seed)
    model = ChatterboxTurboTTS.from_pretrained(device="cpu")
    sr = model.sr

    chunks, timings, t = [], [], 0.0
    for row in parse(a.script):
        if "beat" in row:
            n = int(row["beat"] * sr); chunks.append(np.zeros(n)); t += row["beat"]; continue
        w = model.generate(row["text"], audio_prompt_path=a.ref).squeeze().numpy()
        w = trim(w, sr)
        w = tempo(w, sr, row["speed"]) * row["vol"]
        dur = len(w) / sr
        timings.append({"text": row["text"], "start": round(t, 3), "end": round(t + dur, 3)})
        gap = np.zeros(int(row["gap"] * sr))
        chunks += [w, gap]; t += dur + row["gap"]
        print(f"  {t:6.1f}s  {row['text'][:60]}", flush=True)

    raw = np.concatenate(chunks); raw = raw / max(np.max(np.abs(raw)), 1e-6) * 0.89
    with tempfile.TemporaryDirectory() as d:
        rp = os.path.join(d, "raw.wav"); sf.write(rp, raw, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", rp, "-f", "lavfi", "-i",
                        f"anoisesrc=color=brown:amplitude=0.0025:sample_rate={sr}",
                        "-filter_complex", POLISH, "-ar", str(sr), a.out], check=True)
    json.dump({"duration": round(t, 3), "lines": timings},
              open(os.path.splitext(a.out)[0] + ".json", "w"), indent=1)
    print(f"done: {a.out} ({t:.1f}s)")


if __name__ == "__main__":
    sys.exit(main())
