# FILMLAB — experimenten (stijl × model × aanpak)

Doel (Akke 23-11): ontdekken hoever AI-video kan gaan en een systeem bouwen dat elke film beter maakt. Elk experiment: één vaste testscène, meerdere modellen/stijlen, de jury (JURY.md) scoort, winnaars worden recepten.

## Modellen via imgeditor (`ie_video`, kosten 23-11)
| Model | id | Kosten | Duur | Beeld als start | Bijzonder |
|---|---|---|---|---|---|
| Veo 3.1 Fast | veo-3.1-fast | 35 (8 s 1080p) | 8 | image_url e.a. | volgt startbeeld slecht, gezichten drijven (lab 23-11) |
| Veo 3.1 | veo-3.1 | 120 (4 s 720p) · 180 (6 s 720p) · 260 (8 s 1080p) | 4/6/8 | image_url e.a. | stabiel, zegt exact de dialoog |
| Seedance 1.5 Pro | seedance-1.5 | 50 (4 s 720p) · 95 (8 s 720p) | 4/8/12 | image_url e.a. | verzint extra dialoog (lab 23-11) |
| Seedance 2.5 | seedance-2.5 | 120 (4 s 480p) · 175 (6 s 480p) · 330 (5 s 720p) · 935 (8 s 1080p) | 4–30 | NIET via image_url: geef `first_frame_image`/`image`/`reference_image_urls` mee (anders negeert hij het startbeeld) | audio-referentie (`reference_audio_urls`, 2–30 s) werkt: zegt de zin met onze stem; tot 30 beeld- en 10 audioreferenties |
| MiniMax H3 | minimax-h3 | 130 (6 s 768p) | 4–15 | idem Seedance 2.5 (omni) | resolutie 768p/2k |
| Kling O3 Pro | kling-o3-pro | 340 (5 s 720p) | 5/10 | alleen image_url (omni-velden → fout) | |
| Kling O3 | kling-o3-std | 270 (5 s 720p) | 5/10 | | |

- `name` mag geen punt bevatten (`hug-veo31`, niet `hug-veo-3.1`).
- Kosten vooraf: `ie_cost` met `{type:'video', model_id, duration, resolution, generate_audio}`.

## Stijlen (beginbeelden met nano-banana-pro + castblad)
comic (huidige strip) · real (filmisch fotorealistisch) · 3d (animatiefilm) · paint (geschilderd).
**Realistisch = enkel voor fictieve personages** (Akke 23-11: "wij zijn dat niet"). Akke en Nastya altijd getekend, 3D of geschilderd, nooit realistisch. Realistische stijl wel voor verzonnen personages bij elk merk (bv. SellQo-winkeliers, VanXcel-reizigers), omdat het daar niet uitmaakt op wie ze lijken.

## Experiment 1 — perron "You came!" (23-11)
Beelden: `social-media/loveke/lab/perron-<stijl>.jpg`, clips `perron-<stijl>-<model>.mp4`. Juryscores: zie FILM-SCORES.csv.

### Uitslag experiment 1 (jury, 23-11)
Winnaar: **3D + Veo 3.1 = 8,4** (enige boven de poort). Real: Veo 3.1 en Seedance 2.5 7,4 · comic: Seedance 2.5 7,2 / Veo 3.1 7,0 · paint: Veo 3.1 7,2. Kling 3,8–4,6, Seedance 1.5 4,4–6,0.

Recept-regels:
1. Seedance 1.5 verzint altijd extra tekst → alleen zonder eigen audio gebruiken, stem en geluid apart.
2. Kling O3 Pro: geen audio, verdubbelt voorwerpen → niet voor overdrachten.
3. MiniMax H3: 1–2 s bevroren bij de start → eerste seconde wegknippen of een startactie geven.
4. Seedance 2.5: herkadreert, 480p → voor emotie en knuffels, daarna upscalen.
5. Veo 3.1: betrouwbaarste audio (exact de zin + ruimte); man laat voorwerpen niet los → prompt "he lets go, she holds it alone".
6. Knuffel met voorwerp: voorwerp achter de rug van de ander houden (anders geklemd of opgeslokt).
7. Startbeeld = rustpositie: personages volledig in de scène (niet met een voet in de trein).

### Experiment 2 — zelfde scène, Veo 3.1, prompt met de recept-regels (23-11)
Verandering: één variabele, de prompt ("he lets go, she holds it alone", rozen achter zijn rug, start volledig op het perron).
- comic en 3d: overdracht klopt, rozen blijven heel achter zijn rug, enkel "You came!". Probleem uit exp. 1 opgelost.
- real: overdracht klopt, maar extra "Yes?" en mensen die achteraan opduiken → bij realistisch: "empty platform, nobody else" in de prompt.
Les: recept-regels werken; de prompt is even belangrijk als het model.

