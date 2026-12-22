import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from synth import *
C=lambda r,q='M':[r,r+(4 if q=='M' else 3),r+7]
def accord(ms,d,g=1.):
    t=T(d); x=sum(sum(np.sin(2*np.pi*f(m)*dt*n*t+n)/n**.75*(1 if n%2 else .55) for n in range(1,9) if f(m)*n<9000) for m in ms for dt in(.9965,1.0035))/len(ms)**.7
    return np.tanh(x*.5)*np.minimum(1,t/.018)*np.minimum(1,(d-t)/.04)*.36*g
def vib(m,d=1.6): t=T(d); return add(f(m),t,[(1,.9,2.2),(4,.22,6),(10,.05,18)])*(1+.18*np.sin(2*np.pi*5*t))*env(t,.002,0)*.55
def contra(m,d=.55): t=T(d); return add(f(m),t,[(1,1,4),(2,.6,6),(3,.35,9),(4,.2,12),(5,.1,15)])*env(t,.004,0)*np.minimum(1,(d-t)/.05)*.85+0
def brush(d=.2,p=1): t=T(d); return hp(rng.normal(0,1,len(t)),.8)*np.sin(np.pi*np.minimum(1,t/d))**.8*np.exp(-t*7)*.13*p
def brass(m,d,b=6.,g=1.):
    t=T(d); e=np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05); v=1+.004*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.25); ph=2*np.pi*np.cumsum(f(m)*v)/SR
    return np.tanh(1.4*sum(np.sin(n*ph)/n**.7*np.exp(-n/(b*(.35+.65*np.minimum(1,t/.06)))) for n in range(1,16) if f(m)*n<12000))*e*.42*g
def twang(m,d=.3): t=T(d); return add(f(m),t,[(n,(1 if n%2 else .7)/n**.7,9+1.8*n) for n in range(1,14)])*env(t,.001,0)*.5
def shut(): x=np.zeros(int(.12*SR)); c=hp(rng.normal(0,1,int(.03*SR)),.9)*np.exp(-T(.03)*150)*.6; x[:len(c)]+=c; i=int(.055*SR); x[i:i+len(c)]+=c*.8; return x
# ---------- 4. LOVEKE "Nog één foto" — musettewals, 90 BPM in 3/4 (maat = 2 s), fa groot, 21 tellen
s=Song(90,21)
prog=[C(53),C(48),C(53),C(58),C(48),C(53),C(53)]
for i,ch in enumerate(prog):
    b=i*3; q=1 if i<6 else .8; s(b,contra(ch[0]-12,.8),.85*q,0,.1); [s(b+k,accord([ch[0]+12,ch[1]+12,ch[2]+12],.16),.75*q,-.35,.12) for k in(1,2)]; [s(b+k,brush(.12),1.2*q,.3,.1) for k in(1,2)]; s(b,kick(.55),.6*q)
L=[(0,77,.5),(.5,76,.5),(1,77,.5),(1.5,81,1),(2.5,79,.5),(3,79,.5),(3.5,76,.5),(4,72,.5),(4.5,76,1),(5.5,74,.5),(6,77,.33),(6.33,79,.33),(6.67,81,.34),(7,84,1),(8,81,1),(9,82,.5),(9.5,81,.5),(10,79,.5),(10.5,77,1),(11.5,74,.5)]
for b,n,d in L: s(b,accord([n,n+12],d*s.b*.95),.85,.2,.25)
# "en dan is er altijd eentje": inhouden, triller, dan los
for i in range(12): s(12+i*.125,accord([79 if i%2 else 81],.09),.55+.03*i,.2,.2)
s(13.5,accord([76,79,84],1.3*s.b),.9,.2,.3)
for b,n,d in((15,84,.33),(15.33,86,.33),(15.67,84,.34),(16,81,.5),(16.5,77,.5),(17,81,.95)): s(b,accord([n,n+12],d*s.b*.95),.95,.2,.25); s(b,box(n+12),.4,-.3,.4)
for b,n,d in((18,77,.5),(18.5,81,.5),(19,84,.5),(19.5,89,.4)): s(b,accord([n],d*s.b),.8,.2,.25)
s(20,accord([65,69,72,77],.22),1,0,.3); s(20,contra(41,.5),.9); s(20,kick(.8),.8)
for t in(2.0,2.66,3.3,4.5,6.5): s(t/s.b,shut(),1.3,0,.1)
s.save('loveke-nog-een-foto.wav')
# ---------- 5. SELLQO "De elfde factuur" — late-night jazz, 96 BPM, swing, sol klein, 24 tellen
s=Song(96,24); sw=lambda b:int(b)+(.64 if b%1>=.5 else b%1)
W=[43,46,50,49, 48,51,55,54, 53,52,50,48, 46,45,44,42]
for i in range(16): s(i,contra(W[i]-0,.5),.95,-.05,.12); s(i,brush(.3,.8),1,.25,.15); i%2 and s(i,brush(.12,1.6),1,.25,.2); s(sw(i+.5),hat(.55),.8,.35,.1)
V_=[(.5,70),(1,74),(1.5,77),(2.5,76),(3,74), (4.5,75),(5,79),(5.5,82),(6.5,81)]
for b,n in V_: s(sw(b),vib(n),.62,.15,.45)
for b in(1.5,3.5): [s(sw(b),vib(n,.5),.24,-.3,.3) for n in(58,65,69)]
# elf facturen: elf typetikken, omhoog
for i in range(11): s(4+i*.32,marimba(67+[0,2,3,5,7,8,10,12,14,15,17][i]),.5+.03*i,-.3,.2); s(4+i*.32,tick(1),1,-.3,.1)
s(7.7,box(99,.8),.6,.4,.4)
# boekhouder: stilte, ping, dan de klap
s(8.32,box(91,1.6),1,.2,.6); s(8.48,box(96,1.6),.9,.2,.6)
for b,n in((10,62),(10.5,63),(11,62),(11.5,66)): s(sw(b),vib(n),.6,.1,.5)
for n in(43,55,61,65,70,75): s(12,brass(n,.55*s.b,8),.34,0,.35); 
s(12,crash(1),.9,0,.3); s(12,kick(1.1),1)
for i in range(9): s(12.2+i*.112,marimba(91-i*3),.5,.5-.1*i,.2)
for b in(13.5,14.5,15.5):
    for n in(54,60,64,69): s(sw(b),brass(n,.18,8),.3,0,.3)
