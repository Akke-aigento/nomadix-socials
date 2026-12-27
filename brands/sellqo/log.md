# SellQo Instagram — log

Wat er gepost is, per week (maandag). Lees dit vóór je een nieuwe week maakt: geen onderwerp, scène of changelog-item herhalen.

## Op aanvraag: reels REELS-3 (gemaakt 22-12)

| Dag + uur | Reel | Vorm (wiel) | Kleur · muziek · hook · tempo · einde | Bron |
| --- | --- | --- | --- | --- |
| wo 20/1 21:20 — laat op de avond, past bij "23:47" | "23:47. Je ligt in bed." Eén mok, twee keer verkocht | 2 personage-strip | koraal · speeldoos en pizzicato, 104 BPM · verhaal · rustig dan schrik · stuur naar | landing: één voorraad webshop + kassa |
| do 11/2 21:05 — na sluiting, administratietijd | "Nog één factuur." Het is de elfde | 2 personage-strip | blauw · late jazz, 96 BPM · citaat · versnelt · stuur naar | landing `f_invoice_text`: na een betaalde bestelling maakt SellQo meteen de factuur |

Gespreid (tasje ook op ma 28/12): telkens minstens 3 weken ertussen (REELWIEL §3).

## Week van 2026-12-28 — weektaak (gemaakt 27-12)

