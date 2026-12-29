# rebuild line 17 of dot1 from one clean take, with pauses put in at the gaps
import json,numpy as np,soundfile as sf,re
from scipy.signal import resample_poly,butter,sosfilt
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
SR=48000;k=Kokoro('/home/claude/tts/kokoro.onnx','/home/claude/tts/voices.bin'); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
def tr(a,init=None): return [(w.start-.2,w.end-.2,w.word.strip()) for s in m.transcribe(np.concatenate([np.zeros(3200),resample_poly(a,1,3),np.zeros(3200)]).astype('float32'),beam_size=5,language='en',word_timestamps=True)[0] for w in s.words]
best=None
for v,sp,up in(('am_liam',.72,1.36),('am_puck',.72,1.34),('am_liam',.78,1.3),('af_bella',.8,1.2)):
    a,_=k.create("Zoe? It's me. Let me in.",voice=v,speed=sp,lang='en-us'); a=resample_poly(a,200,int(100*up)); w=tr(a); s=' '.join(x[2] for x in w); print(v,sp,up,round(len(a)/SR,2),s)
    if best is None and re.sub('[^a-z ]','',s.lower())=='zoe its me let me in': best=(v,a,w)
v,a,w=best; print('using',v); a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.13
e=np.convolve(np.abs(a),np.ones(480)/480,'same')
def cut(t0,t1): i,j=int(t0*SR),int(t1*SR); return i+int(np.argmin(e[i:j]))
c1=cut(w[0][1]-.12,w[1][0]+.1); c2=cut(w[2][1]-.12,w[3][0]+.1); z=np.where(e>.01)[0]; P=[a[max(z[0]-300,0):c1],a[c1:c2],a[c2:z[-1]+900]]
def fade(x): x=x.copy(); q=300; x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); return x
P=[fade(x) for x in P]; g=[.42,.34]; st=[0,len(P[0])/SR+g[0],len(P[0])/SR+g[0]+len(P[1])/SR+g[1]]; n=int((st[2]+len(P[2])/SR+.25)*SR); y=np.zeros(n)
for s,x in zip(st,P): i=int(s*SR); y[i:i+len(x)]+=x
y=sosfilt(butter(2,2300,'low',fs=SR,output='sos'),y)*1.2; r=y.copy()
for q,G in((.05,.2),(.1,.1)): d=int(q*SR); r[d:]+=y[:-d]*G
print('final hears:',' '.join(x[2] for x in tr(r)))
J=json.load(open('dot1.json')); vo,_=sf.read('dot1_vo.wav'); L=J['L'][17]; t0=L['t']; olde=L['e']; ow=[x[1] for x in L['w']]; pause=L['e']-L['s']; d=n/SR
new=np.concatenate([vo[:int(t0*SR)],r,np.zeros(int(pause*SR)),vo[int(olde*SR):]]); sh=t0+d+pause-olde
L['w']=[[t0,ow[0]],[t0+st[1],ow[1]],[t0+st[1]+max(.05,(w[2][0]-w[1][0])),ow[2]],[t0+st[2],ow[3]],[t0+st[2]+.18,ow[4]],[t0+st[2]+.34,ow[5]]]; L['s']=t0+d; L['e']=t0+d+pause
q=J['L'][18]; q['t']+=sh;q['s']+=sh;q['e']+=sh;q['w']=[[x+sh,b] for x,b in q['w']]; J['END']=len(new)/SR
h=SR//60; E=np.sqrt(np.convolve(new**2,np.ones(h*2)/(h*2),'same')[::h]); J['env']=[round(float(x),2) for x in np.clip(E/np.percentile(E[E>.01],92),0,1)]
sf.write('dot1_vo.wav',new,SR); json.dump(J,open('dot1.json','w')); print(L,round(J['END'],2))
