exec(open('mix.py').read().split("b=60/124")[0].replace('D=4.5','D=27.67'))
from scipy.signal import fftconvolve
C=dict(C=4.17,D=5.10,E=7.37,F=10.72,G=14.42,H=17.22,I=21.53,J=23.83)
Dm=D; b=60/124
A=[60,64,67,64,62,65,69,65,59,62,67,62,60,67,72,67]; Bn=[57,60,64,60,56,59,64,59]; W_=[60,64,67,72,65,69,72,69,67,71,74,71,72,76,79,76]
def music(a,z,seq,bs,v=1.,br=0):
    k=0;t=a
    while t<z-.05:
        add(mu,t,pizz(seq[k%len(seq)]),.30*v)
        if k%2==0: add(mu,t,bass(bs[(k//2)%len(bs)]),.42*v)
        if k%4==2: add(mu,t,pizz(seq[k%len(seq)]+12,.2),.12*v)
        if br and k%2==1: x=T(.05); add(mu,t,n(bp(R.standard_normal(len(x)),5000,12000)*np.exp(-x*90)),.10*v)
        k+=1;t+=b/2
def pad(ch,a,d,v): t=T(d); x=sum(np.sin(2*np.pi*hz(m)*t+.3*np.sin(2*np.pi*5*t))+.4*np.sin(4*np.pi*hz(m)*t) for m in ch); add(mu,a,n(x)*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.3).clip(0),v)
def bell(t,m,v=.25): x=T(1.0); add(fx,t,n(sum(np.sin(2*np.pi*hz(m)*q*x)*np.exp(-x*(4+3*i))/(i+1) for i,q in enumerate((1,2.76,5.4)))),v)
music(0,4.12,A,[48,43,50,45,43,47,48,43])
# grab, look around, bite (same as the test)
add(fx,.0,whoosh(.2),.35); add(fx,.15,slap(),.75); add(fx,.40,squish(.16,1.5),.35); add(fx,.44,whoosh(.32),.35)
for t in(.60,.94): add(fx,t,boing(700,1000,.07),.16)
add(fx,1.30,boing(520,900,.14),.20); add(fx,1.62,whoosh(.18),.35); add(fx,1.72,slap(),.30); add(fx,1.74,aah(.62),.13); add(fx,2.06,chomp(),.95); add(fx,2.75,aah(1.0),.05)
for i in range(4): add(fx,2.32+(i+.1)/2.35,squish(.11,.9+.15*(i%2)),.26)
# scream + alarm
add(fx,C['C']-.06,whoosh(.16),.4); add(fx,C['C']+.02,aah(1.05),.30)
def siren(d): t=T(d); f0=720+240*np.sign(np.sin(2*np.pi*1.55*t+.5)); s=np.sign(np.sin(2*np.pi*np.cumsum(f0)/SR)); return n(bp(s,500,2600))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.15)
add(fx,5.05,siren(2.25),.085); add(fx,5.85,boing(500,760,.08),.18); add(fx,6.55,boing(760,500,.08),.18); add(fx,6.85,squish(.12),.3); add(fx,7.1,squish(.12,1.2),.26)
for t in(5.1,5.75,6.4,7.0): add(mu,t,bass(36),.5)
# owner
music(C['E']+.05,C['E']+2.0,[55,58,62,58,54,57,62,57],[43,38,43,38],.85)
for i in range(3): add(fx,C['E']+.08+i*.31,slap()*.5+0,.30)
add(fx,C['E']+1.38,boing(420,820,.16),.22)
def ha(p,d=.13): t=T(d); f0=p*(1.12-.9*t); ph=2*np.pi*np.cumsum(np.full(len(t),1.)*f0)/SR; s=sum(np.sin(k*ph)/k**.8 for k in range(1,22)); y=bp(s,600,950)+.8*bp(s,1000,1450)+.2*bp(s,2300,3000)+.25*bp(R.standard_normal(len(t)),900,3000)*np.exp(-t*60); return n(y)*np.minimum(1,t/.012)*np.exp(-t*7)
for i in range(6): add(fx,C['E']+2.08+i*.215,ha(172-5*i+(8 if i%2 else 0)),.30*(1-.06*i))
# new banana
music(C['F'],C['F']+3.7,A,[48,43,50,45,43,47,48,43],1.,1)
add(fx,C['F']+.32,whoosh(.42),.45); [add(fx,C['F']+.80+.05*i,pizz(m,.5),.22) for i,m in enumerate((72,76,79,84))]
add(fx,C['F']+1.9,whoosh(.4),.28); add(fx,C['F']+2.45,squish(.16,.6),.5); add(fx,C['F']+2.46,slap(),.35); bell(C['F']+3.1,84,.16)
# sign flip
add(fx,C['G']+1.36,whoosh(.36),.5); add(fx,C['G']+1.72,slap(),.6); bell(C['G']+1.74,79,.30); bell(C['G']+1.86,84,.28)
k=0
for t in np.arange(C['G'],C['G']+1.3,.24): add(mu,t,pizz([60,59,57,55,53,52][k%6],.3),.32); k+=1
music(C['G']+1.98,C['H'],A[:8],[48,43],.8)
# paper
music(C['H'],C['I']-.05,Bn,[45,40,44,40],.85); add(fx,C['H']+1.15,whoosh(.4),.35)
for i in range(5): add(fx,C['H']+1.45+.05*i,n(bp(R.standard_normal(1500),1800,8000)),.10)
pad([64,68,71,76],C['H']+3.1,1.0,.16); bell(C['H']+3.12,88,.22)
# kid gets one
music(C['I'],C['J'],W_,[48,53,55,48],1.05,1); add(fx,C['I']+.12,whoosh(.4),.4); [add(fx,C['I']+.55+.045*i,pizz(m,.4),.20) for i,m in enumerate((79,83,86,91))]
add(fx,C['I']+1.55,slap(),.35); add(fx,C['I']+1.75,boing(500,1000,.18),.25)
# guard sneaks a bite
music(C['J'],C['J']+1.65,A,[48,43,50,45],.9); add(fx,C['J']+.80,chomp(),.42)
for i in range(2): add(fx,C['J']+1.05+i*.36,squish(.11),.16)
x=T(.5); add(fx,C['J']+1.68,n(bp(np.sign(np.sin(2*np.pi*np.cumsum(900-1500*x+260*np.sin(2*np.pi*9*x))/SR))+R.standard_normal(len(x))*.5,600,5000))*np.exp(-x*7),.22)
add(fx,C['J']+1.95,boing(300,240,.25),.2); music(C['J']+2.95,D-.2,W_,[48,43],1.,1); add(fx,C['J']+3.1,boing(500,900,.14),.22); bell(D-.62,84,.2)
import soundfile as sf
v,_=sf.read('vo2/full_vo.wav'); vo=np.zeros(N+SR); L=min(len(v),N); vo[:L]=v[:L]; e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same')); g=1-.45*np.clip(e/.08,0,1); m=vo*2.4+mu*.42*g+fx*.62*(1-.30*np.clip(e/.08,0,1)); m=m[:N]; m[-4800:]*=np.linspace(1,0,4800); sf.write('mix2.wav',np.tanh(m*.9),SR)
