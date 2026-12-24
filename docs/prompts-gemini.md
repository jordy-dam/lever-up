# Gemini-prompts Lever-up

Eén document voor alle beelden. Alles werkt met **contactbladen**: zes beelden in een raster van 3 kolommen en 2 rijen op één plaatje, in dezelfde zaal en met dezelfde Lev. Jij maakt het blad, ik knip het in losse bestanden en plaats ze in de app. De oudere promptdocumenten staan in `docs/archief/`.

## Stand van zaken

| Beeldset | Waar in de app | Stand | Bestanden |
|---|---|---|---|
| Karakterblad van Lev | referentie voor alles | klaar | `assets/lev/character-sheet.webp` |
| Spierkaart (voor en achter) | uitgelicht oefeningscherm | klaar | `assets/muscles/` |
| Avatars (6) | header, profiel | klaar | `assets/avatars/a1..a6.webp` |
| Rangbeelden (Lev + 5 rangen) | Voortgang, Level up | klaar | `assets/ranks/` |
| **Lev-poses (6)** | rustscherm, afronden | **klaar (2026-10-11)** | `assets/lev/pose-*.webp` |
| Oefeningen per soort (24, 4 bladen) | kaarten in Extra | Duwen klaar, rest later | `assets/cards/<id>.webp` |
| **Begin- en eindstand (17 oefeningen, 2 klaar)** | wisselend plaatje op het uitgelichte scherm en het focusscherm | **volgende (2026-12-15)** | `assets/exercises/<naam>-start\|end.webp` |
| Badges (4) en app-icoon | Voortgang, telefoon | later | `assets/badges/`, `assets/icons/` |

## Zo werk je

1. Geef bij **elke** prompt het karakterblad van Lev mee (`assets/lev/character-sheet.webp`).
2. Plak het **stijlblok** hieronder, en daarna de prompt van het blad.
3. Heb je al een goedgekeurd blad (bijvoorbeeld de rangbeelden)? Voeg dat ook toe als tweede referentie: "zelfde zaal, zelfde camera, zelfde stijl".
4. Sla het blad op als PNG in `assets/_raw/` en geef het aan mij, of knip het zelf met het commando onderaan.
5. Niet goed? Zeg wat er mis is in plaats van "maak opnieuw". Een afwijkende zaal of een andere Lev is wel een reden om opnieuw te beginnen.

## Stijlblok (plak dit vóór elke prompt)

```
Gebruik de bijgevoegde karakterreferentie voor Lev: een atletische man van rond de dertig, korte donkere haren, donkerblauwe pet met een lime-groen ringetje als logo, helderblauw sportshirt, donkere short, grijze sokken, donkere sportschoenen. Vriendelijke, zelfverzekerde uitdrukking. Teken hem exact zo, met hetzelfde gezicht, dezelfde proporties en dezelfde kleding.

Stijl: platte 2D-cartoon, schone dikke contouren, vlakke kleurvlakken met eenvoudige schaduwvlakken, geen gradients, geen fotorealisme, geen 3D-glans. Lichtinval altijd van linksboven, zachte schaduw op de vloer rechts van Lev. Geen tekst, geen logo's, geen watermerk, geen extra personen.

Achtergrond (in elk beeld identiek): volledig effen donkerblauw (#101c38), geen wand, geen paneelband, geen rek, geen schijven, geen ramen, geen verloop. Alleen een egale vloer in iets lichter leisteenblauw (#1a2540) met een zachte schaduw onder Lev en de uitrusting, vloerlijn op 82% van de hoogte. Niets anders in beeld dan Lev en de uitrusting van de oefening. Kleurpalet beperkt tot marineblauw, leisteen, Lev's blauw, huidtinten en staal-grijs voor de uitrusting; lime alleen als ringetje op de pet.

Camera (vast): zijaanzicht op borsthoogte, horizontaal, geen perspectiefvertekening. Lev en zijn uitrusting staan als één geheel in het midden, volledig in beeld, met ruime marge rondom. De hele uitrusting past in het beeld, ook de stang of de palen helemaal tot boven en onder. Lev is ongeveer 60% van de beeldhoogte; de uitrusting mag hoger zijn.

Uitvoering: toon de oefening technisch exact zoals beschreven, in het midden van de beweging, zonder extra bewegingen of hulpmiddelen. Bij twijfel: de beschrijving volgt letterlijk, geen eigen interpretatie.
```

## Klaar: Lev-poses (1 blad, niet opnieuw maken)

Waar: het rustscherm toont `pose-tired` in de ring (de andere kunnen daar later wisselen), de rest is voor het afrondpaneel en tips. Tot die tijd gebruikt de app Lev's gezicht.