for i in range(6): s(15+i*.16,snare(.2+.06*i),.6,0,.15)
# opluchting: majeur, feestelijk swingend
G_=[43,47,50,52, 48,52,55,54]
s(15.84,crash(1),.9,0,.3)
for i in range(4): s(16+i,contra(G_[i],.5),.95); s(16+i,kick(.8),.75); i%2 and (s(16+i,snare(.7),.7,0,.2)); s(sw(16.5+i),hat(.9,1),.8,.3,.08); s(16+i,hat(.7),.9,.3,.05)
for b,n,d in((16,74,.4),(16.5,76,.35),(17,79,.9),(18.5,76,.35),(19,79,.4),(19.5,83,.45)):
    for k in(0,-3 if n in(79,76) else -4,-7 if n!=76 else -9): s(sw(b),brass(n+k,d*s.b,7),.42,.1,.25)
for t in(10.25,10.85,11.45): s((t+.25)/s.b,box(98,1),.8,.4,.5)
for i in range(3): s(20+i,contra([48,50,43][i],.55),.9); s(20+i,brush(.3),1,.2,.15)
for b,n in((20,76),(20.5,79),(21,81),(21.5,78),(22,83)): s(sw(b),vib(n,2),.7,.1,.5)
[s(22+j*.04,vib(n,2),.4,-.3+.2*j,.5) for j,n in enumerate((55,59,62,66,69))]; s(22,contra(43,1.1),.9)
s.save('sellqo-de-elfde-factuur.wav',1.05,1.5)
# ---------- 6. VANXCEL "18 cm" — minimal techno, 120 BPM, 28 tellen
s=Song(120,28)
def acid(b,n,seq,br0,br1,g=.8):
    for i in range(n*4):
        m=seq[i%len(seq)]
        if m: t=T(.13); br=br0+(br1-br0)*i/(n*4); s(b+i*.25,np.tanh(2.2*saw(f(m),t,24,br))*np.exp(-t*9)*np.minimum(1,(.13-t)/.01)*.4,g,.15*(-1)**i,.12)
def four(b,n,o=1,g=1):
    for i in range(n): s(b+i,kick(1.15),g,0,.02); o and s(b+i+.5,hat(1,1),g,.2,.05); [s(b+i+q,hat(.45),g,-.3,.03) for q in(.25,.75)]; i%2 and s(b+i,clap(.9),g,0,.3)
