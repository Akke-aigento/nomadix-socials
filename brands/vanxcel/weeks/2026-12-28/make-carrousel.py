# Bouwt de 8 slides (één sjabloon, 'field notes': foto, routekaartje en echte coördinaten uit media.json, afgerond op 0,01°).
import json,os
D=os.path.dirname(os.path.abspath(__file__));L={x['id'][-4:]:x for x in json.load(open(D+'/../../media.json'))['items']}
R=['0787','0793','0802','0804','0811','0815','0825']  # route in rijvolgorde
S=[('0811','','There\'s a forest<br><b>in this lake.</b>','Two days in south-east Kazakhstan.\nNone of it flat.','50% 40%','cover'),
('0787','Day 74','It starts with<br><b>a river.</b>','Green along the water, bare rock above it.','50% 50%',''),
('0793','Day 74','Then a<br><b>red canyon.</b>','Layers of red rock, with a gap cut right through.','50% 60%',''),
('0802','Day 74','Dark skies.<br><b>Then this.</b>','A dirt track with a rainbow over it.','50% 60%',''),
('0804','Day 74','The gravel<br><b>starts climbing.</b>','Same day. Now with mountains.','50% 45%',''),
('0815','Day 75','Yurts at the edge<br>of the <b>forest.</b>','Right by the lake from the first slide.','50% 70%',''),
('0825','Day 75','And one more<br><b>gorge.</b>','White water, far below.','50% 55%',''),
('0812','Save the coordinates','Put it on<br>the <b>2027 list.</b>','Send this to whoever picks the route.','50% 60%','cta')]
pts=[(L[i]['lon'],L[i]['lat']) for i in R];x0=min(p[0] for p in pts);x1=max(p[0] for p in pts);y0=min(p[1] for p in pts);y1=max(p[1] for p in pts)
P=[(24+(a-x0)/(x1-x0)*182,24+(y1-b)/(y1-y0)*140) for a,b in pts]
def inset(cur):  # 0812 = zelfde meer als 0811
    line=' '.join(f'{a:.0f},{b:.0f}' for a,b in P);o=f'<svg class="map" viewBox="0 0 230 188"><polyline points="{line}"/>'
    for i,(a,b) in zip(R,P):
        if i!=cur:o+=f'<circle cx="{a:.0f}" cy="{b:.0f}" r="5"/>'
    if cur=='0812':cur='0811'
    if cur in R:
        a,b=P[R.index(cur)];o+=f'<circle class="h" cx="{a:.0f}" cy="{b:.0f}" r="17"/><circle class="c" cx="{a:.0f}" cy="{b:.0f}" r="9"/>'
    return o+'</svg>'
for n,(i,k,t,b,pos,cls) in enumerate(S,1):
    m=L[i];co=f"{m['lat']:.2f}° N &nbsp; {m['lon']:.2f}° E"
    top='' if cls=='cover' else (f'<div class="day">{k}</div>')
    extra='<div class="sw">Swipe</div>' if cls=='cover' else ''
    ph=m['id']
    html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="nx-size" content="1080x1350"><link rel="stylesheet" href="../../brand.css"><link rel="stylesheet" href="carrousel.css"></head><body class="{cls}">
<img class="photo" src="../../media/{ph}.jpg" style="object-position:{pos}"><div class="sh"></div>
<div class="fr"></div><div class="tx">{top}<h1 data-slot="title" data-label="Titel" data-max="60">{t}</h1><p data-slot="body" data-label="Tekst" data-max="110">{b}</p>
</div>
<div class="ft">{inset(i)}<div class="co"><span>{co}</span></div>{extra or f'<em>{n}/8</em>'}</div></body></html>'''
    open(f'{D}/carrousel-ma-{n}.html','w').write(html)
