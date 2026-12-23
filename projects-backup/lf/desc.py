"""python3 desc.py <dir> <module> <intro file> -> prints chapters-filled description to <dir>/desc.txt"""
import sys, os, importlib
D, MOD, INTRO = sys.argv[1:4]; os.chdir(D); sys.path.insert(0, D); sys.argv = ['x', 'none']
R = importlib.import_module(MOD).V
ch = []; seen = set()
for i, x in enumerate(R.L):
    k = x['ch'].split()[0]
    if k in seen: continue
    seen.add(k); name = 'Intro' if k == 'HOOK' else ' '.join(x['ch'].split()[1:])
    t = 0 if not ch else int(R.LST[i]); ch.append(f"{t // 60}:{t % 60:02d} {name}")
txt = open(INTRO).read().replace('{CHAPTERS}', '\n'.join(ch))
open('desc.txt', 'w').write(txt); print(txt)