```
Maak één afbeelding met zes beelden in een raster van 3 kolommen en 2 rijen (3:2 liggend, bijvoorbeeld 3072 x 2048). Elk beeld staat in een eigen vierkant van exact dezelfde grootte, zonder kaders, tekst of nummers, in de vaste zaal uit de stijlinstructie, Lev volledig in beeld en in het midden. Vriendelijk en een beetje grappig.

Bovenste rij, van links naar rechts:
1. Moe maar tevreden: Lev staat voorovergebogen met zijn handen op zijn knieën, een zweetdruppel, een grijns.
2. Water drinken: Lev drinkt uit een bidon, hij leunt ontspannen met een elleboog op het klimrek.
3. Rekken: Lev rekt zijn armen boven zijn hoofd uit en zijn ogen zijn dicht, een lange ademhaling.
Onderste rij, van links naar rechts:
4. Juichen: Lev springt met beide armen omhoog en een brede lach.
5. Duim omhoog: Lev kijkt de kijker aan en steekt zijn duim op.
6. Idee: Lev wijst met een vinger omhoog, boven zijn hoofd een kleine lamp, zijn andere hand op zijn heup.
```

## Later: oefeningen per soort voor de kaarten (4 bladen; Duwen is klaar)

Eén sleutelbeeld per oefening, in het midden van de beweging. Het dient voor de kaart, het focusscherm en het uitgelichte scherm; de app pakt `assets/cards/<id>.webp` voor alle drie. Gebruik het stijlblok plus het blad voor één soort. Alle vier delen deze opbouw (herhaal die dus in elk blad):

```
Maak één afbeelding met zes beelden in een raster van 3 kolommen en 2 rijen (3:2 liggend, bijvoorbeeld 3072 x 2048). Elk beeld staat in een eigen vierkant van exact dezelfde grootte, zonder kaders, tekst of nummers, in de vaste zaal uit de stijlinstructie, Lev volledig in beeld en in het midden, met de uitrusting van de oefening erbij. Je ziet duidelijk hoe de oefening wordt gedaan.
```

**Blad Duwen** (`cards-duwen.png`, volgorde p1a p1b p2a p2b p3a p3b)
```
Bovenste rij: 1. Incline push-ups: handen op een stevige bank, schuine plank. 2. Langzame wall push-ups: schuin tegen de muur, handen op de muur, borst dichtbij. 3. Push-ups: klassieke push-up op de vloer, plank bovenaan.
Onderste rij: 4. Pike push-ups: omgekeerde V op de vloer, hoofd tussen de armen. 5. Parallette push-ups: twee lage parallettes, borst laag ertussen. 6. Ring push-ups: handen op lage ringen, push-up.
```

**Uitvoeringsregels (herhaal in elk blad)**: de prompts hieronder beschrijven elke oefening met vier vaste punten: houding van het lichaam, plek en vorm van de uitrusting, handgreep en richting. Gemini verwisselt anders hangen en duwen en chin-up en pull-up. Voeg dit toe onder de beschrijvingen:

```
Let op: dit zijn trek- en hangbewegingen waar dat staat. Bij elke hangoefening hangt Lev ONDER de stang of ringen met zijn armen boven zijn hoofd, zijn voeten van de grond (behalve bij ring rows). Hij staat of ligt NIET op de grond te duwen. De stang is een horizontale stalen stang tussen twee verticale palen; de palen zijn minstens 40 cm langer dan Lev lang is en staan volledig in beeld, de stang zit boven Lev's hoofd. Handgreep: pull-up = handpalmen van Lev af (overhand, schouderbreed of iets breder); chin-up = handpalmen naar Lev toe (onderhand, schouderbreed); ringen = neutraal, handpalmen naar elkaar. Controleer: palen hoger dan de persoon, juiste greep, juiste houding.
```

**Blad Trekken** (`cards-trekken.png`, volgorde t1a t1b t2a t2b t3a t3b)
```
Bovenste rij: 1. Ring rows, hoge hoek: bijna rechtop hangend aan ringen, borst naar de ringen. 2. Scapula-hang: Lev hangt onder een rekstok met gestrekte armen boven zijn hoofd, voeten van de grond, overhandse greep (handpalmen van hem af), schouders omlaag getrokken. 3. Ring rows, lage hoek: bijna horizontaal onder de ringen.
Onderste rij: 4. Chin-up negatives: Lev hangt onder de stang met onderhandse greep (handpalmen naar hem toe), armen half gebogen, kin net boven de stang, langzaam zakkend. 5. Pull-ups: Lev hangt onder de stang met overhandse greep (handpalmen van hem af), kin boven de stang, voeten van de grond. 6. Ring rows, voeten verhoogd: horizontaal onder de ringen, voeten op een lage houten kist.
```

**Blad Core** (`cards-core.png`, volgorde c1a c1b c2a c2b c3a c3b)
```
Bovenste rij: 1. Dead bug: liggend op een dunne mat, tegengestelde arm en been gestrekt. 2. Plank: onderarmplank, rechte lijn. 3. Hollow hold: liggend op een mat, schouders en benen los van de grond, onderrug plat.
Onderste rij: 4. Hanging knee raises: hangend aan een stang, knieën naar de borst. 5. Tuck L-sit op parallettes: opgetrokken knieën in steun op twee parallettes. 6. Hollow rocks: gewiegd in een stijve hollow positie op een mat.
```

