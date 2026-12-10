import numpy as np, wave
SR=48000; DUR=45.6; n=int(SR*DUR)
rng=np.random.default_rng(3)
BPM=90; B=60/BPM
def env(L,a,d): t=np.arange(L)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def mtof(m): return 440*2**((m-69)/12)
def epiano(m, L, vel=1.0):
    t=np.arange(int(L*SR))/SR; f=mtof(m)
    s=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.3)+0.12*np.sin(2*np.pi*3*f*t)*np.exp(-t/0.15)
    s*=(1+0.15*np.sin(2*np.pi*4.5*t))
    return s*env(len(t),0.008,0.9)*vel
def kick(): t=np.arange(int(0.3*SR))/SR; f=110*np.exp(-t/0.04)+45; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.12)
def hat():
    x=rng.standard_normal(int(0.05*SR)); x=np.diff(x,prepend=0); return x*env(len(x),0.001,0.012)*0.35
def snare():
    x=rng.standard_normal(int(0.2*SR)); t=np.arange(len(x))/SR
    return (x*0.5*np.exp(-t/0.05)+np.sin(2*np.pi*190*t)*np.exp(-t/0.04))*0.5
def bass(m,L):
    t=np.arange(int(L*SR))/SR; f=mtof(m); return (np.sin(2*np.pi*f*t)+0.2*np.sin(2*np.pi*2*f*t))*env(len(t),0.01,0.5)
def lp(x,k):
    y=np.zeros_like(x); a=k
    for i in range(1,len(x)): y[i]=y[i-1]+a*(x[i]-y[i-1])
    return y
def pad(ms, L):
    t=np.arange(int(L*SR))/SR; s=sum(np.sin(2*np.pi*mtof(m)*t*(1+0.002*k)) for k,m in enumerate(ms))
    return s*np.minimum(1,t/0.6)*np.minimum(1,(L-t)/0.6)/len(ms)
mus=np.zeros(n)
def add(t0,sig,g=1.0):
    i=int(t0*SR); j=min(n,i+len(sig))
    if i<n: mus[i:j]+=sig[:j-i]*g
# chords (lofi): Fmaj7, Em7, Dm7, Cmaj7
CH=[[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]]
BS=[41,40,38,36]
def groove(t0,t1,drums=True,keys=1.0,warm=False,hats=True):
    t=t0; bar=0
    while t<t1-0.05:
        ch=CH[bar%4]
        for k,m in enumerate(ch): add(t+k*0.012, epiano(m+12 if warm else m, min(4*B, t1-t)+0.5, 0.18*keys))
        add(t, bass(BS[bar%4], 2*B), 0.35*keys)
        add(t+2.5*B, bass(BS[bar%4]+7, 1.2*B), 0.25*keys)
        for b in range(4):
            tb=t+b*B
            if tb>=t1-0.02: break
            if drums:
                if b in (0,2): add(tb,kick(),0.55)
                if b==2.5: pass
                if b in (1,3): add(tb,snare(),0.22)
            if drums and hats:
                add(tb+B/2,hat(),0.5); add(tb,hat(),0.3)
        if drums: add(t+2.5*B,kick(),0.35)
        t+=4*B; bar+=1
# street: soft lofi from 0 to 9.3 (beat starts after the sign dies ~0.6s)
groove(0.6, 9.3, drums=True)
# overhead: keep going lightly, drop drums on 'zero customers' for emphasis
groove(9.3, 10.5, drums=True); groove(10.5, 12.3, drums=False, keys=0.7)
# flashback: warm, filtered, no snare, higher keys
fb=np.zeros(n); _m=mus; mus=fb
groove(12.4, 17.45, drums=False, keys=1.2, warm=True)
mus=_m
seg=fb[int(12.4*SR):int(17.6*SR)]; fb[int(12.4*SR):int(17.6*SR)]=lp(seg,0.18)*1.8
mus+=fb
# 'so why is it empty' -> silence, bell, kid line over a low pad
add(19.6, pad([38,45,50], 6.3), 0.22)
# choice: beat returns, building
groove(25.9, 33.15, drums=True, keys=1.0)
# mechanic: brighter, full groove
groove(33.15, 38.2, drums=True, keys=1.2, warm=True)
# phone: tension drone
add(38.25, pad([37,44,49,52], 4.7), 0.3)
# end card: one warm chord
for k,m in enumerate([53,57,60,64,69]): add(43.6+k*0.03, epiano(m,2.0,0.2))
mus=mus/np.max(np.abs(mus))*0.9
fade=np.ones(n); fe=int(1.2*SR); fade[-fe:]=np.linspace(1,0,fe)
mus*=fade
st=np.stack([mus,mus],1)
with wave.open('music.wav','wb') as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st*32767).astype('<i2').tobytes())
