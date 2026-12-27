#!/usr/bin/env python3
# Maakt de HTML van week 28-12-2026 (carrousel "Wat kost een website", story, QR-post). Nodig: pip install segno
import os, segno
D=os.path.dirname(os.path.abspath(__file__))
N,ROZE,OR,MINT,TEAL,CREME,LR="#0b1a2e","#f0476d","#ffb648","#c9f3ec","#0f8791","#fff8ec","#ffd9e0"
def pagina(naam,w,h,bg,body,css=""):
    open(f"{D}/{naam}.html","w").write(f'''<!doctype html>
<html lang="nl"><head><meta charset="utf-8"><meta name="nx-size" content="{w}x{h}"><title>{naam}</title>
<link rel="stylesheet" href="../../brand.css">
<link rel="stylesheet" href="../../atelier.css">
<style>html,body{{width:{w}px;height:{h}px}} body{{background:{bg};overflow:hidden;position:relative}}{css}</style></head>
<body>{body}</body></html>''')
def svg(s,w=1080,h=1350): return f'<svg class="vol" viewBox="0 0 {w} {h}">{s}</svg>'
def merk(l=72,t=64,c=N): return f'<div class="merk" style="left:{l}px;top:{t}px;color:{c}"><span><img src="../../mark.svg" alt=""></span>Studio Akke</div>'
def nr(i,c=N): return f'<div class="nr" style="right:72px;top:76px;color:{c}">{i}/7</div>'
def r(x,y,w,h,f,rx=0,e=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {e}/>'
def raam(x,y,w=62,h=78,aan="#ffe9b0"):
    return r(x-7,y-7,w+14,h+14,"#fff",6)+r(x,y,w,h,aan,2)+f'<path d="M{x} {y+h}L{x+w} {y}V{y+h*.45}L{x+w*.45} {y+h}Z" fill="#fff" opacity=".5"/>'+r(x+w/2-2.5,y,5,h,"#fff")+r(x-12,y+h+7,w+24,9,N,3,'opacity=".25"')
def deur(x,y,h=130,c=N): return r(x-8,y-h-8,88,h+8,"#fff",8)+r(x,y-h,72,h,c,5)+r(x+12,y-h+14,48,42,"#8fd8e0",4)+f'<circle cx="{x+59}" cy="{y-h/2+10}" r="5" fill="{OR}"/>'
def boom(x,g,s=1): return r(x-7*s,g-70*s,14*s,70*s,"#7a4b2a")+f'<circle cx="{x}" cy="{g-120*s}" r="{58*s}" fill="#14937f"/><circle cx="{x-18*s}" cy="{g-138*s}" r="{30*s}" fill="#2bb89f"/>'
def luifel(x,y,w,c):
    n=6; b=w/n; s=""
    for i in range(n):
        k=c if i%2==0 else "#fff"; X=x+i*b
        s+=f'<path d="M{X} {y}h{b}v44a{b/2} {b/2} 0 0 1 -{b} 0z" fill="{k}"/>'
    return s+r(x-6,y-10,w+12,14,N,5)
def straat(g,licht="#ffe9b0"):
    "drie zaken: 1, 4 en 9 ramen (= pagina's)"
    s=r(0,g,1080,1350-g,"#f0cfa0")+r(0,g,1080,16,"#d9ad72")
    s+=boom(330,g,.95)
    # klein: 1 raam
    s+=f'<path d="M48 {g-250}L170 {g-352}L292 {g-250}Z" fill="{N}"/>'+r(228,g-345,30,70,N)+r(66,g-252,208,252,ROZE)+r(66,g-252,208,14,N,0,'opacity=".18"')
    s+=raam(90,g-196,64,86,licht)+deur(184,g)
    # midden: 4 ramen
    s+=r(388,g-470,270,470,TEAL)+f'<path d="M376 {g-470}h294v-26h-32v-24h-40v-24h-150v24h-40v24h-32z" fill="{N}"/>'
    for i,x in enumerate((424,556)): s+=raam(x,g-430,66,88,licht)
    for i,x in enumerate((424,556)): s+=raam(x,g-300,66,88,licht)
    s+=deur(487,g,98)+luifel(398,g-182,250,OR)
    # groot: 8 ramen
    s+=r(724,g-590,310,590,"#6c5bd4")+r(712,g-614,334,30,N,6)+r(780,g-672,16,60,N)+r(760,g-690,56,24,N,5)
    for y in (g-548,g-420,g-292):
        for j,x in enumerate((752,848,944)):
            s+=raam(x,y,60,82,licht)
    s+=deur(843,g,92,CREME).replace("#8fd8e0",N)+luifel(740,g-172,278,ROZE)
    return s
def kaartje(x,y,t,rot=0,fs=52,w=None,f="#fff",c=N,slot=""):
    w=w or 46+len(t)*fs*.6
    return f'<g transform="rotate({rot} {x} {y-46})"><path d="M{x} {y-60}V{y-18}" stroke="{N}" stroke-width="5"/><path d="M{x-w/2+18} {y-22}h{w-36}l18 20v{fs+26}a14 14 0 0 1 -14 14h{-(w-28)}a14 14 0 0 1 -14 -14v{-(fs+26)}z" fill="{f}" stroke="{N}" stroke-width="5"/><circle cx="{x}" cy="{y-6}" r="7" fill="{N}"/><text x="{x}" y="{y+fs+8}" text-anchor="middle" font-family="Manrope" font-weight="800" font-size="{fs}" letter-spacing="-2" fill="{c}">{t}</text></g>'
wolk=lambda x,y,s=1,o=.9:f'<g fill="#fff" opacity="{o}" transform="translate({x} {y}) scale({s})"><circle cx="50" cy="50" r="42"/><circle cx="105" cy="34" r="54"/><circle cx="165" cy="54" r="38"/><rect x="20" y="50" width="180" height="42" rx="21"/></g>'
def slot(n,l,m,t,st,cl="t",tag="h1"): return f'<{tag} class="{cl} abs" style="{st}" data-slot="{n}" data-label="{l}" data-max="{m}">{t}</{tag}>'

G=1240
# 1 — hook
pagina("post-ma-1-kost",1080,1350,OR,svg(f'<circle cx="930" cy="170" r="250" fill="#ffc977"/>'+wolk(20,560,.8,.65)+straat(G)
  +kaartje(170,G-470,"€ ?",-5,62,150)+kaartje(523,G-650,"€ ?",4,62,150)+kaartje(879,G-792,"€ ?",-4,62,150))
  +merk()+nr(1)+slot("titel","Vraag",40,"Wat kost<br>een website<br>in België?","left:72px;top:150px;font-size:114px")
  +'<div class="abs k" style="left:72px;bottom:32px;font-size:38px">Het antwoord, met bedragen →</div>')
# 2 — antwoord
pagina("post-ma-2-kost",1080,1350,MINT,svg(wolk(30,470,.9)+straat(1130)
  +kaartje(170,1130-470,"€895",-4,60)+kaartje(523,1130-612,"€1.795",3,60)+kaartje(879,1130-790+8,"€2.995",-3,60))
  +merk()+nr(2)+slot("titel","Antwoord",40,"Bij mij: €895<br>tot €2.995.","left:72px;top:142px;font-size:88px")
  +'<p class="s abs" style="left:72px;top:330px;font-size:38px;width:560px">Eén keer, excl. btw.<br><b>Elk raam is een pagina.</b></p>'
  +''.join(f'<div class="abs" style="left:{x}px;width:{w}px;top:1164px;text-align:center;font-size:36px;line-height:1.2;font-weight:800">{a}<br><span style="font-weight:600;font-size:34px">{b}</span></div>' for x,w,a,b in ((20,300,"Landing Page","1 pagina"),(343,360,"Business Starter","3 tot 5 pagina's"),(709,340,"Professional","6 tot 10 pagina's")))
  +'<p class="abs" style="left:0;right:0;text-align:center;bottom:36px;font-size:34px;font-weight:600">Een andere bouwer kan goedkoper of duurder zijn.</p>')
# 3 — wat terugkomt
ic={
"nr":r(6,22,138,100,"#1b6fd6",16)+r(16,32,118,80,"none",10,'stroke="#fff" stroke-width="4"')+'<text x="75" y="88" text-anchor="middle" font-family="Manrope" font-weight="800" font-size="46" fill="#fff">.be</text>',
"host":''.join(r(10,12+i*42,130,34,c,8)+f'<circle cx="30" cy="{29+i*42}" r="6" fill="#fff"/>'+r(48,25+i*42,70,8,"#fff",4,'opacity=".7"') for i,c in enumerate((TEAL,"#1aa596",TEAL))),
"ond":f'<path d="M44 140L64 8M106 140L86 8" stroke="{OR}" stroke-width="11" stroke-linecap="round"/><path d="M62 34h26M58 62h34M54 90h42M50 118h50" stroke="{OR}" stroke-width="9"/>'+r(100,18,44,40,ROZE,6)+f'<path d="M104 18q18 -26 36 0" stroke="{N}" stroke-width="5" fill="none"/>',
"mail":r(66,84,18,60,"#7a4b2a")+f'<path d="M12 92V56a34 34 0 0 1 34-34h58a34 34 0 0 1 34 34v36z" fill="{ROZE}"/><path d="M12 92V56a34 34 0 0 1 68 0v36z" fill="#c01f4c"/>'+r(26,52,40,8,"#fff",4)+r(118,4,8,44,N)+r(118,4,28,18,OR,3)}
rij=lambda y,i,a,b,p:f'<div class="abs" style="left:72px;right:72px;top:{y}px;height:196px;background:#fff;border-radius:30px;color:{N};display:flex;align-items:center;gap:30px;padding:0 34px"><svg width="136" height="136" viewBox="0 0 150 150" style="flex:none">{ic[i]}</svg><div style="flex:1"><div style="font-size:42px;font-weight:800;letter-spacing:-.02em">{a}</div><div style="font-size:34px;font-weight:600;line-height:1.22;margin-top:4px;color:#33445a">{b}</div></div><div style="font-size:44px;font-weight:800;letter-spacing:-.03em;text-align:right;line-height:1.05;color:#c01f4c">{p}</div></div>'
sm='<span style="font-size:34px;letter-spacing:0;color:#33445a">'
pagina("post-ma-3-kost",1080,1350,N,svg(f'<circle cx="900" cy="250" r="96" fill="#ffe9b0"/><circle cx="862" cy="226" r="84" fill="{N}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" opacity=".7"/>' for x,y in ((700,150),(640,300),(1010,150),(1000,390),(760,370))))
  +merk(c="#fff")+nr(3,"#fff")+slot("titel","Titel",44,"En dan komt er<br>nog iets terug.","left:72px;top:170px;font-size:92px;color:#fff")
  +rij(408,"nr","Domeinnaam","je adres, zoals jouwzaak.be",f"per<br>jaar")
  +rij(622,"host","Hosting","als je het zelf regelt",f"€10–20<br>{sm}/maand</span>")
  +rij(836,"ond","Onderhoud","updates, back-ups én je hosting",f"{sm}vanaf</span> €69<br>{sm}/maand</span>")
  +rij(1050,"mail","Mail op je domein","handig, niet verplicht",f"{sm}vanaf</span> €10<br>{sm}/maand</span>")
  +'<p class="abs" style="left:72px;bottom:36px;font-size:34px;font-weight:600;color:#fff">Excl. btw. Je domeinprijs hangt af van de registrar.</p>')