**Blad Benen** (`cards-benen.png`, volgorde l1a l1b l2a l2b l3a l3b)
```
Bovenste rij: 1. Squats: diepe squat, armen naar voren. 2. Glute bridges: liggend op een mat, heupen omhoog, schouders op de mat. 3. Split squats: diepe split squat, rechtop.
Onderste rij: 4. Wall sit: rug plat tegen de muur, bovenbenen horizontaal. 5. Pistol squat naar bank: zakkend op één been naar een bank, het andere been gestrekt voor. 6. Jump squats: in de lucht, benen gestrekt, armen omhoog.
```

## Later: doelstappen (2 bladen, 11 beelden)

De elf extra stappen voor de paden naar Front lever, L-sit en Handstand (zie `DECISIONS.md`, 2026-10-12). Zelfde opbouw, stijlblok en uitvoeringsregels als hierboven; ze gaan naar `assets/cards/<id>.webp` (fl1 t/m hs4). Het zesde vak van blad 2 laat je leeg (een lege, effen achtergrond).

**Blad Doel 1** (`cards-doel-1.png`, volgorde fl1 fl2 fl3 fl4 fl5 ls1)
```
Bovenste rij: 1. Tuck front lever: Lev hangt aan een rekstok of ringen, armen recht, knieën bij de borst, rug horizontaal, lichaam parallel aan de grond. 2. Advanced tuck front lever: zelfde, maar de heupen open en de rug bijna horizontaal, knieën nog gebogen. 3. One-leg front lever: horizontaal, één been gestrekt, het andere been getuckt.
Onderste rij: 4. Straddle front lever: horizontaal, benen wijd en gestrekt. 5. Front lever hold: horizontaal als een plank, hele lichaam recht, benen samen en gestrekt. 6. One-leg L-sit: in steun op twee parallettes, één been recht naar voren, het andere been getuckt.
```

**Blad Doel 2** (`cards-doel-2.png`, volgorde ls2 hs1 hs2 hs3 hs4, zesde vak leeg)
```
Bovenste rij: 1. L-sit op parallettes: in steun op twee parallettes, beide benen recht en samen naar voren, schouders omlaag. 2. Wall plank: Lev in plankhouding met zijn voeten tegen een muur, handen op de vloer onder zijn schouders. 3. Handstand tegen de muur: Lev staat op zijn handen met zijn borst en buik naar de muur gedraaid, voeten tegen de muur, lichaam recht.
Onderste rij: 4. Handstand met muurtikjes: handstand nabij de muur, één voet net los van de muur. 5. Vrije handstand: Lev staat vrij op zijn handen, lichaam recht, tenen gestrekt, ver van de muur. 6. Leeg vak.
```

## Losse prompts: de vier hangoefeningen

Eén plaatje per prompt, vierkant (1:1, bijvoorbeeld 2048 x 2048). Geef het karakterblad mee, plak het stijlblok en daarna de prompt. De regels staan in elke prompt zelf, zodat ze niet verloren gaan.

Gedeeld voor alle vier (zit al in de prompts, hier ter controle): Lev hangt ONDER de stang, armen boven zijn hoofd; twee verticale stalen palen, minstens 40 cm hoger dan Lev, volledig in beeld van vloer tot boven; de stang horizontaal tussen de palen boven Lev; effen achtergrond.

**Scapula-hang** (`t1b`)
```
Eén afbeelding, vierkant, van Lev in een scapula-hang. Zijaanzicht. Een horizontale stalen stang tussen twee verticale stalen palen; de palen staan helemaal in beeld, van de vloer tot boven de stang, en zijn duidelijk hoger dan Lev, de stang zit boven zijn hoofd. Lev hangt ONDER de stang, zijn voeten hangen vrij boven de vloer. Zijn armen zijn volledig gestrekt omhoog, overhandse greep: zijn handpalmen wijzen van hem af, handen iets breder dan zijn schouders. Zijn schouders zijn actief omlaag getrokken (hij hangt "gespannen", niet slap), borst iets naar voren. Hij kijkt rustig voor zich uit. Hij staat niet op de grond en hij duwt niet.
```

**Chin-up negatives** (`t2b`)
```
Eén afbeelding, vierkant, van Lev in de langzame zakkende fase van een chin-up. Zijaanzicht. Een horizontale stalen stang tussen twee verticale stalen palen; de palen staan helemaal in beeld, van de vloer tot boven de stang, en zijn duidelijk hoger dan Lev, de stang zit boven zijn hoofd. Lev hangt ONDER de stang, voeten vrij boven de vloer, kin net boven de stang, armen ongeveer halfgebogen. Onderhandse greep: zijn handpalmen wijzen NAAR HEM TOE, handen op schouderbreedte, duimen om de stang. Zijn gezicht toont inspanning en controle. Hij staat niet op de grond en hij duwt niet.
```

**Pull-ups** (`t3a`)
```
Eén afbeelding, vierkant, van Lev bovenaan een strakke pull-up. Zijaanzicht. Een horizontale stalen stang tussen twee verticale stalen palen; de palen staan helemaal in beeld, van de vloer tot boven de stang, en zijn duidelijk hoger dan Lev, de stang zit boven zijn hoofd. Lev hangt ONDER de stang, voeten vrij boven de vloer, zijn kin boven de stang, borst naar de stang, ellebogen naar beneden en naar achter. Overhandse greep: zijn handpalmen wijzen VAN HEM AF, handen iets breder dan schouderbreed. Zijn lichaam is recht en gespannen. Hij staat niet op de grond en hij duwt niet.
```

