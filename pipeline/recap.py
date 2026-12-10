#!/usr/bin/env python
"""Fix Whisper caption words and add big on-screen text, then rewrite captions.ass.

Usage: python recap.py episodes/<slug>/ [extras.json]
extras.json (optional, defaults to <ep>/extras.json):
{
  "fix": [["Rant", "Rent"], ["A .M.", "AM"]],      # replace word sequences (space-separated, case-insensitive)
  "drop_after": 15.9,                               # optional: no caption words after this time
  "text": [{"t0": 0.0, "t1": 2.5, "text": "3:07 AM", "y": 330, "size": 120, "color": "FFFFFF", "pop": true}]
}
Big text uses Montserrat Black-weight style with a thick outline, inside the safe area.
"""
import re
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import captions as C


def bgr(hexrgb):
    h = hexrgb.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}&".upper()


def apply_fixes(words, fixes):
    for src, dst in fixes:
        s = src.lower().split()
        i = 0
        while i <= len(words) - len(s):
            seg = [w["w"].lower().strip(",.!?") for w in words[i:i + len(s)]]
            if seg == [x.strip(",.!?") for x in s]:
                tail = words[i + len(s) - 1]["w"]
                punct = "".join(ch for ch in tail[-1:] if ch in ",.!?")
                d = dst + (punct if not dst[-1:] in ",.!?" else "")
                new = {"w": d, "s": words[i]["s"], "e": words[i + len(s) - 1]["e"]}
                words[i:i + len(s)] = [new]
            i += 1
    return words


def main():
    ep = sys.argv[1]
    xp = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ep, "extras.json")
    x = json.load(open(xp)) if os.path.exists(xp) else {}
    wpath = os.path.join(ep, "captions.words.json")
    words = json.load(open(wpath))
    words = apply_fixes(words, x.get("fix", []))
    if "drop_after" in x:
        words = [w for w in words if w["s"] < x["drop_after"]]
    json.dump(words, open(wpath, "w"), indent=0)
    ass = C.build_ass(words)
    ass = ass.replace(
        "Style: Cap,",
        "Style: Big,Montserrat,120,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,9,4,5,60,60,0,1\nStyle: Cap,",
    )
    lines = []
    for t in x.get("text", []):
        col = bgr(t.get("color", "FFFFFF"))
        longest = max(len(re.sub(r"\{[^}]*\}", "", x)) for x in t["text"].split("\n"))  # ignore {\c..} overrides
        size = int(min(t.get("size", 120) * 1.6, 960 / (0.66 * max(longest, 1))))
        pop = "\\fscx60\\fscy60\\t(0,120,\\fscx112\\fscy112)\\t(120,220,\\fscx100\\fscy100)" if t.get("pop", True) else ""
        fade = "\\fad(0,120)"
        txt = t["text"].replace("\n", "\\N")
        lines.append(
            f"Dialogue: 2,{C.ts(t['t0'])},{C.ts(t['t1'])},Big,,0,0,0,,"
            f"{{\\pos(540,{t.get('y', 330)})\\fs{size}\\c{col}{pop}{fade}}}{txt}"
        )
    open(os.path.join(ep, "captions.ass"), "w").write(ass.rstrip("\n") + "\n" + "\n".join(lines) + "\n")
    print("captions rewritten:", len(words), "words,", len(lines), "big texts")


if __name__ == "__main__":
    main()
