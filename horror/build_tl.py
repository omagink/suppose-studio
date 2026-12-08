import json, os, sys, numpy as np, soundfile as sf
D = "/home/claude/suppose-studio/engine/assets/audio/narration/horror1"
ids = ["l1","l2","l3","l4","l5","l6","l7"]
gap = {"l1":0.45,"l2":0.3,"l3":0.6,"l4":0.5,"l5":0.4,"l6":0.35,"l7":0.0}
t = 0.15; out=[]; lines=[]
sr=None
for i in ids:
    p=f"{D}/{i}.wav"
    if not os.path.exists(p):  # placeholder timing for preview
        dur = len(json.load(open("topic/voice.json"))[i].split())*0.36; w=None
    else:
        w,sr=sf.read(p); w = w if w.ndim==1 else w.mean(1); dur=len(w)/sr
    toks=json.load(open("topic/voice.json"))[i].split("} ",1)[-1].split()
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
total=t+2.7
json.dump({"duration":round(total,2),"lines":lines},open("src/timeline.json","w"),indent=0)
if out:
    sr=sr or 44100; mix=np.zeros(int(total*sr))
    for s,w in out: a=int(s*sr); mix[a:a+len(w)]+=w
    sf.write("narration.wav",mix,sr)
print("duration",round(total,2))