# 4 — bonnetjes
def bon(x,y,w,h,rot,kop,regels,tot,kl):
    z="".join(f"L{w-(i+.5)*w/14:.1f} {h+18} L{w-(i+1)*w/14:.1f} {h} " for i in range(14))
    rg="".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;font-size:34px;font-weight:600;margin-top:16px"><span>{a}</span><b style="white-space:nowrap">{b}</b></div>' for a,b in regels)
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h+20}px;transform:rotate({rot}deg)"><svg width="{w}" height="{h+20}" viewBox="0 0 {w} {h+20}" style="position:absolute;filter:drop-shadow(0 22px 22px rgba(120,30,55,.28))"><path d="M0 0H{w}V{h}{z}Z" fill="#fff"/><path d="M0 0H{w}V16H0Z" fill="{kl}"/></svg><div style="position:relative;padding:46px 34px"><div style="font-size:40px;font-weight:800;line-height:1.1;letter-spacing:-.02em;height:92px">{kop}</div><div style="border-top:4px dashed #b8c3cd;margin-top:18px;padding-top:8px">{rg}</div><div style="border-top:4px dashed #b8c3cd;margin-top:28px;padding-top:24px;font-size:34px;font-weight:700">Eerste jaar</div><div style="font-size:66px;font-weight:800;letter-spacing:-.045em;line-height:1.04;margin-top:4px">{tot}</div></div></div>'
pagina("post-ma-4-kost",1080,1350,LR,svg(f'<circle cx="150" cy="500" r="210" fill="#ffc4d0"/><circle cx="960" cy="980" r="240" fill="#ffc4d0"/>'+r(0,1130,1080,220,"#0f8791")+r(0,1130,1080,18,"#0b6b73"))
  +merk()+nr(4)+slot("titel","Titel",44,"Eén pagina,<br>het eerste jaar.","left:72px;top:168px;font-size:98px")
  +bon(62,452,462,610,-2.5,"Zelf hosting<br>regelen",[("Website","€895"),("Hosting","€120–240")],"€1.015<br>tot €1.135",OR)
  +bon(556,476,462,610,2.2,"Met<br>onderhoud",[("Website","€895"),("12 × €69","€828")],"€1.723",ROZE)
  +'<p class="abs s" style="left:72px;right:72px;top:1190px;color:#fff;font-size:38px"><b>Zelf prutsen?</b> Links. <b>Nooit omkijken?</b> Rechts.</p><p class="abs" style="left:72px;bottom:34px;color:#fff;font-size:34px;font-weight:600">Excl. btw en zonder domeinnaam.</p>')
