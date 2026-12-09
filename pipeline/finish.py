#!/usr/bin/env python
"""Final assembly + quality check.

Usage: python finish.py episodes/<slug>/ visuals.mp4 out.mp4 [--sfx sfx_cues.json] [--no-captions]

- visuals.mp4: silent 1080x1920 render from the engine (any fps >= 24)
- mixes narration (full), music bed (ducked to ~-22 dB under voice), optional SFX
  cues [{"t": 3.2, "name": "pop", "vol": 0.6}] from pipeline/sfx/ or assets/sfx/
- burns word-by-word captions (captions.ass)
- loudness-normalises to -14 LUFS (Reels/Shorts target), H.264 high, 30 fps, AAC 192k
- then runs qa.py; exits non-zero if the video fails QA
"""
import argparse, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SFX_DIRS = [os.path.join(HERE, "..", "assets", "sfx")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep"); ap.add_argument("visuals"); ap.add_argument("out")
    ap.add_argument("--sfx"); ap.add_argument("--no-captions", action="store_true")
    a = ap.parse_args()
    p = lambda f: os.path.join(a.ep, f)

    inputs = ["-i", a.visuals, "-i", p("narration.wav"), "-i", p("bed.wav")]
    fc = ["[1]apad=pad_dur=1.2,asplit=2[nar][key]", f"[2]volume={os.environ.get('BED_VOL', '0.16')}[bed]",
          "[bed][key]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck]"]
    mix = ["[nar]", "[duck]"]
    if a.sfx:
        for i, c in enumerate(json.load(open(a.sfx))):
            f = next((os.path.join(d, c["name"] + ".wav") for d in SFX_DIRS
                      if os.path.exists(os.path.join(d, c["name"] + ".wav"))), None)
            if not f:
                print("missing sfx", c["name"]); continue
            idx = 3 + i
            inputs += ["-i", f]
            ms = int(c["t"] * 1000)
            fc.append(f"[{idx}]volume={c.get('vol', 0.5)},adelay={ms}|{ms}[s{i}]")
            mix.append(f"[s{i}]")
    fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:duration=first:normalize=0,"
              f"loudnorm=I=-14:TP=-1.5:LRA={os.environ.get('LN_LRA', '9')},alimiter=limit=0.82:level=false,aresample=48000[a]")
    vf = "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p"
    if not a.no_captions and os.path.exists(p("captions.ass")):
        vf += f",ass={p('captions.ass')}"
    fc.append(f"[0]{vf}[v]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[v]", "-map", "[a]", "-shortest",
           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high",
           "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", a.out]
    subprocess.run(cmd, check=True)
    sys.exit(subprocess.call([sys.executable, os.path.join(HERE, "qa.py"), a.out]))


if __name__ == "__main__":
    main()