## Kosten: imgeditor vs rechtstreeks (onderzoek 23-11)
imgeditor-credit ≈ $0.022–0.06 (abonnementen; packs niet gepubliceerd). Per shot van 6 s:
| Model | imgeditor | Rechtstreeks |
|---|---|---|
| Veo 3.1 720p met audio | 180 cr ≈ $4,0–4,4 | Gemini API $0,40/s → $2,40 |
| Veo 3.1 Fast 720p | ±26 cr ≈ $0,60 | Gemini API $0,10/s → $0,60 |
| Veo 3.1 Lite 720p | n.v.t. | Gemini API $0,05/s → $0,30 |
| Seedance 2.5 480p | 175 cr ≈ $4,0 | Replicate/OpenRouter $0,1028/s → $0,62 |
Conclusie: voor de topmodellen is imgeditor 2–6× duurder. Plan: (1) Watchtower-route naar Gemini API (Veo) en Replicate of OpenRouter (Seedance), sleutel door Akke; (2) trapsgewijs: varianten eerst goedkoop (Lite/Fast/480p-draft), jury kiest, enkel de winnaar in topkwaliteit; (3) kost per goedgekeurde seconde bijhouden in FILM-SCORES.

## Update 30-11: Google rechtstreeks
- Veo 3.1 (preview) is op de Gemini API **uitgeschakeld sinds 22-10-2026**; opvolger is **Gemini Omni Flash** (Interactions API, `POST /v1beta/interactions`). Omni 1.2 Flash (GA 5-11): 3–15 s, eigen audio, beeld- en video-input, begin- en eindbeeld, video bewerken in gesprek; ±$0,07/s op 720p, $0,03/s op 360p (versie 1.1). Geen gratis laag.
- Facturatie: Default Gemini Project (sleutel "Gemini API Key - Watchtower") hangt sinds 30-11 aan factureringsaccount 01133C-F804F0-E9A205 (info@sellqo.app, Nomadix), Tier 1. Het oude account 0130CD-… is gesloten.
- Watchtower-route: `gm_video` (body wordt doorgegeven, `{type:'image', url}` wordt automatisch base64; `background:true`), `gm_status` (slaat video op als social-media/<name>.mp4), `gm_models`. Secret: `GEMINI_API_KEY`.
- Strategie: drafts op 360p (±$0,03/s) laten jureren, winnaar op 720p/1080p; video-bewerking gebruiken om een AI-fout te herstellen i.p.v. opnieuw te genereren.
- **Eerste test 30-11 (route werkt):** `gemini-omni-1.2-flash`, 360p, 9:16, beginbeeld k3-gate-v2 (3D). Resultaat 10 s (standaardduur; veld voor duur nog uitzoeken), personage, kleren, rugzak en achtergrond blijven stabiel, zegt "Made it." op 5,6 s + lachen. 19.310 output-tokens ≈ $0,23. Modellen beschikbaar: gemini-omni-flash-preview, -1.1-flash, -1.2-flash.

### Omni-iteratie Final call (30-11)
- Deur-shot met zichtbare lippen: 4 van 5 generaties op hetzelfde beeld gaven `failed` zonder uitleg (geen video, geen tekst). Lukte wel: korte, neutrale prompt ("looks up… says softly… her mouth moves clearly… the man stays quiet"). Zinnen als "whispers sleepily", "rests his cheek on her head", "tightens her arms" lijken de filter te raken. Regel: bij een failed eerst de prompt neutraler maken, niet het beeld.
- Een kale tekstprompt (papieren bootje, 360p) slaagde meteen: de API en de facturatie werken.
- Kost: ±5 × 4 s 720p ≈ $1,40 aan deur-pogingen; failed generaties lijken niet aangerekend (verbruik in AI Studio natrekken).

