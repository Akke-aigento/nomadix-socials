"""Week 28 dec 2026: carrousel (notitieboek), post (foto + getekende feesthoedjes), nieuwjaarsstory (Fonske, water)."""
import re, math
P='../../../photos/2026-10-24/'
ILL=lambda n: re.sub(r'^.*?<svg','<svg',open(f'../../illustrations/{n}.svg').read(),flags=re.S)
def head(size,title,css,note):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="nx-size" content="{size}"><title>{title}</title>
<link rel="stylesheet" href="../../../brand.css">
<!-- {note} -->
<style>{css}</style></head><body>'''
NB='''
body{background:#F4EDE0;color:#110C08}
.rules{position:absolute;inset:0;background:repeating-linear-gradient(180deg,transparent 0 62px,rgba(60,90,130,.17) 62px 64px)}
.shade{position:absolute;inset:0;background:radial-gradient(90% 70% at 30% 20%,rgba(255,255,255,.55),transparent 70%),linear-gradient(90deg,rgba(80,50,20,.28),transparent 9%,transparent 92%,rgba(80,50,20,.16))}
.margin{position:absolute;top:0;bottom:0;left:112px;width:3px;background:#D45A4F;opacity:.55}
.hole{position:absolute;left:34px;width:44px;height:44px;border-radius:50%;background:#2a1d12;box-shadow:inset 5px 7px 8px #000,0 1px 0 #fff}
.t{position:absolute;left:150px;right:70px}
.display{color:#110C08}
.gold,.o{background:none;color:#C4650F;-webkit-text-fill-color:#C4650F}
.sub{font-size:42px;line-height:1.28;font-weight:500;color:#2b2119}
.photo{position:absolute;background:#fffdf8;padding:22px 22px 26px;box-shadow:0 26px 50px rgba(50,28,8,.38),0 3px 8px rgba(50,28,8,.3)}
.photo .f{width:100%;height:100%;overflow:hidden;position:relative}
.photo img{position:absolute;width:100%;height:100%;object-fit:cover}
.tape{position:absolute;width:210px;height:58px;background:rgba(244,164,52,.78);box-shadow:0 3px 7px rgba(60,30,0,.22);clip-path:polygon(0 0,3% 20%,0 40%,3% 60%,0 80%,3% 100%,97% 100%,100% 80%,97% 60%,100% 40%,97% 20%,100% 0)}
.prog{position:absolute;left:150px;bottom:62px;display:flex;gap:18px}
.wm{position:absolute;right:70px;bottom:64px;display:flex;align-items:center;gap:12px;font-family:"Bebas Neue";font-size:38px;letter-spacing:.05em}
.wm i{display:block;width:46px;height:46px;border-radius:50%;background:#110C08 url(../../../logo-mark.png) center/68% no-repeat}
'''
def box(on,s=60,d=0):
    tick=f'<path d="M14 {34+d} C22 42 27 50 31 57 C40 34 56 12 80 -4" fill="none" stroke="#C4650F" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>' if on else ''
    return f'<svg width="{s}" height="{s}" viewBox="0 0 70 70" style="overflow:visible"><path d="M8 10 C28 7 46 9 63 8 C65 26 62 44 64 63 C44 65 26 62 7 64 C6 46 9 28 8 10Z" fill="#fffdf8" stroke="#110C08" stroke-width="5" stroke-linejoin="round"/>{tick}</svg>'
def nb(n): 
    return '<div class="rules"></div><div class="shade"></div><div class="margin"></div>'+''.join(f'<div class="hole" style="top:{y}px"></div>' for y in (190,653,1116))+\
      '<div class="prog">'+''.join(box(i<n,58) for i in range(5))+'</div><div class="wm"><i></i>The Fonske Crawl</div>'
def photo(f,x,y,w,h,r,pos,extra='',tape=(None,)):
    return f'<div class="photo" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg)"><div class="f"><img src="{P}{f}" alt="" style="object-position:{pos};{extra}"></div><div class="tape" style="left:{w/2-105}px;top:-30px;transform:rotate({-r*1.6}deg)"></div></div>'
S=[]
S.append(nb(0)+f'''<h1 class="display t" style="top:92px;font-size:166px;line-height:.86" data-slot="titel" data-label="Titel" data-max="60">5 New Year's<br>resolutions.<br><span class="o" style="display:block;font-size:143px;line-height:1">Done in one night.</span></h1>
<svg style="position:absolute;left:150px;top:526px" width="830" height="34" viewBox="0 0 830 34"><path d="M6 20 C190 4 420 30 824 10" fill="none" stroke="#C4650F" stroke-width="9" stroke-linecap="round"/></svg>'''
 +photo('37aca576-af92-4498-8b4d-ac5ac3f0c824.jpg',190,606,800,600,-2.2,'50% 66%'))
def res(n,title,sub,body):
    S.append(nb(n)+f'''<div class="t" style="top:96px;display:flex;gap:44px;align-items:flex-start"><div style="padding-top:8px">{box(True,132)}</div>
<h1 class="display" style="font-size:158px;line-height:.86" data-slot="titel" data-label="Titel" data-max="30">{title}</h1></div>
<p class="sub t" style="top:1052px" data-slot="tekst" data-label="Tekst" data-max="110">{sub}</p>{body}''')
res(1,'Meet new<br>people',"Bring flatmates, colleagues and plus-ones who've never met. Four bars to fix that.",photo('7f8e63f3-12c7-43cc-b293-9744ca8f86be.jpg',190,430,790,570,1.8,'50% 58%'))
res(2,'Stay dry<br>in January','Every shot comes alcohol-free on request, same price. The rain is out of our hands.',photo('still-cdd717dc-t3-2.jpg',190,430,790,570,-1.8,'50% 8%'))
res(3,'Put the<br>phone away','Nobody has to play photographer. Photos of the night are included.',photo('still-3e7b98d1-t9-2.jpg',190,430,790,570,1.6,'50% 34%'))
res(4,'Walk<br>more','Four bars, one local host, every metre on foot. Yes, it counts.',photo('still-f3f4f5c4-t16-0.jpg',190,430,790,570,-1.6,'50% 74%'))
om=ILL('oude-markt').replace('<svg','<svg style="position:absolute;inset:0;width:100%;height:100%" preserveAspectRatio="xMidYMid slice"',1)
res(5,'Learn some<br>local lore',"Locals call the Oude Markt the longest bar in Europe. It's where every crawl ends.",f'<div class="photo" style="left:190px;top:430px;width:790px;height:570px;transform:rotate(1.4deg)"><div class="f" style="background:radial-gradient(80% 90% at 50% 100%,#5b3513,#17110B 75%)">{om}</div><div class="tape" style="left:290px;top:-30px;transform:rotate(-3deg)"></div></div>')
S.append(nb(5)+f'''<h1 class="display t" style="top:92px;font-size:188px;line-height:.86" data-slot="titel" data-label="Titel" data-max="50">Now pick<br><span class="o">your night.</span></h1>
<p class="sub t" style="top:446px;font-size:44px" data-slot="tekst" data-label="Tekst" data-max="120">A private crawl, just for your crew. You choose the date, we bring the host, the route and the four bars.</p>
<div style="position:absolute;left:150px;top:690px;width:850px;transform:rotate(-1.6deg);background:#F4A434;box-shadow:0 26px 50px rgba(50,28,8,.36);padding:44px 54px 46px">
<div class="display" style="font-size:210px;line-height:.86" data-slot="prijs" data-label="Prijs" data-max="8">€19.99</div>
<div style="font-size:42px;font-weight:700;line-height:1.3;margin-top:12px" data-slot="voorwaarde" data-label="Voorwaarde" data-max="80">per person, minimum €239.88<br>(the price of 12 people)</div>
<div class="tape" style="left:320px;top:-28px;background:rgba(255,253,248,.85);transform:rotate(2deg)"></div></div>
<p class="sub t" style="top:1140px;font-weight:700" data-slot="cta" data-label="CTA" data-max="60">Request your date: link in our bio. 18+</p>''')
for i,b in enumerate(S,1):
    open(f'carrousel/carrousel-ma-resolutions-{i}.html','w').write(head('1080x1350',f'Resolutions {i}',NB,'Carrousel ma 28 dec. Foto\'s crawl 01, feiten van fonskecrawl.com (landing.ts).')+b+'</body></html>')

# ---- post: January birthday, foto met getekende feesthoedjes
def hat(x,y,w,r,c1,c2,k):
    h=w*1.35
    st=''.join(f'<path d="M{-w/2+w*a:.0f} {-h*b:.0f} L{-w/2+w*(a+.0)+w*.42*(1-b):.0f} {-h*(b+.16):.0f}" stroke="{c2}" stroke-width="{w*.1:.0f}" stroke-linecap="round"/>' for a,b in ((.2,.06),(.32,.3)))
    dots=''.join(f'<circle cx="{w*dx:.0f}" cy="{-h*dy:.0f}" r="{w*.065:.0f}" fill="{c2}"/>' for dx,dy in ((-.26,.12),(.02,.16),(.27,.1),(-.13,.38),(.13,.42),(0,.65)))
    return f'<g transform="translate({x} {y}) rotate({r})"><path d="M{-w/2:.0f} 0 Q0 {w*.16:.0f} {w/2:.0f} 0 L0 {-h:.0f} Z" fill="{c1}" stroke="#110C08" stroke-width="7" stroke-linejoin="round"/>{dots if k else st}<g stroke="{c2}" stroke-width="7" stroke-linecap="round">'+''.join(f'<path d="M0 {-h:.0f} l{math.cos(a)*w*.24:.0f} {math.sin(a)*w*.24:.0f}"/>' for a in [i*math.pi/4 for i in range(8)])+f'</g><circle cx="0" cy="{-h:.0f}" r="{w*.09:.0f}" fill="{c2}"/></g>'
HATS=eval(open('post/hats.txt').read())
import random; random.seed(7)
def bit():
    x,y=random.randint(20,1060),random.randint(590,1060)
    while 660<y<960 and x<900: x,y=random.randint(20,1060),random.randint(590,1060)
    return f'<rect x="{x}" y="{y}" width="{random.choice([14,20,26])}" height="11" rx="3" fill="{random.choice(["#F4A434","#F4F1EC","#D45A4F","#F6CB6A"])}" transform="rotate({random.randint(0,180)} {x} {y})"/>'
conf=''.join(bit() for _ in range(30))
css='''.bg{position:absolute;left:0;top:0;width:1080px;height:1920px;transform:translateY(-96px)}.bg img{width:1080px;height:1920px;display:block}
.v{position:absolute;inset:0;background:linear-gradient(180deg,#F4A434 0,#F4A434 39%,rgba(244,164,52,0) 46%,transparent 74%,rgba(17,12,8,.94) 90%)}
.display{color:#110C08}'''
body=f'''<div class="bg"><img src="{P}5a77fe58-16fd-4f4f-bad3-ac6c83ff4e99.jpg" alt=""></div><div class="v"></div>
<svg style="position:absolute;inset:0" width="1080" height="1350" viewBox="0 0 1080 1350">{conf}{''.join(hat(*h) for h in HATS)}</svg>
<h1 class="display" style="position:absolute;left:70px;right:60px;top:74px;font-size:196px;line-height:.85" data-slot="titel" data-label="Titel" data-max="40">January<br>birthday?</h1>
<p style="position:absolute;left:74px;right:70px;top:424px;font-size:44px;font-weight:700;line-height:1.2;color:#110C08" data-slot="tekst" data-label="Tekst" data-max="80">Everyone's broke, dry or studying.<br>You still get a party.</p>
<div style="position:absolute;left:70px;right:70px;bottom:62px;display:flex;justify-content:space-between;align-items:flex-end"><div><div class="display" style="color:#F4A434;font-size:92px" data-slot="prijs" data-label="Prijs" data-max="30">Private crawl €19.99 p.p.</div><div style="font-size:36px;font-weight:500;margin-top:8px" data-slot="voorwaarde" data-label="Voorwaarde" data-max="60">Minimum €239.88 (price of 12) · your date · 18+</div></div><img src="../../../logo-mark.png" style="width:92px" alt=""></div>'''
open('post/post-za-birthday.html','w').write(head('1080x1350','January birthday',css,'Post za 2 jan. Echte groepsfoto 5a77fe58 (crawl 01) met getekende feesthoedjes. Prijs: landing.ts.')+body+'</body></html>')

# ---- story 1 januari
roofs='M0 1500 V1290 h70 v-34 h26 v-34 h26 v-34 h26 v34 h26 v34 h26 v34 h40 V1330 l70 -86 70 86 v-60 h30 v-190 l34 -100 34 100 v190 h60 l62 -76 62 76 V1360 h70 v-120 h28 v-30 h28 v-30 h28 v30 h28 v30 h28 v120 h56 l74 -90 74 90 V1500 Z'
fw=ILL('fonske-water')
fw=re.sub(r'<svg[^>]*>','<svg viewBox="180 150 640 910" style="position:absolute;left:170px;top:850px;width:740px;height:1052px;overflow:visible">',fw,count=1)
for a,b in (('<circle cx="500" cy="440" r="70"/>','<circle cx="500" cy="440" r="70" fill="#D98A35"/><path d="M462 440 q12 12 24 0 M514 440 q12 12 24 0 M474 468 q26 24 52 0" stroke-width="7"/>'),
  ('585 620 560 710 Z"/>','585 620 560 710 Z" fill="#B96A22"/>'),
  ('<path d="M430 850 L450 700"/><path d="M570 850 L545 700"/>','<path d="M430 850 L446 708 H494 L478 850 Z M530 850 L510 708 H556 L576 850 Z" fill="#8E4F1A"/>'),
  ('L740 1040"/>','L740 1040 Z" fill="#CFE0DC"/>'),('L670 900"/>','L670 900 Z" fill="#F4F1EC"/>')):
    assert a in fw,a
    fw=fw.replace(a,b)
rays=''.join(f'<path d="M540 1130 L{540+1500*math.cos(a):.0f} {1130+1500*math.sin(a):.0f} L{540+1500*math.cos(a+.13):.0f} {1130+1500*math.sin(a+.13):.0f}Z" fill="#fff" opacity=".13"/>' for a in [i*2*math.pi/24 for i in range(24)])
drops=''.join(f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M0 -26 C14 -4 20 6 20 16 A20 20 0 0 1 -20 16 C-20 6 -14 -4 0 -26Z" fill="#E6F4FB" stroke="#110C08" stroke-width="6"/>' for x,y,r,s in ((380,990,-40,1.1),(320,1070,-60,.8),(410,900,-20,.75),(760,1110,60,.7)))
css='''body{background:linear-gradient(180deg,#8FC3DC 0,#CFE0DC 34%,#F6CB6A 62%,#F4A434 100%)}.display{color:#110C08}'''
body=f'''<svg style="position:absolute;inset:0" width="1080" height="1920" viewBox="0 0 1080 1920">{rays}<circle cx="540" cy="1190" r="320" fill="#FFF3CF" opacity=".95"/><path d="{roofs}" transform="translate(0 230)" fill="#E58A2A" opacity=".55"/><rect y="1720" width="1080" height="200" fill="#E58A2A" opacity=".55"/></svg>
{fw}<svg style="position:absolute;inset:0" width="1080" height="1920" viewBox="0 0 1080 1920">{drops}<text x="540" y="1709" text-anchor="middle" font-family="Bebas Neue" font-size="48" letter-spacing="4" fill="#110C08">FONSKE · LEUVEN</text></svg>
<div style="position:absolute;left:80px;right:80px;top:262px;font-size:48px;font-weight:700;color:#110C08" data-slot="kicker" data-label="Bovenregel" data-max="30">Good morning, 2027.</div>
<h1 class="display" style="position:absolute;left:78px;right:60px;top:336px;font-size:206px;line-height:.85" data-slot="titel" data-label="Titel" data-max="36">Be like<br>Fonske.<br>Water first.</h1>'''
open('stories/story-vr-water.html','w').write(head('1080x1920','Water first',css,'Story vr 1 jan. Fonske (Fons Sapientiae) giet water over zijn hoofd: README Leuven Lore. Geen sticker.')+body+'</body></html>')
