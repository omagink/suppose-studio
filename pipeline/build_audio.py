#!/usr/bin/env python
"""Episode audio in one step: script -> voice -> captions -> mouth cues -> music bed.

Usage: python build_audio.py episodes/<slug>/   (folder must contain script.txt)
Optional episodes/<slug>/meta.json: {"mood": "playful", "seed": 7}
Produces in that folder:
  narration.wav / narration.json   voice + line timings
  captions.ass / captions.words.json
  mouth.json                       lip-sync cues (A-H, X)
  bed.wav                          music bed, matched to narration length (+1.5 s)
The visual engine reads narration.json + mouth.json to time scenes and mouths,
then finish.py mixes everything and burns in captions.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def run(*cmd):
    print("$", " ".join(cmd), flush=True)
    subprocess.run([sys.executable, *cmd], check=True)


def main(ep):
    meta = {}
    mp = os.path.join(ep, "meta.json")
    if os.path.exists(mp):
        meta = json.load(open(mp))
    p = lambda f: os.path.join(ep, f)
    run(os.path.join(HERE, "voice.py"), p("script.txt"), p("narration.wav"), "--seed", str(meta.get("seed", 3)))
    run(os.path.join(HERE, "captions.py"), p("narration.wav"), p("captions"))
    run(os.path.join(HERE, "lipsync.py"), p("narration.wav"), p("mouth.json"), "--text", p("script.txt"))
    dur = json.load(open(p("narration.json")))["duration"] + 1.5
    run(os.path.join(HERE, "music.py"), "bed", p("bed.wav"), "--mood", meta.get("mood", "playful"),
        "--seconds", f"{dur:.2f}", "--seed", str(meta.get("seed", 3)))
    print("audio ready:", ep)


if __name__ == "__main__":
    main(sys.argv[1])
