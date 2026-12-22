import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from synth import *
C=lambda r,q='M':[r,r+(4 if q=='M' else 3),r+7]
# ---------- 1. LOVEKE "Kyiv 08:14" — 128 BPM, do groot, 36 tellen
s=Song(128,36)
def uke(b,ch,g=.5,n=4):
    for o,dn in((0,1),(1,1),(1.5,0),(2.5,0),(3,1),(3.5,0)):
        if o>=n: continue
        ns=[ch[0]+12,ch[1]+12,ch[2]+12,ch[0]+24]; ns=ns if dn else ns[::-1]
        for i,n in enumerate(ns): s(b+o+i*.018,pluck(n,.5,.85),g*(.8 if dn else .55),-.25+.12*i,.12)
def drums(b,n,full=1):
    for i in range(n):
        if i%2==0: s(b+i,kick(),.85,0,.02)
        else: s(b+i,clap(),.9,.05,.25); full and s(b+i,snare(.5),.6)
        for h in(0,.5): s(b+i+h,hat(.9 if h else .5),1,.3,.03)
def mel(b,seq,ins=whistle,g=.62,**k):
    for n,d in seq:
        if n: s(b,ins(n,d*s.b*.96) if ins is whistle else ins(n),g,k.get('pan',.1),k.get('rev',.3))
        b+=d
# hook: wie deed het meeste moeite?
uke(0,C(60)); mel(0,[(76,.5),(79,.5),(84,1),(83,.5),(81,.5),(79,1)]); drums(0,4,0); s(0,bass(36,.9*s.b),.7); s(2,bass(43,.9*s.b),.7)
# vliegen: licht, stijgend
for i,n in enumerate([65,69,72,76,77,81,84,88]): s(4+i*.25,marimba(n),.6,-.4+.1*i,.35)
s(4,pad([65,69,72,76],2.6*s.b,7),1.3,0,.4); s(6.5,kick(1.2),1); s(6.5,pluck(53,.9),.8); s(6.5,pluck(60,.9),.7); s(7,hat(1,1),1,.3); s(7.25,riser(.75*s.b),.9)
# trein: tsjoeke-tsjoeke, 2 maten, mineur
for i in range(8):
    b=8+i; s(b,kick(.8),.75)
    for k,p in enumerate((1,.45,.75,.6)): s(b+k*.25,shaker(p*1.6),1.3,.25-.5*(k%2),.05)
    s(b+.5,snare(.35),.6,0,.1)
    root=[57,57,57,57,53,53,55,55][i]
    for h,o in((0,0),(.5,12)): s(b+h,bass(root-24+o,.45*s.b,3),.65)
    ch=C(root,'m' if root==57 else 'M'); 
    for h in(.25,.75): [s(b+h+j*.012,pluck(x+12,.3,.7),.36,.2,.08) for j,x in enumerate(ch)]
mel(8,[(76,1),(72,.5),(74,.5),(76,1),(81,1),(77,.5),(76,.5),(74,.5),(72,.5),(74,1.4)],g=.5)
s(13,box(100,.8),.45,-.4,.5); s(14.33,box(96,.8),.45,0,.5); s(15.3,box(91,.8),.45,.4,.5)
# moe: alles valt weg, sip pianootje
s(16,pad([57,60,64],3.6*s.b,2.2,.25),1.3,0,.6)
for b,n in((16,69),(16.75,67),(17.5,64),(18.25,60),(19,57)): s(b,box(n,1.4),.95,-.1,.6)
# rozen: opbouw
for i in range(5):
    b=20+i; ch=[C(65),C(65),C(67),C(67),C(67)][i]; [s(b+h+j*.012,pluck(x+12,.4,.8),.42,-.2,.12) for h in(0,.5) for j,x in enumerate(ch)]
    s(b,kick(.7+.08*i),.8); s(b,bass([41,41,43,43,43][i],.8*s.b),.65)
    for k in range(4 if i>2 else 2): s(b+k/(4 if i>2 else 2),snare(.25+.09*i+.03*k),.55,0,.1)
mel(20,[(77,.5),(79,.5),(81,1),(79,.5),(81,.5),(83,1),(86,.95)],g=.55); s(23,riser(2*s.b),1.3)
# knuffel: refrein
s(25,crash(),1.2,0,.4)
for i,ch in enumerate([C(60),C(67-12+0),C(57,'m'),C(65-12)]):
    b=25+i*1.5; s(b,pad([x+12 for x in ch]+[ch[0]+24],1.5*s.b,7,.03),1.4,0,.35); s(b,bass(ch[0]-24,1.4*s.b,5),.85)
    for o in(0,.5,1): [s(b+o+j*.014,pluck(x+12,.4,.9),.42,-.3+.2*j,.12) for j,x in enumerate(ch)]
