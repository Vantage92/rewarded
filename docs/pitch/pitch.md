# Rewarded — Pitch (v5, 28 december 2026)

*Voor het kritische team. Alle getallen en data over de pilot en het geld volgen uit `docs/pilot/besluit-voorjaarspilot.md`, versie 1.3; bij verschil geldt dat document. Verdere onderbouwing: `docs/01-businessplan.md`, `docs/02-productplan.md`, `docs/pilot/voorregistratie.md` en `docs/research/`. Wat "aanname" heet, is niet getoetst. Rekensommen zijn van het strategieteam. Wat alleen via zoekresultaten is gezien, staat zo gemarkeerd.*

*Status: **[B]** is een besluit van de founder van 28 december 2026. **[U]** is uitwerking door het team, te bevestigen door de founder. **[I]** vraagt instemming van de investeerder en is niet afgesproken.*

## In één zin

Rewarded laat studenten samen hun telefoon wegleggen en beloont hun focustijd met status in hun squad en vereniging en met verdiende beloningen. Het is bedoeld om te worden betaald door instellingen die belang hebben bij studiesucces.

## Wat er sinds november veranderde

De pilot met vier experimenten en een start uiterlijk op 4 januari is vervangen. De redenen:

1. **De pilot kon niet op 4 januari starten.** In productie kan niemand inloggen, omdat de mail met de inlogcode niet wordt verstuurd. Ook de vragenlijst en de toesteltest ontbreken.
2. **De toets op blijvend gedrag was te klein om te beslissen.** Klopt de hypothese dat studenten blijven focussen als de punten stoppen, dan herkent de toets dat bij 300 tot 800 deelnemers in 9% tot 34% van de gevallen (simulatie op aannames). Toch hing het bedrag van tranche 2 daarvan af.
3. **De kernvraag werd niet getoetst.** Iedereen kreeg tijdens de tentamens een beloning.

Daarom geldt nu:

- De pilot loopt in de eerste tentamenperiode van het voorjaar. In de junitentamens meten we wie terugkomt. **[B]**
- Er is één experiment: met of zonder punten en catalogus. **[B]**
- Gedrag na afloop van de beloning beschrijven we hooguit. We toetsen en beloven het niet, en er hangt geen geld aan. **[B]**
- Januari en februari zijn voor 10 tot 15 gesprekken met budgethouders. Tekent niemand een intentieverklaring, dan is er geen pilot. **[B]**
- Voor tranche 2 stellen we vier voorwaarden voor. Twee oude vervallen, als de investeerder daarmee instemt. **[I]**

## Het probleem

Studenten kunnen in de weken voor hun tentamens hun telefoon moeilijk wegleggen en weten dat zelf. Focus-apps bestaan al tien jaar: Forest heeft tientallen miljoenen downloads, Opal naar eigen zeggen miljoenen omzet. Toch houden ze gebruikers slecht vast. Dertig dagen na installatie is doorgaans minder dan tien procent nog actief.

De behoefte zit in de tentamenperiodes. Die verschillen per faculteit.

## Het inzicht

Belonen voor telefoonvrije tijd is al geprobeerd. Hold bereikte in Noorwegen naar eigen zeggen veertig procent van de studenten. Pocket Points zat op meer dan tweehonderd Amerikaanse campussen. Beide zakten weg. Ons onderzoek (rapport 01) wijst drie oorzaken aan. De derde lossen we niet op.

1. **Niemand wilde de beloning blijvend betalen.** Merken betalen weinig, want een student die zijn telefoon weglegt, ziet geen advertenties. Bij ons moet de instelling betalen. Of instellingen dat doen, toetsen we in januari en februari. Het beloningsbudget komt uit geboekte omzet of uit een vooraf begrote post met een plafond.
2. **Beloning en controle liepen niet gelijk op.** Zodra er iets te halen is, loont valsspelen. Bij ons bepaalt de sterkte van het bewijs hoe hoog de beloning mag zijn. Op het web zijn er alleen punten en kleine verdiende prijzen, nooit geld.
3. **Het effect verdween zodra de beloning stopte.** Dat hoort bij geldprikkels: van 54 interventies had acht procent na afloop nog een meetbaar effect (rapport 08). Wij claimen geen uitzondering. Een instelling koopt Rewarded per tentamenperiode. Of studenten de volgende periode terugkomen, meten we in juni.

Het bedrijf rust op de vraag of studenten tijdens de tentamens meer focussen omdat ze beloond worden. De pilot toetst een deel daarvan: of studenten met punten en catalogus vaker hun dagdoel halen in de app. Of ze ook meer studeren, bewijst dat niet.

## De oplossing

De web-MVP heeft vier onderdelen.

1. **Focus-engine.** Sessies van 25, 50 of 90 minuten. Een sessie loopt alleen zolang Rewarded zichtbaar op het scherm staat: telefoon met het scherm naar beneden, terwijl de app het scherm aanhoudt. Wie de app verlaat, ziet waarom de sessie stopte.
2. **Dagdoel, weekprestatie en punten.** Het zelfgekozen dagdoel en de weekprestatie staan voorop. Punten per minuut volgen een vaste, gepubliceerde ratio, met een plafond van 300 minuten per dag. Ze zijn inwisselbaar in een vooraf gefinancierde catalogus, niet voor geld. De eerste verzilvering kan na vijf uur getelde focus en een wachttijd van zeven dagen.
3. **Squads, duels en verenigingen.** Drie tot zes vrienden zien live wie focust en bouwen samen een streak op. Duels win je op gehaalde dagdoelen. Verenigingen staan op een ranglijst op deelnamegraad, met een openbaar ledental uit een externe bron. Individuele vergelijking blijft binnen de squad.
4. **Verenigingsprijs en Belofte.** Elke vereniging die een vooraf bekende drempel haalt (25% deelname, werkhypothese), krijgt dezelfde prijs in natura. De uitslag is pas definitief na een steekproef. Er is geen prijs voor de eerste plaats. **[B]** Bij de Belofte belooft een student zichzelf dagen en minuten, met zijn squad als getuige en zonder punten. Iedereen krijgt dat aanbod zes dagen voor het einde van de tentamenperiode. **[U]**

Trekkingen worden niet gebouwd en er is geen inzet met geld. Rewarded verdient nooit aan falen.

**Stand van de bouw op 28 december.** De web-MVP draait van begin tot eind op demodata. Nog niet gebouwd zijn: een werkende mailer in productie, de vragenlijst, de loting, het startdoel vóór de loting, het vaste tegoed, de schermen voor de groep zonder punten, het junivenster in de kalender en een A/A-controle op de nieuwe opzet. Ook de toesteltest op iPhone en Android staat open. De founder bouwt met AI-ondersteunde ontwikkeling. De code wordt vóór 1 maart bevroren en onafhankelijk gereviewd. **[U]**

## Waarom nu

- **Instellingen erkennen de telefoon als probleem.** Yondr haalde volgens GovSpend $19 miljoen omzet bij Amerikaanse scholen in 2025, meer dan tien keer zoveel als in 2021.
- **"Study with me" is een bestaande cultuur op TikTok.**
- **De native API's bestaan.** De iOS Screen Time-API's en Android UsageStats maken controle mogelijk die er in de tijd van Hold niet was. Opal gebruikt ze al.

