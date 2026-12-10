import numpy as np, wave
SR=48000; D=46.0; n=int(SR*D); out=np.zeros(n)
rng=np.random.default_rng(1)
def add(t0, sig, g=1.0):
    i=int(t0*SR); j=min(n, i+len(sig)); out[i:j]+=sig[:j-i]*g
def env(L, a=0.005, d=0.2):
    t=np.arange(L)/SR; e=np.minimum(1,t/a)*np.exp(-t/d); return e
def tone(f, L, d=0.3, a=0.004):
    t=np.arange(int(L*SR))/SR; return np.sin(2*np.pi*f*t)*env(len(t),a,d)
def noise(L): return rng.standard_normal(int(L*SR))
def lp(x, k):  # simple one-pole lowpass
    y=np.zeros_like(x); a=k
    for i in range(1,len(x)): y[i]=y[i-1]+a*(x[i]-y[i-1])
    return y
# street ambience
amb=lp(noise(7.5),0.02)*0.25; add(0, amb, 1.0)
# neon buzz 0-0.75 with flicker gaps
t=np.arange(int(0.75*SR))/SR
buzz=np.sign(np.sin(2*np.pi*120*t))*0.05+np.sin(2*np.pi*240*t)*0.04
mask=((t<0.30)|((t>0.38)&(t<0.48))|((t>0.56)&(t<0.62))).astype(float)
add(0, buzz*mask)
add(0.62, lp(noise(0.3),0.3)*env(int(0.3*SR),0.002,0.06), 0.5)   # pop
# key whistle fall + ding
t=np.arange(int(0.6*SR))/SR; f=1800-1200*(t/0.6)
add(1.3, np.sin(2*np.pi*np.cumsum(f)/SR)*0.06*np.minimum(1,t/0.1))
add(1.9, tone(1760,1.0,0.35)*0.35+tone(2637,1.0,0.25)*0.2)
# slam register
add(3.0, tone(70,0.5,0.15,0.001)*0.9 + lp(noise(0.5),0.25)*env(int(0.5*SR),0.001,0.05)*0.5)
for k in range(16): add(3.05+k*0.045, lp(noise(0.02),0.6)*env(int(0.02*SR),0.0005,0.004), 0.35)
# sad womp
t=np.arange(int(0.7*SR))/SR; f=420-260*(t/0.7)
add(3.85, np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/0.02)*np.exp(-t/0.5)*0.25)
# sign drop chains + thud
add(5.3, lp(noise(0.5),0.5)*env(int(0.5*SR),0.01,0.15), 0.15)
add(5.62, tone(90,0.4,0.12,0.001)*0.7)
# whoosh into cut
t=np.arange(int(0.5*SR))/SR; w=lp(noise(0.5),0.08)*np.sin(np.pi*t/0.5)**2
add(7.25, w, 1.2)
# overhead city ambience
add(7.5, lp(noise(3.5),0.05)*0.3)
# counter pop
add(8.55, tone(880,0.3,0.08)*0.4+tone(1320,0.3,0.06)*0.2)
# wind + tumbleweed
t=np.arange(int(1.3*SR))/SR
add(8.7, lp(noise(1.3),0.01)*np.sin(np.pi*t/1.3)*1.6)
# flashback: whoosh in, crackle + crowd murmur
add(10.75, w, 1.0)
cr=np.zeros(int(5.6*SR)); idx=rng.integers(0,len(cr),900); cr[idx]=rng.uniform(-1,1,900)
add(11.0, lp(cr,0.5)*0.9)
add(11.0, lp(noise(5.6),0.03)*0.55*np.minimum(1,np.arange(int(5.6*SR))/SR/0.4))
add(12.9, tone(1046,0.6,0.25)*0.2+tone(1318,0.6,0.25)*0.15)
# back to present
add(16.35, w, 1.0)
add(16.6, lp(noise(9.2),0.02)*0.2)
add(17.4, tone(660,0.25,0.06)*0.3+tone(990,0.25,0.05)*0.2)
# door bell jingle
for k in range(6): add(18.8+k*0.07, tone(2093+(k%2)*300,0.5,0.18)*0.18)
# freeze sting
t2=np.arange(int(0.9*SR))/SR
add(21.6, (np.sin(2*np.pi*110*t2)+0.5*np.sin(2*np.pi*116*t2)+0.4*np.sin(2*np.pi*220*t2))*np.exp(-t2/0.45)*0.35)
# sign zoom whoosh + tiny spark
add(22.7, w, 0.7); add(24.9, lp(noise(0.25),0.4)*env(int(0.25*SR),0.002,0.05), 0.4)
# choice scene
add(25.55, w, 1.0)
add(27.8, tone(70,0.4,0.12,0.001)*0.6+tone(880,0.4,0.08)*0.3)
add(30.0, tone(70,0.4,0.12,0.001)*0.6+tone(1046,0.4,0.08)*0.3)
# mechanic
add(32.0, tone(880,0.3,0.08)*0.35); add(32.4, tone(1320,0.4,0.12)*0.3)
add(34.0, tone(880,0.3,0.08)*0.35); add(35.05, tone(1976,0.8,0.3)*0.3+tone(2637,0.8,0.2)*0.18)
add(36.0, tone(70,0.4,0.12,0.001)*0.5)
# phone slide + buzz
add(37.7, w, 0.8)
t3=np.arange(int(0.25*SR))/SR; bz=np.sign(np.sin(2*np.pi*170*t3))*0.25*np.minimum(1,t3/0.01)
add(38.5, bz); add(38.95, bz)
add(39.3, tone(1568,0.3,0.08)*0.3+tone(2093,0.3,0.06)*0.2)
add(40.0, tone(1200,0.15,0.04)*0.25); add(41.0, tone(1200,0.15,0.04)*0.25)
# FRIDAY sting + sign slam
add(41.8, (np.sin(2*np.pi*98*t2)+0.6*np.sin(2*np.pi*146.8*t2))*np.exp(-t2/0.5)*0.4)
add(43.2, tone(60,0.5,0.18,0.001)*0.9 + lp(noise(0.5),0.25)*env(int(0.5*SR),0.001,0.05)*0.5)
add(44.0, tone(880,0.3,0.08)*0.35+tone(1320,0.3,0.1)*0.25)
out=out/np.max(np.abs(out))*0.85
st=np.stack([out,out],1)
with wave.open('sfx.wav','wb') as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((st*32767).astype('<i2').tobytes())
