import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt
SR=48000; D=4.5; N=int(D*SR); R=np.random.default_rng(3); mu=np.zeros(N+SR); fx=np.zeros(N+SR); T=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def add(b,t,x,v): i=int(t*SR); x=x[:max(0,len(b)-i)]; b[i:i+len(x)]+=x*v
n=lambda x:x/(np.abs(x).max()+1e-9); hz=lambda m:440*2**((m-69)/12)
def pizz(m,d=.35): t=T(d); return n(sum(np.sin(2*np.pi*hz(m)*k*t)*np.exp(-t*(9+5*k))/k for k in(1,2,3,4)))*np.minimum(1,t/.002)
def bass(m): t=T(.4); return n(np.sin(2*np.pi*hz(m)*t)+.3*np.sin(4*np.pi*hz(m)*t))*np.exp(-t*7)*np.minimum(1,t/.004)
def slap(): t=T(.16); return n(bp(R.standard_normal(len(t)),500,4500)*np.exp(-t*55)+1.2*np.sin(2*np.pi*(150-300*t)*t)*np.exp(-t*30))
def whoosh(d=.34): t=T(d); x=R.standard_normal(len(t)); return n(bp(x,500,3800)*np.sin(np.pi*t/d)**2)
def squish(d=.10,f=1.): t=T(d); return n(bp(R.standard_normal(len(t)),350*f,2200*f)*np.sin(np.pi*t/d)*(1+.8*np.sin(2*np.pi*38*t)))
def chomp(): t=T(.20); return n(bp(R.standard_normal(len(t)),700,5000)*np.exp(-t*38)*.8+1.3*np.sin(2*np.pi*(120-180*t)*t)*np.exp(-t*20)+.5*np.r_[np.zeros(int(.05*SR)),squish(.15)][:len(t)])
def boing(a,b,d=.16): t=T(d); f=a+(b-a)*t/d; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*13)*np.minimum(1,t/.004)
def aah(d):  # cartoon wail from across the room
    t=T(d); f0=300+130*np.minimum(1,t/.18)+14*np.sin(2*np.pi*6.5*t); ph=2*np.pi*np.cumsum(f0)/SR; s=sum(np.sin(k*ph)/k**.7 for k in range(1,14)); y=bp(s,650,1000)*1.2+bp(s,1100,1500)*.8+bp(s,2300,3000)*.25; return n(y)*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.25)
b=60/124; seq=[60,64,67,64,62,65,69,65,59,62,67,62,60,67,72,67]; bs=[48,43,50,45,43,47,48,43]
k=0;t=.0
while t<D-.1:
    add(mu,t,pizz(seq[k%16]),.30); 
    if k%2==0: add(mu,t,bass(bs[(k//2)%8]),.42)
    if k%4==2: add(mu,t,pizz(seq[k%16]+12,.2),.12)
    k+=1;t+=b/2
add(fx,.0,whoosh(.2),.35); add(fx,.15,slap(),.75); add(fx,.40,squish(.16,1.5),.35); add(fx,.44,whoosh(.32),.35)
for t in(.60,.94): add(fx,t,boing(700,1000,.07),.16)
add(fx,1.30,boing(520,900,.14),.20); add(fx,1.62,whoosh(.18),.35); add(fx,1.72,slap(),.30)
add(fx,1.74,aah(.62),.13); add(fx,2.06,chomp(),.95); add(fx,2.75,aah(1.0),.05)
for i in range(4): add(fx,1.72+.60+(i+.1)/2.35,squish(.11,.9+.15*(i%2)),.26)
for t in(4.02,4.38): add(fx,t,boing(420,760,.12),.22)
v,_=sf.read('vo/nana_vo.wav'); vo=np.zeros(N+SR); vo[:len(v)]=v; e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same')); g=1-.45*np.clip(e/.08,0,1); m=vo*2.4+mu*.42*g+fx*.62*(1-.25*np.clip(e/.08,0,1)); m=m[:N]; m[-2400:]*=np.linspace(1,0,2400); sf.write('mix.wav',np.tanh(m*.9),SR)
