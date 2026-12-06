#!/usr/bin/env python
"""Narration audio -> word timings + word-by-word caption file (.ass) for ffmpeg.

Usage: python captions.py narration.wav out_base [--words 3] [--y 1420]
Writes out_base.words.json and out_base.ass

Style: chunky white words with a dark outline, 2-3 words on screen at a time,
the word being spoken pops in yellow and slightly bigger. Sits in the
platform-safe middle band (default y=1420 on a 1080x1920 frame) so it never
hides under the Reels/Shorts buttons or caption text.
Burn in with: ffmpeg -i video.mp4 -vf "ass=out_base.ass" ...
"""
import argparse, json

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Sans,86,&H00FFFFFF,&H00FFFFFF,&H00141414,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def transcribe(wav, model_size="base.en"):
    from faster_whisper import WhisperModel
    m = WhisperModel(model_size, device="cpu", compute_type="int8")
    segs, _ = m.transcribe(wav, word_timestamps=True, vad_filter=False)
    words = []
    for s in segs:
        for w in s.words:
            txt = w.word.strip()
            if txt:
                words.append({"w": txt, "s": round(w.start, 3), "e": round(w.end, 3)})
    return words


def groups(words, per):
    """Chunks of <= per words that never run across a sentence or clause end."""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == per or w["w"][-1] in ".,!?;:":
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def build_ass(words, per=3, y=1420):
    out = [HEADER]
    grps = groups(words, per)
    for gi, grp in enumerate(grps):
        for j, cur in enumerate(grp):
            start = cur["s"]
            if j + 1 < len(grp):
                end = grp[j + 1]["s"]
            else:
                nxt = grps[gi + 1][0]["s"] if gi + 1 < len(grps) else cur["e"] + 0.4
                end = min(cur["e"] + 0.4, nxt)
            if end <= start:
                end = start + 0.05
            parts = []
            for k, w in enumerate(grp):
                t = w["w"].upper()
                if k == j:
                    parts.append(r"{\c&H00D7FF&\fscx112\fscy112}" + t + r"{\c&HFFFFFF&\fscx100\fscy100}")
                else:
                    parts.append(t)
            pop = r"{\pos(540,%d)\t(0,80,\fscx104\fscy104)\t(80,160,\fscx100\fscy100)}" % y
            out.append(f"Dialogue: 0,{ts(start)},{ts(end)},Cap,,0,0,0,,{pop}{' '.join(parts)}\n")
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wav"); ap.add_argument("out_base")
    ap.add_argument("--words", type=int, default=3)
    ap.add_argument("--y", type=int, default=1420)
    ap.add_argument("--model", default="base.en")
    a = ap.parse_args()
    words = transcribe(a.wav, a.model)
    json.dump(words, open(a.out_base + ".words.json", "w"), indent=0)
    open(a.out_base + ".ass", "w").write(build_ass(words, a.words, a.y))
    print(f"{len(words)} words -> {a.out_base}.ass")


if __name__ == "__main__":
    main()
