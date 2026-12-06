#!/usr/bin/env python
"""Narration -> mouth-shape timeline (Rhubarb Lip Sync, MIT licence).

Usage: python lipsync.py narration.wav out.json [--text script_plain.txt]
Output: {"mouthCues": [{"start", "end", "value"}]} where value is one of the
Preston Blair shapes A-H and X (rest):
  A closed (M B P)   B slight open (most consonants)   C open (EH AE)
  D wide open (AA)   E rounded (AO ER)   F puckered (UW OW W)
  G teeth on lip (F V)   H tongue up (L)   X rest / silence
Characters need one mouth sprite or blend-shape per letter; the engine swaps
them on these timings. Passing the script text (tags stripped) improves accuracy.
"""
import argparse, os, re, subprocess, tempfile

RHUBARB = os.environ.get("RHUBARB", os.path.expanduser("~/.suppose/rhubarb/rhubarb"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wav"); ap.add_argument("out")
    ap.add_argument("--text")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as d:
        w16 = os.path.join(d, "a.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.wav, "-ar", "16000", "-ac", "1", w16], check=True)
        cmd = [RHUBARB, "-q", "-f", "json", "-o", a.out]
        if a.text:
            plain = re.sub(r"\[[^\]]*\]|\{[^}]*\}", "", open(a.text).read())
            tp = os.path.join(d, "t.txt"); open(tp, "w").write(plain)
            cmd += ["-d", tp]
        subprocess.run(cmd + [w16], check=True)
    print("mouth cues ->", a.out)


if __name__ == "__main__":
    main()
