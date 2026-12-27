# Animatie en muziek met code (REELS-3, 22-12-2026)

Geen beeldmodel, geen ElevenLabs, geen samples. Goedgekeurd door Akke op 22-12 ("PAKKEN BETER", over de eigen muziek).

| Bestand | Wat |
|---|---|
| `anim.js` | tijdfuncties: `p` (voortgang), `io`/`out`/`back` (easing), `bump`, `pop(id,t,start,eind,{x,y,s,r})` |
| `synth.py` | instrumenten: ukelele, pizzicato, marimba, speeldoos, gefluit, pad, bas, drums, riser, crash; `Song(bpm,tellen)` met galm en `pump` |
| `voorbeelden/componeer.py` | ukelelepop met treinritme · speeldoos en slaapliedje · synthwave |
| `voorbeelden/componeer2.py` | musettewals (accordeon) · late jazz (contrabas, vibrafoon, koper) · minimal techno · ska-fanfare |
| `mux.sh` | muziek + geluidjes onder de stille reel, -14 LUFS met begrenzer, zonder opnieuw te renderen |
| `sfx/` | pop, ding, klik, bons, zwiep |

## Volgorde
1. Schrijf eerst de scènes in **maten**: kies BPM, `maat = 4*60/BPM`, en leg elke knip op een maat of tel.
2. Bouw `index.html` met `<meta name="nx-reel" content="1080x1920" data-duration data-fps="30">` en `window.setT(t)`. Kijk naar 8 à 10 stills vóór de volle render.
3. `node shared/reel.mjs <index.html> <basis>` → `<basis>-stil.mp4`.
4. **Componeer op het verhaal:** de muziek verandert op elke knip (stilte vóór de klap, mineur bij pech, majeur bij de oplossing). Eindig precies op de laatste tel.
5. `bash shared/animatie/mux.sh <stil> <wav> <basis>-muziek.mp4 zwiep@2.0@0.3 …`
6. Meet: -14 LUFS (±1), piek onder 0 dBFS, bestand onder 9,5 MB.

## Muziek: ook hier afwisselen
Nooit hetzelfde genre als de vorige twee reels van dat merk. Al gebruikt: zie `voorbeelden/` en het log. Surfrock: loveke `reel-wijs/muziek.py`. Nog open: bossa, chiptune, drum and bass, a-capella-achtig (gefluit in lagen), klassieke strijkers, cowboy, lo-fi, disco, middeleeuwse luit.
Let op: controleer elke melodienoot tegen het akkoord eronder. Je kan het zelf niet horen; schrijf dus eenvoudige, zekere harmonie.
Een bibliotheeknummer (ElevenLabs, `MUZIEK.md`) blijft goed voor reels met echt beeld.

## In SellQo
`music_hint.track` = `{"title":"<titel>","source":"Eigen compositie (Nomadix)","license":"Eigen werk van Nomadix BV"}`. Status zoals elke reel met muziek in de MP4.

## Afspraken
- Titels tussen y 230 en 560, niets belangrijks onder y 1600.
- Tekst uit een Engelse strip vertaal je in het tekstvak zelf (Loveke = Nederlands).
- Loveke gebruikt een kopie van `anim.js` in `marketing/instagram/`.