# 5 — toren
vl=[("Haast","+€300 tot €500",ROZE,"#fff"),("Iets wat moet werken","webshop, reservaties","#6c5bd4","#fff"),("Productfoto's maken","€65 tot €95/product",OR,N),("Teksten schrijven","€65/pagina","#fff",N),("Meer pagina's","elke pagina is werk",MINT,N)]
s=r(0,1240,1080,110,"#0b6b73"); h=""
for i,(a,b,c,k) in enumerate(vl):
    y=520+i*132; dx=(14,-12,10,-8,0)[i]
    s+=r(92+dx,y,896,126,c,10)+r(92+dx,y+112,896,14,N,0,'opacity=".14"')
    h+=f'<div class="abs" style="left:{128+dx}px;top:{y}px;width:824px;height:116px;display:flex;align-items:center;justify-content:space-between;color:{k}"><span style="font-size:41px;font-weight:800;letter-spacing:-.03em">{a}</span><span style="font-size:34px;font-weight:700">{b}</span></div>'
s+=f'<path d="M76 524L540 404L1032 524Z" fill="{N}"/>'+r(800,400,44,80,N)+boom(1040,1240,.8)+boom(36,1240,.7)
s+=f'<path d="M936 384V196M890 244L936 192L982 244" stroke="{OR}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
s+=r(500,1180,80,62,N,6)
pagina("post-ma-5-kost",1080,1350,TEAL,svg(s)+merk(c="#fff")+nr(5,"#fff")+slot("titel","Titel",44,"Dit duwt de<br>prijs omhoog.","left:72px;top:168px;font-size:100px;color:#fff")+h
  +'<p class="abs" style="left:72px;bottom:30px;color:#fff;font-size:34px;font-weight:600">Mijn prijzen, excl. btw.</p>')