**Hanging knee raises** (`c2b`)
```
Eén afbeelding, vierkant, van Lev bovenaan een hanging knee raise. Zijaanzicht. Een horizontale stalen stang tussen twee verticale stalen palen; de palen staan helemaal in beeld, van de vloer tot boven de stang, en zijn duidelijk hoger dan Lev, de stang zit boven zijn hoofd. Lev hangt ONDER de stang met gestrekte armen, overhandse greep (handpalmen van hem af), handen op schouderbreedte, voeten vrij boven de vloer. Zijn knieën zijn opgetrokken tot voor zijn borst, bovenbenen ongeveer horizontaal of hoger, onderbenen hangend, zijn bekken licht gekanteld. Hij staat niet op de grond en hij duwt niet.
```

Controle per resultaat: zijn de palen hoger dan Lev en volledig in beeld, hangt hij onder de stang, klopt de greep? Zo niet, zeg welk van de drie fout is.

Knippen (één vierkant plaatje per bestand):

```
python3 tools/sheet-cut.py assets/_raw/hang-t1b.png assets/cards t1b --cols 1
python3 tools/sheet-cut.py assets/_raw/hang-t2b.png assets/cards t2b --cols 1
python3 tools/sheet-cut.py assets/_raw/hang-t3a.png assets/cards t3a --cols 1
python3 tools/sheet-cut.py assets/_raw/hang-c2b.png assets/cards c2b --cols 1
```

## NU: begin- en eindstand per oefening (17 beelden-paren)

Dezelfde stijl als de twee paren die er al zijn en goedgekeurd zijn: **Parallette push-ups** (`assets/_raw/parallette-push-ups-sheet.webp`) en **Pull-ups** (`assets/_raw/pull-ups-sheet.png`). Eén afbeelding per oefening, met twee panelen naast elkaar: links de beginstand, rechts de eindstand. De app wisselt ze af op het uitgelichte scherm en het focusscherm. Gaat dit boven de kaartbeelden in: heeft een oefening een paar, dan toont de app dat; anders het kaartbeeld of "Plaatje volgt".

Let op: deze stijl wijkt af van het stijlblok hierboven (lichtgrijze achtergrond in plaats van marineblauw). Dat is bewust, Jordy koos het parallettes-paar als maatstaf. Gebruik voor deze paren het blok hieronder, niet het stijlblok.

Alle oefeningen hebben genoeg aan twee standen. Bij houdingen die je vasthoudt (Plank, Hollow hold, Side plank, Frog stand, Prone cobra) is links het opzetten en rechts de houding zelf.

**Zo werk je**

1. Geef **twee** referenties mee: het blad **Parallette push-ups** (stijl, achtergrond, camera) en het **karakterblad** (`assets/lev/character-sheet.webp`, Lev zelf). Begin een nieuw gesprek in de beeldgenerator: een oud gesprek met het navy stijlblok trekt Lev naar de cartoonversie.
2. Plak het **pareblok**, en daarna de regel van de oefening.
3. Sla op als `assets/_raw/ex-<naam>.png` (de naam staat bij elke oefening) en geef het aan mij, of knip zelf (onderaan).
4. Controle per resultaat: is het dezelfde Lev in beide panelen, staat de uitrusting op dezelfde plek, en klopt de beweging? Zo niet, zeg welk van de drie fout is.

**Pareblok (plak dit vóór elke oefening)**

```
Gebruik de bijgevoegde afbeelding als exacte referentie voor stijl, personage, achtergrond en camera. Maak één liggende afbeelding (16:9) met twee panelen van gelijke grootte naast elkaar. Links: de beginstand van de oefening. Rechts: de eindstand van dezelfde oefening. In beide panelen dezelfde Lev, dezelfde uitrusting op dezelfde plek, dezelfde camera en hetzelfde licht; alleen Lev's houding verandert.

Lev: precies de man uit de referentie, met hetzelfde gezicht (hoekige kaak, rechte neus, smalle ogen), dezelfde gespierde bouw (brede schouders, duidelijke armspieren) en dezelfde verhoudingen. Korte donkere haren, donkerblauwe pet met een lime-groen ringetje als logo, helderblauw sportshirt, donkere short, grijze sokken, donkere sportschoenen. Geconcentreerde, rustige uitdrukking. Geen rond cartoongezicht, geen grote ogen, geen slanker of jonger lichaam.

Stijl: precies de tekenstijl van de referentie: semi-realistische illustratie met zachte schaduwen en dunne, donkere contouren in de kleur van het vlak. Geen dikke zwarte stripcontouren, geen comic-stijl. Effen lichtgrijze achtergrond, zachte schaduw op de vloer onder Lev. Camera: zijaanzicht, iets van boven, Lev en de uitrusting in het midden van elk paneel, volledig in beeld met ruime marge rondom (ook bij liggende oefeningen: hoofd en voeten niet afgesneden). Geen tekst, geen nummers, geen pijlen, geen logo's, geen extra personen.

Toon de oefening technisch precies zoals hieronder beschreven, zonder eigen interpretatie.
```