## Concurrentie en verdediging

- **Opal en Forest.** Opal heeft "Social Sessions": vrienden blokkeren samen apps en zien wie de sessie verlaat. Forest heeft "Plant Together": verlaat één iemand de app, dan sterft de boom van de hele groep. Beide zagen we alleen via zoekresultaten.
- **Opal for Schools.** Volgens zoekresultaten lanceerde Opal in september 2025 een aanbod voor scholen: appblokkering, meldingen over naleving, optioneel beloningen en geanonimiseerde ranglijsten. Een aanbod voor universiteiten of Nederland is niet gevonden. De bronnen zijn promotioneel.
- **Zelfbouw.** Een universiteit kan een timer met een ranglijst zelf inbouwen. Een vereniging kan een challenge in WhatsApp organiseren.

Opal en Forest zijn native, controleren sterker dan wij op het web en hebben meer bereik. Squads en verkoop aan instellingen zijn dus geen verdediging. **Onze verdediging rust op twee dingen:**

1. **Het kanaal.** Wij komen binnen via de studievereniging. Opal for Schools zit daar voor zover wij weten niet. Elke vereniging die meedoet, maakt de ranglijst voor de andere verenigingen in de stad waardevoller.
2. **De rivaliteit.** Verenigingen vergelijken zich op een gedeelde ranglijst op deelnamegraad, later stad tegen stad. Een instellingsapp of een WhatsApp-groep heeft dat niet. Of het studenten vasthoudt, weten we nog niet.

Gemeten blijvend gedrag vervalt als mogelijk derde punt. Dat maakt de verdediging smaller. Halen studenten met punten significant vaker hun dagdoel, ook zonder verdachte accounts, dan mogen we dat na het bedrijfsbesluit in juli in de verkoop noemen, met grootte en interval. **[U]** Het beschermt niet: een concurrent kan ook belonen.

Daarom vragen we elke budgethouder naar Opal for Schools, zelfbouw en WhatsApp. In de pilot meten we hoeveel deelnemers Forest of Opal gebruiken.

## Markt, wedge en go-to-market

**Wedge.** We beginnen met de **blokchallenge**: studenten in de tentamenperiode van het voorjaar van 2027, via studieverenigingen in Utrecht en Groningen (werkhypothese). Leden vormen squads, elke vereniging kan een drempel halen voor een collectieve prijs, en het bestuur krijgt een dashboard. Een toezegging is schriftelijk en noemt het ledental met bron, een promotieverplichting, een contactpersoon en de tentamenkalender. Minstens één bestuur heeft niet zelf aangedrongen.

**Bereik van de pilot [U].** Alleen de twee faculteiten in de kalender hieronder doen mee. Andere studenten komen op een wachtlijst tot het lanceringsbesluit. Of twee faculteiten genoeg opleveren (minstens vijf verenigingen en 300 tot 800 deelnemers), is niet onderbouwd. De founder toetst dat vóór 1 februari.

**Betaler.** De student betaalt niet, en de vereniging zelden: 500 seats kosten bij onze prijshypothese €18.000 per jaar. De waarschijnlijke betalers zijn een faculteit, studentenwelzijn of een werkgever die via een vereniging sponsort. Dat is een hypothese; in de stukken staat nog geen betaler die heeft getekend.

**Marktomvang.** Bij €36 per seat per jaar (hypothese) is het theoretische plafond in Nederland ongeveer €27,8 miljoen per jaar (773.270 hbo- en wo-studenten, CBS; rekensom). €1 miljoen ARR vraagt ongeveer 27.800 seats, 3,6% van alle Nederlandse studenten. Hoeveel verenigingsleden bereikbaar zijn, weten we niet. De founder vraagt dat uiterlijk 1 februari 2027 op (voorstel strategieteam).

**Pad naar een groter bedrijf.** €5 miljoen ARR vraagt bij €36 ongeveer 139.000 seats, of 280 contracten van 500 seats. Bij €24 is het ongeveer 208.000 seats (rekensommen). In Nederland alleen is dat niet realistisch: het is ongeveer 18% van alle studenten. Het vraagt minstens één tweede land met een verenigingskanaal: Vlaanderen, het Verenigd Koninkrijk of Duitsland. Dat het kanaal daar werkt, is een aanname. Zonder tweede land is het realistische beeld een Nederlandse tool van €1–3 miljoen ARR. Toetreding valt buiten deze ronde; in tranche 2 voeren we wel gesprekken.

**Spanning in de route.** Wij meten inputs: getelde focustijd en gehaalde dagdoelen. Instellingen willen uitkomsten: studiesucces en minder uitval. We vragen daarom elke budgethouder of een instelling op inputs alleen zou verlengen, en of geaggregeerde studievoortgang achteraf beschikbaar is. Bij elk cijfer vermelden we het verificatieniveau.

## De pilot

**Hypothese (H1) [U].** "Studenten met punten en catalogus halen in de weken tot en met hun voorjaarstentamens vaker hun dagdoel dan studenten zonder."

| Onderdeel | Opzet |
|---|---|
| Beloonde groep | Punten, doelbonus en catalogus **[B]** |
| Niet-beloonde groep | Dezelfde app met dagdoel, streak, squad, ranglijst en Belofte, zonder punten, doelbonus en catalogus **[B]** |
| Gelijk maximum | €5 per persoon in beide groepen. De beloonde groep kan dat bedrag verdienen. De andere groep krijgt het na de voorjaarstentamens als vast tegoed. Voor beide gelden een bevestigd instellingsadres en zeven dagen wachttijd. We meten of verdienen helpt, niet of een cadeau helpt **[U]** |
| Ook gelijk | De collectieve verenigingsprijs **[U]** |
| Loting | Eén keer per persoon, tot twee weken vóór het einde van de voorjaarstentamens en tot hoogstens 400 deelnemers per groep. Wie zich via een squadlink registreert, krijgt de groep van de maker. Een squad kan gemengd zijn; dat rapporteren we **[U]** |
| Duur | Van registratie tot en met de laatste voorjaarstentamenweek. Daarna verdient iedereen punten. Wie te laat is voor de loting, doet tot dan mee zonder punten of tegoed en telt niet mee in H1 **[U]** |
| Maat | Aandeel dagen waarop het startdoel is gehaald. De student kiest dat doel vóór hij zijn groep hoort **[U]** |
| Juni | Terugkeer op het volledige product, voor beide groepen samen. Het verschil naar oorspronkelijke groep is beschrijvend **[U]** |

Een onafhankelijke analist, niet betaald naar uitkomst, doet de analyse (naam volgt) volgens de voorregistratie. Die leggen we uiterlijk 1 maart vast. **[U]**

**Juridische poort voor de loting [U].** Onze lijn is dat loten geen kansspel is zolang geen groep een hoger maximum heeft. Een advocaat heeft dat niet bevestigd. Is het antwoord op 1 maart negatief of afwezig, dan loten we niet: iedereen krijgt punten, H1 vervalt en we claimen geen effect van belonen. Voorwaarden (c) en (d) van tranche 2 gelden dan voor alle deelnemers van 18 jaar en ouder. Dat laatste vraagt ook instemming van de investeerder. **[I]**

