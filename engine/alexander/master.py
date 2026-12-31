# joins the narration with acted pauses and writes full.wav + full.json (word times)
import json,numpy as np,soundfile as sf,glob
C=json.load(open('n/chunks.json'));SR=24000;out=[np.zeros(int(.1*SR))];T=.1;L=[]
LONG={"Kevin laughs.":.5,"Why is nobody driving it?":.6,"And then they threw it.":.7,"Kevin's asleep.":.8,"And that's where he dies.":1.1,"Kevin saw them doing it.":.9,"And Kevin didn't say anything.":1.2,"He almost packed up, and left.":.7,"And a piece of it moves.":.7,"And their own guys can't hear them.":.8}
for i,(p,s,end) in enumerate(C):
    a,sr=sf.read(f'n/{i:03d}.wav');J=json.load(open(f'n/{i:03d}.json'))
    n=min(len(a),240);a=a.copy();a[-n:]*=np.linspace(1,0,n)
    L.append(dict(i=i,p=p,t=round(T,3),d=round(len(a)/SR,3),s=s,w=[[round(T+x[0],3),round(T+x[1],3),x[2]] for x in J['w']]));out.append(a);T+=len(a)/SR
    nxt=C[i+1] if i+1<len(C) else None
    g=.22 if not end else .5
    if nxt and nxt[0]!=p: g=1.15
    if nxt and s.endswith('...'): g=.75
    for k,v in LONG.items():
        if s.endswith(k): g=max(g,v)
    if p>=10: g*=1.2
    out.append(np.zeros(int(g*SR)));T+=int(g*SR)/SR
y=np.concatenate(out);sf.write('full.wav',y,SR);json.dump(dict(L=L,END=round(T,3)),open('full.json','w'));print(round(T/60,2),'min')
