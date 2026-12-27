# SELLQO "Inhoud: één jaar" — disco, 120 BPM, 32 tellen (16 s), la klein → do groot. python3 componeer.py <uit.wav>
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../../shared/animatie'))
from synth import *
s=Song(120,32)
Am,F,C_,G=[57,60,64],[53,57,60],[48,52,55],[55,59,62]
# 0-6: geheim: gedempte bas, tikken, stappen
for b in range(6):
    s(b,bass([33,33,36,33,40,38][b],.3,2),.8,0,.1); s(b+.5,tick(1),.8,.3,.2); s(b,tick(0),.8,-.3,.2)
for b,n in((0,69),(.5,72),(1,76),(2,69),(2.5,72),(3,77),(3.5,76)): s(b,marimba(n,.4),.5,.2,.4)
for i in range(6): s(4.4+i*.2,hp(rng.normal(0,1,int(.07*SR)),.8)*np.exp(-T(.07)*30)*.35,.9,.2,.1)   # mes door tape
s(4,riser(1*s.b*2),2.2)
# 6: open → strijkersglijder en pauze
s(6,crash(1.6),1.1,0,.5); s(6,kick(1.2),1,0,.3); s(6,pad([57,64,69,72,76],1.9*s.b,9,.01),2.,0,.6)
for i in range(8): s(6.9+i*.13,snare(.25+.08*i),.8,0,.15)
def disco(b,ch,root,n=4,g=1.):
    for i in range(n):
        s(b+i,kick(1.1),g,0,.03); s(b+i+.5,hat(1.1,1),g,.25,.08); s(b+i+.25,hat(.5),g,-.25,.03); s(b+i+.75,hat(.5),g,-.25,.03)
        if i%2: s(b+i,clap(1.1),g,0,.25); s(b+i,snare(.55),g*.7,0,.15)
        s(b+i,bass(root,.22,6,1.3),g*.95,0,.03); s(b+i+.5,bass(root+12,.2,6,1.3),g*.85,0,.03)
        for q in(.25,.75): s(b+i+q,pluck(ch[1]+12,.12,.8)+pluck(ch[2]+12,.12,.8)+pluck(ch[0]+24,.12,.8),g*.38,-.4,.1)
def strijk(b,ch,d,g=1.): s(b,pad([c+12 for c in ch]+[ch[0]+24],d*s.b,8,.03),1.15*g,.15,.5)
# 8-14 ticket (Am, F) · 14-20 kaart (C, G) · 20-26 krant (Am, F→G)
P=[(8,Am,33,3),(11,F,29,3),(14,C_,36,3),(17,G,31,3),(20,Am,33,3),(23,F,29,1),(24,G,31,2)]
for b,ch,r,n in P: disco(b,ch,r,n); strijk(b,ch,n*.92)
for b in(8,14,20): s(b,crash(1.2),.9,0,.4)
L=[(8.5,76),(9,76),(9.5,74),(10,72),(11,77),(11.5,76),(12,72),(13,69), (14.5,79),(15,79),(15.5,76),(16,84),(17,83),(17.5,79),(18,74),(19,79), (20.5,76),(21.5,81),(22,81),(22.5,79),(23,77),(23.5,81),(24,83),(25,86)]
for b,n in L: s(b,box(n,.9),.75,.25,.35); s(b,marimba(n,.4),.55,-.2,.25)
for i in range(6): s(20+i*.2,whistle(88-i*2,.09),.3,.4,.3)   # krant draait
s(21.25,kick(1.5),1,0,.4)
for i in range(6): s(25+i*.166,snare(.35+.08*i),.8,0,.15)
# 26-32 slot in do
s(26,crash(1.8),1.1,0,.5); disco(26,C_,36,2); strijk(26,C_,1.9,1.1); disco(28,F,29,1); strijk(28,F,.95); disco(29,G,31,1); strijk(29,G,.95)
for b,n in((26,84),(26.5,79),(27,84),(27.5,88),(28,84),(28.5,81),(29,83),(29.5,86)): s(b,box(n,1),.8,.25,.4); s(b,marimba(n,.4),.5,-.2,.25)
s(30,kick(1.3),1,0,.2); s(30,crash(1.6),.8,0,.5); s(30,pad([60,64,67,72,76],1.6*s.b,8,.01)*np.exp(-T(1.6*s.b)*1.6),1.8,0,.6); s(30,bass(36,.7,5),1); s(30,box(96,1),.7,0,.5); s(31.5,box(84,.25),.5,.2,.2)
s.pump([*range(8,30)],.4); s.d*=s.k; s.w*=s.k
s.save(sys.argv[1],.9,1.3)