**Wat de pilot kan aantonen.** Of punten en catalogus een fors verschil maken in gehaalde dagdoelen. Het kleinste verschil dat we met 80% kans zien, is 9,4 procentpunt bij 300 deelnemers, 7,0 bij 550 en 5,8 bij 800. Dat rust op aannames die de statisticus nog moet bevestigen.

**Wat de pilot niet kan aantonen:**

- dat gedrag blijft als de beloning stopt;
- dat een kleiner effect er niet is: geen significant verschil is geen bewijs van geen effect;
- dat belonen studenten in juni laat terugkomen: dan verdient iedereen punten;
- dat studenten meer studeren of betere cijfers halen;
- dat squads, de ranglijst of de verenigingsprijs werken: beide groepen hebben die;
- of een andere of grotere beloning werkt.

**Meetvervuiling.** De beloonde groep heeft een reden om een sessie te laten lopen zonder te studeren. De niet-beloonde groep kan studeren zonder de app te openen. Een verschil kan dus deels schijn zijn. We rapporteren H1 daarom ook zonder verdachte en frauduleuze accounts, met zelfgerapporteerde studietijd ernaast. Verenigingsgenoten kunnen elkaars groep kennen.

| Uitkomst van H1 | Gevolg, na het bedrijfsbesluit in juli **[U]** |
|---|---|
| Beloond significant hoger, ook zonder verdachte accounts | De beloningslaag blijft. We mogen zeggen: "studenten met punten haalden in de app vaker hun dagdoel, in de weken tot en met de tentamens", met grootte en interval |
| Beloond significant hoger, maar niet zonder verdachte accounts | Geldt als geen significant verschil |
| Beloond significant lager | De individuele beloningslaag gaat er vanaf het najaar uit. De voorwaarden voor tranche 2 gaan opnieuw naar de investeerder, omdat juni een ander product mat. De uitbetaling wacht tot de investeerder schriftelijk beslist, uiterlijk 1 september |
| Geen significant verschil | We claimen geen effect van belonen en breiden de beloningslaag niet uit |

Alleen bij "significant lager" raakt H1 tranche 2. Tot het bedrijfsbesluit gebruiken we geen vergelijking tussen de groepen, ook niet in de verkoop, behalve om deelnemers te beschermen. **[U]**

**Beloningen in de pilot [U].** Samen €8.000. De voorraad ligt per periode vooraf vast.

- €3.000 voor verenigingsprijzen: €300 per vereniging per periode **[B]**, voor vijf verenigingen en twee periodes. Zonder positief advies van de advocaat op 1 maart is de prijs hoogstens €75. Een zesde vereniging kan alleen als €600 extra vooraf gedekt is;
- €1.000 voor de catalogus van de beloonde groep, genoeg voor 200 deelnemers die het maximum halen. Is dat op, dan vult de buffer aan met hoogstens €1.000. Iedereen die €5 verdient, krijgt die ook;
- €2.000 voor het vaste tegoed van de andere groep, genoeg voor 400 deelnemers. Zonder loting gaat dit naar de voorjaarscatalogus;
- €2.000 voor de catalogus na de voorjaarstentamens tot en met juni, voor alle deelnemers. Dat is €7 per actieve student, even royaal als het product dat we verkopen (rekensom).

**Kalender [U].** De tentamendata zijn alleen via zoekresultaten gezien en zijn een aanname tot de founder ze op de primaire pagina's heeft bevestigd, uiterlijk 1 februari.

| | Groningen, Ruimtelijke Wetenschappen | Utrecht, bètawetenschappen |
|---|---|---|
| Start pilot | 8 maart | 22 maart |
| Tentamens voorjaar | 22 maart – 2 april | 12 – 16 april |
| Prijsperiode | 22 maart – 4 april | 5 – 18 april |
| Rustige weken na de herkansingen | 12 – 25 april | 26 april – 9 mei |
| Junivenster | 31 mei – 13 juni | 21 juni – 4 juli |

**Schuifregel [U].** Een poort is een punt dat klaar moet zijn vóór de start; ze staan in de tabel bij "Plan en go/no-go". Is er op 8 maart nog een open, dan start alleen de kalender van 22 maart, als alles dan dicht is. Lukt dat ook niet, dan is er geen voorjaarspilot en herziet de founder het plan. Een poort wordt nooit omgezet om een datum te halen. Vier punten zijn geen poort: het commercieel criterium, de reactie van de investeerder en de twee adviezen over de loting en de verenigingsprijs.

**Deelnemersbescherming.** Dit is een experiment met jongeren in hun drukste weken.

- De loting, het vaste tegoed, de datum waarop iedereen punten verdient en de regel dat we punten kunnen stoppen, staan vóór het akkoord in de onboarding. Uitstappen kan altijd, zonder nadeel; het tegoed blijft, maar punten komen niet eerder. **[U]**
- 16- en 17-jarigen loten niet mee. Zij krijgen beloningen volgens de leeftijdsregels van de catalogus, uit de gratis laag. **[U]** Hun live aanwezigheid staat standaard uit.
- Er is een korte vragenlijst bij instroom, na de voorjaarstentamens en na juni, plus twee vragen per week: over stress en druk vanaf 18 jaar, over studietijd en afleiding voor 16- en 17-jarigen. **[U]**
- Toont in een week 2% of meer van de actieven een schadesignaal, dan kijkt de onderzoeker. Twee weken op rij blokkeert de uitbreiding tot er een oordeel is. **[B]** Zo'n alarm is geen bewijs van schade: bij 200 actieven en 1% normaal voorkomen is de kans op een vals alarm 9% in zes weken.
- Is het aandeel studenten met een schadesignaal in de beloonde groep twee weken op rij meer dan twee keer zo hoog als in de andere groep, dan stoppen punten en catalogus. H1 is dan alleen nog beschrijvend en geldt als geen significant verschil. De onderzoeker oordeelt binnen zeven dagen; is het toeval, dan gaan de punten weer aan. Dit geldt tot en met de voorjaarstentamens, vanaf 40 actieven per groep en 3 beloonde studenten met een signaal. **[U]**
- Een tentamendag schort het dagdoel op. We adverteren niet met schaamte. We vragen een lichte ethische toets aan via een partneruniversiteit.

## Plan en go/no-go