# 6 — vragen
vr=["Staat de domeinnaam op mijn naam?","Wat betaal ik na het eerste jaar?","Hoeveel keer mag ik iets laten aanpassen?","Krijg ik alle toegangsgegevens?","Wat gebeurt er met mijn site als ik stop?"]
h="".join(f'<div style="display:flex;gap:28px;align-items:center;min-height:128px;border-bottom:{"0" if i==4 else "3px solid #dbe5ea"}"><svg width="60" height="60" viewBox="0 0 60 60" style="flex:none"><rect x="4" y="4" width="52" height="52" rx="12" fill="none" stroke="{TEAL}" stroke-width="7"/></svg><span style="font-size:42px;font-weight:700;line-height:1.18;letter-spacing:-.02em">{v}</span></div>' for i,v in enumerate(vr))
pagina("post-ma-6-kost",1080,1350,MINT,svg(f'<circle cx="980" cy="330" r="260" fill="#a9e7dc"/>'+r(72,452,936,790,"#a56a3a",36)+r(100,496,880,718,"#fff",14)+r(410,412,260,84,N,20)+f'<circle cx="540" cy="424" r="32" fill="{N}"/><circle cx="540" cy="424" r="13" fill="{MINT}"/>')
  +merk()+nr(6)+slot("titel","Titel",44,"Vraag dit vóór<br>je tekent.","left:72px;top:166px;font-size:104px")
  +f'<div class="abs" style="left:146px;width:790px;top:526px">{h}</div>'
  +svg(f'<g transform="translate(984 1010) rotate(24)"><rect x="-19" y="-190" width="38" height="270" rx="8" fill="{ROZE}"/><rect x="-19" y="-190" width="38" height="40" rx="8" fill="#c01f4c"/><path d="M-19 80h38l-19 52z" fill="#f0cfa0"/><path d="M-7 112h14l-7 20z" fill="{N}"/></g>')
  +'<p class="abs" style="left:72px;right:72px;bottom:36px;font-size:34px;letter-spacing:-.02em;font-weight:700">Geen duidelijk antwoord? Zoek verder. Ook als ik het ben.</p>')
