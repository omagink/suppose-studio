import numpy as np,soundfile as sf,json,shutil
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
SR=48000
def g(f,a,b):
    x=sf.read(f)[0][int(a*SR):int(b*SR)].copy();n=480;x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.125
def h(x):
    y=np.concatenate([np.zeros(16000),resample_poly(x,1,3),np.zeros(16000)]).astype('f4');return ' '.join(s.text for s in m.transcribe(y,language='en')[0])
W=[g('c2_0.7.wav',.43,.99),g('c5_0.7.wav',.28,.63),g('c4_0.7.wav',.47,.94)]
A=[g('c5_0.7.wav',.0,.28),g('c5_0.7.wav',.28,.62),g('c1_0.7.wav',.34,.84),g('c5_0.7.wav',.62,1.02)]
print([h(x) for x in W],[h(x) for x in A]);S=lambda q:np.concatenate(sum([[x,np.zeros(int(.5*SR))] for x in q],[]));print(h(S(W)))
v,_=sf.read('ny_vo.wav');d=json.load(open('ny.json'));L=d['L'][-1];t=L['t'];o=[v[:int(t*SR)]];w=[];T=t
for x,n in zip(W,('Ten!','Nine!','Eight!')):
    w.append([round(T,3),n]);o.append(np.clip(x,-.98,.98));T+=len(x)/SR
    if n!='Eight!':o.append(np.zeros(int(.5*SR)));T+=.5
L['w']=w;L['d']=T-t;L['e']=T+.3;END=T+2.3;o.append(np.zeros(int(2.3*SR)));y=np.concatenate(o);sf.write('ny_vo.wav',y,SR);d['END']=END
e=np.sqrt(np.convolve(y**2,np.ones(1600)/1600,'same')[::800]);e=np.clip(e/np.percentile(e[e>.01],92),0,1);d['env']=[round(float(q),2) for q in e];json.dump(d,open('ny.json','w'));print(w,END)