### Rustbeelden in de nieuwe stijl (3)

Het rustscherm toont nu nog de oude cartoon-Lev (`assets/lev/pose-tired|water|stretch.webp`, oktober). Maak ze opnieuw in de stijl van de paren. Eén **vierkante** afbeelding per houding (1:1), met dezelfde twee referenties (blad Parallette push-ups en karakterblad), in een nieuw gesprek. Plak het **rustblok** en daarna de regel van de houding. Sla op als `assets/_raw/rest-<naam>.png` en geef ze aan mij; ik zet ze om naar `assets/lev/pose-<naam>.webp`.

```
Gebruik de bijgevoegde afbeelding als exacte referentie voor stijl, personage, achtergrond en licht. Maak één vierkante afbeelding (1:1) van Lev tijdens de rust tussen twee oefeningen. Lev: precies de man uit de referentie, met hetzelfde gezicht (hoekige kaak, rechte neus, smalle ogen), dezelfde gespierde bouw en verhoudingen. Korte donkere haren, donkerblauwe pet met een lime-groen ringetje als logo, helderblauw sportshirt, donkere short, grijze sokken, donkere sportschoenen. Stijl: semi-realistische illustratie met zachte schaduwen en dunne, donkere contouren, geen stripstijl. Effen lichtgrijze achtergrond, zachte schaduw op de vloer. Lev staat in het midden, volledig in beeld van pet tot schoenen, met ruime marge rondom. Geen tekst, geen logo's, geen extra personen.
```

- `tired`: Lev staat licht voorovergebogen met zijn handen op zijn knieën, hijgt even uit, een paar zweetdruppels, tevreden blik.
- `water`: Lev staat rechtop en drinkt uit een zwarte sportbidon, andere hand ontspannen langs zijn zij.
- `stretch`: Lev staat rechtop en rekt zijn schouder: één arm gestrekt voor zijn borst, met de andere arm tegen zich aan getrokken.

### Ronde 1: wat in je programma's staat (14)

Dit zijn de oefeningen van Thuis, fase 1 en 2 die nog geen beeld hebben.

**Incline push-ups** (`ex-incline-push-ups.png`, p1a)
```
Oefening: incline push-up met de handen op de rand van een stevige houten bank op kniehoogte. Links: armen gestrekt, lichaam in één rechte schuine lijn van hoofd tot hielen, voeten op de vloer. Rechts: ellebogen gebogen, borst vlak boven de rand van de bank, lichaam nog steeds één rechte lijn, billen niet omhoog.
```

**Pike push-ups** (`ex-pike-push-ups.png`, p2b)
```
Oefening: pike push-up op de vloer. Links: omgekeerde V, handen op de vloer iets breder dan de schouders, armen gestrekt, heupen hoog, benen bijna gestrekt, hoofd tussen de armen. Rechts: ellebogen gebogen, kruin van het hoofd vlak boven de vloer tussen en iets voor de handen, heupen blijven hoog.
```

**Prone cobra** (`ex-prone-cobra.png`, pc1)
```
Oefening: prone cobra, liggend op een dunne donkergrijze mat. Links: Lev ligt plat op zijn buik, voorhoofd net boven de mat, armen langs zijn lichaam met de handpalmen naar de mat. Rechts: borst en handen een paar centimeter los van de mat, schouderbladen naar elkaar geknepen, armen langs het lichaam met de duimen omhoog, nek in het verlengde van de rug, blik naar de vloer, benen blijven op de mat.
```

**Plank** (`ex-plank.png`, c1b)
```
Oefening: onderarmplank op een dunne donkergrijze mat. Links: Lev op zijn knieën en onderarmen, ellebogen recht onder zijn schouders, klaar om op te zetten. Rechts: de plank zelf: op onderarmen en tenen, lichaam in één rechte lijn van hoofd tot hielen, heupen niet omhoog en niet doorgezakt.
```

**Squats** (`ex-squats.png`, l1a)
```
Oefening: squat zonder gewicht. Links: rechtop staan, voeten op heupbreedte, tenen iets naar buiten, armen langs het lichaam. Rechts: diepe squat, bovenbenen minstens horizontaal, hielen op de vloer, knieën in de richting van de tenen, rug recht, armen gestrekt naar voren voor balans.
```

**Push-ups** (`ex-push-ups.png`, p2a)
```
Oefening: push-up op de vloer, handen direct op de vloer (geen parallettes). Links: armen gestrekt, handen onder de schouders, lichaam in één rechte lijn van hoofd tot hielen. Rechts: borst vlak boven de vloer, ellebogen schuin naar achter (niet wijd uit), lichaam nog steeds één rechte lijn.
```

**Bird dog** (`ex-bird-dog.png`, bd1)
```
Oefening: bird dog op een dunne donkergrijze mat. Links: op handen en knieën, handen onder de schouders, knieën onder de heupen, rug plat als een tafel. Rechts: de linkerarm gestrekt naar voren en het rechterbeen gestrekt naar achter, beide horizontaal in één lijn met de rug, rug blijft plat, heupen recht.
```

