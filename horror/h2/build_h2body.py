import json, os, sys, numpy as np, soundfile as sf
D = "/home/claude/suppose-studio/engine/assets/audio/narration/horror2"
ids = ['b1', 'b2', 'b3', 'b4', 'b5']
gap = {'ra': 0, 'rb': 0, 'b1': 0.2, 'b2': 0.35, 'b3': 0.3, 'b4': 0.4, 'b5': 0}
t = 0.12; out=[]; lines=[]
sr=None
for i in ids:
    p=f"{D}/{i}.wav"
    if not os.path.exists(p):  # placeholder timing for preview
        dur = len(json.load(open("h2/voice.json"))[i].split())*0.36; w=None
    else:
        w,sr=sf.read(p); w = w if w.ndim==1 else w.mean(1); dur=len(w)/sr
    toks=json.load(open("h2/voice.json"))[i].split("} ",1)[-1].split()
    words=[]
    wj=f"{D}/{i}.words.json"
    if os.path.exists(wj):
        J=json.load(open(wj)); tm=J["times"]; tk=J["tokens"]
        known=[k for k in range(len(tk)) if tm[k]]
        for k,tok in enumerate(tk):
            if tm[k]: s,e=tm[k]
            else:
                a=max([q for q in known if q<k],default=None); b=min([q for q in known if q>k],default=None)
                s0=tm[a][1] if a is not None else 0; s1=tm[b][0] if b is not None else dur
                n=(b if b is not None else len(tk))-(a if a is not None else -1)-1; j=k-(a if a is not None else -1)-1
                s=s0+(s1-s0)*j/n; e=s0+(s1-s0)*(j+1)/n
            words.append({"w":tok,"s":round(t+s,3),"e":round(t+e,3)})
    else:
        for k,tok in enumerate(toks): words.append({"w":tok,"s":round(t+dur*k/len(toks),3),"e":round(t+dur*(k+1)/len(toks),3)})
    lines.append({"id":i,"start":round(t,3),"end":round(t+dur,3),"words":words})
    if w is not None: out.append((t,w))
    t+=dur+gap[i]
total=t+1.6
json.dump({"duration":round(total,2),"lines":lines},open("src/h2body_timeline.json","w"),indent=0)
if out:
    sr=sr or 44100; mix=np.zeros(int(total*sr))
    for s,w in out: a=int(s*sr); mix[a:a+len(w)]+=w
    sf.write("h2/h2body_narration.wav",mix,sr)
print("duration",round(total,2))