drums(25,6); mel(25,[(84,.75),(83,.25),(84,.5),(88,1),(86,.5),(84,.5),(83,.5),(81,1),(79,.5),(81,.5)],g=.72)
for i,n in enumerate([72,76,79,84]*3): s(25+i*.5,marimba(n+12),.3,.5-.1*(i%8),.3)
# eindkaart
s(31,crash(1.2),.7); uke(31,C(65),.42,2); uke(33,C(67),.42,2); s(31,bass(41,.9*s.b),.7); s(33,bass(43,.9*s.b),.7); s(31,kick(),.8); s(33,kick(),.8); s(32,clap(),.8); s(34,clap(),.8)
mel(31,[(81,.5),(84,.5),(83,.5),(81,.5),(83,1),(79,.5)],g=.55)
for j,n in enumerate([48,60,64,67,72,76,84]): s(35+j*.03,pluck(n,1.2,.9),.6,-.4+.13*j,.4)
s.save('loveke-een-hele-dag-trein.wav')
# ---------- 2. SELLQO "Nog één mok" — 104 BPM, re klein → re groot, 28 tellen
s=Song(104,28)
for i in range(18): s(i+0.0,tick(i%2==0),.55 if i<8 else .3,.5,.15); i<13 and s(i+.5,tick(0),.25,.5,.15)
def tip(b,ns,g=.75):
    for i,n in enumerate(ns): n and s(b+i*.5,pizz(n),g,-.2,.18)
tip(0,[50,0,57,0,53,0,57,55]); s(0,pad([62,65,69],3.8*s.b,1.8,.4),.8,0,.5)
for b,n in((.5,81),(1,77),(1.5,74),(2.5,76),(3,77)): s(b,box(n),.6,.25,.5)
# vraag: melodie die omhoog blijft hangen
tip(4,[46,0,53,0,45,0,52,49]); s(4,pad([58,62,65],1.9*s.b,1.8,.2),.8,0,.5); s(6,pad([57,61,64],1.9*s.b,1.8,.2),.8,0,.5)
for b,n in((4,74),(4.5,77),(5,82),(6,81),(6.5,80),(7,81),(7.5,85)): s(b,box(n),.7,.2,.5)
# tellen: op de tenen, noot per mok
tip(8,[50,56,55,0,50,56,55,0,50,51],.95)
for t,n in((4.665,86),(5.415,88),(6.565,87)): s(t/s.b,box(n,1.5),1.,0,.6); s(t/s.b,marimba(n-12),.7,0,.4)
for i in range(10): s(8+i*.5,shaker(.8),.9,-.4,.1)
s(6.6/s.b,pad([62,65,68,71],.85*s.b,3,.05),1,0,.4)
# twee keer verkocht: schrik, schrik
for t,ch in((7.5,[38,50,62,65,68]),(8.45,[39,51,63,66,69,72])):
    for n in ch: s(t/s.b,bass(n,.5,6,1.3),.3,0,.35); s(t/s.b,pizz(n+12),.5,.2,.3)
    s(t/s.b,kick(1.3),1,0,.2); s(t/s.b,crash(.7),.7,0,.3)
for i in range(18): s(13.5+i*.25,pizz([74,75][i%2],.16),.32+.02*i,.3*(-1)**i,.2); i%2==0 and s(13.5+i*.25,kick(.5),.6)
for i in range(8): s(16+i*.25,snare(.15+.05*i),.6,0,.15)
# slaapliedje in re groot, driekwartsgevoel
for i,(r,ch) in enumerate([(50,[62,66,69]),(55,[62,67,71]),(57,[61,64,69]),(50,[62,66,69])]):
    b=18+i*1.5; s(b,pad(ch,1.55*s.b,2.2,.15),1.15,0,.6); s(b,pluck(r-12,1.2,.6),.8,0,.3)
    for k in(.5,1): [s(b+k,box(x,1.),.34,-.3,.5) for x in ch[1:]]