**Hollow hold** (`ex-hollow-hold.png`, c2a)
```
Oefening: hollow hold op een dunne donkergrijze mat. Links: Lev ligt op zijn rug, armen gestrekt boven zijn hoofd, benen gestrekt, alles op de mat. Rechts: schouders en gestrekte benen een stukje los van de mat, armen gestrekt naast de oren, onderrug plat op de mat, lichaam als een ondiepe banaan.
```

**Dead bug** (`ex-dead-bug.png`, c1a)
```
Oefening: dead bug op een dunne donkergrijze mat. Links: Lev ligt op zijn rug, armen recht omhoog naar het plafond, heupen en knieën in een hoek van 90 graden, onderbenen horizontaal. Rechts: de rechterarm gestrekt naar achter boven het hoofd en het linkerbeen gestrekt vlak boven de vloer; de andere arm en het andere been blijven in de beginstand, onderrug plat.
```

**Glute bridges** (`ex-glute-bridges.png`, l1b)
```
Oefening: glute bridge op een dunne donkergrijze mat. Links: Lev ligt op zijn rug, knieën gebogen, voeten plat op de vloer op heupbreedte, armen langs het lichaam. Rechts: heupen omhoog tot één rechte lijn van schouders tot knieën, schouders en voeten blijven op de vloer, billen aangespannen.
```

**Tuck L-sit op parallettes** (`ex-tuck-l-sit-op-parallettes.png`, c3a)
```
Oefening: tuck L-sit op twee lage parallettes (dezelfde parallettes als in de referentie), parallel naast elkaar op schouderbreedte. Links: Lev zit tussen de parallettes, handen om de grepen, armen gestrekt, voeten nog op de vloer. Rechts: Lev drukt zich op met gestrekte armen, schouders omlaag, knieën opgetrokken tegen de borst, voeten los van de vloer, zwevend tussen de parallettes.
```

**Split squats** (`ex-split-squats.png`, l2a)
```
Oefening: split squat zonder gewicht. Links: rechtop in een grote spreidstand, linkervoet voor, rechtervoet achter op de bal van de voet, handen in de zij. Rechts: diep gezakt, voorste bovenbeen horizontaal, achterste knie net boven de vloer, bovenlichaam rechtop.
```

**Hollow rocks** (`ex-hollow-rocks.png`, c3b)
```
Oefening: hollow rocks op een dunne donkergrijze mat, in een stijve hollow-houding (armen gestrekt naast de oren, benen gestrekt, lichaam als een banaan). Links: naar achter gewiegd: schouders op de mat, benen hoog. Rechts: naar voren gewiegd: onderrug op de mat, schouders hoog, benen laag. In beide panelen exact dezelfde lichaamsvorm, alleen gekanteld.
```

**Pistol squat naar bank** (`ex-pistol-squat-naar-bank.png`, l3a)
```
Oefening: pistol squat naar een lage houten bank (zithoogte) achter Lev. Links: Lev staat op zijn rechterbeen voor de bank, linkerbeen gestrekt naar voren boven de vloer, armen gestrekt naar voren. Rechts: Lev is op één been gezakt tot zijn billen de bank net raken, linkerbeen nog steeds gestrekt naar voren, armen naar voren, rug recht.
```

### Ronde 2: de overige basiskaarten (3)

**Side plank** (`ex-side-plank.png`, sp1)
```
Oefening: zijplank op een dunne donkergrijze mat, camera van voren zodat je de zijkant van de plank ziet. Links: Lev ligt op zijn zij op zijn onderarm, elleboog recht onder de schouder, benen gestrekt en op elkaar, heup nog op de mat. Rechts: heup omhoog tot één rechte lijn van hoofd tot voeten, steunend op onderarm en de zijkant van de onderste voet, bovenste hand in de zij.
```

**Calf raises** (`ex-calf-raises.png`, cr1)
```
Oefening: calf raise op de rand van een houten traptree of lage stevige verhoging. Links: Lev staat met de ballen van zijn voeten op de rand, hielen gezakt tot onder het niveau van de rand, één hand licht tegen een muur voor balans. Rechts: hoog op zijn tenen, hielen zo hoog mogelijk, lichaam recht.
```

**Frog stand** (`ex-frog-stand.png`, fs1)
```
Oefening: frog stand op twee lage parallettes (dezelfde als in de referentie), parallel op schouderbreedte. Links: Lev zit gehurkt, handen om de grepen, ellebogen gebogen, knieën tegen de buitenkant van zijn bovenarmen, voeten op de vloer. Rechts: hij leunt naar voren tot zijn voeten loskomen, knieën rusten op zijn ellebogen, hoofd naar voren, in balans op zijn handen.
```

**Knippen** (één paar per blad; de app pakt het vanzelf op)