| Moment | Datum | Wat er moet zijn | Gevolg |
|---|---|---|---|
| Gesprekken | 1 januari – 28 februari 2027 **[B]** | 10–15 budgethoudergesprekken, elk met het moment waarop budget wordt toegekend | Voeden het commercieel criterium. Komt de eerste geldige verklaring na 10 februari, dan start alleen de kalender van 22 maart **[U]** |
| Poorten 1 | Uiterlijk 1 februari **[U]** | Rechtspersoon opgericht; kalenders bevestigd; offertes van advocaat en reviewer; beschrijving van de founder; minimum aan eigen middelen (€12.000, werkhypothese) | Op 8 maart nog open: de schuifregel |
| Poorten 2 | Uiterlijk 15 februari **[U]** | Poweranalyse; red-teamdag; prijslijst; mail, vragenlijst en groep zonder punten gebouwd; toesteltest | Op 8 maart nog open: de schuifregel |
| Commercieel criterium | 1 maart (één keer verschoven **[B]**; datum **[U]**) | ≥ 3 geldige intentieverklaringen, minstens één bij een betaler die niet afhangt van een aandringend bestuur; de gesprekken zijn gevoerd **[B]**. Geldig is: getekend, ≥ €8 per seat per tentamenperiode (of ≥ €24 per jaar) en ≥ 150 seats **[U]** | Geen geldige verklaring: geen pilot **[B]**, ook niet op 22 maart. Eén of twee, of een andere eis niet gehaald: de pilot mag door, zonder aangetoonde betaler en zonder tranche 2 **[U]** |
| Poorten 3 | Uiterlijk 1 maart **[U]** | Ondertekende DPIA; overig advies van de advocaat; code bevroren en gereviewd; A/A-controle; ≥ 5 verenigingen schriftelijk toegezegd; voorregistratie vastgelegd | Op 8 maart nog open: de schuifregel |
| Start | 8 maart en 22 maart **[B]** | Alle poorten dicht | — |
| Lanceringsbesluit | Uiterlijk 3 mei **[U]** | D7 ≥ 25% in de beloonde groep (minstens één sessiedag op dag 6–8, registratie in de eerste tien dagen); activatie ≥ 60% **[U]**; bovengrens van de geschatte fraude onder 5% **[B]**; elk alarm over schade beoordeeld, zonder bezwaar tegen uitbreiding; beloningen binnen het budget | **D7 < 15%: geen uitbreiding en geen tranche 2.** Tussen 15% en 25%: hoogstens één herhaling; tot die slaagt geen uitbreiding |
| Gecontroleerde uitbreiding | Mei – augustus | Nieuwe verenigingen op uitnodiging; hoogstens 3.000 maandelijks actieve gebruikers (werkhypothese), daarboven een wachtlijst | Een kanaal met een fraudebovengrens van 5% of meer stopt, gemeten vanaf 150 gecontroleerde accounts **[U]** |
| Bedrijfsbesluit | 5 – 15 juli **[U]** | Voorwaarden voor tranche 2; H1; gebruik in de rustige weken; terugkeer van studenten en squads; deelnamegraad per vereniging; welzijn | **Gebruik in de rustige weken < 6%: geen tranche 2 en geen opschaling** |

De fraudesteekproef omvat minstens 240 unieke accounts tot het lanceringsbesluit, of alle accounts als er minder zijn, plus de prijswinnaars. Hoogstens 5 van de 240 mogen frauduleus zijn. **[B]** Zijn het er meer, dan is er nergens uitbreiding tot een nieuwe steekproef de grens haalt. **[U]**

## Verdienmodel en unit economics

| Bron | Mechanisme | Rekensom (strategieteam, kostenposten uit rapport 02) |
|---|---|---|
| Instellingen (faculteiten, studentenwelzijn, werkgevers via verenigingen) | Seats per tentamenperiode of semester, met challenge, dashboard, geaggregeerde rapportage en 30% beloningsbudget in de prijs | Hypothese €36 per seat per jaar, ca. €9 per periode; marge ca. €17,82 per jaar (ca. 50%). Bij de ondergrens van €24: ca. €9,96 (ca. 41%) |
| Gratis laag | Punten, status, kleine catalogus | Geen omzet. Kosten hoogstens €0,25 per maandelijks actieve gebruiker per maand; 3.000 gebruikers van mei tot en met augustus kosten hoogstens €3.000 |
| Sponsorchallenges | Een partij betaalt per voltooide challenge | Alleen bij getekende omzet; niet in het model |
| Rewarded Plus | Abonnement; blokkering komt pas met native | Niet in het model. We meten interesse met een aankondiging in de web-app, nooit in een app-build |

**Actieve seat.** Een seat met minstens twee sessiedagen per week in de tentamenperiode. Het model rekent met vier tentamenperiodes per studiejaar, samen ongeveer twaalf weken, met 30% actief in die weken en 8% daarbuiten (aannames). Dat geeft ongeveer €120 omzet en €59 marge per actieve student per jaar. Is maar 12% actief, dan betaalt de klant ongeveer €300 per actieve student. Daarom toetsen we ook een prijs per actieve student.

**Verkoopkosten.** De eerste vijf contracten verdienen hun verkoopkosten niet in het eerste jaar terug: ongeveer €22,50 per seat, terugverdiend in ongeveer 15 maanden. Het bedrijf hangt dus aan herhaalorders.

**Break-even [U].** Het financierbare punt van 2.500 seats is geen break-even. Die seats dekken in het zuinigste scenario (ca. €13.840 per maand) ongeveer 27% van de kosten bij €36 per seat en ongeveer 15% bij €24. Break-even ligt daar bij ongeveer 9.300 seats van €36 of 16.700 seats van €24, als klanten alle vier de periodes bestellen. Bestellen ze er twee, dan is ongeveer het dubbele nodig.

## Groei

Verenigingen brengen de eerste gebruikers, squads de volgende. Onze hypothese is dat wie via een vriend komt, vaker terugkomt. De squad is voor iedereen de standaardingang **[U]**, dus we vergelijken squad en solo alleen beschrijvend. De belangrijkste groeimaat is het aandeel squads dat in juni weer actief is.

Na het lanceringsbesluit groeien we alleen op uitnodiging van nieuwe verenigingen, tot wat het budget draagt. Uitnodigen levert punten op, maar pas na de voorjaarstentamens **[U]**, na drie sessies van de genodigde en na zijn wachttijd. Ambassadeurs zijn 18 of ouder en krijgen betaald per gebruiker die op dag 14 minstens vijf sessies en een bevestigd instellingsadres heeft (werkhypothese €5, hoogstens 40 gebruikers per maand). Zonder fiscale route en getekend contract betalen we niet, en vóór elke uitbetaling is er een steekproef.

## Wat het bewijs zegt

Het bewijs voor belonen van inputs is zwak tot matig en tegenstrijdig: de gepubliceerde versie van Fryer 2011 vond in geen enkele stad een statistisch aantoonbaar effect. Belonen voor cijfers pakte voor zwakkere studenten negatief uit (Leuven e.a. 2010). Inputs belonen is dus de voorzichtige keuze, geen bewezen keuze (rapport 08). Kleine geldbedragen kunnen slechter werken dan niets. Daarom staan dagdoel en weekprestatie voorop.

Verwacht geen groot effect. In Patel e.a. 2016 gaf een gewone winstbeloning 5 punten verschil, en dat was niet significant (rapport 08). Voor zo'n verschil hebben wij ongeveer 1.070 deelnemers nodig; we rekenen op 300 tot 800. Een uitkomst zonder significant verschil is dus een reële mogelijkheid.

## Juridisch

Punten met een vaste ratio en zonder uitbetaling in geld, en verdiende prijzen op een vooraf bekende drempel, zijn volgens onze lijn geen kansspel. Een advocaat heeft die lijn nog niet bevestigd.

In januari gaan twee kleine opdrachten uit: de poweranalyse door de statisticus en twee vragen aan de advocaat, met antwoord uiterlijk 1 maart **[U]**:

- **De loting.** Klopt onze lijn (zie "De pilot")?
- **De verenigingsprijs.** De conceptvoorwaarden begrenzen de drempelprijs op €75; de €300 is nieuw.