3 nieuwe items + de tasje-reel op aanvraag van ma 28/12 (telt mee als code-reel) = 4. Instagram **gekoppeld**, alle drie `pending_approval`. Geen sticker-story: de vier van 24/11 tot 15/12 gingen nooit online. Geen links in captions, dus geen UTM.
Bron voor claims: sellqo-repo (main d4528fe): changelog `uitgepakt`, `uitgepakt_delen`, `stock_report`, `recept_inlezen`, `kaart_food_cost`; helpartikel `uitgepakt` (live); live `pricing_plans` (`yearUnboxed` staat aan in elk plan); cron `uitgepakt-jaarlijks` actief (1 jan 10:00 Brussel, dus de reel gaat pas 's avonds). Inventarisregels: wolterskluwer.com, cnc-cbn.be art. III.89, dezaak.nl (tel zo dicht mogelijk bij 31 dec, nooit aan verkoopprijs), accountable.eu (aankoopprijs excl. btw tenzij niet aftrekbaar).
**Echt beeld (nieuwe weg):** de echte schermen van de app, gerenderd met het harnas in de sellqo-repo (`scripts/harness`, tijdelijke scenario's, niets gecommit) en voorbeelddata: kassaticket, ruilkaart en krant uit Uitgepakt, Voorraadrapport, nakijklijst van Recepten inlezen. Zo kunnen we beheerschermen tonen zonder login. Aangepast tegenover de app: vlag- en maan-emoji vervangen door getekende vlaggen en maan (geen emoji in beelden), en de balken op het ticket op schaal gezet (zie bug 1).
Geen nieuw materiaal van Akke (mediabibliotheek = kopieën van posts). Meetdata 30 d: bereik 2–26, scores 0–50, ruis; geen signalen van Akke. Toegepast uit `lessen.md`: hook `cijfer`, tips + `opslaan` op de avond, geen `lijst`, vooral `explore`, reel voor bereik.
Onafhankelijke review (subagent): carrousel 10, reel **9 (afgekeurd)**, post 11. Verwerkt: reel 1 s korter en nieuwe hook, naam "Uitgepakt" in beeld, "(voorbeeldwinkel)" op het etiket, balken juist, cover zonder confetti; slide 6 en caption zeggen nu eerst tellen, dan rapport (een rapport achteraf is een reconstructie zonder handmatige correcties); slides 3, 4 en 5 leesbaarder; post: derde ingrediënt zichtbaar, "Voorbeeld: kost per portie". Niet verwerkt: kleine tekst binnen de echte schermen, donker hengsel van het witte logo.
Score na verwerking (eigen herbeoordeling): carrousel 11, reel 11, post 11.

| Dag + uur | Wat | Pijler | Idee | Structuur / format | Hook | Score |
| --- | --- | --- | --- | --- | --- | --- |
| di 29/12 20:25 — na sluiting, administratietijd, twee dagen vóór 31 december | carrousel (7) | Ondernemerstips | Eén vergeten doos (24 mokken × € 10) = € 240 minder winst op papier; waar ze ligt, aan welke prijs je telt, Voorraadrapport, telblad | **Problem-Proof** / g-magazijn (nieuw, getekend, per slide een andere kleur) | cijfer ("Eén doos vergeten. Je winst klopt € 240 niet.") | 11/12 |
| vr 01/01 20:15 — sterkste slot (20u) en ruim na 10:00, wanneer Uitgepakt klaarstaat | reel (15 s, eigen muziek "Inhoud: één jaar") | Feature | Unboxing van je jaar: kassaticket, bestseller als ruilkaart, krant, telkens met een plagerij uit de Eerlijk-stand | **17 Uitpakken** (nieuwe vorm, gok) / reel-uitgepakt | open vraag ("Deze doos weet alles over je jaar.") | 11/12 |
| zo 03/01 10:40 **(test)** — zondagochtend, nog nooit geprobeerd | post | Feature | Recept van de kok inlezen: per portie, bereiding en kost | beeld-eerst met echt scherm / post-recept (nieuw) | contrast ("Je kok is op vakantie. Zijn stoofvlees niet.") | 11/12 |

De drie vragen:
- **di carrousel** — naar wie bij jullie donderdag telt of een collega-winkelier. Hook: zaklamp op een vergeten doos + € 240. Eén idee: wat je niet telt, kost je winst op papier.
- **vr reel** — naar je vennoot of partner die weet dat jij om 23:12 op je gsm kijkt. Hook: een doos die beeft. Eén idee: pak je jaar uit.
- **zo post** — naar de kok (of wie de recepten in zijn hoofd heeft). Hook: vakantiebriefje op een vettig recept. Eén idee: het recept blijft in de zaak.

Reelwiel §3, reel vr: vorm uitpakken · kleur karton en geel met wisselende achtergrond · muziek disco 120 BPM (eigen, `componeer.py`) · hook raadsel · tempo snel, elke 1–1,5 s iets nieuws · einde vraag. Tegenover ma 28/12 (tasje, crème/koraal, vrolijke pop, belofte, logo) en di 22/12 (schermopname, navy, akoestisch, statement): alle zes anders.
Rekenwerk: € 3,09 = 200 g × € 13,50/kg + 50 g × € 1,20/kg + 100 ml × € 1,10/33 cl (voorbeeldprijzen, door de app zelf berekend). Voorraadrapport: € 240 + 360 + 288 + 1.020 + 552 + 540 = € 3.000.
Labels: di `tips/rekenvoorbeeld/g-magazijn/cijfer/lang/opslaan/exploit, genre problem-proof` · vr `feature/reel-uitpakken/reel-uitgepakt/vraag/lang/reageren/explore, genre animatie` · zo `feature/beeld-eerst/post-recept/contrast/lang/delen/test(tijd), genre ui-scene-echt`.
Gevonden: (1) **bug in Uitgepakt**: op het kassaticket krimpt de langste balk (`Slides.tsx` ReceiptSlide, `span` met breedte in % zonder `shrink-0`), waardoor 14 en 12 bestellingen even lang zijn; (2) Recepten inlezen is volgens de role-audit nog niet getest met een echte handgeschreven foto: daarom toont de post een getypte kaart en belooft de caption geen handschrift.
In SellQo gezet op 27-12: 3 rijen, alle `pending_approval` (4f163357 carrousel, d05be0ec reel, 9cf276f9 post), recept zo via net.http_get (md5 gecontroleerd), geen dubbele uren, raw-URL's 200, melding `social_posts_ready` verstuurd.
Nog niet gebruikt: `recept_per_maat`, `keuken_cijfers`, `gast_kassa`, `wie_zat_waar`, `klanten_horeca`, `tafel_rapport`, `themas_eigen_opbouw` (zeven thema's), `widget_nu`, `gratis_duidelijk`, `assistent_*`, `printful_pakketten`, `onboarding_licht`.

## Week van 2026-12-28 — op aanvraag (TASJE-1, gemaakt 22-12)

Eén reel op vraag van Akke, buiten de weektaak. De weektaak van 27-12 maakt haar eigen items, op een ander uur en met een ander onderwerp dan het pakket Winkel; deze reel telt als de reel van maandag.

| Dag + uur | Wat | Pijler | Idee | Structuur / format | Hook | Bron |
| --- | --- | --- | --- | --- | --- | --- |
| ma 28/12 20:40 — sterkste slot (20u), na sluiting; tussen kerst en nieuw kijken winkeliers vooruit | reel (10,3 s, Open Voor Zaken) | Feature | Het tasje verkoopt een mok aan de kassa en één in de webshop; de teller gaat van 3 naar 1. Pakket Winkel, €49 per maand excl. btw | animatie / tasje (nieuw) | belofte ("Eén voorraad. Twee winkels.") | blogartikel `nieuw-pakket-winkel-webshop-en-kassa`, live `pricing_plans` (winkel = 49), 22-12 |

Verwant: ma 19/10 "Verkocht aan de kassa. Ook weg uit je webshop." (beeldpost, meer dan 4 weken geleden). Ander format, ander personage, en nu met het pakket Winkel als aanbod.
Labels: `feature/animatie/tasje/belofte/lang/link/explore`, genre `animatie`.

## Week van 2026-12-21 (POSTS-2: 4 items, kerstweek)

Gemaakt op 20-12 door de weektaak volgens POSTS-2. Instagram **gekoppeld**: alle 4 items `pending_approval` (reel met bibliotheeknummer). **Bewust geen poll-sticker**: de 4 sticker-stories van 24/11, 01/12, 08/12 en 15/12 staan nog altijd op `manual` en gingen nooit online; deze story heeft geen sticker en gaat na "Week goedkeuren" vanzelf online.
Kerstweek: geen items op do 24 (kerstavond, horeca draait) en vr 25; de reel schuift naar dinsdag, de story naar zondagavond (venster "zondag plannen").
Bron voor claims: sellqo-repo (main b70817c): changelog `qr_staff_call`, `menu_lang_1`; landing `sector.horeca.f_qrcall_text`, `sector.horeca.f_qr_text`, `examples.subtitle`, `examples.try_bar/try_pizzeria/try_koffie/try_festival`. Live `pricing_plans`: menutalen (`features.multilingual_menu`) in Horeca, Horeca Delivery, Horeca Pro en Enterprise (de changelogtekst noemt nog "Horeca Small, Horeca Big"). Geen SellQo-prijzen gebruikt; prijzen in beeld zijn demoprijzen.
**Echt beeld:** schermafbeeldingen van de demowinkels op sellqo.app/voorbeelden (gsm 360 px, DPR 3, 20-12). Enkel bekeken, taal gewisseld en productopties geopend; niets in een mandje gelegd, besteld of de bediening geroepen. Geen nieuw materiaal van Akke (mediabibliotheek `social` = kopieën van vorige posts).
Meetdata 28 d: bereik 1–12, scores 0–50; geen signalen van Akke. Toegepast uit `lessen.md`: geen `lijst`-carrousel (scoorde 0) maar een walkthrough met echte schermen; reel en carrousel 's avonds (20u-slot); feature anders gebracht (echte schermafbeelding i.p.v. nagebouwde UI).
Onafhankelijke review (subagent, zonder maakgeschiedenis), ronde 1: A 10, B **9 (afgekeurd)**, C **6 (afgekeurd)**, D 10. Verwerkt: B opnieuw opgebouwd (schermafbeeldingen in een kaart op navy, ondertitels op een rustige zone, opent op de Franse kaart zodat hook en beeld hetzelfde zeggen, eindkaart zonder ongetoonde keukenclaim, cover met volledige ondertitel); C vervangen door een ander idee: de eerste versie ("5 vragen aan de assistent", nagebouwde chatbellen zonder echt beeld) is geschrapt voor een Demo Walkthrough met echte schermen; D toont nu echte Franse gerechten; A caption. Ronde 2: B 11, C 9 → verwerkt ("echte winkels" → "demowinkels", uitsnedes tonen extra mozzarella en drie malingen, toogzin weg, nieuwe hook), D 11.
Score na verwerking (eigen herbeoordeling): A 10, B 11, C 10, D 11.

| Dag + uur | Wat | Pijler | Idee | Structuur / format | Hook | Score | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 21/12 16:20 **(test)** — maandag eind namiddag, vóór de avondservice; nog nooit geprobeerd | post | Feature | Gasten roepen de bediening of vragen de rekening via de tafel-QR; jij ziet het op de kassa bij Binnenkomend, tikt Afgehandeld | ui-scene met echte schermafbeelding / post-ober-roepen (nieuw) | contrast ("Tafel 4 wil de rekening. Zwaaien hoeft niet meer.") | 10/12 | changelog `qr_staff_call`, landing `f_qrcall_text`; QR-kaart Café De Wissel |
| di 22/12 20:50 — sterkste slot (avond, 20u); do 24 valt weg (kerstavond) | reel (18,4 s, Eerlijk Werk) | Feature | QR-menukaart in de taal van je gast: FR-kaart, taalkeuze, gerechten + allergenen in het Frans, allergenenfilter, Engels, terug naar NL (opnieuw gemaakt 20-12, eindcontrole: hookvak lag 0–1,6 s over de groene demobanner → eerste scène `img/r1-fr-top-v2.jpg`, telefoonbeeld 0,8× en lager zodat het hookvak er vrij boven staat; rest ongewijzigd, `reel-menutaal-*-v2.mp4`, score 11/12) | reel-schermopname (schermafbeeldingen) | statement ("Je gast spreekt Frans. Je kaart ook.") | 11/12 | changelog `menu_lang_1`, landing `f_qr_text`, live `pricing_plans`; demo Bistro Mirabelle |
| wo 23/12 20:35 — na sluiting, administratietijd (bewaren) | carrousel (6) | Bewijs | Probeer 4 demowinkels zelf: pintje in 3 maten, pizza formaat + extra, koffie gewicht + maling, festivaldag kiezen; niets aangerekend | **Demo Walkthrough** / HTML wo-demo (nieuw) | statement ("Zo bestellen jouw klanten. Probeer het zelf in 4 demowinkels.") | 10/12 | landing `examples.*`; Café De Wissel, Pizzeria Fiamma, Koffiebranderij Mokka, Zomerfest Leuven |
| zo 27/12 20:20 — zondagavond, ondernemers plannen hun week | story (zonder sticker) | Bewijs | Lees de kaart van Bistro Mirabelle zelf in het Frans (vervolg op de reel) (opnieuw gemaakt 20-12, eindcontrole: kop "Mirabelle" half en prijs door de naam (sticky kop over gescrolde kaart) → schone opname `img/s-fr-kaart-v2.jpg` (03-fr-top: demobanner, volledige kop, Carte, tabs, filter); tekst en idee ongewijzigd, `story-zo-franse-kaart-v2.jpg`, score 11/12) | beeld-eerst / story-demo-taal (nieuw) | statement | 11/12 | landing `examples.subtitle`, changelog `menu_lang_1` |

De drie vragen:
- **ma post** — naar wie bij jullie de zaal rondloopt of de vennoot ("zet dit aan voor de feestdagen"). Hook: "Tafel 4 wil de rekening. Zwaaien hoeft niet meer." Eén idee: gasten roepen je via de QR-code.
- **di reel** — naar een zaak aan de kust, in Brussel of Brugge met toeristen/expats aan tafel. Hook: "Je gast spreekt Frans. Je kaart ook." + de Franse kaart. Eén idee: je QR-kaart in de taal van je gast.
- **wo carrousel** — naar de vennoot of vriend die twijfelt hoe hun kaart of winkel online zou ogen. Hook: "Zo bestellen jouw klanten. Probeer het zelf." Eén idee: klik zelf rond in echte demowinkels.
- **zo story** — geen doorstuur-item maar een doe-moment voor wie de reel zag. Hook: de Franse kaart. Eén idee: probeer het zelf.

Labels (`content_tags`): ma `feature/ui-scene/post-ober-roepen/contrast/middel/delen/test(tijd)` · di `feature/reel-schermopname/remotion-reel/statement/middel/delen/explore, genre schermopname` ·
wo `bewijs/demo-walkthrough/wo-demo/statement/middel/opslaan/explore, genre demo-walkthrough` · zo `bewijs/beeld-eerst/story-demo-taal/statement/kort/profiel/explore`.
Gebruikte changelog-items: `qr_staff_call`, `menu_lang_1`. Gebruikte demo's: Café De Wissel (tafel 4, Pils), Pizzeria Fiamma (Margherita), Koffiebranderij Mokka (Huisblend Mokka), Zomerfest Leuven (dagticket), Bistro Mirabelle (kaart in FR/EN/NL).
Muziek: di Eerlijk Werk (96 BPM, scènes 4 tellen = 2,5 s, start 0). Reel 5,6 MB.
In SellQo gezet op 20-12: 4 rijen, alle `pending_approval` (reel met `video_url` = `-muziek.mp4` en `music_hint.track`), recepten ma/zo via net.http_get (md5 gecontroleerd), uurcontrole zonder dubbels, melding `social_posts_ready` verstuurd.
Gevonden bij de recon: (1) Bistro Mirabelle in het **Duits**: de categorieën (Starters, Main courses …) blijven Engels en "Veggie" is niet vertaald, ook in een verse sessie; NL→EN→NL toonde in dezelfde sessie ook Engelse categorieën in NL; (2) demo-webshop (Atelier Nord) toont "We openen binnenkort" terwijl /voorbeelden hem aanprijst (`try_webshop`); (3) Zaal De Linde: nog altijd "geen datums in verkoop" (sinds 22-11); (4) Zomerfest: "Online tickets kopen kan binnenkort"; (5) publieke changelog toont de december-items als "November 2026" en "1 updates"; (6) README en claim-audit zeggen "nooit cadeaubonsaldo", maar changelog `cadeaukaart_webshop` (15-12) zegt dat het restbedrag op de kaart blijft: regel na te kijken vóór we het gebruiken.
Nog niet gebruikt (nieuw sinds vorige week): `assistent_shift`, `assistent_drukte_btw`, `assistent_facturen_uren`, `assistent_rapporten`, `assistent_pdf` (wachten op een echte opname van de assistent), `kassa_kroonkurken`/`kassa_kurk_producten`, `kassa_geschiedenis`, `kassa_korting_overal`, `kassa_zaal_volledig`, `widget_iphone`/`widget_meer` (Siri), `tip_van_de_dag`, `teambord`, `herinneringen`, `offerte_betaallink`, `leveranciers_uitgaven`, `maandrapport_onderneming`, `vegen_in_lijsten`, `variant_volgorde`, `peppol_echte_status`, `cadeaukaart_webshop` (zie 6).

## Week van 2026-12-14 (POSTS-2: 4 items)

Gemaakt op 13-12 door de weektaak volgens POSTS-2. Instagram **gekoppeld**: post, carrousel en reel (met bibliotheeknummer) `pending_approval`; poll-story `manual` + `sticker`.
Bron voor claims: sellqo-repo (main 5da91df): changelog 2026.17dp `kassa_winkel_geen_bon`, `inkoop_prijscontrole`, `inkoop_7_slepen_foto`; landing `sector.horeca.video_desc_online`, `sector.horeca.f_pay_text` ("SellQo rekent geen kosten per bestelling, enkel je betaalprovider bij online betalen"), `sector.horeca.meta_desc` ("Vast maandbedrag, geen commissie"). Live `pricing_plans` gelezen; geen prijzen gebruikt.
**Echt beeld:** de bestel-demovideo `sellqo.be/assets/demo/sellqo-online.mp4` (nog niet gebruikt; bijgesneden tot de gsm op 1080×1920, `weeks/2026-12-14/clips/online-afhalen.mp4`), de keukenbon uit `sellqo-kassa.mp4` (`img/keukenbon.jpg`) en de drankenkaart uit `sellqo-online-betalen.mp4` (`img/fiamma-dranken.jpg`). De carrousel is een rekenvoorbeeld met eigen getallen (staat in beeld); slide 6 is een nagebouwde controlelijst. Geen nieuw materiaal van Akke in de mediabibliotheek (map `social` = kopieën van vorige posts, `ai` niet gebruikt).
Meetdata 21 d: bereik 2–12, scores 0–50. Geen signalen van Akke behalve goedkeuringen. Toegepast uit `lessen.md`: geen `lijst`-carrousel meer (scoorde 0) maar een rekenvoorbeeld met hook `cijfer` (best scorende hook), tips + `opslaan` op wo-avond (`exploit`), reel en carrousel 's avonds (20u-slot), feature anders gebracht (voor-na, cijfer).
Onafhankelijke review (subagent, zonder maakgeschiedenis): A **8 (afgekeurd)**, B 10, C 11, D 10. Verwerkt: A opnieuw gemaakt als voor-na (rekening met cadeaupakket links, echte keukenbon rechts, "Geen cadeaupakket.") met ondubbelzinnige hook "Cadeaupakket aan de toog? Je keuken hoeft daar geen bon van."; B uitsnede vanaf "Dranken" en subregel "Water: € 3,00. Woensdag: …"; C slide 1 "Eén fles. Reken mee.", slide 7 subtekst navy; D gsm groter in beeld (760 px breed), hook op twee regels. Niet verwerkt: echte screenshot van Bestellen › Posten en van de controlelijst (geen beheertoegang vanuit de taak), ondertitels per zin i.p.v. woord per woord en onder de gsm (gedeelde Reel.tsx).
Score na verwerking (eigen herbeoordeling): A 10, B 10, C 11, D 11.

| Dag + uur | Wat | Pijler | Idee | Structuur / format | Hook | Score | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 14/12 14:40 **(test)** — horecadal op maandag, nog nooit geprobeerd; horeca-onderwerp | post | Feature | Cadeaupakket/merch aan de toog: zelfde rekening, nooit op een keuken- of barbon (Bestellen › Posten › Geen bon) | voor-na / post-geen-bon (nieuw) | contrast | 10/12 | changelog `kassa_winkel_geen_bon`; keukenbon demovideo |
| di 15/12 12:25 — lunch, drukste moment voor een sticker | story + poll | Samen | "Wanneer merk jij dat je inkoop duurder werd?" (Op de factuur / Pas aan mijn marge), teaser voor wo | poll / story-poll-foto (donker) | vraag | 10/12 | geen claim; drankenkaart demowinkel Pizzeria Fiamma |
| wo 16/12 20:35 — na sluiting, administratietijd (bewaren) | carrousel (7) | Ondernemerstips | Leverancier +10 %, verkoopprijs gelijk: marge 60 → 56 %, € 0,12/fles = € 120/1.000, zelfde marge = ÷ 0,40 = € 3,30; SellQo-slide prijscontrole bij inlezen factuur | **Problem-Proof** / HTML-genre "leveranciersfactuur" (wo-factuur, nieuw) | cijfer ("Je leverancier: +10 %. Jouw prijs: dezelfde.") | 11/12 | changelog `inkoop_prijscontrole`, `inkoop_7_slepen_foto` |
| do 17/12 20:50 — sterkste slot (avond, 20u) | reel (18,3 s, Kassa Percussie) | Feature | Afhaalbestelling op je eigen bestelsite: kaart met allergenen, formaat/extra's, mandje € 23,00, afhaaluur kiezen, betalen bij afhalen, commissie € 0,00 | reel-schermopname (bestel-demovideo) | cijfer ("€ 23 besteld. € 0 commissie.") | 11/12 | landing `sector.horeca.video_desc_online`, `f_pay_text`, `meta_desc`; demovideo Pizzeria Fiamma |

De drie vragen:
- **ma post** — doorsturen naar wie bij jullie de cadeaupakketten of merch verkoopt, of naar de kok die zich ergert aan bonnen voor T-shirts. Hook: "Cadeaupakket aan de toog? Je keuken hoeft daar geen bon van." Eén idee: merch op de rekening zonder keukenbon.
- **di story** — geen doorstuur-item maar een reactie: elke uitbater krijgt prijsverhogingen. Hook: de vraag. Eén idee: wanneer merk jij het?
- **wo carrousel** — naar wie de facturen inleest of de vennoot die de prijzen zet ("dit kost ons dus …"). Hook: "Je leverancier: +10 %. Jouw prijs: dezelfde." Eén idee: wat een stille prijsstijging je marge kost.
- **do reel** — naar een bevriende pizzeria/frituur die met de feestdagen afhaalbestellingen aan de telefoon noteert of via een platform met commissie werkt. Hook: "€ 23 besteld. € 0 commissie." Eén idee: je eigen bestelsite, zonder commissie.

Labels (`content_tags`): ma `feature/voor-na/post-geen-bon/contrast/middel/delen/test(tijd)` · di `samen/poll/story-poll-foto/vraag/kort/reageren/explore` ·
wo `tips/rekenvoorbeeld/wo-factuur/cijfer/lang/opslaan/exploit, genre problem-proof` · do `feature/reel-schermopname/remotion-reel/cijfer/lang/delen/explore, genre schermopname`.
Gebruikte changelog-items: `kassa_winkel_geen_bon`, `inkoop_prijscontrole`, `inkoop_7_slepen_foto`. Gebruikt beeld: bestel-demovideo (website, menukaart, Margherita groot + extra mozzarella, mandje € 23,00, afhaaluur, betalen bij afhalen, bedankt/afhalen 18:30), keukenbon tafel B2 (kassa-demovideo), drankenkaart (betalen-demovideo).
Muziek: do Kassa Percussie (112 BPM, scènes 4 tellen = 2,143 s, start 0). Reel 6,8 MB.
In SellQo gezet op 13-12: 4 rijen (ma, wo, do `pending_approval`; di `manual` + `sticker`), recepten ma/di via net.http_get (md5 gecontroleerd), uurcontrole zonder dubbels, melding `social_posts_ready` verstuurd.
Nog niet gebruikt (nieuw sinds vorige week): `kassa_vertrek_overnemen` (kassa overnemen bij shiftwissel), `kassa_vertrek_laatste`, `kassa_vertrek_auto_z`, `kassa_waterdicht_*`, `kassa_loon_cash`, `kassa_standaardmaat`, `bereiding_details` (ⓘ aan de toog), `kaart_dupliceren_verwijderen`, `voorraadlijst_horeca`, `modifier_voorraad`, `ebay_1`, `kassa_winkel_start`/`kassa_winkel_scan` (kassa voor winkels), `kassa_zaken_kiezen`, `fact_1` (bankregels verklaard), `afpunt_1_*`, `maandrapport_2`, `pdf_zoom_1`, `spoor_bestellingen_per_soort`, `connect_bedrijf_keuze`; demovideo `sellqo-online-betalen` (enkel één frame gebruikt).

## Week van 2026-12-07 (POSTS-2: 4 items)

Gemaakt op 06-12 door de weektaak volgens POSTS-2. Instagram **gekoppeld**: post, carrousel en reel (met bibliotheeknummer) `pending_approval`; poll-story `manual` + `sticker`.
Bron voor claims: sellqo-repo (main 308216a): changelog 2026.17cw `kas_tellen_2`, `maandrapport_1`, 2026.17cv `werkdag_1`; landing `sector.horeca.video_desc_bar`, `video_desc_beheer`. Live `pricing_plans` gelezen; geen prijzen gebruikt.
**Echt beeld:** de officiële demovideo's op sellqo.app/horeca (`sellqo.be/assets/demo/sellqo-bar.mp4`, bijgesneden tot de gsm, zonder ingebrande ondertitels: `weeks/2026-12-07/clips/bar-tafel.mp4`; `sellqo-beheer.mp4`, frame van het dashboard van Café De Wissel: `img/beheer-dashboard.jpg`). De post is een nagebouwde telling (staat in beeld). Geen nieuw materiaal van Akke in de mediabibliotheek (map `social` = kopieën van vorige posts, map `ai` = AI-beelden, niet gebruikt).
Meetdata 14 d: bereik 2–12 per item, scores 0–50 (1 like). Geen signalen van Akke. Toegepast uit `lessen.md`: tips-carrousel met cta `opslaan` op wo-avond (`exploit`), reel en carrousel 's avonds.
Onafhankelijke review (subagent, zonder maakgeschiedenis): A 9, B 9, C 10, D 11. Verwerkt: A "De telling en de envelop komen op je Z" → "De telling komt op je Z" (envelop is een aparte instelling) + doorstuurzin in de caption; B kicker gelijk met de carrousel ("Einde van de maand"); C slide 4 "Betalingen en fooien", slide 6 concreet ("Later een bon verbeterd?"), slide 7 genderneutraal; D overgangen `cut` i.p.v. `slide` (geen halve frames meer). Niet verwerkt: echte opname van het telscherm en van het maandrapport (geen kassa-/beheertoegang vanuit de taak), contrast witte subtekst op koraal (gedeelde Slide.tsx), ondertitels woord per woord (gedeelde Reel.tsx).
Score na verwerking (eigen herbeoordeling): A 9 (echt beeld 0), B 10, C 10, D 11.

| Dag + uur | Wat | Pijler | Idee | Structuur / format | Hook | Score | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 07/12 22:50 **(test)** — na sluiting, het moment dat de kas geteld wordt; nog nooit geprobeerd | post | Feature | Kas tellen per biljet en munt, de kassa telt op; envelop; standaard uit | typografisch + ui-scene / post-kastelling (nieuw) | contrast ("Jij telt de briefjes. De kassa telt op.") | 9/12 | changelog `kas_tellen_2` |
| di 08/12 12:35 — lunch, drukste moment voor een sticker | story + poll | Samen | "Wat krijgt je boekhouder elke maand van jou?" (Een doos bonnetjes / Een bestand), teaser voor wo | poll / story-poll-foto (licht) | vraag | 10/12 | geen claim; frame beheer-demovideo |
| wo 09/12 20:40 — na sluiting, administratietijd (bewaren) | carrousel (7) | Ondernemerstips | Maandrapport voor je boekhouder: waar, wat erin staat, werkdag tot 06:00, rekent opnieuw, "vraag je boekhouder" | **Value-Stack** / Remotion statement + split + list + cta | belofte ("Je boekhouder vraagt je cijfers. Eén download.") | 10/12 | changelog `maandrapport_1`, `werkdag_1` |
| do 10/12 20:55 — sterkste slot (avond) | reel (19,8 s, Bossa Terras) | Feature | Gasten bestellen zelf via QR, één mandje, rekening loopt mee, op het einde betalen ze met hun gsm (gelijk delen, fooi), bediening ziet het | reel-schermopname (demovideo bar) | statement ("Ze bestellen zelf. Ze betalen zelf.") | 11/12 | landing `sector.horeca.video_desc_bar`; demovideo Café De Wissel |

De drie vragen:
- **ma post** — doorsturen naar wie bij jou 's avonds de kas sluit ("zet dit aan"). Hook: "Jij telt de briefjes. De kassa telt op." Eén idee: de kassa telt je kas op.
- **di story** — geen doorstuur-item maar een reactie: elke uitbater levert iets aan zijn boekhouder. Hook: de vraag. Eén idee: hoe lever jij je cijfers aan?
- **wo carrousel** — naar je boekhouder of wie de cijfers doorgeeft ("kan jij hiermee?"). Hook: "Je boekhouder vraagt je cijfers. Eén download." Eén idee: het maandrapport.
- **do reel** — een uitbater naar zijn vennoot, of iemand naar een café waar je aan de toog moet aanschuiven om af te rekenen. Hook: "Ze bestellen zelf. Ze betalen zelf." Eén idee: bestellen en betalen aan tafel.

Labels (`content_tags`): ma `feature/typografisch/post-kastelling/contrast/lang/link/test(tijd)` · di `samen/poll/story-poll-foto/vraag/kort/reageren/explore` ·
wo `tips/lijst/remotion-slide/belofte/lang/opslaan/exploit, genre value-stack` · do `feature/reel-schermopname/remotion-reel/statement/lang/delen/explore, genre schermopname`.
Gebruikte changelog-items: `kas_tellen_2`, `maandrapport_1`, `werkdag_1`. Gebruikt beeld: bar-demovideo (QR-menukaart, mandje, Al besteld aan tafel 4, rekening, gelijk delen, fooi, betaald), beheer-demovideo (dashboard Café De Wissel).
Muziek: do Bossa Terras (92 BPM, start 0). Reel 7,8 MB.
In SellQo gezet op 06-12: 4 rijen (ma, wo, do `pending_approval`; di `manual` + `sticker`), recepten ma/di via net.http_get (md5 gecontroleerd), uurcontrole zonder dubbels, melding `social_posts_ready` verstuurd. Caption ma kreeg de doorstuurzin "Wie sluit bij jullie 's avonds de kas? Stuur het naar die persoon."
Opgemerkt: de reel van 26-11 (allergenenfilter) staat in SellQo op `failed`.
Nog niet gebruikt (nieuw sinds vorige week): `telling_verbeter_1` (kastelling verbeteren tot de Z), `rapport_pdf_1/2` (alle rapporten als PDF), `csv_xlsx_1` (Excel naast CSV), `kassa_rapport_1` (kassa-omzet in de btw-aangifte), `verkopen_corrigeren_1/2` (enkel witte kassa!), `correctie_voorraad_1`, `voorraad_sluit_1`, `rapport_bron_1`, `zaal_opstelling_kassa_1`, `kassa_zoek_zaal_1`, `kassa_zoom_1`, `drukte_1`, `vandaag_per_spoor`, `open_sinds_1`, `editor_3`, `lever_werkdag_1`; demovideo's `sellqo-online` en `sellqo-online-betalen`.

## Week van 2026-11-30 (POSTS-2: 4 items)

Gemaakt op 29-11 door de weektaak volgens POSTS-2. Instagram **gekoppeld**: post, carrousel en reel (met bibliotheeknummer) `pending_approval`; poll-story `manual` + `sticker`.
**Let op:** de 4 items van de week van 23-11 staan nog op `pending_approval`/`manual` en zijn nooit online gegaan (niet goedgekeurd). Daarom is het testslot van vorige week (ma 19:40) herhaald.
Bron voor claims: sellqo-repo (main 2ef15c5): changelog 2026.17ao `rapport_bonnen_1`, `kassa_huis_redenen_1`, `kassa_afspraken_1`; landing `sector.horeca.video_desc_kassa`. Live `pricing_plans` gelezen; geen prijzen gebruikt.
**Echt beeld:** frames uit de officiële kassa-demovideo (`https://sellqo.be/assets/demo/sellqo-kassa.mp4`, opgenomen in de demowinkel, staat op sellqo.app/horeca), met ffmpeg bijgesneden tot verticale clips (`weeks/2026-11-30/clips/`, zonder de ingebrande ondertitels). De post is een nagebouwd scherm met voorbeeldgegevens (staat in beeld). Geen nieuw materiaal van Akke in de mediabibliotheek (enkel kopieën van vorige posts).
Meetdata 14 d: bereik 0–15 per item, scores 0–33. Geen signalen van Akke behalve goedkeuringen. Toegepast uit `lessen.md`: tips-carrousel met cta `opslaan` op wo-avond (`exploit`), reel en carrousel 's avonds, hook `contrast`/`vraag`.
Onafhankelijke review (subagent, zonder maakgeschiedenis): A 10, B **8 (afgekeurd)**, C 9, D 9. Verwerkt: B andere vraag ("Krijgt je team na de shift een gratis drankje?"), kortere ondertitel, beeld = rekening met drankjes i.p.v. barscherm; C slides 5+6 samengevoegd (7 slides, één idee), laatste slide met doorstuurzin; D eindkaart "In één kassa." (was "Op één scherm.", las als overclaim) en korter; A "open de bon" weg uit de UI-regel, CSV uit de caption. Niet verwerkt: schuine hook-sticker en woord-per-woord-ondertitels (gedeelde Reel.tsx); echte screenshots van de knoppen Personeel/Van het huis en het rapportblok (niet beschikbaar: geen beheer-/kassatoegang vanuit de taak).
Score na verwerking (eigen herbeoordeling): A 10, B 9, C 10 (echt beeld 0 buiten slide 2), D 10.

| Dag + uur | Wat | Pijler | Idee | Structuur / format | Hook | Score | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 30/11 19:45 **(test)** — maandagavond vóór het avondvenster; vorige week gepland op 19:40 maar nooit online gegaan | post | Feature | "Ik denk dat ik vrijdag dubbel betaald heb.": Rapporten › Bonnen, zoeken op bedrag, bon openen | typografisch + ui-scene / post-bonnen (nieuw) | verhaal (citaat) | 10/12 | changelog `rapport_bonnen_1` |
| di 01/12 12:20 — lunch, drukste moment voor een sticker | story + poll | Samen | "Krijgt je team na de shift een gratis drankje?" (Ja / Nee, ze betalen), teaser voor wo | poll / story-poll-foto | vraag | 9/12 | geen claim; frame demovideo |
| wo 02/12 20:50 — na sluiting, administratietijd (bewaren) | carrousel (7) | Ondernemerstips | Personeel of van het huis: twee knoppen, apart in X/Z-rapport, kortingsafspraken, "vraag je boekhouder" | **Problem-Proof** / Remotion statement + split + cta | contrast | 10/12 | changelog `kassa_huis_redenen_1`, `kassa_afspraken_1` |
| do 03/12 21:10 — sterkste slot (avond) | reel (14,6 s, Kassa Groove) | Feature | Tafel 4 → Verstuur → bar tapt → Klaar → keuken krijgt de bon met allergenen (opnieuw gemaakt 29-11: Akke, barscherm toont 4× Pils + 2× Kriek (2 min), niet de twee pils van die ronde → ondertitel "Aan de bar: elke drankbon per tafel." en caption aangepast aan wat in beeld staat, `reel-tafel4-v2-*.mp4`, score 10/12) | reel-schermopname (demovideo) | contrast ("Geen briefjes. Geen geloop.") | 10/12 | landing `sector.horeca.video_desc_kassa`; demovideo |

De drie vragen:
- **ma post** — doorsturen naar je vennoot of zaalverantwoordelijke die de telefoon opneemt: "zo vind je dat terug". Hook: het citaat van de gast. Eén idee: elke bon terugvinden op bedrag.
- **di story** — geen doorstuur-item maar een reactie: elke uitbater heeft er een regel voor. Hook: de vraag. Eén idee: hoe doe jij het?
- **wo carrousel** — naar je boekhouder of vennoot ("zo houden we dat apart"). Hook: "Personeel of van het huis? Je rapport weet het." Eén idee: gratis per reden apart houden.
- **do reel** — een uitbater naar zijn barman/kok, of naar een zaak waar de briefjes nog over de toog vliegen. Hook: "Geen briefjes. Geen geloop." + rekening van tafel 4. Eén idee: één tik en bar en keuken weten het.

Labels (`content_tags`): ma `feature/typografisch/post-bonnen/verhaal/middel/link/test(tijd)` · di `samen/poll/story-poll-foto/vraag/kort/reageren/explore` ·
wo `tips/lijst/remotion-slide/contrast/lang/opslaan/exploit, genre problem-proof` · do `feature/reel-schermopname/remotion-reel/contrast/middel/delen/explore, genre schermopname`.
Gebruikte changelog-items: `rapport_bonnen_1`, `kassa_huis_redenen_1`, `kassa_afspraken_1`. Gebruikt beeld: kassa-demovideo (rekening tafel 4, Verstuur, barscherm, keukenscherm).
Muziek: do Kassa Groove (122 BPM, scènes op 4–6 tellen, start 0). Reel 3,2 MB.
In SellQo gezet op 29-11: 4 rijen (ma, wo, do `pending_approval`; di `manual` + `sticker`), uurcontrole zonder dubbels, melding `social_posts_ready` verstuurd. **`image_recipes` = null**: het ophalen via `net.http_get` werd in deze run geweigerd (toestemming), dus tekst-in-beeld aanpassen vanuit de planning werkt niet voor ma/di; de `.recipe.json`-bestanden staan wel in `weeks/2026-11-30/`.
Nog niet gebruikt (nieuw sinds vorige week): `kassa_dag_afsluiten_1` (dag afsluiten in 5 stappen), `kassa_zaalplan_aanpassen_1`, `kassa_donker_1`, `kassa_auto_versturen_1`, `kassa_lang_drukken_1`, `kassa_korting_rekening_1`, `kassa_mijn_verbruik_1` (niet met GKS), `kassa_rechten_per_medewerker_1`, `kassa_offline_naam_1`, `kassa_netwerk_advies_1`, `kassa_nood_*`, `inkoop_controle_1`, `incasso_stopzetten_1`, `app_split_1`, `kassa_toestelnamen_1`, `kassa_koppelen_account_1`, `kassa_vergeten_uit_1`.

## Week van 2026-11-23 (POSTS-2: 4 items)

Gemaakt op 22-11 door de weektaak volgens POSTS-2. Instagram **gekoppeld**: post, carrousel en reel (met bibliotheeknummer) `pending_approval`; poll-story `manual` + `sticker`.
Bron voor claims: sellqo-repo (main 4e121da): `landing.nl.json` (examples, sectors) en de changelog. Live `pricing_plans` gelezen; geen prijzen gebruikt.
**Echt beeld:** schermafbeeldingen en een schermopname (frame per frame, 360 px gsm, DPR 3) van de demowinkels op sellqo.app/voorbeelden. Niets besteld of aangeklikt dat iets wegschrijft (enkel bekijken en het allergenenfilter). Geen nieuw materiaal van Akke in de mediabibliotheek (de 12 recente `social`-beelden zijn kopieën van vorige posts).
Meetdata 14 d: bereik 0–15 per item, za-reel 14-11 nog altijd de uitschieter (78). Geen signalen van Akke. Toegepast uit `lessen.md`: tips-carrousel met cta `opslaan` op wo-avond (`exploit`), reel en carrousel 's avonds.
Onafhankelijke review (subagent, zonder maakgeschiedenis): A 9, B 11, C **8 (afgekeurd)**, D 11. Verwerkt: A grotere tegels (5 + "En jouw zaak?") en hook "Bestel iets. Er wordt niets aangerekend.", doorstuurzin weg; B kicker concreet + brug naar de reel; C ★-teken weg, "in één tik" → "Pincode in, shift start.", slide 5 concreter. Niet verwerkt: dekkende ondertitelbalk (gedeelde Reel.tsx, geldt voor alle merken; voorstel aan Akke).
Score na verwerking (eigen herbeoordeling): A 11, B 11, C 9 (echt beeld 0: geen kassabeelden beschikbaar), D 11.

| Dag + uur | Wat | Pijler | Idee | Structuur / format | Hook | Score | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 23/11 19:40 **(test)** — maandagavond vóór het avondvenster, nog nooit geprobeerd | post | Bewijs | Elf echte demowinkels, bestel gerust, niets aangerekend (5 tegels + "En jouw zaak?") | beeld-eerst / post-demowinkels (nieuw) | "Bestel iets. Er wordt niets aangerekend." | 11/12 | landing.examples.subtitle, own_title |
| di 24/11 12:25 — lunch, drukste moment voor een sticker | story + poll | Samen | "Een gast vraagt: zit hier gluten in?" (Ik weet het uit het hoofd / Ik loop naar de keuken), teaser voor do | poll / story-poll-foto (nieuw) | vraag | 11/12 | geen claim; beeld demo Bistro Mirabelle |
| wo 25/11 20:45 — na sluiting, administratietijd (bewaren) | carrousel (7) | Ondernemerstips | Jobstudenten in de kerstvakantie: 5 dingen op je kassa vóór hun eerste shift | **Hack List** / Remotion statement + cta | "Jobstudenten achter je toog? Stel dit nu in." | 9/12 | changelog `favorieten_1`, `shift_start_1`, `kassa_rechten_2`, `kassa_beheer_slot_1`, `kassa_wie_1` |
| do 26/11 21:05 — sterkste slot (avond) | reel (19,3 s, Focus) | Feature | Je gast filtert de QR-kaart zelf op gluten; 5 gerechten verdwijnen; sporen nog altijd melden | reel-schermopname (nieuw) | "Tafel 4 eet glutenvrij." | 11/12 | changelog `qr_menu_allergen_filter`, landing.sectors.horeca_p2; demo-restaurant.sellqo.shop |

De drie vragen:
- **ma post** — doorsturen naar een maat die twijfelt over een webshop of kassa: hij kan zelf rondklikken zonder iets te betalen. Hook: "Bestel iets. Er wordt niets aangerekend." Eén idee: probeer een echte SellQo-winkel.
- **di story** — geen doorstuur-item maar een reactie: elke uitbater herkent de vraag. Hook: de vraag zelf op een echte menukaart. Eén idee: hoe beantwoord jij die vraag?
- **wo carrousel** — naar je vennoot of zaalverantwoordelijke die de jobstudenten inwerkt. Hook: kerstvakantie + jobstudenten. Eén idee: je kassa klaarzetten voor nieuw personeel.
- **do reel** — een uitbater naar zijn chef ("dit vragen ze elke avond"), iemand met een allergie naar zijn vaste restaurant. Hook: "Tafel 4 eet glutenvrij." + filter in beeld. Eén idee: de gast filtert de kaart zelf.

Labels (`content_tags`): ma `bewijs/beeld-eerst/post-demowinkels/statement/middel/link/test(tijd)` · di `samen/poll/story-poll-foto/vraag/kort/reageren/explore` ·
wo `tips/lijst/remotion-slide/belofte/lang/opslaan/exploit, genre hack-list` · do `feature/reel-schermopname/remotion-reel/verhaal/lang/delen/explore, genre schermopname`.
Gebruikte changelog-items: `qr_menu_allergen_filter`, `favorieten_1`, `shift_start_1`, `kassa_rechten_2`, `kassa_beheer_slot_1`, `kassa_wie_1`. Gebruikte demo's: Café De Wissel, Pizzeria Fiamma, Maison Lune, Zaal De Linde, Vinotheek Lemmens, Bistro Mirabelle.
Muziek: do Focus (85 BPM, start 0) + sting. Reel 7,1 MB.
Nog niet gebruikt (nieuw sinds vorige week): `menu_lang_1` (QR-menu in nl/en/fr/de; niet aan te tonen: geen enkele demo heeft menutalen aan), `samenstelling_1`, `voorraad_kaart_1/2`, `voorraad_maat_1`, `inkoop_prijs_1`, `zaal_opstelling_1/3`, `kassa_opstelling_1`, `zaal_vorm_1`, `rapport_huis_1`, `kassa_vastetab_1`, `vrij_artikel_1`, `maten_1`, `qr_toog_1`.
In SellQo gezet op 22-11: 4 rijen (ma, wo, do `pending_approval`; di `manual` + `sticker`), recepten via net.http_get (md5 gecontroleerd), uurcontrole zonder dubbels, melding `social_posts_ready` verstuurd.
Gevonden bij de recon: (1) de "Kies je stoel"-link op /voorbeelden (Zaal De Linde, Brussels String Quartet) toont "Er zijn op dit moment geen datums in verkoop"; (2) op 340 px breed schuift de winkelnaam van Bistro Mirabelle onder de mandknop (360 px is goed).

## Week van 2026-11-16

Gemaakt op 15-11 door de weektaak. Instagram **gekoppeld**: alle 7 items `pending_approval` (geen stickers; de drie reels met bibliotheeknummer gaan na "Week goedkeuren" vanzelf online).
**Drie reels** (Akke, 01-11): do-avond op het sterkste slot, di-middag en za-ochtend, elk een ander format en nummer. Geen vierde reel: de nieuwe changelog-items (2026.15r–16g) zitten in de reels, de carrousel, de story en de vr-post.
Bron voor claims: de sellqo-repo was niet te clonen vanuit deze sessie (repo niet in de sessie-scope); dezelfde bestanden (`landing.nl.json`, `PublicChangelog.tsx`, claim-audit-skill) zijn read-only gelezen via de Lovable-connector op het SellQo-project (synct main).
LinkedIn-versies (1200×1200) in `published/2026-11-16/linkedin/`. Meetdata 14 dagen: 12 posts, bereik 0–6, behalve de za-reel 14-11 09:10 (reel-lijst, Black Friday): **bereik 74** (één post, nog geen 48u-score). Geen signalen van Akke.
Toegepast uit `lessen.md`: tip-carrousel met cta `opslaan` op wo-avond (`exploit`); avond 19:00–21:30 voor carrousel en sterkste reel. Uit de data (zwak signaal, 1 post): za-ochtendreel herhaald (09:20). Reel-formats: geen enkel format van vorige week herhaald (VARIATIE regel 6).
Geen eigen links in captions (overal "link in bio"), dus geen UTM nodig. Geen prijzen van SellQo in beeld of caption; bedragen in carrousel en reel zijn als rekenvoorbeeld/demo gemarkeerd.

| Dag + uur | Wat | Pijler | Onderwerp | Format / template | Hook | Licht/donker | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 16/11 08:05 — vóór de zaak opengaat | post | Feature | "Dicht met de feestdagen? Hang het aan je deur.": A4 met openingsuren en uitzonderlijke sluitingsdagen aan de deur van Pizzeria Fiamma + knop Afdrukken (A4) | beeld-eerst / feature-deur (nieuw) | vraag | licht (crème) | changelog 2026.15y `uren_print_1`, 2026.15d `opening_hours` |
| di 17/11 12:20 — lunch, kort kijkmoment | reel (21,3 s, Eerlijk Werk) | Feature | "Voor. En nu.": apart afrekenen bij Afrekenen, vaste klanten altijd in je tabs, reden Andere kort invullen | reel-voor-na / reel-voorna (nieuw) | contrast | fel (koraal), donkere eindkaart | changelog 2026.15z `split_pay_1`, `vaste_tabs_1`, 2026.16f `void_note_1` |
| wo 18/11 12:40 — lunch, ander piekmoment dan de carrousel | story | Build in public | "Je wachtwoord. Plus zes cijfers.": tweestapsverificatie in 3 stappen | typografisch / story-code (nieuw) | statement | donker | changelog 2026.15w `tweestap_1` |
| wo 18/11 20:45 — na sluiting, administratietijd (bewaren) | carrousel (6) | Ondernemerstips | "€ 80 voor een vat. Wat kost dan één glas?": rekenvoorbeeld vatprijs → verlies → portie → foodcost, "vraag je boekhouder" + SellQo-slide | mini-gids / tip-cover + tip-step + cta-dark | cijfer | donker + licht | changelog 2026.16g `vat_portie_1`, 2026.14x `kaart_food_cost` |
| do 19/11 21:15 — sterkste slot (avond) | reel (24,0 s, Bouwlog) | Feature | "23:10. Laatste gast is weg.": Z-rapport toont wie nog ingeklokt is, zaakvoerder sluit toch af, Rapporten › Horeca (uren, personeelskost, omzet, %), betaalwijzen | reel-flow / reel-flow (donkere variant) | verhaal | donker, lichte eindkaart | changelog 2026.16f `z_uitklokken_1`, 2026.16g `personeelskost_1` |
| vr 20/11 22:05 **(test)** — na het venster, laat op vrijdag; nog nooit geprobeerd | post | Build in public | "Je beheer luistert beter naar jou.": zoeken in instellingen (ook webshops/events), app volgt je taal, zelf je account verwijderen | lijst / buildlog | belofte | donker | changelog 2026.15s `zoek_sporen_1`, 2026.15u `app_taal_1`, 2026.15t `account_verwijderen_1` |
| za 21/11 09:20 — zaterdag kort en vroeg (za-reel 14-11 haalde bereik 74) | reel (20,4 s, Knipoog) | Feature | "POV: Zaterdag. Je zaak is dicht. Je gsm niet.": meldingen pauzeren (een uur / tot morgen 10:00 / tot je ze zelf aanzet), geldt in al je zaken, kassa blijft piepen | reel-pov / reel-pov | pov | licht, donkere eindkaart | changelog 2026.16a `melding_pauze_1` |

Labels (`content_tags`), alle `bucket: explore` behalve wo-carrousel (`exploit`) en vr (`test`, `experiment: tijd`):
ma `feature/beeld-eerst/feature-deur/vraag/middel/link` · di `feature/reel-voor-na/reel-voorna/contrast/middel/link` · wo-story `build/typografisch/story-code/statement/kort/geen` ·
wo `tips/tip/tip-step/cijfer/lang/opslaan` · do `feature/reel-flow/reel-flow/verhaal/lang/delen` · vr `build/lijst/buildlog/belofte/lang/link` · za `feature/reel-pov/reel-pov/pov/kort/profiel`.

Gebruikte changelog-items: `uren_print_1`, `opening_hours`, `split_pay_1`, `vaste_tabs_1`, `void_note_1`, `tweestap_1`, `vat_portie_1`, `kaart_food_cost`, `z_uitklokken_1`, `personeelskost_1`, `zoek_sporen_1`, `app_taal_1`, `account_verwijderen_1`, `melding_pauze_1`.
Gebruikte scènes: openingsuren-A4 aan de deur (Fiamma), kassa voor/nu (tafel 6, tabs Mariette/Dirk/Voetbalploeg, "omgestoten glas"), tweestapscode, vat 20 l / € 80 / 25 cl rekenvoorbeeld, Z-rapport met Sam en Lien + rapport vrijdag, meldingen pauzeren (Fiamma + Atelier Nord). Geen foto's gebruikt.
Muziek: di Eerlijk Werk (96 BPM, intro 4 tellen, scènes 8 tellen = 5 s), do Bouwlog (112 BPM, 8 tellen = 4,286 s), za Knipoog (104 BPM, 6 tellen = 3,462 s); alle drie start 0 s.
Nog niet gebruikt: `reservatie_herinnering_1`, `menukaft_a4_1`, `menu_vrij_1` (wifi-code op je menukaart), `setup_skip_1`, `vrije_ruimte_1` (strook naast het zaalplan), `tabs_sort_2`, `personeel_archief_1`, `kassa_wissel_1`, `kassa_knop_1`, `table_together`, `qr_menu_allergen_filter`, `qr_order_progress`, `qr_staff_call`, `dining_courses`, `kassa_staff_hours`, `settings_search`, `addon_self_serve`, `printful_auto_forward`, `photo_order`, demowinkels (/voorbeelden), overstappen, prijzen per plan.
In SellQo gezet op 15-11: 7 rijen, alle `pending_approval` (3 reels met `video_url` = `-muziek.mp4` en `music_hint.track`), recepten via net.http_get (md5 gecontroleerd), uurcontrole zonder dubbels, melding `social_posts_ready` verstuurd.

## Week van 2026-11-09

Gemaakt op 08-11 door de weektaak. Instagram **gekoppeld**: alle 7 items `pending_approval` (geen stickers deze week; de drie reels met bibliotheeknummer gaan na "Week goedkeuren" vanzelf online).
**Drie reels** (Akke, 01-11): do-avond op het sterkste slot, di-middag en za-ochtend, elk een ander format en nummer; ze nemen de plaats van de story di en de story za in. Geen vierde reel (geen aparte release-reel nodig: de changelog-items zitten in de reels zelf).
LinkedIn-versies (1200×1200) in `published/2026-11-09/linkedin/`. Meetdata: 13 posts, bereik 0–6, geen signalen van Akke, `lessen.md` leeg.
Toegepast uit de data (nog geen les in `lessen.md`): de drie carrousels (wo-avond, cta `opslaan`) halen score_48h 100, 120 en 50, gemiddeld 90 tegen ±40 voor de rest → carrousel weer wo-avond met cta `opslaan`, als enige `exploit`. Bij dit bereik (4–6 accounts) blijft het een zwak signaal.
Geen eigen links in captions (overal "link in bio"), dus geen UTM nodig. Geen prijzen in beeld of caption (enkel demoprijzen op de menukaart van Pizzeria Fiamma).

| Dag + uur | Wat | Pijler | Onderwerp | Format / template | Hook | Licht/donker | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 09/11 07:40 — vóór de zaak opengaat | post | Feature | "Je kaart op papier. In je eigen kleuren.": A5-boekje van Pizzeria Fiamma (kaft + binnenkant met allergeennummers en QR) | beeld-eerst / feature-print (nieuw) | belofte | licht (crème) | changelog 2026.15k `menu_card_print` |
| di 10/11 12:35 — lunch, het moment uit de reel zelf | reel (23,6 s, Kassa Groove) | Feature | "12:05. Het begint te regenen.": Nu-paneel → terras dicht, QR-menu op het terras gesloten, keuken pauzeren (dranken blijven), dagschotel | reel-ui / reel-tegels (nieuw) | verhaal | donker, lichte eindkaart | changelog 2026.15g `now_panel`, `zone_closed`, `daily_special`, 2026.15h `kitchen_pause_drinks` |
| wo 11/11 12:15 — lunch, ander piekmoment dan de carrousel | story | Bewijs | "Jouw zaak als demowinkel.": 3 stappen (menukaart sturen → wij bouwen → rondklikken en pas daarna beslissen) | lijst / story-steps (nieuw) | statement | licht (crème + koraal) | landing.examples.own_* |
| wo 11/11 20:55 — na sluiting, administratietijd (bewaren) | carrousel (6) | Ondernemerstips | "€10.000. Daarboven verandert de btw op je factuur.": afstandsverkopen aan particulieren in de EU, drempel, btw van de klant, OSS, "vraag je boekhouder" | tip / tip-bigcijfer (nieuw) + tip-step + cta-dark | cijfer | donker + licht | EU-btw-regels e-commerce sinds 1-7-2021; landing.core.invoices_text |
| do 12/11 21:20 — sterkste slot (avond) | reel (23,8 s, Focus) | Feature | "Het internet valt weg.": kassa-noodmodus op het hoofdtoestel (30 s, aantikken + bon op scherm, afrekenen contant/terminal/QR, in volgorde terug) | reel-vraag / reel-vraag (nieuw) | vraag | licht, donkere eindkaart | changelog 2026.15q `kassa_noodmodus_1` |
| vr 13/11 17:35 **(test)** — einde werkdag, pendel naar huis; nog nooit geprobeerd | post | Build in public | "Vier plekken. Eén logo.": voor/na van logo op website, mails, facturen, kassabon (Atelier Nord) | voor-na / buildlog-voorna (nieuw) | contrast | donker | changelog 2026.15d `branding_one_place` |
| za 14/11 09:10 — zaterdag kort en vroeg | reel (23,5 s, Open Voor Zaken) | Ondernemerstips (seizoen) | "POV: Black Friday" (vr 27/11): je kortingscode klaarzetten, 4 vinkjes (kleine letters, tot 23:59, één keer per klant, enkel bepaalde producten) | reel-lijst / reel-lijst (nieuw) | pov | fel (koraal), donkere eindkaart | landing.core.promos_*; changelog `discount_code_case_insensitive`, `discount_dates_scope`, `discount_once_per_customer`, `cart_discount_totals` |

Labels (`content_tags`), alle `bucket: explore` behalve wo-carrousel (`exploit`) en vr (`test`, `experiment: tijd`):
ma `feature/beeld-eerst/feature-print/belofte/kort/link` · di `feature/reel-ui/reel-tegels/verhaal/middel/link` · wo-story `bewijs/lijst/story-steps/statement/kort/profiel` ·
wo `tips/tip/tip-step/cijfer/lang/opslaan` · do `feature/reel-vraag/reel-vraag/vraag/lang/delen` · vr `build/voor-na/buildlog-voorna/contrast/middel/link` · za `tips/reel-lijst/reel-lijst/pov/kort/opslaan`.

Gebruikte changelog-items: `menu_card_print`, `now_panel`, `zone_closed`, `daily_special`, `kitchen_pause_drinks`, `kassa_noodmodus_1`, `branding_one_place`, `discount_code_case_insensitive`, `discount_dates_scope`, `discount_once_per_customer`, `cart_discount_totals`.
Gebruikte scènes: menukaart-boekje (Pizzeria Fiamma), Nu-paneel + QR-menu terras/keuken/dagschotel (Fiamma, "Calzone della casa"), kassa-noodmodus (Fiamma, tafel 4/7), branding voor/na (Atelier Nord), kortingscode VRIJDAG20. Geen foto's gebruikt.
Muziek: di Kassa Groove (122 BPM, 8 tellen = 3,934 s), do Focus (85 BPM, 6 tellen = 4,235 s), za Open Voor Zaken (116 BPM, 8 tellen = 4,138 s); alle drie start 0 s.
Nog niet gebruikt: `table_together` (samen bestellen aan tafel, één mandje), `kassa_offline_state`, `my_business_settings` + `settings_search` ("tik fooi"), `opening_hours` + `website_horeca` + `horeca_themes`, `qr_menu_allergen_filter`, `qr_order_progress`, `qr_staff_call`, `allergens_declared`, `dining_courses` (gangen), `kassa_staff_hours`, `kaart_food_cost`, `kassa_z_to_odoo`, `horeca_reports_admin`, `addon_self_serve`, `printful_auto_forward`, `photo_order`, barscherm, bonprinters, demowinkels (/voorbeelden, elf winkels), overstappen, prijzen per plan.
Bewust niet: `social_ai_post_proposal` ("Post met AI"): social planning is geen klantfeature volgens README/bible.
In SellQo gezet op 08-11: 7 rijen, alle `pending_approval` (3 reels met `video_url` = `-muziek.mp4` en `music_hint.track`), recepten via net.http_get (md5 gecontroleerd), uurcontrole zonder dubbels, melding `social_posts_ready` verstuurd.

## Week van 2026-11-02

Gemaakt op 01-11 door de weektaak. Instagram **gekoppeld**: posts, carrousel, story di en reel `pending_approval` (reel met bibliotheeknummer, gaat na "Week goedkeuren" vanzelf online); poll-story za `manual` + `sticker`.
LinkedIn-versies (1200×1200) in `published/2026-11-02/linkedin/`. Meetdata (8 posts, bereik 0–6): te weinig voor een les, dus alles `explore` + één testslot.
Toegepast uit de data (nog geen les, <3 posts): de twee avondcarrousels (wo 20:40 en 21:15) scoorden het hoogst (score_48h 100 en 120) → carrousel en reel weer 's avonds. Geen signalen van Akke in social_post_events. `lessen.md` is nog leeg.
Geen eigen links in captions (overal "link in bio"), dus geen UTM nodig. Geen prijzen in beeld of caption (Events Flex: "vaste kost per betaald ticket", bedrag op /pricing).

| Dag + uur | Wat | Pijler | Onderwerp | Format / template | Hook | Licht/donker | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 02/11 08:10 — vóór de zaak opengaat (café's/horeca) | post | Feature | "Bompa Ré zit altijd aan het raam. Nu ook op je zaalplan.": vaste klant op het zaalplan, rekening op naam | ui-scene / feature-zaalplan (nieuw) | verhaal | licht (crème) | changelog 2026.14o `regulars_1` |
| di 03/11 12:25 — lunch, rustig moment | story | Bewijs | "Deze pub crawl verkoopt zijn tickets op SellQo.": echte foto Fonske Crawl 24/10 (regen, groep van achteren, fonske 0eb2b9b0) | beeld-eerst / story-photo (nieuw) | statement | donker + foto | landing.running.fonske |
| wo 04/11 20:50 — na sluiting, administratietijd (bewaren) | carrousel (6) | Ondernemerstips | "Je eerste tickets online verkopen? Check deze 4 dingen." (datums, tickettypes/early bird, plaatsen, scannen) + SellQo-slide | checklist / tip-cover + check-step (nieuw) + cta-dark | belofte | donker + licht | landing.sectors.events, faq events |
| do 05/11 21:10 — sterkste slot (avond) | reel (20,8 s, muziek Knipoog) | Feature | "POV: vrijdag 17 uur, iemand wil een tafel voor 6": Reserveren → aanvraag oranje → bevestigen + mail → tafel paars (Pizzeria Fiamma, Sam) | reel-pov / reel-pov (nieuw) | pov | licht, donkere eindkaart | changelog 2026.14p `reservations_online`, 2026.14n `reservations_1`, landing.scene.horeca |
| vr 06/11 06:50 **(test)** — vóór het venster, nog nooit geprobeerd (vroege vogels) | post | Build in public | "Geen rapport zoeken. Gewoon vragen.": de assistent kent je cijfers (omzet, winst, lijst zonder foto, CSV) | typografisch / buildlog-chat (nieuw) | contrast | donker | changelog 2026.14t `ai_agent_2` |
| za 07/11 09:05 — zaterdag kort en vroeg | story + poll-sticker | Samen | "Wanneer doe jij je administratie?" (Vroeg / Middag / Na sluiting / Zondag) | poll / poll-story (typografische variant) | vraag | licht (crème + koraal) | geen claim; helpt bij POSTTIJDEN |

Labels (`content_tags`), alle `bucket: explore` behalve vr (`test`, `experiment: tijd`):
ma `feature/ui-scene/feature-zaalplan/verhaal/middel/link` · di `bewijs/foto/story-photo/statement/kort/profiel` (people ja) · wo `tips/checklist/check-step/belofte/lang/opslaan` ·
do `feature/reel-pov/reel-pov/pov/middel/link` · vr `build/typografisch/buildlog-chat/contrast/lang/link` · za `samen/poll/poll-story/vraag/kort/reageren`.

Gebruikte changelog-items: `regulars_1`, `reservations_online`, `reservations_1`, `ai_agent_2`. Gebruikte scènes: zaalplan + rekening op naam (Bompa Ré, Jef), reservatie (Pizzeria Fiamma, Sam), events-checklist. Gebruikt beeld: `fonske/photos/2026-10-24/0eb2b9b0…jpg`.
Muziek reel: Knipoog (ElevenLabs, 104 BPM, start 0 s, scènes van 6 tellen = 3,46 s).
In SellQo gezet op 01-11: 6 rijen (5× `pending_approval`, za `manual` + `sticker`), recepten via net.http_get (md5 gecontroleerd), uurcontrole zonder dubbels, melding `social_posts_ready` verstuurd.
Nog niet gebruikt: `addon_self_serve` (zelf een spoor aanzetten), `printful_auto_forward`, `photo_order`, kassa-snel-tikken (14h/j/m), barscherm (14i), bonprinters (14d), QR-tafelrekening online betalen (14a), keukenscherm, demowinkels (/voorbeelden), "jouw zaak als voorbeeld", overstappen uit Shopify/WooCommerce, prijzen per plan.

## Week van 2026-10-19

Gemaakt op 18-10 door de weektaak (vóór de week van 26-10, die er al stond). Instagram **gekoppeld** (@sellqo.app, sinds 17-10):
posts en carrousel `pending_approval`, story di `story` + `pending_approval`, poll-story en reel `manual` (sticker / music).
LinkedIn-versies (1200×1200) in `published/2026-10-19/linkedin/`. Nog geen meetdata (`social_post_performance` leeg, geen signalen):
alles `explore`, één testslot. Geen eigen links in captions (overal "link in bio"), dus geen UTM nodig deze week.
Bewust **geen prijzen**: pakketten en limieten wijzigden deze week (changelog 2026.12q/t; Free nu 10 producten/20 bestellingen, Events Flex €0,69) → eerst Akke (bible §9).

| Dag + uur | Wat | Pijler | Onderwerp | Format / template | Hook | Licht/donker | Bron |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ma 19/10 07:50 — vóór de zaak opengaat | post | Feature | "Verkocht aan de kassa. Ook weg uit je webshop.": kassabon + webshopkaart, één voorraad (Atelier Nord, Mok Fjord) | ui-scene / feature-split (nieuw) | belofte | licht (crème) | landing.core.pos_text, faq kassa |
| di 20/10 12:20 — lunch, rustig moment | story | Bewijs | "Onze eigen webshop. Ons eigen platform.": echte schermafbeelding vanxcel.be | beeld-eerst / story-screenshot (nieuw) | statement | donker + foto | landing.running.vanxcel, core.orders_text |
| wo 21/10 20:40 — na sluiting, administratietijd (bewaren) | carrousel (6) | Ondernemerstips | "Overstappen: 4 dingen die niet kloppen" (producten opnieuw intikken, geld bij het platform, weken werk, gegevens kwijt) | mythe-feit / tip-cover + myth-fact (nieuw) + cta-dark | contrast | donker + licht | landing.faq (overzetten, betaalmethoden, gegevens), core.shop_text, hero.trust |
| do 22/10 21:05 — sterkste slot (avond) | reel (15 s, stil) | Feature | "Van ticket tot deur. 3 stappen.": kopen → QR per mail → scannen met je gsm (Leuven Pub Crawl) | reel-tekst (3 stappen, nieuw t.o.v. flow) / reel-steps | cijfer | licht, donkere eindkaart | landing.sectors.events, landing.scene.events |
| vr 23/10 14:50 **(test)** — horecadal tussen lunch- en avondservice | post | Build in public | "Diavola op? Eén tik. Overal.": per gerecht waar te bestellen + "Op voor vandaag" | achter-de-schermen / buildlog-ui (variant) | verhaal | donker | changelog 2026.12r `horeca_channels`, labels nl.json admin.storefront.food |
| za 24/10 09:15 — zaterdag kort en vroeg | story + poll-sticker | Samen | "Waar gaat jouw tijd naartoe?" (Facturen / Voorraad / Bestellingen / Social media) | poll / poll-fel (nieuw, koraal, typografisch) | vraag | fel (koraal) | geen claim |

Labels (`content_tags`), allemaal `bucket: explore` behalve vr (`test`, `experiment: tijd`):
ma `feature/ui-scene/feature-split/belofte/kort/link` · di `bewijs/screenshot/story-screenshot/statement/kort/profiel` · wo `tips/mythe-feit/myth-fact/contrast/lang/opslaan` ·
do `feature/reel-tekst/reel-steps/cijfer/middel/link` · vr `build/achter-de-schermen/buildlog-ui/verhaal/lang/link` · za `samen/poll/poll-fel/vraag/kort/reageren`.

Gebruikte changelog-items: `horeca_channels`. Gebruikte scènes: retail-kassa (Atelier Nord), events (Leuven Pub Crawl), horeca-gerecht (Pizzeria Fiamma, Diavola). Gebruikt beeld: `studio-akke/media/site-vanxcel.jpg`.
Muziek reel (SocialPilot, 12–25 okt 2026, niet herhalen): Rikas – Last Train to London, Andrea Vanzo – Autumn Journey, Adrián Berenguer – October.
Nog niet gebruikt: keukenscherm (Fiamma), deurscanner bij slecht bereik, zaalplannen, combitickets/munten, demowinkels (/voorbeelden), "jouw zaak als voorbeeld", homepage-secties, opgeruimde zijbalk.

## Week van 2026-10-26 (eerste week)

Instagram niet gekoppeld: alles op `manual` in SellQo (Akke post zelf). LinkedIn-versies (1200×1200) in `published/2026-10-26/linkedin/`.

| Dag | Wat | Pijler | Onderwerp | Template | Bron |
| --- | --- | --- | --- | --- | --- |
| ma 26/10 18:00 | post | Feature | "Eén bestelling. Drie dingen geregeld.": bestelling, factuur, voorraad (demowinkel Atelier Nord, Mok Fjord) | feature | landing.scene.retail, landing.core |
| di 27/10 18:05 | story | Build in public | "Gebouwd in Oud-Heverlee. Getest op onze eigen zaken.": VanXcel, Fonske Crawl, Loveke | story-dark | landing.facts, landing.running |
| wo 28/10 12:00 | carrousel (6) | Ondernemerstips | "Peppol in 60 seconden": wat, wie (sinds 1 jan 2026, B2B), PDF telt niet, particulieren niet, in SellQo (Odoo, Pro) | tip-cover, tip-step, cta-dark | landing.faq Peppol |
| do 29/10 19:00 | reel (14 s, stil) | Feature | "Eén bestelling. Alles mee.": geanimeerde flow webshop → bestellingen → factuur → voorraad (webshop, kassa, bol.com binnen het half uur) | reel-flow | landing.scene.retail, landing.core |
| vr 30/10 12:00 | post | Build in public | "Je productfoto's, eindelijk op orde.": mediabibliotheek, fotostandaard, bijsnijden zonder AI-credits | buildlog | changelog 2026.12j, 2026.12k |
| za 31/10 18:05 | story + poll-sticker | Samen | "Wat verkoop jij?" (Producten / Horeca / Events) | poll-story | landing.hero.doors |

Gebruikte changelog-items: `media_library_all_photos`, `photo_standard`, `photo_editor_frame`, `media_library_ai_social`.
Gebruikte scènes: retail (Atelier Nord). Nog niet gebruikt: horeca (Pizzeria Fiamma), events (Leuven Pub Crawl / Fonske), kassa, bol.com apart, Events Flex, demowinkels (/voorbeelden), "jouw zaak als voorbeeld", overstappen uit Shopify/WooCommerce, prijzen per plan.

## Week 16 nov 2026: genres v2, opnieuw gemaakt op 16-11 (Akke: "mega variatie")
Wo–zo opnieuw gemaakt in een eigen genre per item (shared/GENRES.md). Bron: weeks/2026-11-16-g/. Oude versies blijven in weeks/2026-11-16/ (niet gebruikt).
- e4cca352 · genre `terminal` · template `g-terminal` (opnieuw gemaakt)
- 15ed933d · genre `bierviltje` · template `g-bierviltje` (opnieuw gemaakt)
- 4d81da2c · genre `bon-print` · template `g-reel-bonprint` · muziek funk-kassa-percussie.mp3 + sting (opnieuw gemaakt)
- acb9e3c4 · genre `dagboek` · template `g-dagboek` (opnieuw gemaakt)
- 97570c9c · genre `pov-tik` · template `g-reel-povtik` · muziek bossa-terras.mp3 + sting (opnieuw gemaakt)