```
for n in incline-push-ups pike-push-ups prone-cobra plank squats push-ups bird-dog hollow-hold dead-bug glute-bridges tuck-l-sit-op-parallettes split-squats hollow-rocks pistol-squat-naar-bank side-plank calf-raises frog-stand; do
  [ -f assets/_raw/ex-$n.png ] && python3 tools/sheet-cut.py assets/_raw/ex-$n.png assets/exercises $n-start $n-end --cols 2
done
```

Nog zonder paar, en voorlopig niet nodig omdat ze niet in je programma's staan: Langzame wall push-ups, Ring push-ups, de ring rows, Scapula-hang, Chin-up negatives, Hanging knee raises, Wall sit, Jump squats en de elf doelstappen. Die volgen als je ze gaat doen.

### Warming-up (6 stappen)

De zes stappen van de warming-up (`WARM` in de code). Zelfde werkwijze als de paren hierboven: twee referenties, het **pareblok**, dan de regel van de stap. Sla op als `assets/_raw/warm-<naam>.jpg` (of .png). Het warming-upscherm toont het paar boven de naam van de stap. Alle zes klaar (22 dec): Polsen, Armcirkels, Schouderbladen, Plank naar down dog, Heupen, Diepe squats. Polsen heeft sinds 24 dec ook eigen paren voor de delen Losdraaien (`polsen-losdraaien`, losse vuisten) en Rekken (`polsen-rekken`, arm gestrekt, andere hand buigt de pols).

Knippen (de naam is de stapnaam in kleine letters met streepjes; de app pakt het vanzelf op):

```
python3 tools/pair-cut.py assets/_raw/warm-diepe-squats.jpg assets/exercises diepe-squats
```

**Polsen** (`warm-polsen.png`)
```
Oefening: polsen opwarmen op handen en knieën, op een dunne donkergrijze mat. Links: Lev op handen en knieën, handen plat op de mat recht onder zijn schouders, vingers wijzen naar voren, armen gestrekt; hij leunt iets naar voren zodat zijn schouders net voorbij zijn vingertoppen komen. Rechts: dezelfde houding, maar de handen zijn omgedraaid: handpalmen plat op de mat, vingers wijzen naar zijn knieën, armen gestrekt; hij leunt iets naar achteren, billen richting zijn hielen. In beide panelen een rechte rug en de knieën op dezelfde plek.
```

**Polsen, deel Losdraaien** (`warm-polsen-losdraaien.jpg`), klaar

Eigen paar voor het eerste deel van Polsen (staand, polsen draaien); het paar hierboven blijft voor de twee delen op de mat. Van dichterbij dan de andere paren, anders zijn de polsen op de telefoon niet te zien. Daarom staat de camera in de regel zelf. Knippen met naam `polsen-losdraaien`. Een deel met een eigen paar heeft `i` in `WARM`.
```
Oefening: polsen losdraaien, staand, zonder uitrusting en zonder mat (laat de parallettes uit de referentie weg). Camera, in afwijking van hierboven: Lev schuin van voren, in beeld van zijn pet tot halverwege zijn bovenbenen, met marge boven zijn pet en naast zijn ellebogen. In beide panelen staat Lev rechtop met ontspannen schouders, ellebogen gebogen en dicht langs zijn romp, onderarmen naar voren op borsthoogte, handen als losse vuisten naast elkaar met een handbreedte ertussen. Hij kijkt naar zijn handen. Links: beide polsen omhoog gebogen, de knokkels wijzen naar het plafond. Rechts: beide polsen omlaag gebogen, de knokkels wijzen naar de vloer, halverwege een rustig rondje. Alleen de polsen bewegen: onderarmen, ellebogen, schouders en hoofd staan in beide panelen op precies dezelfde plek. Beide handen volledig zichtbaar, vijf vingers per hand, niets voor de polsen.
```

Variant met de vingers in elkaar (niet gebruikt; de losse vuisten hierboven zijn gekozen):
```
Oefening: polsen losdraaien met de vingers in elkaar, staand, zonder uitrusting en zonder mat (laat de parallettes uit de referentie weg). Camera, in afwijking van hierboven: Lev schuin van voren, in beeld van zijn pet tot halverwege zijn bovenbenen, met marge boven zijn pet en naast zijn ellebogen. In beide panelen staat Lev rechtop met ontspannen schouders, ellebogen gebogen en los van zijn romp, handen voor zijn borst met de handpalmen tegen elkaar en de vingers losjes in elkaar gevlochten. Hij kijkt naar zijn handen. Links: de gevouwen handen zijn naar zijn linkerkant gekanteld, de ene pols hoger dan de andere. Rechts: de gevouwen handen zijn naar zijn rechterkant gekanteld, nu is de andere pols hoger, halverwege een rustig rondje. De handen blijven in beide panelen gevouwen en op dezelfde plek voor zijn borst; alleen de polsen kantelen en de onderarmen bewegen licht mee. Schouders, romp en hoofd staan stil. Beide handen volledig zichtbaar, de vingers om en om en natuurlijk gevlochten, vijf per hand, niets voor de polsen.
```