DPIA-ondersteuning, codereview en overig advies, zoals over de uitstapregel en de vragenlijst voor 16- en 17-jarigen, volgen pas na de eerste geldige intentieverklaring. **[U]** De conceptvoorwaarden en de DPIA gaan nog uit van de oude opzet en worden aangepast.

## Risico's

| Risico | Hoe we het begrenzen |
|---|---|
| Niemand betaalt, of alleen symbolisch | Geen geldige intentieverklaring: geen pilot. Geen getekende opdracht: geen tranche 2 |
| De verkoop duurt langer | 21 maanden runway zonder omzet als beide tranches vrijkomen; contracten per periode. Zonder tranche 2 stoppen we uiterlijk op 1 september 2027 **[U]** |
| De founder is de eerste maanden alleen | Pilotbeheerder van maart tot en met juli. De uren van de founder worden vóór 1 februari geschat (voorstel strategieteam) |
| Fraude rond prijs, catalogus en ambassadeurs | Extern ledental; één account per instellingsadres; steekproef bij alle winnaars; controle op overlappende sessies op één toestel; wachttijd, ook voor het vaste tegoed; geen geld op het web |
| Batterij, schermvergrendeling en iOS-gedrag | Toesteltest per platform vóór 15 februari |
| Regels van Apple en Google | Entitlement vroeg aanvragen, ontwerp vooraf voorleggen, beleid lezen vóór de Android-bouw |

## De founder

*Invulkader. De founder vult dit zelf in, uiterlijk 1 februari 2027 **[U]**; het team verzint hier niets. Ongeveer een halve pagina. Ontbreekt ervaring met institutionele verkoop, dan start de commerciële kracht in maand 1 in plaats van maand 4.*

- **Achtergrond:** [in te vullen door de founder]
- **Netwerk in studieverenigingen en instellingen in Utrecht en Groningen** (wie neemt de telefoon op): [in te vullen door de founder]
- **Eerdere ervaring in bouwen** (wat, met wie, met welk resultaat): [in te vullen door de founder]
- **Eerdere ervaring in verkopen** (aan wie, welke omvang): [in te vullen door de founder]
- **Waarom deze founder voor dit probleem:** [in te vullen door de founder]

**Eigen middelen vóór de ronde [U].** Het minimum is **€12.000** (werkhypothese) voor DPIA, advocaat, codereview en fraudesteekproef. Is de ronde op 8 maart niet gesloten, dan komen ook de pilotbeheerder (€7.500), de pilotbeloningen (€8.000) en twee kleine reserves voor beloningen (€1.250) uit eigen middelen: samen hoogstens ca. €28.750. De offertes geven het precieze bedrag. Is dat er niet, dan start de pilot niet. Totaal beschikbaar: **[invulkader, door de founder in te vullen]**.

## Team en vraag

**Team.** De founder doet product en verkoop en bouwt in januari en februari af wat nog ontbreekt. Van maart tot en met juli doet een pilotbeheerder de steekproef en het beheer (werkhypothese €1.500 per maand; geen lid van een deelnemende vereniging, geen ambassadeur en geen deelnemer). Vanaf maart werven we een full-stack engineer en een ontwerper in deeltijd, vanaf maand 4 (juni) een commerciële kracht in deeltijd. Een senior native engineer komt er alleen bij de volle tranche 2, vanaf september. Deze mensen zijn er nog niet. De investeerdersvoorwaarde "benoemde mensen" blijft open.

**Financierbaar volgend punt** (werkhypothese, maand 15, mei 2028): ≥ 5 betaalde contracten met samen ≥ 2.500 seats, ≥ 30% actieve seats in de tentamenperiode bij minstens twee klanten, en één herhaalorder van dezelfde klant voor een volgende periode. Dat is ongeveer €22.500 gecontracteerde omzet per tentamenperiode (rekensom).

**Vraag: €560.000 pre-seed in twee tranches**, gelijk aan de begroting over 21 maanden. Maand 1 is maart 2027 **[B]**, maand 21 is november 2028.

| Post (21 maanden, aannames) | Bedrag |
|---|---|
| Team: founder, full-stack engineer, ontwerper 0,5 fte, commerciële kracht 0,5 fte vanaf maand 4, native engineer vanaf maand 7 | €391.500 |
| Juridisch en fiscaal | €45.000 |
| Onderzoek en meting | €8.000 |
| Campus, ambassadeurs, creators | €50.000 |
| Gratis laag, zonder pilotprijzen | €13.500 |
| Pilotbeloningen | €8.000 |
| Infrastructuur, tooling, verzekeringen | €21.000 |
| Pilotbeheerder, maart – juli 2027 | €7.500 |
| Buffer (2,8%) | €15.500 |
| **Totaal** | **€560.000** |

De begroting rekent in elk scenario met nul omzet. Na het financierbare punt is er zes maanden runway. Start de commerciële kracht in maand 1, dan kost dat €7.500 extra; van de buffer blijft dan €8.000 over (ca. 1,4%). Vult de buffer ook de catalogus aan, dan is dat nog hoogstens €1.000 minder.

**Salarissen.** Ze zijn aannames, en de founder betaalt in jaar 1 onder de markt. Zijn de teamkosten over de hele periode 20% hoger, dan kost dat ca. €78.300. Na de buffer is er dan ca. €62.800 tekort, en blijft na het punt ruim drieënhalve maand runway over in plaats van zes (rekensom).

| Tranche | Bedrag | Dekt | Voorwaarde |
|---|---|---|---|
| 1 | €200.000 | Maart – augustus 2027: pilot, lanceringsbesluit, gecontroleerde uitbreiding, junimeting, juridische trajecten, eerste verkoop | Bij sluiting |
| 2, vol | €360.000 | September 2027 – november 2028: verkoop per tentamenperiode, herhaalorders, native (eerst Android UsageStats, dan iOS **[U]**), gesprekken over een tweede land | (a) tot en met (d) gehaald, met een opdracht vóór 1 mei 2027; geen stopregel geraakt **[I]** |
| 2, beperkt | €180.000 | Dezelfde periode en dezelfde verkoop; van native alleen Android UsageStats, door de full-stack engineer **[U]** | (a) tot en met (d) gehaald, met een opdracht van 1 mei tot en met 1 september 2027; geen stopregel geraakt **[I]** |

De eerste zes maanden kosten ca. €153.300. Van tranche 1 blijft dan ca. €46.700 over. Komt tranche 2 er niet, dan stoppen we uiterlijk op 1 september. **[U]**

**Open vraag aan de investeerder.** Sluit tranche 1 pas na het commercieel criterium van 1 maart? En wat gebeurt er met de €200.000 als er geen pilot komt? Daarover is niets afgesproken.

### Voorwaarden voor tranche 2

**Er is geen instemming van de investeerder vastgelegd. Deze voorwaarden zijn dus een voorstel en niet afgesproken. [I]**

