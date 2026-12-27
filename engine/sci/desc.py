"""python3 desc.py <dir>  -> desc.txt using script.META (intro, names{badge:label}, outro) and chapter timings"""
import sys, json, subprocess
D = sys.argv[1]; sys.path.insert(0, '/home/claude/sci'); sys.path.insert(0, D)
from sci import Vid
V = Vid(D); S = V.S; M = S.META
chs = [(0, V.B[0])] + [(i, V.B[i]) for (i,) in V.shots]
out = []; seen = set()
for i, b in chs:
    t = 0 if i == 0 else V.LST[i] - 0.3
    lab = M["names"].get(b)
    if lab is None or lab in seen: continue
    seen.add(lab); out.append(f"{int(t // 60)}:{int(t % 60):02d} {lab}")
d = M["intro"] + "\n\nThe story is fiction. The science is real.\n\nChapters\n" + "\n".join(out) + "\n\n" + M["outro"] + "\n\nMade with AI animation and voice.\n\n" + M["tags"]
open(f"{D}/desc.txt", "w").write(d); print(d)
