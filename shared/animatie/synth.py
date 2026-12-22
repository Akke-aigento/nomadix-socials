# Eigen muziek met code: kleine synthesizer (numpy). Geen samples, geen AI-dienst.
import numpy as np, wave
from numpy.fft import rfft,irfft
SR=44100; rng=np.random.default_rng(7)
f=lambda m:440*2**((m-69)/12)
def T(d): return np.arange(int(SR*d))/SR
def env(t,a,d,hold=0): return np.minimum(1,t/max(a,1e-4))*np.where(t<hold,1,np.exp(-(t-hold)*d))
def add(fr,t,harm):
    x=np.zeros_like(t)
    for n,a,dc in harm:
        if fr*n<16000: x+=a*np.exp(-t*dc)*np.sin(2*np.pi*fr*n*t)
    return x
def pluck(m,d=.7,b=1.): t=T(d); return add(f(m),t,[(n,b**(n-1)/n**1.1*(1 if n%5 else .3),3.2+1.5*n) for n in range(1,13)])*env(t,.002,0)*.55
def pizz(m,d=.35): t=T(d); return (add(f(m),t,[(n,1/n**1.4,11+3*n) for n in range(1,10)])+.12*rng.normal(0,1,len(t))*np.exp(-t*160))*env(t,.002,0)*.8
def marimba(m,d=.7): t=T(d); return add(f(m),t,[(1,1,6),(3.93,.32,16),(9.2,.1,34)])*env(t,.001,0)*.7
def box(m,d=1.7): t=T(d); return add(f(m),t,[(1,.8,2.4),(2,.18,4),(3.01,.3,5),(5.42,.14,9),(8.2,.05,16)])*env(t,.001,0)*.45
def whistle(m,d): t=T(d); v=1+.006*np.sin(2*np.pi*5.6*t)*np.minimum(1,t/.18); p=2*np.pi*np.cumsum(f(m)*v)/SR; e=np.minimum(1,t/.035)*np.minimum(1,(d-t)/.07); return (np.sin(p)+.12*np.sin(2*p)+.018*rng.normal(0,1,len(t)))*e*.4
def saw(fr,t,N,br): return sum(np.sin(2*np.pi*fr*n*t+n)*(1/n)*np.exp(-n/br) for n in range(1,N) if fr*n<15000)
def pad(ms,d,br=5,a=.12):
    t=T(d); x=sum(saw(f(m)*dt,t,16,br) for m in ms for dt in(.996,1,1.005))/len(ms); return x*np.minimum(1,t/a)*np.minimum(1,(d-t)/.12)*.16
def bass(m,d,br=4,drive=1.): t=T(d); x=saw(f(m),t,14,br)+.9*np.sin(2*np.pi*f(m)*t); return np.tanh(x*drive)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.03)*np.exp(-t*1.6)*.55
def kick(p=1.): t=T(.34); return np.tanh(1.7*np.sin(2*np.pi*(46*t+ 11*(1-np.exp(-t*34))))*np.exp(-t*9))*p
def hp(x,k=.94): y=np.copy(x); y[1:]-=k*x[:-1]; return y
def lp(x,fc): X=rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); return irfft(X/(1+(fr/fc)**4),len(x))
def snare(p=1.): t=T(.24); return (hp(rng.normal(0,1,len(t)),.7)*np.exp(-t*19)*.5+np.sin(2*np.pi*192*t)*np.exp(-t*26)*.6)*p*.7
def clap(p=1.):
    t=T(.26); n=hp(rng.normal(0,1,len(t)),.75); e=sum(np.where(t>=o,np.exp(-(t-o)*90),0) for o in(0,.011,.023))+np.exp(-t*17)*.55; return n*e*p*.3
def hat(p=1.,o=0): t=T(.22 if o else .06); return hp(hp(rng.normal(0,1,len(t))))*np.exp(-t*(17 if o else 75))*p*.16
def shaker(p=1.): t=T(.09); return hp(rng.normal(0,1,len(t)),.9)*np.sin(np.pi*t/.09)**2*p*.15
def tick(hi=1): t=T(.03); return np.sin(2*np.pi*(2300 if hi else 1700)*t)*np.exp(-t*190)*.35
def crash(d=1.8): t=T(d); return hp(rng.normal(0,1,len(t)),.85)*np.exp(-t*2.8)*.2
def riser(d): t=T(d); return hp(rng.normal(0,1,len(t)),.6)*(t/d)**2.4*.16+np.sin(2*np.pi*(220*t+ 330*t*t/d))*(t/d)**2*.07
class Song:
    def __init__(s,bpm,beats,tail=0): s.b=60/bpm; s.n=int(round(s.b*beats*SR)); s.d=np.zeros((2,s.n+SR*3)); s.w=np.zeros_like(s.d); s.k=np.ones(s.n+SR*3)
    def __call__(s,beat,x,g=1.,pan=0.,rev=.15,duck=0):
        i=int(beat*s.b*SR); 
        if i<0: return
        x=x[:s.d.shape[1]-i]; L,R=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)
        for c,q in((0,L),(1,R)): s.d[c,i:i+len(x)]+=x*g*q*1.2; s.w[c,i:i+len(x)]+=x*g*q*rev
    def pump(s,beats,amt=.5):
        for b in beats:
            i=int(b*s.b*SR); t=T(.28); s.k[i:i+len(t)]*=1-amt*np.exp(-t*11)
    def save(s,name,wet=1.,size=1.3):
        t=T(size); o=[]
        for c in(0,1):
            ir=lp(rng.normal(0,1,len(t))*np.exp(-t*4.2/size*1.2),5200); ir/=np.sqrt((ir**2).sum()); N=s.d.shape[1]+len(ir)
            o.append(s.d[c]+wet*irfft(rfft(s.w[c],N)*rfft(ir,N),N)[:s.d.shape[1]])
        x=np.array(o)[:,:s.n]; x/=np.percentile(np.abs(x),99.7); x=np.tanh(x*.95)*.9
        fd=int(.03*SR); x[:,-fd:]*=np.linspace(1,0,fd); w=wave.open(name,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x.T*32000).astype('<i2').tobytes())