Q=[33,0,33,45,0,33,36,0,33,0,40,45,0,33,43,0]
for i in range(8): s(i*.5,marimba([81,76,88,76][i%4],.3),.45,.5*(-1)**i,.5)
four(0,4,0,.8); acid(0,4,Q,1.2,2); four(4,4); acid(4,4,Q,2,4); s(4,marimba(88,.8),.7,-.5,.5); s(6,marimba(83,.8),.7,.5,.5); s(6,riser(2.6*s.b),1.4)
# kabel schuurt: metaalgeluid, spanning
four(8,1); s(9.2,hp(rng.normal(0,1,int(.5*SR)),.6)*np.sin(2*np.pi*31*T(.5))**2*np.exp(-T(.5)*2)*.5,.7,0,.3); acid(9,3,[33,34],5,12,.9); [s(9+i*.5,kick(.9),.8) for i in range(6)]; [s(11+i*.125,snare(.15+.06*i),.6) for i in range(8)]
# A: knal, stilte, rust
s(12.05,kick(1.5),1.1,0,.6); s(12.05,crash(1.4),1,0,.5); s(12.6,pad([57,64,69,73],3*s.b,3,.1),1.4,0,.6); s(12.6,box(85,1.6),.8,.2,.6); s(13.4,box(88,1.6),.7,-.2,.6)
# B: alarm
s(15.6,riser(.2),2); four(16,4,1,1.05); acid(16,4,[29,29,30,29,41,29,30,42],8,16,1); [s(16+i*.5,pad([77 if i%2 else 78],.4*s.b,10,.005),1.3,0,.35) for i in range(8)]
# 18 cm: opgelost
s(20,crash(1.5),1.1,0,.4); four(20,4); acid(20,4,[33,0,45,33,0,45,40,45],5,7,.8); [s(20+i*.75,pad(c,.6*s.b,8,.005),1.5,0,.4) for i,c in enumerate(([57,61,64,69],[57,61,64,69],[59,64,68,71],[61,64,69,73],[61,64,69,76]))]
s(24,crash(1.6),1.1,0,.5); s(24,kick(1.3),1,0,.3); s(24,pad([45,57,61,64,69],3.8*s.b,5,.01)*np.exp(-T(3.8*s.b)*.6),1.8,0,.6); [s(24+i*.5,marimba([81,76,88,76,81,85][i],.4),.5,.5*(-1)**i,.5) for i in range(6)]; s(27,kick(1.1),1,0,.4)
s.pump([*range(4,9),*range(16,24)],.45); s.d*=s.k; s.w*=s.k
s.save('vanxcel-18-cm.wav',.9,1.4)
# ---------- 7. FONSKE "Home by eleven" — braaf → ska-fanfare → kater, 144 BPM, 38,4 tellen
s=Song(144,38.4)
# voor: brave tuba en triangel
for i in range(8): s(i,brass([41,48][i%2]-0,.3,2.5),.75 if i<8 else 0,-.1,.12); s(i+.5,pizz([65,69,72][i%3]),.5,.2,.15)
for b,n in((0,77),(1,76),(2,74),(3,72),(4,74),(5,76),(6,77)): s(b,pizz(n+0),.8,.15,.25)
s(6.5,riser(1.5*s.b),1.6)
# tijdens: ska
P=[C(53),C(53),C(58),C(48),C(53),C(50,'m'),C(55,'m'),C(48)]
def ska(b,n,g=1):
    for i in range(n):
        ch=P[(i//2)%8]; s(b+i,bass(ch[0]-24+[12,7][i%2]+(0 if ch[0]>50 else 0),.8*s.b,4),.75*g); s(b+i,kick(1),.8*g) if i%2==0 else (s(b+i,snare(1),.8*g,0,.15))
        [s(b+i+.5+j*.004,twang(x+12),.55*g,-.35,.12) for j,x in enumerate(ch)]; [s(b+i+q,hat(.8 if q else .5),g,.3,.03) for q in(0,.5)]
ska(8,16)
H=[(8,77,.5),(8.5,77,.5),(9,81,.9),(10,84,.9),(11,81,.5),(11.5,77,.45),(12,82,.5),(12.5,81,.5),(13,79,.9),(14,76,.5),(14.5,79,.5),(15,84,.9),(16,81,.5),(16.5,84,.4)]
for b,n,d in H: s(b,brass(n,d*s.b,7),.75,.15,.2); s(b,brass(n-(3 if n in(84,79) else 4 if n in(81,) else 5),d*s.b,6),.45,-.15,.2)
s(8,crash(),1.1,0,.3)
# 02:31 kebab: break + drie koperstoten
for t in(7.3,8.1,8.5,8.9):
    b=t/s.b; [s(b,brass(n,.26,9),.5,0,.3) for n in(53,60,65,69,72,77)]; s(b,kick(1.3),1,0,.15); s(b,crash(.6),.7,0,.2)
for b,n in((22,77),(22.33,79),(22.67,81),(23,84)): s(b,brass(n,.3*s.b,8),.7,.1,.25)
[s(23.4+i*.1,snare(.5-.07*i),.6,0,.2) for i in range(6)]
# na: kater, trage tuba en triestige trombone
for b,n,d in((24,41,.9),(26,36,.9),(28,41,.9),(30,36,.9)): s(b,brass(n,d*s.b,2.2),.85,-.1,.3)
for b,n,d in((24.5,65,.9),(25.5,64,.9),(26.5,63,.9),(27.5,62,1.6)): s(b,brass(n,d*s.b,3),.6,.15,.4)
for b,n in((29.5,69),(30.24,72)): s(b,pizz(n),.8,.2,.4)
s(30.6,riser(1.4*s.b),1.5)
# eindkaart: ska terug
s(32,crash(),1.1,0,.3); ska(32,4)
for b,n,d in((32,77,.5),(32.5,81,.5),(33,84,.9),(34,82,.45),(34.5,79,.45),(35,76,.45),(35.5,79,.45)): s(b,brass(n,d*s.b,7),.8,.1,.2)
[s(36,brass(n,.5*s.b,9),.5,0,.4) for n in(41,53,60,65,69,77)]; s(36,kick(1.2),1,0,.2); s(36,crash(1.2),1,0,.4)
s.save('fonske-home-by-eleven.wav')
