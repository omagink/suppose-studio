import soundfile as sf,numpy as np,json
from scipy.signal import resample_poly
a,sr=sf.read('../v/B.wav');b=resample_poly(a,2,1);sf.write('cold_vo.wav',np.clip(b,-1,1),48000)
h=400;e=np.sqrt(np.convolve(a**2,np.ones(800)/800,'same')[::h]);e=np.clip(e/np.percentile(e[e>.01],92),0,1);json.dump([round(float(x),2) for x in e],open('cold_env.json','w'))