- **(a) Opdracht.** Een onvoorwaardelijk getekende opdracht van ≥ €4.000 of ≥ 500 seats bij een onafhankelijke betaler. Of twee opdrachten van samen ≥ €4.000, elk ≥ 150 seats, waarvan minstens één bij een onafhankelijke betaler. Elke opdracht heeft een prijs van minstens €8 per seat per tentamenperiode (of €24 per jaar). De laatste benodigde handtekening bepaalt het bedrag: vóór 1 mei 2027 €360.000, van 1 mei tot en met 1 september €180.000, later of niet geen tranche 2.
- **(b) Intentieverklaringen.** Het commercieel criterium van 1 maart is gehaald.
- **(c) Terugkeer in juni.** Minstens 25% van de voorjaarsactieven, uit beide groepen, heeft minstens één sessiedag in het junivenster. Voorjaarsactief is wie 18 jaar of ouder is, is geloot en minstens twee sessiedagen had in de prijsperiode.
- **(d) D7.** Minstens 25% van het eerste cohort (registratie in de eerste tien dagen) in de beloonde groep, want dat is het product dat we verkopen. Tussen 15% en 25% mag één herhaling: minstens 100 nieuwe, beloonde deelnemers van de wachtlijst, buiten het experiment, uiterlijk begonnen op 31 mei. Lukt dat niet, dan is (d) niet gehaald. **[U]**

Daarnaast gelden drie stopregels: D7 onder 15%, gebruik in de rustige weken na de tentamens onder 6% van het eerste cohort, en een schriftelijk oordeel van de onderzoeker, na een schadealarm, dat het product schade veroorzaakt of dat er geen uitbreiding mag komen. Bevestigd frauduleuze accounts tellen in (c), (d) en het gebruik in de rustige weken niet mee. Verdachte accounts wel; we rapporteren het cijfer ook zonder hen.

**We vragen de investeerder vóór 1 maart 2027 schriftelijk om instemming met negen wijzigingen samen [I]:**

1. Twee voorwaarden vervallen: 20% gebruik buiten het seizoen en de toets op blijvend gedrag.
2. De omvang van tranche 2 hangt aan de datum van de opdracht. Ook de founder moet dit nog bevestigen. **[U]**
3. (b) schuift van 19 januari naar 1 maart, met de gevolgen uit de go/no-go-tabel.
4. (c) meet juni in plaats van april, bij beide groepen en met een nieuwe definitie van actief.
5. (d) beslist op de beloonde groep.
6. Alle opdrachten onder (a) krijgen een prijsondergrens, en twee opdrachten samen een minimum van €4.000.
7. Wordt er niet geloot, dan gelden (c) en (d) voor alle deelnemers van 18 jaar en ouder.
8. Scoort de beloonde arm significant lager, dan wacht de uitbetaling op een schriftelijk besluit van de investeerder, uiterlijk 1 september.
9. Bevestigd frauduleuze accounts tellen niet mee in (c), (d) en het gebruik in N.

Zonder instemming op 1 maart zijn de voorwaarden voor tranche 2 niet afgesproken. De pilot kan dan wel starten. **[U]**

**Onzeker.** Bij 300 tot 800 deelnemers zijn er ongeveer 105 tot 280 voorjaarsactieven (aanname: 35%). Is de ware terugkeer precies 25%, dan is de kans op halen ongeveer de helft. Bij 30% halen we de lat in ongeveer 86% tot 97% van de gevallen. (c) meet terugkeer met punten, een verenigingsprijs en nieuwe tentamens, dus geen blijvend gedrag.

**Krap.** Vóór 1 mei heeft een betaler nog geen junicijfers. Reken dus eerder op een latere opdracht en de beperkte tranche.

### Scenario's

| Scenario | Eerste omzet (aanname) | Punt in mei 2028 | Conclusie |
|---|---|---|---|
| 1. Basis: opdracht vóór 1 mei 2027 | Op zijn vroegst de junitentamens van 2027 (maand 4) | Haalbaar | Volle tranche; volgende ronde ophalen met zes maanden runway |
| 2. Eerste omzet twee keer zo laat, opdracht wel vóór 1 mei 2027 | September 2027 (maand 7) | Haalbaar met een herhaalorder vóór mei 2028 | Als 1, met minder marge in de tijd |
| 3. Budgetten voor 2027/'28 zijn al verdeeld | September 2028 (maand 19) | Niet haalbaar | Op 1 september 2027 nog geen opdracht: **stoppen**. Wel een opdracht, maar met start in september 2028: **overbruggen** alleen als er vóór mei 2028 opdrachten voor ≥ 2.500 seats liggen, anders stoppen (voorstel strategieteam; besluit founder) |
| 4. Beperkte tranche: opdracht van 1 mei tot en met 1 september 2027 | September 2027 of later in studiejaar 2027/'28 | Haalbaar als de eerste periode in het najaar valt; anders blijft alleen het voorjaar van 2028 over voor de herhaalorder | Zes maanden runway na het punt; begroting hieronder |

**Beperkte tranche per post** (maand 7–21, rekensommen en aannames). Beschikbaar: €180.000 plus ca. €46.700 uit tranche 1, samen ca. €226.700.

| Post | Bedrag |
|---|---|
| Founder en full-stack engineer | €135.000 |
| Commerciële kracht | €37.500 |
| Ontwerper (op projectbasis) | €7.500 |
| Juridisch en fiscaal | €15.000 |
| Campus, ambassadeurs, creators | ca. €700 |
| Gratis laag (geen catalogus voor nieuwe gebruikers) | ca. €1.400 |
| Infrastructuur | €10.500 |
| Buffer | ca. €13.800 |
| **Totaal** | **ca. €221.400** |

Er blijft ca. €5.300 onbegroot, bedoeld voor juridisch en fiscaal. Start de commerciële kracht in maand 1, dan kost dat €7.500. Het tekort van ca. €2.200 komt dan uit de buffer van de beperkte tranche. **[U]**

## Wat ons van gedachten doet veranderen

Naast de regels hierboven geldt:

| Wat we zien | Wat we doen |
|---|---|
| Budgethouders kiezen Opal for Schools, zelfbouw of WhatsApp | Kanaal en rivaliteit houden bij de betaler geen stand; we herzien de route |
| Op 22 maart minder dan vijf toegezegde verenigingen | Geen voorjaarspilot; we herzien het plan en de wedge |
| Geen enkele vereniging haalt de drempel voor de prijs (25% deelname, werkhypothese) | Het kanaal werkt niet zoals gedacht; we herzien de wedge (voorstel, te bevestigen door de founder) |
| Minder dan 30% actieve seats bij de eerste klanten | We stappen over op een prijs per actieve student |
| Minder dan 5% van het eerste cohort met een sessiedag in de rustige weken toont interesse in Plus | Plus verdwijnt uit deze pitch |

## Wijzigingslog

**Ronde 1 — 5 november 2026.** Herzien na pitchronde 1 volgens de bindende besluiten in `docs/pitch/ronde-1-founder-reactie.md`, gelijkgetrokken met `docs/01-businessplan.md` v2.