# 7 — cta
pagina("post-ma-7-kost",1080,1350,OR,svg(f'<circle cx="820" cy="700" r="430" fill="#ffc977"/>'+r(0,1240,1080,110,"#f0cfa0")+r(0,1240,1080,16,"#d9ad72"))
  +merk()+nr(7)
  +f'<div class="abs" style="right:64px;top:330px;width:452px;height:938px;border-radius:62px;background:{N};padding:16px;transform:rotate(3deg);box-shadow:0 40px 60px -20px rgba(90,50,0,.45)"><div style="width:100%;height:100%;border-radius:48px;overflow:hidden;background:#fff;position:relative"><img src="img/blog-kost-gsm.jpg" alt="" style="width:100%;display:block"><i style="position:absolute;left:0;right:0;bottom:0;height:56px;background:#fff"></i></div></div>'
  +slot("titel","Titel",60,"Offertes<br>aan het<br>vergelijken?","left:72px;top:190px;font-size:80px")
  +f'<div class="abs" style="left:72px;top:520px;width:430px"><div style="display:inline-flex;align-items:center;gap:18px;background:{N};color:#fff;border-radius:22px;padding:24px 32px;font-size:44px;font-weight:800"><svg width="36" height="46" viewBox="0 0 36 46"><path d="M4 4h28v38L18 30 4 42z" fill="{OR}"/></svg>Bewaar dit.</div><p class="s" style="margin-top:44px;font-size:40px">Zoekt er iemand rond jou een website? Stuur het door.</p><p class="s" style="margin-top:36px;font-size:36px">Het hele antwoord staat op mijn blog.<br><b>Link in bio, onder Atelier.</b></p></div>')

# story — aanmelden De verbouwing
def venster(oud):
    a=("#c4d1da","#9fb0bd","#8496a5") if oud else ("#fff","#ffe1e7",N)
    s=r(0,0,860,560,a[0],26)
    s+=f'<path d="M0 26a26 26 0 0 1 26-26h808a26 26 0 0 1 26 26v44H0z" fill="{a[1]}"/>'+"".join(f'<circle cx="{38+i*34}" cy="35" r="10" fill="{c}"/>' for i,c in enumerate((a[2],)*3 if oud else (ROZE,OR,"#14b8a6")))
    if oud: s+=r(40,104,400,34,a[2],4)+"".join(r(40,160+i*26,w,12,a[2],3,'opacity=".75"') for i,w in enumerate((780,740,770,690,755,720)))+r(40,340,230,180,a[1],4)+r(300,340,230,180,a[1],4)+r(560,340,260,180,a[1],4)
    else: s+=r(30,96,800,270,"#ffe1e7",20)+r(70,134,250,44,N,8)+r(70,192,190,44,N,8)+r(70,272,170,56,ROZE,28)+f'<circle cx="690" cy="176" r="50" fill="{OR}"/><path d="M430 366q130-170 214-84 66-72 156 84z" fill="{N}"/>'+r(30,390,250,140,OR,18)+r(305,390,250,140,N,18)+r(580,390,250,140,"#14b8a6",18)
    return s