for b,n in((18,78),(19,76),(19.5,74),(20.5,71),(21,76),(22,73),(22.5,74),(23.5,69)): s(b,box(n+12-0,2),.95,.15,.6)
# slot
s(24,pad([55,59,62,66],1.9*s.b,2.4,.1),1.1,0,.6); s(26,pad([50,57,62,66],2*s.b,2,.15),1.1,0,.6); s(24,pluck(43,1.4,.6),.8,0,.3); s(26,pluck(38,1.6,.6),.9,0,.3)
for b,n in((24,83),(24.5,81),(25,78),(25.5,76),(26,74),(26.5,78),(27,86)): s(b,box(n,1.6),.85,.1,.6)
s.save('sellqo-nog-een-mok.wav',1.1,1.6)
# ---------- 3. VANXCEL "Too thin" — 108 BPM, la klein → la groot, 24 tellen
s=Song(108,24)
def arp(b,n,ch,br,g):
    for i in range(n*4): t=T(.2); m=ch[i%len(ch)]; x=saw(f(m),t,18,br*(1+.5*np.sin(i/5)))*np.exp(-t*13)*.4; s(b+i*.25,x,g,.45*(-1)**i,.3)
A=[57,64,69,72,76,72,69,64]; F=[53,60,65,69,72,69,65,60]; E_=[52,59,64,68,71,68,64,59]; AM=[57,64,69,73,76,81,76,73]
def drive(b,n,r,br=4,dr=1.2):
    for i in range(n*4): i%4 and s(b+i*.25,bass(r+(12 if i%4==2 else 0),.23*s.b,br,dr),.6)
    for i in range(n): s(b+i,bass(r,.23*s.b,br,dr),.5)
def beat(b,n,g=1):
    for i in range(n):
        s(b+i,kick(1.1),g,0,.03); i%2 and (s(b+i,snare(1),g*.9,0,.45),s(b+i,clap(),g*.8,0,.4)); s(b+i+.5,hat(1,1),g,.3,.05); [s(b+i+q,hat(.5),g,-.3,.03) for q in(.25,.75)]
s(0,pad([45,57,64],3.9*s.b,3,.02),1.2,0,.5); arp(0,4,A,2.2,.7); s(0,kick(1.3),1,0,.5); s(2,kick(.9),.8,0,.4)
s(4,pad([41,53,60,65],3.9*s.b,3,.02),1.2,0,.5); arp(4,4,F,3,.8); [s(4+i,kick(.9),.8) for i in range(4)]; s(6,riser(2*s.b),1.6)
# schakelaar aan
s(8,crash(),1.1,0,.4); beat(8,4); drive(8,4,33); arp(8,4,A,5,.8); s(8,pad([57,60,64,69],3.9*s.b,4,.02),1.1,0,.4)
for b,n in((8,76),(8.75,74),(9.5,72),(10.25,71),(11,69),(11.5,71)): s(b,pad([n,n+12],.7*s.b,8,.01),1.5,.1,.45)
s(10,riser(2*s.b),1.6)
# brand: vuile bas, halve noten wrijving
s(12,crash(),1.3,0,.4); beat(12,4,1.05); drive(12,2,29,9,3); drive(14,2,28,9,3); arp(12,2,F,8,.7); arp(14,2,E_,8,.7)
for i in range(4): s(12+i,pad([77,76] if i<2 else [80,76],.5*s.b,9,.01),1.2,0,.4)
for i in range(8): s(14+i*.25,snare(.3+.07*i),.6,0,.2)
# dik = nooit een probleem: groot akkoord
s(16,crash(),1.2,0,.4); beat(16,4); drive(16,2,33,5); drive(18,2,38,5); arp(16,4,AM,8,.8)
s(16,pad([57,61,64,69],1.95*s.b,7,.01),1.4,0,.4); s(18,pad([54,62,66,69],1.95*s.b,7,.01),1.4,0,.4)
for b,n in((16,81),(16.75,80),(17.5,76),(18,78),(18.75,81),(19.5,85)): s(b,pad([n,n-12],.7*s.b,9,.01),1.7,.1,.45)
# eindkaart
s(20,crash(2),1.2,0,.5); s(20,kick(1.3),1,0,.3); s(20,pad([45,57,61,64,69,76],3.9*s.b,6,.01)*np.exp(-T(3.9*s.b)*.55),1.8,0,.6); s(20,bass(33,1.6*s.b,4),.9); arp(20,3,AM,4,.55); s(23,kick(1.2),1,0,.4); [s(23,pluck(n,.6),.5,0,.4) for n in(57,64,69,73)]
s.pump([b for b in range(8,20)],.4); s.d*=s.k; s.w*=s.k
s.save('vanxcel-too-thin.wav',1.,1.8)
