# Reelwiel — elke reel voelt anders (REELS-3, Akke, 22-12-2026)

Akke: "dergelijke reels moeten mee in de trein" en "het is vooral belangrijk dat ze mooi gevarieerd zijn, dat het boeiend blijft". Dit bestand gaat voor bij alles over reels.

## 1. Hoeveel
- **2 reels per week** voor Loveke, VanXcel en SellQo: één gemaakt met code (§2, nr. 1–12) en één met echt beeld of een schermopname (nr. 13–15). Fonske en Studio Akke: 1 per week, om en om (Fonske 2 in een crawlweek).
- Het minimum van 4 items per merk blijft: 2 reels + 1 carrousel + 1 post of story. Bij 1 reel: + 1 carrousel + 1 post + 1 story.
- Staat er al een reel "op aanvraag" in die week, dan telt die mee als de code-reel. Maak enkel de andere.

## 2. Het wiel
| # | Vorm | Voorbeeld |
|---|---|---|
| 1 | Levende strip (Loveke, echte stripvakken) | loveke `weeks/2026-12-28/reel-meeste-moeite` |
| 2 | Personage-strip (tasje, SellQo) | `brands/sellqo/weeks/2027-01-18/reel-23u47` |
| 3 | A/B-proef: twee dezelfde, één gaat mis | `brands/vanxcel/weeks/2026-12-28/reel-fire-hazard` |
| 4 | Groepschat of berichten | `brands/fonske/weeks/2026-12-28/reel-groupchat` |
| 5 | Spraakbericht: golfvorm + ondertitels | nog te maken |
| 6 | Kaart of route die zich tekent | `brands/vanxcel/weeks/2026-12-28/reel-one-line` |
| 7 | Split-screen: hij/zij, zaal/keuken, vroeger/nu | nog te maken |
| 8 | 8-bit spelletje (levens, score, eindbaas) | nog te maken |
| 9 | Voorwerp vertelt (bonnetje, ticket, factuur, doos) | nog te maken |
| 10 | Typografie op de beat, geen beeld | nog te maken |
| 11 | Raad het / kies er één, antwoord op het einde | nog te maken |
| 12 | Eén lang shot, bijna geen tekst, geluid vertelt | nog te maken |
| 13 | Echte clips op de beat | `shared/remotion` |
| 14 | Schermopname van iets echts | `shared/remotion` |
| 15 | Foto's met een verhaal | `shared/remotion` |
| 16 | Exploded view: 3D-product gaat open en weer dicht | VanXcel-studio (Mac: Archief › VanXcel), eerst op 6-1-2027 |
| 17 | Uitpakken (unboxing): een doos gaat open, er komen echte schermen uit | `brands/sellqo/weeks/2026-12-28/reel-uitgepakt` |
| 18 | Samen spelen: opdracht aan twee kijkers, aftellen 3-2-1, wijs | loveke `weeks/2026-12-28/reel-wijs` |

Een nieuwe vorm bedenken mag altijd en is beter dan een oude herhalen. Zet hem dan in de tabel.

## 3. Harde regels voor afwisseling
1. **Zelfde vorm: pas na 3 weken opnieuw** bij hetzelfde merk. Een reeks ("23:47") komt dus hooguit één keer per 3 weken terug.
2. **Vergelijk met de vorige twee reels van het merk** op zes punten: vorm, hoofdkleur, muziekgenre, soort hook, tempo, einde. Minstens **vier van de zes** moeten anders zijn. Schrijf de zes in het log.
3. **Over de merken heen:** in één week nooit twee merken met dezelfde vorm.
4. **Het tasje hooguit in 1 op de 3 SellQo-reels.** De strip hooguit in 1 op de 2 Loveke-reels.
5. **Einde wisselen.** "Stuur dit naar …" hooguit om de andere reel. Wissel met een vraag, een knipoog, een lus die weer bij beeld 0 uitkomt, of gewoon het logo.
6. **Elke vierde reel is een gok:** een vorm die nog nooit gebruikt is.
7. Zien de drie laatste covers er naast elkaar uit als een reeks? Dan is de nieuwe te gewoon: ander idee.

Al ingepland met deze regels (code-reels): tasje 28-12, 20-1 en 11-2 · strip 29-12 en 26-1 · A/B-proef 29-12 en 20-1 · groepschat 30-12. De weken ertussen vragen dus een andere vorm.

## 4. Wat een goede reel doet
Eén idee · hook op beeld 0 in hooguit 7 woorden · een open vraag tot het einde · elke 2 s iets nieuws, op de beat · 10–17 s · een pointe, geen reclame · merk pas op de eindkaart · **eerst de oorzaak, dan het gevolg** · te volgen zonder geluid.

## 5. Hoe je ze maakt: `shared/animatie/`
Lees de README daar. HTML met `setT(t)` → `shared/reel.mjs` (stil) → eigen muziek met `synth.py` → `mux.sh`.