- De drie overkoepelende besluiten bovenaan (verkennende pilot, commercieel criterium, inzetlaag en trekkingen uit de ronde) (besluiten 1–3, GS11).
- Overclaimende formuleringen over focus en de verkeerde prijsmaatstaf verwijderd; verenigingen strijden op deelnamegraad (JS1).
- Trekkingen niet meer als onderdeel van de lancering; "stilte is nee" (J4, S9). Inzetlaag als visie (besluit 3, JS7).
- Unit economics herrekend: de oude margecijfers uit rapport 02 voor de gratis laag en B2B2C verdwenen; gratis laag als begrensde acquisitiekostenpost, B2B2C per seat en per actieve gebruiker met seizoensprofiel, Plus als nepdeur (M2, S3, S4).
- Commercieel go/no-go-criterium, betaler benoemd (M1); go/no-go met stopregel en scheiding tussen lanceringsbesluit en bedrijfsbesluit, onafhankelijke fraudeschatting, kosten per actieve gebruiker per week (M4, G3, J1).
- Hypotheses herschreven naar de voorregistratie: één gepowerde vergelijking, Belofte bij de stop van de doelbonus, nawerking in april, rustperiode-arm onder voorbehoud, encouragement design (G1, G2).
- Nieuwe secties over concurrentie en verdediging (M6) en deelnemersbescherming (G4); risicotabel uitgebreid met fraude rond de verenigingsprijs en deelnemersbescherming (J2, J3, G4).
- "Waarom nu" beperkt tot onderbouwde argumenten; Focus Friend, de mobieltjesafspraak en Forfeit geschrapt (S5).
- Markt van onderaf, route naar institutionele SaaS, seizoen, definitie van verenigingstoezeggingen, referentievereniging (S1, S2, S4, S7, S10).
- Team eerlijk beschreven met beheeruren; vraag van €400.000 (begroting €370.000) vervangen door €560.000 in twee tranches, gelijk aan de begroting, met commerciële rol, juridische bandbreedte en 18 maanden runway in het trage verkoopscenario (M3, M5, JS9).

**Ronde 1, eindredactie — 5 november 2026.** Gelijkgetrokken met de aanvulling van de founder na de samenhangcontrole (`docs/pitch/ronde-1-founder-reactie.md`, 5 november), het businessplan en de voorregistratie.

- Hypotheses in de nummering H1–H4 en letterlijk in de formuleringen van de voorregistratie §4; H2 heet "meer gehaalde dagdoelen tijdens het seizoen"; fraude als H4 (G2).
- Stopregel gesplitst: D7 onder 15% in het lanceringsbesluit; D30 buiten de tentamenweken onder 6%, gemeten in 1–14 februari, in het bedrijfsbesluit (geen tweede tranche en geen opschaling) (M4, G3).
- Lanceringsbesluit op 19 januari 2027, op data tot en met 18 januari 04:00.
- Kostenplafond: €0,25 per MAU per maand in het model, €0,06 per wekelijks actieve gebruiker per week als go/no-go-maat (werkhypothese, aanname); pilotprijzen en catalogus binnen de gratis laag (M2, M4).
- Bouw van R1–R3 door de founder vóór de begroting eerlijk benoemd (M5).
- Belofte-aanbod op 11 januari; rustperiode van 19 januari tot en met 31 maart; ambassadeurs op het instellingsanker met een plafond als werkhypothese (G1, J3).

**Ronde 2 — 5 november 2026.** Herzien na pitchronde 2 volgens de bindende besluiten in `docs/pitch/ronde-2-founder-reactie.md`, gelijkgetrokken met `docs/01-businessplan.md` v3. Versie v3.

- Nieuwe sectie "Wat er sinds ronde 2 veranderde": kalender per instelling, gecontroleerde uitbreiding in plaats van een open lancering, rustperiode tot en met het aprilvenster, bindende tranche-2-voorwaarden (besluiten 1–3, MF1, MF2). De term "publieke lancering" is verdwenen (S1).
- Go/no-go-tabel herschreven: lanceringsbesluit na de laatste tentamenweek van het laatste pilotcohort, D7 ≥ 25% als vaste lat met hoogstens één herhaling, fraude op de bovengrens van het interval, kosten als pilottotaal, schadegrens; rij "Gecontroleerde uitbreiding" in plaats van de lancering; commercieel criterium met ondergrens voor prijs en seats (MF1, MF5, G3, G-S2, G-S7, J4).
- Tranche-2-voorwaarden (a)–(f) in getallen; contracten per tentamenperiode met de herhaalorder als maat; iOS-engineer naar tranche 2; begroting over 21 maanden met zes maanden runway na het punt en een buffer van ca. 4%; drie scenario's met conclusie bij eerste omzet in september 2028; rekensom voor geval (f) als open punt (MF1, MF2).
- Nieuwe sectie "De founder" met invulkader voor achtergrond, netwerk en ervaring in bouwen en verkopen, plus capaciteitsplan, pilotbeheerder en begroting vóór de ronde met terugval naar één stad (MF3).
- Concurrentie uitgebreid met Opal for Schools (via zoekresultaten, gemarkeerd) en zelfbouw; verdediging herformuleerd naar verenigingskanaal, rivaliteit en een eventueel gemeten nawerking (MF4).
- Aparte posten voor de aprilchallenge en de catalogus februari–april; vast vrijgaveschema; weekmaat pas vanaf de uitbreiding (MF5, G3).
- Pad naar een bedrijf van betekenis: landen met een verenigingskanaal en wat €5 miljoen ARR vraagt; de EU/VK-marktomvang verwijderd als argument (S3). Prijs per actieve student met de Yondr-referentie (S2); definitie actieve seat (S5); Plus-drempel van 5% (S7); verlengen op inputs als vraag (S8).
- "H2 draagt geen bedrijfsbesluit" letterlijk opgenomen (G-S10); hypothese-uitleg bijgewerkt naar Belofte zeven dagen vóór de bonusstop, rustperiode tot en met het aprilvenster, gescheiden uitstap, H3 primair binair (besluit 3, J2, G-S9); deelnemersbescherming met wekelijkse meting, stopregel met correctie en minimum-n (G4); ITT als hoofdresultaat, reactivering van squads, pauze van hersamenstelling (G-S1, G-S6); onafhankelijke analist (G-S11); codebevriezing en review (G-S12).
- Juridisch: rechtspersoon vóór 18 november en vragen 2 en 3 direct naar de advocaat (J6, J7); ambassadeurscontract (J5); "geverifieerd" vervangen door "getelde focus" en "focustijd die telde" (J3); samenspanning met één laptop in de risicotabel (J1); catalogusschaarste (J10); geen Plus-nepdeur in een app-build (J12).

**Ronde 2, eindredactie — 5 november 2026.** Gelijkgetrokken met de voorregistratie, het businessplan v3 en de besluiten in `docs/pitch/ronde-2-founder-reactie.md` na een onafhankelijke samenhangcontrole. Kopregel en ronde-2-log gedateerd op 5 november, de datum van de founder-reactie.

- H3 en H4 nu letterlijk als in de voorregistratie §4: "tot en met die tentamenperiode punten bleven verdienen" (besluit 3) en "ook aan de bovenkant van het betrouwbaarheidsinterval" (J4).
- Voorwaarde (c): venster per instelling volgens besluit 1; voorwaarde (f): de eis van zes maanden runway geldt ook dan, de keuze van de posten blijft bij de founder (MF1, MF2).
- Pilotbeheerder tot en met het laatste aprilvenster uit eigen middelen (aanname; MF3).
- Wekelijkse twee items voor iedereen met aparte toestemming, ook 16- en 17-jarigen (G4).

**Ronde 3 — 5 november 2026.** Herzien na pitchronde 3 volgens de bindende besluiten in `docs/pitch/ronde-3-founder-reactie.md`, gelijkgetrokken met `docs/01-businessplan.md` v4. Versie v4.