**Plank naar down dog** (`warm-plank-naar-down-dog.png`)
```
Oefening: van hoge plank naar down dog, op een dunne donkergrijze mat. Links: hoge plank op gestrekte armen, handen recht onder de schouders, lichaam in één rechte lijn van hoofd tot hielen, op de tenen. Rechts: down dog: handen en voeten op precies dezelfde plek als links, heupen hoog omhoog en naar achteren, lichaam in een omgekeerde V, armen en rug in één rechte lijn, hoofd tussen de armen, benen bijna gestrekt, hielen richting de mat.
```

**Armcirkels** (`warm-armcirkels.png`)
```
Oefening: armcirkels, staand, zonder uitrusting. Links: Lev staat rechtop, voeten op heupbreedte, beide armen gestrekt recht naar voren op schouderhoogte. Rechts: dezelfde stand, beide armen gestrekt recht omhoog naast zijn oren, halverwege een grote cirkel. Romp blijft recht, geen holle rug.
```

**Schouderbladen** (`warm-schouderbladen.png`)
```
Oefening: scapula push-up in hoge plank op een dunne donkergrijze mat. In beide panelen gestrekte armen, de ellebogen buigen niet, en het lichaam in één rechte lijn. Links: de borst is tussen de schouders gezakt, de schouderbladen zijn naar elkaar toe getrokken en steken zichtbaar uit op de rug. Rechts: Lev duwt de vloer weg, de bovenrug is licht bol, de schouderbladen liggen breed en plat, de romp staat een paar centimeter hoger dan links.
```

**Heupen** (`warm-heupen.png`)
```
Oefening: heupen losmaken, staand, zonder uitrusting. Links: Lev staat rechtop, voeten op heupbreedte, handen in zijn zij, heupen duidelijk naar één kant uitgeschoven, halverwege een grote cirkel. Rechts: dezelfde stand, handen in zijn zij, één knie hoog opgetrokken tot heuphoogte, standbeen gestrekt, romp rechtop.
```

**Diepe squats** (`warm-diepe-squats.png`)
```
Oefening: diepe squat zonder gewicht. Links: rechtop staan, voeten iets breder dan heupbreedte, tenen iets naar buiten, armen langs het lichaam. Rechts: helemaal onderin de squat, heupen onder kniehoogte, hielen op de vloer, knieën in de richting van de tenen, rug recht, handen voor de borst in elkaar.
```

## Later: badges en app-icoon

- **Badges (blad 2 x 2, `badges-sheet.png`)**: vierkant, platte vormen, lime accent op marineblauw, geen tekst. Volgorde: `eerste-sessie` (ster), `vijf-keer-raak` (een vijf), `consistentie-koning` (kroon boven een kalender), `kaartenjager` (waaier van kaarten). De app tekent nu zelf medailles; de beelden komen later.
- **App-icoon (1 beeld)**: `assets/icons/source-1024.png`, 1024 x 1024, Lev's hoofd met pet in een cirkel op marineblauw met een lime ring, 10% marge rondom. Het icoon in de app is nu een tijdelijk avatarbeeld.

## Klaar (alleen voor opnieuw maken)

**Avatars** (`avatars-sheet.png`, 3 x 2, alleen hoofd en schouders op effen marineblauw #1b2a4d, iedereen met de Lever-up pet en een blauw shirt, niet Lev): 1 man licht, korte bruine haren; 2 man donker, kort krullend zwart haar; 3 man Oost-Aziatisch, kort zwart haar; 4 vrouw licht, bruine staart onder de pet; 5 vrouw donker, lang krullend haar of vlechten onder de pet; 6 vrouw Oost-Aziatisch, lang zwart haar in een staart onder de pet.

**Rangbeelden** (`ranks-sheet.png`, 3 x 2, de vaste zaal, steeds moeilijker): 1 algemeen, Lev zwaait; 2 Groentje, wiebelige push-up op de knieën met een zweetdruppel; 3 Veertje, pull-up aan de stang met één oog dicht en trillende sterretjes; 4 Bar Baas, trots bovenop de stang met duim omhoog; 5 Lucht Ninja, horizontaal aan een paal als een vlag met windstrepen; 6 Legende, zwevend in kleermakerszit met een zachte lichte rand.

## Knippen

Elk blad wordt een rij vierkante webp-bestanden van 512 px. Vereist pillow (`pip install pillow`).

```
python3 tools/sheet-cut.py assets/_raw/poses-sheet.png assets/lev pose-tired pose-water pose-stretch pose-cheer pose-thumbs-up pose-idea
python3 tools/sheet-cut.py assets/_raw/cards-duwen.png assets/cards p1a p1b p2a p2b p3a p3b
python3 tools/sheet-cut.py assets/_raw/cards-trekken.png assets/cards t1a t1b t2a t2b t3a t3b
python3 tools/sheet-cut.py assets/_raw/cards-core.png assets/cards c1a c1b c2a c2b c3a c3b
python3 tools/sheet-cut.py assets/_raw/cards-benen.png assets/cards l1a l1b l2a l2b l3a l3b
python3 tools/sheet-cut.py assets/_raw/badges-sheet.png assets/badges eerste-sessie vijf-keer-raak consistentie-koning kaartenjager --cols 2
```

De app pakt alles vanzelf op zodra een bestand er staat; tot die tijd toont hij een plaatshouder of een getekende terugval.
