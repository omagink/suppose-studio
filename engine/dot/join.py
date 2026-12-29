import json,soundfile as sf,numpy as np
b=json.load(open('dot2.json')); vb,sr=sf.read('dot2_vo.wav')
for k in 'ab':
    a=json.load(open(f'dot2{k}.json')); va,_=sf.read(f'dot2{k}_vo.wav'); T=len(va)/sr; L=a['L']+[dict(l,t=l['t']+T,s=l['s']+T,e=l['e']+T,w=[[x+T,y] for x,y in l['w']]) for l in b['L']]; tail=.9; L[-1]['e']+=tail
    v=np.concatenate([va,vb,np.zeros(int(tail*sr))]); sf.write(f'dot2{k.upper()}_vo.wav',v,sr); env=a['env'][:round(T*60)]; env+= [0]*(round(T*60)-len(env)); json.dump(dict(L=L,END=len(v)/sr,env=env+b['env']+[0]*60),open(f'dot2{k.upper()}.json','w')); print(k,len(v)/sr)