### Castblad-first (30-11, Final call v5)
- Oorzaak van het plafond op 6,8: elk beginbeeld apart gemaakt, dus Nastya, hoodieprint en rugzak verschillen per shot.
- Nieuwe vaste volgorde: (1) castblad per personage met nano-banana-pro (front, 3/4, rug, portret; 16:9; 6 credits), (2) elk beginbeeld = oud beeld als compositie + castblad(en) als referentie, (3) Omni 720p 4 s, 2 varianten per shot, (4) 6 fps-QC, (5) jury.
- Valkuilen: wie in de prompt beschreven wordt, verschijnt in beeld. Shots met één personage krijgen enkel dat castblad en "he is the only person". Een castblad met "young woman" werd geweigerd (CONTENT_FILTERED); "adult woman of about 28" met volwassen proporties werkt en oogt beter.
- Kost Final call v5: 2+2 castbladen + 16 beginbeelden ≈ 100 credits, 10 Omni-shots 720p ≈ $2,80.
- Film.tsx: `top` per bericht, `bottom` per ondertitel, `instant` voor een bubbel die over een cut doorloopt, `end.bg` (stilstaand laatste beeld achter de eindkaart, met fade en blur).

### Plafond Final call (30-11, v3–v7 tussen 6,3 en 6,8)
- Montage, geluid en tekst zijn nu technisch in orde (loudness, lipsync, onset-timing, pings, eindkaart).
- Wat blijft terugkomen bij elke onafhankelijke jury:
  1. In de Pixar-achtige 3D-stijl leest Nastya als tiener naast een bodybuilder-Akke. Dat is een stijlprobleem, niet op te lossen met prompts op losse beelden.
  2. Hook: de eerste seconde is een stille knuffel.
  3. Payoff: "Made it!" in een lege hal, zonder gate of deur.
- Volgende proef (v9): nieuwe stijl met volwassen proporties (painterly 3D of semi-realistisch geanimeerd, Arcane-achtig), Akke slanker. Cold open op het rennen of de omroep. Payoff aan de vliegtuigdeur die achter hem sluit. Kostenraming ±$4 Omni en ±80 credits.
- Omni-shots kunnen interne sprongetjes bevatten: altijd scènedetectie (`select='gt(scene,0.08)'`) op de eindmontage en vóór de sprong knippen.

### Stijl 2 gekozen (30-11, 23u)
- Akke kiest stijl 2: getekende animatiefilm, warm, zachte lijnen, aansluitend bij de Loveke-strip. Castbladen: storage `loveke/films/s2/cast-nastya-2.jpg` en `cast-akke-1.jpg` (Akke in zwart T-shirt, slank).
- Nieuw scenario Final call: (1) cold open, hij sprint, omroep "Final call." (2) flashback gang "One more minute..." (3) hij stapt net op tijd het vliegtuig in, "Made it!" (4) Nastya in bed stuurt "Was it worth it?" (5) hij antwoordt "Every second." (6) eindkaart.
- Beginbeelden: `loveke/films/s2/k1-2, k2-1, k3-1, k4-1, k5-2.jpg`. Kwaliteit op stills al duidelijk boven de 3D-versie.
- Omni-generaties van 23u15 faalden allemaal, ook een kale tekstprompt: tegoed of quotum bij Google. `gm_status` geeft geen foutreden door; die moet erbij.
- `filmqc.py`: vaste technische check vóór de jury (loudness, sprongen tegenover geplande cuts, stem tegenover ondertitel, stilte bij de start, zwart eindframe). Getest op v8: groen.

### Stijlkeuzes merken (Akke, 30-11 23u36–23u38)
- VanXcel: stijl 1 (geschilderd 2D). Castblad Sandy: storage `loveke/films/stijltest-merken/vanxcel-cast-sandy.jpg`.
- SellQo: stijl 1 (plat 2D, vette lijnen). Bestaand castblad `brands/sellqo/films/characters/winkeliers-sheet.jpg`.
- Studio Akke: stijl 2 (platte vector-explainer). Castblad Akke: `stijltest-merken/studio-akke-cast.jpg`.
- Fonske: stijl 4, retroposter (zeefdruk 70s, oranje/mosterd/crème/bruin), gekozen door Akke 30-11 23u48. Castblad: `stijltest-merken/fonske-cast-retro.jpg`.
- TikTok Loveke: Engels.

### Nacht 30-11 → 1-12: klaar voor de videorun van 09:03
- Stills klaar: Final call stijl 2 (5), Loveke TikTok afl. 1–7 (21), pilots VanXcel/SellQo/Studio Akke/Fonske (12).
- Videorun 1 dec (max 40): Final call 5 + afl. 1–5 15 + pilots 12 = 32, 8 in reserve voor herkansingen. Afl. 6–7 overmorgen.
- imgeditor-saldo na de nacht: ±50 credits. Bijkopen nodig voor volgende reeksen.

