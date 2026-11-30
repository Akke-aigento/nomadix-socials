# FILM-LESSEN: wat we leerden (elke film leest dit eerst, elke feedback van Akke komt hier bij)

Vorm: datum · wat misging · regel die het voorkomt. Een regel die hier staat, is verplicht.

## Beeld
- 22-11 · gezichten en baarden drijven weg in een shot · altijd castblad + expressieblad als referentie, begin- én eindbeeld per shot.
- 22-11 · dubbele armleuning in vliegtuig · elke shot per frame nakijken, fout stuk wegknippen.
- 23-11 · wekkerwijzers draaien, deken vervormt · statische scènes (slapen, wachten) als stilstaand beeld met trage zoom, niet via Veo.
- 23-11 · bloemen wisselen van hand, trein vervormt, borden en mensen duiken op (Akke: "veel AI-fouten") · geen Veo bij voorwerpen die van hand wisselen, treinen, mensenmassa's, lange wandelingen; controle aan 6 beelden/s + tweede blik (FILM.md §5b).

## Geluid en stem
- 22-11 · Veo-stem klonk als echo/alien en brabbelde · Veo-geluid met spraak altijd op 0, vaste ElevenLabs-stemmen (CAST.md).
- 22-11 · sting na de reel trok op niets · geen sting.
- 23-11 · eerste aanroep van een nieuwe stem parallel → 409 · nieuwe stem eerst alleen.
- 23-11 · mondjes praten veel langer dan de zin (Pub crawl) · in de Veo-prompt de EXACTE zin laten zeggen (zelfde lengte), de andere persoon "lips closed, listening"; daarna spraakherkenning op de Veo-audio: onze stem start waar Veo start, en het stuk wordt geknipt waar Veo stopt. Personage dat niet spreekt: mond dicht in de prompt.

## Efficiëntie
- Hergebruik: goedgekeurde begin- en eindbeelden en achtergronden blijven per merk staan (`films/<film>/keyframes`), nieuwe films starten daarvan.
- Kosten per goedgekeurde film en aantal afgekeurde shots noteer je onderaan; doel: elke maand minder afgekeurde shots.

## Logboek
| Datum | Film | Shots gemaakt | Afgekeurd/geknipt | Credits |
|---|---|---|---|---|
| 22-11 | Loveke Final call | 9 | 4 | ±300 |
| 22-11 | Loveke Pub crawl | 5 | 2 | ±250 |
| 23-11 | VanXcel Sandy 1 | 2 | 0 | 94 |

## 23-11 — Final call 3D (lab, Veo 3.1)
- Merklogo op kleding vervormt zodra handen bewegen ("Loreke") · logo nooit door AI laten tekenen in beweging: kledingstuk zonder logo genereren en het echte logo als overlay (tracking) of enkel in stilstaande shots.
- Kostuum verschilt per beginbeeld (lange broek vs. cargoshort) · één vast kostuumblad per film; elk beginbeeld krijgt het kostuumblad als referentie en wordt naast elkaar gecontroleerd vóór de video's.
- Telefoon verdwijnt uit handen (2× in vliegtuigshot) · bij telefoon-shots ≤ 2 s gebruiken of het scherm als close-up inzetten.
- Veo laat eigen dialoog in sfeershots horen (ook op volume 0,2 hoorbaar) · shot met vervangen stem: volume 0.
- Reacties vóór de oorzaak (zij straalt vóór zijn antwoord) · montage volgt oorzaak → reactie.
- ElevenLabs leest regie-aanwijzingen tussen haakjes voor · geen regie in de tekst; via voice_settings (stability laag, speed 0,85).
- Eindkaart dipte via grijs · gefixt in Film.tsx (achtergrond vol, enkel tekst fadet).
- Tekstbubbels nooit over het merklogo op kleding: `msgTop` zo zetten dat de bubbel onder het logo zit (Final call: 1450).
- Wie praat, moet in beeld zijn met zichtbare mond. Een gezicht tegen een borst = geen lipsync = jury-aftrek.
- Knip een shot af vóór een prop-drift (telefoon wisselt model of kleur): liever 0,5 s korter dan een AI-fout.
- Vertel de jury expliciet welke regels tekstbubbels zijn; anders verwachten ze stem.
- Eén personage, één referentie: elk keyframe van hetzelfde personage krijgt hetzelfde castbeeld mee (Nastya-gezicht uit k5), anders verschuiven ogen, sproeten en leeftijd tussen shots.
- Tekst in de Instagram-safe-zone (niet onder ±75 % hoogte) én niet over gezichten of logo's: bubbelhoogte per bericht zetten (`top` per lijn), niet één vaste hoogte.
- Chatperspectief: in het shot van de afzender staat het bericht rechts/oranje (verstuurd), in het shot van de ontvanger links/wit.
- Geen sprekerlabels: te klein op een gsm.
- Eindkaart minstens 2 s; muziek zonder fade-in, zodat frame 0 geluid heeft.
- (Ingetrokken: de blur was niet de oorzaak van de knipperende pil, zie stapelregel hieronder.)
- Ondertitels en pings op de gemeten stemmomenten zetten (RMS per 0,1 s van het shot), niet op Whisper-tijden: Whisper zat 0,3–0,6 s te vroeg.
- In een gestileerde 3D-stijl oogt een vrouw al snel kinderlijk (grote ogen, klein). Altijd "adult, about 30", volwassen proporties en lengte tot zijn kin; de jury controleert "leest het koppel als twee volwassenen".
- Eindkaart-pil "knipperde" niet door blur maar door stapeling: een absoluut gepositioneerde achtergrond-Img wordt over gewone tekst geschilderd; alleen tekst met een transform bleef zichtbaar. Tekstlagen boven een absolute achtergrond krijgen altijd `position: relative; zIndex: 1`. Controle: verzadiging per frame meten op de pil (signalstats), niet op een 3–5 fps-blad.
- Dode tijd vóór een gebeurtenis maximaal ±0,7 s na een cut; alle gesproken ondertitels op één vaste hoogte.
