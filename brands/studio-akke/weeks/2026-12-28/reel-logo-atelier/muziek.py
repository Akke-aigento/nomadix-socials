import sys;sys.path.insert(0,'shared/animatie')
from synth import *
# "Negen koffietassen", 100 BPM, do groot, 28 tellen (7 maten): nieuwsgierig -> open -> werkritme -> kleur -> opstijgen -> slot
s=Song(100,28);M=lambda r:[r,r+4,r+7];m_=lambda r:[r,r+3,r+7]
def strum(b,ch,g=.4,sl=(0,.75,1.5,2.5,3.25)):
    for o in sl:
        for j,n in enumerate(ch+[ch[0]+12]): s(b+o+j*.012,pluck(n+12 if n<60 else n,.45,.75),g,-.25+.13*j,.12)
def groef(b,n,p=1.):
    for i in range(n):
        s(b+i,kick(.9),.8*p,0,.02)
        if i%2: s(b+i,clap(),.8*p,.05,.25)
        for h in(0,.25,.5,.75): s(b+i+h,shaker(1.3 if h==.5 else .7),1.1*p,.3,.05)
def bs(b,r,p=1.):
    for o,q,d in((0,0,.7),(1.5,7,.4),(2,0,.7),(3.5,7,.4)): s(b+o,bass(r+q,d*s.b,4),.62*p)
def mel(b,seq,g=.6,ins=marimba,oc=0):
    for n,d in seq:
        if n: s(b,ins(n+oc),g,.12,.3)
        b+=d
# maat 1: vraag
s(0,pad([60,67,74],3.9*s.b,3,.3),1.1,0,.5);mel(0,[(79,.75),(76,.75),(74,.5),(None,.5),(67,.5),(74,1)],.75,box)
# maat 2: openklappen
s(4,crash(1.2),.6,0,.4);s(4,pad([53,60,65,69],1.95*s.b,5),1.2,0,.4);s(6,pad([55,62,67,71],1.95*s.b,6),1.2,0,.4)
for i,n in enumerate([65,69,72,77,81,84,89,93]): s(4+i*.25,marimba(n),.5,-.4+.1*i,.35)
for i,n in enumerate([67,71,74,79,83,86,91,95]): s(6+i*.25,marimba(n),.5,.4-.1*i,.35)
s(7,riser(s.b),.7)
# maat 3 en 4: werkdagen
for b,r,ch in((8,36,M(60)),(12,33,m_(57))): bs(b,r);strum(b,ch)
groef(8,8);mel(8,[(76,.5),(79,.5),(81,.5),(79,1),(76,.5),(74,.5),(72,.5),(76,.75),(81,.75),(84,.5),(81,1),(79,1)],.7)
# maat 5: kleur per tel
bs(16,29);strum(16,M(53),.42);groef(16,4,1.05);mel(16,[(81,.5),(84,.5),(77,.5),(81,.5),(83,.5),(86,.5),(84,.5),(81,.5)],.7);
for i in range(3): s(17+i,box(89+2*i,.9),.35,.3,.4)
# maat 6: opstijgen
s(20,pad([55,62,67,71,74],3.9*s.b,6,.2),1.4,0,.4);s(20,bass(31,3.6*s.b,4),.6);s(21,riser(3*s.b),1.1)
for i,n in enumerate([67,71,74,79,74,79,83,86,83,86,91,95]): s(20+i/3,marimba(n),.45,-.5+.09*i,.35)
for i in range(8): s(22+i*.25,snare(.2+.07*i),.5,0,.1)
# maat 7: refrein, dan logo op tel 26
s(24,crash(),1.1,0,.4);s(24,pad([60,64,67,72,76],3.6*s.b,8,.02),1.5,0,.4);groef(24,2,1.1);bs(24,36,1);strum(24,M(60),.45,(0,.75,1.5))
mel(24,[(84,.5),(88,.5),(86,.5),(83,.5)],.8)
for j,n in enumerate([48,60,64,67,72,79,84]): s(26+j*.03,pluck(n,1.1,.9),.6,-.4+.13*j,.4)
s(26,kick(),.8);s(26,box(96,1.3),.5,0,.5)
s.save('uit/muziek.wav')