### Videorun 1 dec (09:03)
- 37 Omni-shots (32 + 5 herkansingen), 37 van 40 per dag. De 5 mislukte zaten allemaal in de derde batch: drie batches van 8 binnen ±2 min overschrijdt de 8/min-limiet bij Google, ook al worden ze aanvaard. Regel: 1 batch van max 8 per 70 s, en altijd status nakijken.
- Klaar: Final call stijl 2 (v2, 11 s), TikTok reeks 1 afl. 1–5, pilots VanXcel, SellQo, Studio Akke, Fonske. Bouwscript `shared/remotion/build_episode.py` (props, render, pings, loudnorm + limiter, filmqc, contactblad).
- Jury Final call stijl 2 v1: beeld 7, geluid 6, verhaal 6 (gem. 6,3). In v2 opgelost: chronologische volgorde, dode stukken eruit (13,7 naar 11 s), eindkaart onderaan, luidere pings, ondertitels op één hoogte. Blijft: Akke's haar en gezicht verschillen per shot (stijl 2 is nog niet strak genoeg voor hem; het castblad sterker herhalen).
- `filmqc.py`: scènewissels onder 0,2 worden een waarschuwing (zooms); de stemdetectie geeft vals alarm als de muziek meteen bij de start inzet. Bij twijfel Whisper met woordtijden (`language='nl'`) op de eindmontage.
- Loudness: met luide pings haalt lineaire loudnorm −14 niet. Daarom een limiter met oversampling erna en een dynamische fallback in build_episode.py.
- Omni spreekt Nederlands correct ("Laadt jouw website ook zo traag?", "Ik maak hem snel.").

### Beslissing 1 dec (Akke): alles via Google, langere afleveringen
- Beelden voortaan rechtstreeks via Gemini: Watchtower-actie `gm_image` (commit 590e836, Akke moet publiceren). Standaard `gemini-3-pro-image` (Nano Banana Pro, ±$0,134 per 2K-beeld); goedkoper `gemini-nano-banana-2.1`. imgeditor wordt niet meer bijgekocht.
- Afleveringen zijn te kort (±10 s). Omni kan tot 15 s per shot en de daglimiet telt verzoeken, geen seconden. Nieuw formaat: 30–45 s per aflevering, 4–5 shots van 6–10 s, meer dialoog. ±$3 per aflevering.
- Akke (1 dec, 09u52): korte versies van ±10 s worden niet gebruikt. Doel: afleveringen van 1–2 minuten, opbouwend en spannend. Per aflevering ±10 shots van 8–10 s, ±$7 (video + beelden). Max ±3–4 afleveringen per dag binnen de Tier 1-limiet (40 video's). Nieuw probleem: vaste stem per personage over meerdere shots, zie e01-barefoot.md.

### Videorun 2 dec: lang formaat afl. 1 "Barefoot" + afl. 2 "Becherovka at noon"
- 21 Omni-shots in 3 batches (8, 8, 5) met 75 s tussenruimte: 21/21 gelukt. Daarna 3 herkansingen (Nastya-close-ups volwassener, treinshot met Nastya erbij). 24 van 40 vandaag.
- Omni improviseert extra zinnen en personages ("Nastya, don't worry, it's just me", "I'm Aki", "Here they are", een vreemd koppel achter de deur, een vreemde vrouw in de trein). Regel: elke shot transcriberen (faster-whisper) + contactblad, en in de montage wegknippen. Bruikbaar per shot: meestal 3–6 s van de 6–10.
- Spraakinzet: whisper-starttijden liggen 0,3–0,8 s te vroeg. Energie-inzet (bed + 15 dB) gebruiken; ondertitel 0,3 s vóór de inzet.
- Stemproef A vs B: A (Omni spreekt zelf, vaste stemomschrijving in elke prompt) wint. B (ElevenLabs erover) heeft slechte lipsync (6 van 13 zinnen 1–1,5 s korter dan de mondbeweging) en verliest alle sfeergeluid. Toonhoogte A per personage blijft redelijk binnen bereik. Standaard voortaan: A.
- Montage: muziek (30 s) liep op in alle films; `Film.tsx` herhaalt de muziek nu (musicLoop, standaard aan). Shotgeluid krijgt een korte inzet (3 frames vanaf 30 %) en shots worden onderling gelijk getrokken (90e percentiel, max 1). build_episode.py corrigeert loudness nog eens als de limiter onder −14 drukt.
- Nastya-close-ups: castblad-referentie geeft een te jong poppengezicht (grote ogen, rode wangen). Beter: een al volwassen keyframe (e02-s04-v3) als gezichtsreferentie + "mature face, light blush only". Nog niet perfect.
- Lengte na montage: ±50 s per aflevering. Jury verhaal: niet samenvoegen, wel na 3 afleveringen een "full story"-compilatie van 1:30–2:00.