- Nieuwe sectie "Wat er sinds ronde 3 veranderde" met de zes besluiten.
- Scenario (f) als vierde scenario met een begroting per post voor maand 7–21 binnen ca. €225.200 en zes maanden runway na het punt; verkoop blijft (investeerder MF1).
- Steigertoets als non-inferioriteit met vier uitkomsten, gevoeligheidstoets en Holm; "nulresultaat" verdwenen uit go/no-go, verdediging, risico's en voorwaarde (f) (gedragswetenschapper MF1).
- Voorwaarden (a), (c), (d) en (e) aangescherpt: koopbeslissing ≥ €4.000 of ≥ 500 seats of twee opdrachten, variant "te laat maar echt", januari-actieven op T − 13 tot en met T − 7, (c) en (d) op de doorlopende arm, (c) als keuze van de investeerder, (d) ook buiten verenigingen, D7 op dag 6–8 (investeerder S1, S3, S5; gedragswetenschapper MF2, S7, S8).
- De founder: invulkader met datum 18 november en de regel voor de commerciële kracht in maand 1; minimum eigen middelen voor de vier poorten (werkhypothese €12.000) met de schuifregel in plaats van een pilot in één stad; pilotbeheerder met één bron en als post in de begroting, buffer ca. 2,8% (investeerder MF2).
- Schuifregel en schrapvolgorde in go/no-go, risico's en mijlpalen (gedragswetenschapper MF3).
- Salarisgevoeligheid; periodeomzet en herbestelratio in plaats van "geannualiseerd"; accountmanagement bij vier bestellingen; tweede land in tranche 2; Android UsageStats als eerste native stap (investeerder S2, S4, S6, S7).
- Deelnemersbescherming en fraude: weekitems voor 16- en 17-jarigen alleen over studietijd en afleiding zonder positief antwoord op 9a, bewakingsregel rustarm, uitbreidingscohort doorlopend, uitweg in april herhaald, uniek instellingsanker, H12 op overlap, één fraudegrens, onafhankelijke pilotbeheerder, gerichte ambassadeurssteekproef en fiscale route (jurist; gedragswetenschapper S1, S5).
- De inzetlaag uit de pitch gehaald: alleen nog "geen inzet met geld in dit plan" (jurist).

**Ronde 3, eindredactie — 5 november 2026.** Gelijkgetrokken met het businessplan v4, de voorregistratie (ronde 3) en de spec (versie 1.3) na een onafhankelijke samenhangcontrole, volgens `docs/pitch/ronde-3-founder-reactie.md`. Kopregel en ronde-3-log gedateerd op 5 november, de datum van de founder-reactie.

- Scenario 4 per post: de buffer gaat omlaag zoals het besluit zegt (investeerder MF1), van €15.500 naar ca. €13.800, in plaats van omhoog naar ca. €17.600; maand 7–21 begroot op ca. €221.400 binnen de beschikbare ca. €225.200 (rekensommen strategieteam, businessplan §10).
- "Hoe we de steigertoets lezen": rangorde van de vier uitkomsten en de extra gevallen van onbeslist (differentiële uitstap, rustarm vervallen) uit de voorregistratie §4, als lezing productteam ter bevestiging door founder en investeerder vóór 2 december; het gevoeligheidsvenster T + 1 tot en met T + 14 als voorstel productteam gemarkeerd (gedragswetenschapper MF1).
- De iOS-engineer in "Wat er sinds ronde 2 veranderde" vervangen door de senior engineer native, eerst Android UsageStats en daarna iOS, niet zolang de native bouw is uitgesteld (investeerder S7).
- Releases: in de januarivariant gaan R1–R3 samen op 4 januari live (gedragswetenschapper MF3).
- Deelnemersbescherming: het uitbreidingscohort en 16- en 17-jarigen verdienen in een rustsquad persoonlijk punten, in de woorden van het besluit (jurist; gedragswetenschapper S2).
- Marktomvang: ARR alleen als ambitiemaat, niet in de rapportage (lezing strategieteam van investeerder S4).

**Voorjaarspilot, 28 december 2026.** Herzien volgens `docs/pilot/besluit-voorjaarspilot.md`, versie 1.3. Versie v5. De founder bevestigde de startdata, de verenigingsprijs van €300 zonder hoofdprijs en maand 1 in maart 2027.

- Eén sectie "Wat er sinds november veranderde" vervangt de drie secties per ronde, met de redenen voor de nieuwe opzet.
- Nieuwe sectie "De pilot": één experiment (met of zonder punten en catalogus) tot en met de voorjaarstentamens, een gelijk maximum van €5 per persoon in beide groepen, het startdoel als basis voor H1, terugkeer gemeten in juni, wat de toets wel en niet kan aantonen, en de meetvervuiling. De vier oude experimenten en de toets op blijvend gedrag zijn uit de tekst.
- De claim bij H1 staat letterlijk in de pitch. Hij mag alleen bij een significant verschil dat ook zonder verdachte accounts blijft, met grootte en interval. Dezelfde voorwaarden staan bij de verdediging.
- Juridische poort: zonder positief advies over de loting op 1 maart wordt er niet geloot en vervalt H1; (c) en (d) gelden dan voor alle deelnemers van 18 jaar en ouder. Zonder positief advies over de verenigingsprijs is die hoogstens €75.
- Loting per persoon, tot twee weken vóór het einde van de voorjaarstentamens en tot 400 deelnemers per groep, met gemengde squads als mogelijkheid. Gelijke voorwaarden voor beide groepen en dekking van het vaste tegoed en de catalogus, met de buffer als aanvulling. Alleen twee faculteiten doen mee; of dat genoeg deelnemers geeft, is niet onderbouwd.
- Go/no-go: vastgelegd wat een poort is en wat niet; de schuifregel kijkt op 8 maart. Een alarm over schadesignalen blokkeert tot de onderzoeker heeft geoordeeld. De fraudegrens per kanaal geldt vanaf 150 gecontroleerde accounts. De Plus-drempel volgt de definitie uit de voorregistratie.
- "Het inzicht" en de verdediging beloven geen blijvend gedrag meer; de verdediging rust op kanaal en rivaliteit.
- Commercieel criterium van 19 januari naar 1 maart 2027, met een definitie van een geldige verklaring. Voorwaarden voor tranche 2 heten nu (a)–(d), met een prijsondergrens voor elke opdracht en een regel voor frauduleuze accounts. De negen wijzigingen waarvoor instemming van de investeerder wordt gevraagd, staan in één lijst. Bij een significant lager resultaat in H1 beslist de investeerder opnieuw.
- Begroting en scenario's met maand 1 in maart 2027: pilotbeloningen €8.000, buffer €15.500, restant tranche 1 ca. €46.700, eigen middelen hoogstens ca. €28.750. Salarisgevoeligheid en beperkte tranche herrekend; break-even opgenomen. Een tekort in de beperkte tranche komt uit de buffer daarvan.
- In januari gaan alleen de poweranalyse en twee vragen aan de advocaat uit: de loting en de hoogte van de verenigingsprijs. De overige opdrachten volgen na de eerste geldige intentieverklaring.
- Ingekort en waar mogelijk in tabellen gezet.