st=f'<circle cx="960" cy="330" r="330" fill="#ffc4d0"/><circle cx="60" cy="1450" r="300" fill="#ffc4d0"/>'
st+='<g transform="translate(140 824) scale(.93)"><defs><clipPath id="k"><path d="M430 -10L870 -10V570H330L372 470L352 380L398 290L372 190L420 90Z"/></clipPath></defs>'
st+=f'<rect x="10" y="24" width="860" height="560" rx="26" fill="{N}" opacity=".16"/>'+venster(True)+f'<g clip-path="url(#k)">{venster(False)}</g>'
st+=f'<g transform="translate(398 250) rotate(-8)"><rect x="-150" y="-46" width="150" height="92" rx="22" fill="{OR}"/><rect x="-150" y="-46" width="150" height="26" rx="13" fill="#ffd38c"/><path d="M0 0h34v120h-110v46" fill="none" stroke="{N}" stroke-width="13" stroke-linejoin="round"/><rect x="-95" y="160" width="38" height="150" rx="16" fill="{ROZE}"/></g></g>'
pagina("story-za-lijst",1080,1920,LR,svg(st,1080,1920)
  +merk(80,262)+slot("titel","Titel",40,"Zet jouw zaak<br>op de lijst.","left:80px;top:350px;font-size:124px")
  +slot("tekst","Tekst",120,"Om de twee weken kies ik één zaak en teken ik haar homepage opnieuw. Je krijgt het ontwerp en de uitleg. <b>Gratis.</b>","left:80px;width:900px;top:624px;font-size:44px;line-height:1.26","s","p")
  +'<div class="sticker-slot abs" style="left:240px;top:1400px;width:600px;height:110px"></div>'
  +'<p class="abs s" style="left:0;right:0;text-align:center;top:1526px;font-size:36px">Ik toon niets zonder jouw akkoord.</p>')

# post — twee QR-codes
vc="BEGIN:VCARD\nVERSION:3.0\nN:;Studio Akke;;;\nFN:Studio Akke\nTEL:+32490397544\nEMAIL:info@studioakke.com\nEND:VCARD"
url="https://studioakke.com/atelier/hoe-nomadix-een-film-werd?utm_source=instagram&utm_medium=social&utm_campaign=studioakke-20270103&utm_content=voor-na"
def qr(data,x,y,maat,c):
    q=segno.make(data,error="l",micro=False,boost_error=False); m=[list(z) for z in q.matrix]; n=len(m); p=maat/n
    d="".join(f"M{x+j*p:.2f} {y+i*p:.2f}h{p+.3:.2f}v{p+.3:.2f}h-{p+.3:.2f}z" for i in range(n) for j in range(n) if m[i][j])
    return f'<path d="{d}" fill="{c}"/>'
snij=lambda x,y,w,h:"".join(f'<path d="M{a} {b}h{dx}M{a2} {b2}v{dy}" stroke="{N}" stroke-width="3"/>' for a,b,dx,a2,b2,dy in ((x-46,y,32,x,y-46,32),(x+w+14,y,32,x+w,y-46,32),(x-46,y+h,32,x,y+h+14,32),(x+w+14,y+h,32,x+w,y+h+14,32)))
def kaart(x,y,bg,data): return snij(x,y,920,420)+f'<rect x="{x+8}" y="{y+16}" width="920" height="420" rx="6" fill="{N}" opacity=".18"/>'+r(x,y,920,420,bg,6)+r(x+32,y+32,356,356,"#fff",18)+qr(data,x+52,y+52,316,N)
b=r(0,0,1080,1350,"#f3efe6")+"".join(r(780+i*46,60,38,38,c) for i,c in enumerate(("#00a4e4","#ec008c","#ffe600",N,ROZE)))
b+=kaart(80,376,LR,vc)+kaart(80,856,MINT,url)
b+=f'<g transform="translate(916 742) rotate(-12)"><rect x="-112" y="-40" width="224" height="80" rx="12" fill="none" stroke="{ROZE}" stroke-width="8"/><text y="17" text-anchor="middle" font-family="Manrope" font-weight="800" font-size="46" letter-spacing="2" fill="{ROZE}">VAST</text></g>'
pagina("post-zo-qr",1080,1350,"#f3efe6",svg(b)+merk(80,52)
  +slot("titel","Titel",60,"Deze QR-code kan je<br>nooit meer aanpassen.","left:80px;top:142px;font-size:86px")
  +slot("vast","Kaart 1",90,"Er zitten enkel contactgegevens in. Nieuw nummer? Nieuwe kaartjes.","left:500px;top:424px;width:460px;font-size:42px;line-height:1.24","s","p")
  +slot("wel","Kaart 2 titel",20,"Deze ook niet.","left:500px;top:888px;font-size:66px")
  +slot("vrij","Kaart 2",110,"Maar hij gaat naar je eigen adres. Wat daar staat, pas je aan wanneer je wil.","left:500px;top:976px;width:470px;font-size:42px;line-height:1.24","s","p")
  +'<p class="abs" style="left:500px;top:1208px;font-size:34px;letter-spacing:-.02em;font-weight:800;color:#0b6b73">Scan hem maar eens.</p>')
