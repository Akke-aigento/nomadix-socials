# Het tasje — SellQo-personage en decor (TASJE-1, 22-12-2026)

Goedgekeurd door Akke op 22-12-2026 ("Hier bouwen we op"). Alles is code (SVG): geen beeldmodel, geen kost per beeld, elke tekst en taal in één regel aan te passen.

| Bestand | Wat |
| --- | --- |
| `scene.js` | Decor (winkel met kassa links, rek in het midden, webshop rechts), props (`mug`, `vase`, `fold`, `plant`) en het personage `bagSVG({x,y,s,sq,rot,hl,hr,blink,look,happy,tail})` |
| `sfx/` | pop, ding, klik, bons, zwiep (zelf gesynthetiseerd, vrij te gebruiken) voor `reel.mjs --sfx` |
| `../../weeks/2026-12-28/reel-winkel/index.html` | Voorbeeldreel (10,3 s, 5 scènes op de beat) |
| `../../blog/cover-winkel.html` | Voorbeeldcover 16:9, tekstloos |

## Regels
1. **Het logo blijft de PNG.** Het tasje met ogen, armen en benen is een personage, nooit een vervanging van het logo. In elke reel staat het echte logo (`logo-navy.png` / `logo-white.png`) op de eindkaart.
2. **Altijd hetzelfde tasje**: vorm, kantel, gezicht en kleuren uit `bagSVG`. Geen nieuwe versie tekenen en geen beeldmodel erop loslaten. Nieuwe pose = andere parameters.
3. **Oorzaak vóór gevolg**: eerst de bestelling of betaling, dan beweegt het product, dan verandert de teller.
4. **Blogcovers tekstloos** (werken in elke taal), 16:9. Reels: titels tussen y 230 en 560, teller vanaf y 1490, niets belangrijks daaronder.
5. **Schermen zijn schematisch** (geen leesbare nep-UI). Wil je een echte functie tonen, neem een echte schermopname.
6. Nieuw decor (pizzeria, event) = nieuw bestand naast `scene.js`, zelfde kleuren en hetzelfde tasje.
7. Wissel af (`shared/VARIATIE.md`): hoogstens één tasje-item per week.

## Renderen
Cover: `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`, viewport 1920x1080, deviceScaleFactor 1,4334, JPEG kwaliteit 90 (±0,35 MB).
Reel (vanuit de repo-root, <1 minuut):
```
T=brands/sellqo/templates/tasje/sfx
node shared/reel.mjs brands/sellqo/weeks/2026-12-28/reel-winkel/index.html out/sellqo/2026-12-28/reel-winkel \
  --music brands/sellqo/music/vrolijk-open-voor-zaken.mp3 --music-start 0 \
  --sfx $T/bons.wav@0.42@0.8 --sfx $T/pop.wav@1.05@0.5 --sfx $T/zwiep.wav@1.55@0.6 --sfx $T/ding.wav@2.48@0.7 \
  --sfx $T/klik.wav@4.63@0.7 --sfx $T/pop.wav@4.8@0.6 --sfx $T/zwiep.wav@4.85@0.5 --sfx $T/bons.wav@5.38@0.8 \
  --sfx $T/pop.wav@6.8@0.5 --sfx $T/pop.wav@6.94@0.5 --sfx $T/zwiep.wav@8.15@0.6
```
