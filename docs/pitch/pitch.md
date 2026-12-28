# Rewarded — Pitch (v5, 28 december 2026)

*Voor het kritische team. Alle getallen en data over de pilot en het geld volgen uit `docs/pilot/besluit-voorjaarspilot.md`; bij verschil geldt dat document. Verdere onderbouwing: `docs/01-businessplan.md`, `docs/02-productplan.md`, `docs/pilot/voorregistratie.md` en de rapporten in `docs/research/`. Wat "aanname" heet, is niet getoetst. Rekensommen zijn van het strategieteam. Wat alleen via zoekresultaten is gezien, staat zo gemarkeerd.*

*Status: **[B]** is een besluit van de founder van 28 december 2026. **[U]** is uitwerking door het team, te bevestigen door de founder. **[I]** is een voorstel dat instemming van de investeerder vraagt; het is niet afgesproken.*

## In één zin

Rewarded laat studenten samen hun telefoon wegleggen en beloont hun focustijd met status in hun squad en vereniging en met verdiende beloningen. Het is bedoeld om te worden betaald door instellingen die belang hebben bij studiesucces.

## Wat er sinds november veranderde

In november stond er een pilot met vier experimenten, met een start in december of uiterlijk op 4 januari. Die opzet is vervangen. De redenen:

1. **De pilot kon niet op 4 januari starten.** In productie kan niemand inloggen, omdat de mail met de inlogcode niet wordt verstuurd. De vragenlijst is niet gebouwd, de toesteltest is niet gedaan en de voorregistratie had nog 52 open invulkaders.
2. **De toets op blijvend gedrag was te klein om te beslissen.** We wilden meten of studenten blijven focussen als de punten stoppen. Klopt die hypothese, dan herkent de toets dat bij 300 tot 800 deelnemers in 9% tot 34% van de gevallen (simulatie op aannames). Toch bepaalde die uitkomst of tranche 2 €360.000 of €180.000 werd.
3. **De kernvraag werd niet getoetst.** Iedereen kreeg tijdens de tentamens een beloning. We zouden dus niet weten of belonen beter werkt dan niet belonen.

Daarom geldt nu:

- De pilot loopt in de eerste tentamenperiode van het voorjaar. In de junitentamens meten we wie terugkomt. **[B]**
- Er is één experiment: met of zonder punten en catalogus. **[B]**
- Gedrag na afloop van de beloning beschrijven we hooguit. We toetsen het niet, er hangt geen geld aan en we beloven het niet. **[B]**
- Januari en februari zijn voor 10 tot 15 gesprekken met budgethouders. Tekent niemand een intentieverklaring, dan is er geen pilot. **[B]**
- Voor tranche 2 blijven vier voorwaarden over. Twee vervallen, als de investeerder daarmee instemt. **[I]**

De prijs van deze keuze: de pilot zegt niets meer over blijvend gedrag. De oude opzet had dat waarschijnlijk ook niet gekund.

## Het probleem

Studenten verliezen in de weken voor hun tentamens de strijd met hun telefoon en weten dat zelf. Focus-apps bestaan al tien jaar: Forest heeft tientallen miljoenen downloads, Opal naar eigen zeggen miljoenen omzet. Toch houden ze gebruikers slecht vast. Dertig dagen na installatie is doorgaans minder dan tien procent nog actief. De motivatie moet bij die apps van de gebruiker zelf komen, juist als die het zwakst is.

De behoefte zit in de tentamenperiodes, en die verschillen per instelling en per faculteit.

## Het inzicht

Belonen voor telefoonvrije tijd is al geprobeerd. Hold bereikte in Noorwegen naar eigen zeggen veertig procent van de studenten. Pocket Points zat op meer dan tweehonderd Amerikaanse campussen. Beide zakten weg. Ons onderzoek (rapport 01) wijst drie oorzaken aan. Voor de eerste twee hebben we een ontwerpkeuze gemaakt. De derde lossen we niet op; daar passen we onze belofte op aan.

1. **Niemand wilde de beloning blijvend betalen.** Een student die zijn telefoon weglegt, ziet geen advertenties, en merken betalen daar weinig voor. Sweatcoin haalt naar schatting zeven dollarcent per gebruiker per jaar op. Bij ons moet de instelling betalen. Of instellingen dat doen, toetsen we in januari en februari in gesprekken met budgethouders. Het beloningsbudget komt uit geboekte omzet of uit een vooraf begrote post met een plafond.
2. **Beloning en controle liepen niet gelijk op.** Zodra er iets te halen is, loont valsspelen. StickK zag van 650.000 dollar aan inzet maar 50.000 verbeurd. Bij ons bepaalt de sterkte van het bewijs hoe hoog de beloning mag zijn, in vier treden. De laagste is "pagina zichtbaar in de browser", de hoogste native blokkade met controle van het toestel en menselijke steekproeven. Op het web zijn er alleen punten en kleine verdiende prijzen, nooit geld.
3. **Het effect verdween zodra de beloning stopte.** Dat hoort bij geldprikkels: van 54 interventies had acht procent na afloop nog een meetbaar effect (rapport 08). Wij claimen geen uitzondering. Een instelling koopt Rewarded per tentamenperiode, voor de weken waarin studenten het nodig hebben. Of ze de volgende periode terugkomen, meten we in juni. Of ze zonder beloning blijven focussen, weten we na deze pilot niet.

Wat we wel willen weten: focussen studenten tijdens de tentamens meer omdat ze beloond worden? Daarop rust het bedrijf. De pilot toetst een deel daarvan: of studenten met punten en catalogus vaker hun dagdoel halen in de app. Of ze ook meer studeren, bewijst dat niet.

## De oplossing

De web-MVP heeft vier onderdelen, uitgewerkt in `docs/02-productplan.md`.

1. **Focus-engine.** Sessies van 25, 50 of 90 minuten. Een sessie loopt alleen zolang Rewarded zichtbaar op het scherm staat: telefoon met het scherm naar beneden, terwijl de app het scherm aanhoudt. Wie de app verlaat, ziet waarom de sessie stopte.
2. **Dagdoel, weekprestatie en punten.** Het zelfgekozen dagdoel en de weekprestatie staan voorop. Punten per minuut volgen een vaste, gepubliceerde ratio, met een plafond van 300 minuten per dag. Ze zijn inwisselbaar in een vooraf gefinancierde catalogus, bij voorkeur voor collectieve of symbolische beloningen. De catalogus toont de voorraad naast het aantal studenten dat mag verzilveren. Punten zijn niet inwisselbaar voor geld. De eerste verzilvering kan na vijf uur getelde focus en een wachttijd van zeven dagen.
3. **Squads, duels en verenigingen.** Drie tot zes vrienden zien live wie focust en bouwen samen een streak op. Duels win je op gehaalde dagdoelen. Verenigingen staan op een ranglijst op deelnamegraad, met een openbaar ledental uit een externe bron. Individuele vergelijking blijft binnen de squad.
4. **Verenigingsprijs en Belofte.** Elke vereniging die een vooraf bekende drempel haalt, krijgt dezelfde prijs. De uitslag is pas definitief na een steekproef. Er is geen prijs voor de eerste plaats. **[U]** Bij de Belofte belooft een student zichzelf dagen en minuten, met zijn squad als getuige en zonder punten. Iedereen krijgt dat aanbod zes dagen voor het einde van de tentamenperiode. **[U]**

Trekkingen worden niet gebouwd en er is geen inzet met geld. Rewarded verdient nooit aan falen.

**Stand van de bouw op 28 december.** De web-MVP draait van begin tot eind op demodata. De server bepaalt of een sessie telt, en elke vereniging heeft een eigen tentamenkalender. Nog niet gebouwd zijn: een werkende mailer in productie, de vragenlijst, de loting beloond of niet beloond, de schermen voor de groep zonder punten, het junivenster in de kalender en een A/A-controle op de nieuwe opzet. Ook de toesteltest op iPhone en Android staat open. De founder bouwt met AI-ondersteunde ontwikkeling. De code voor toewijzing en puntengrootboek wordt vóór 1 maart bevroren en onafhankelijk gereviewd. **[U]**

## Waarom nu

- **Instellingen erkennen de telefoon als probleem.** Yondr haalde volgens GovSpend $19 miljoen omzet bij Amerikaanse scholen in 2025, meer dan tien keer zoveel als in 2021. Daar richten wij ons op.
- **"Study with me" is een bestaande cultuur op TikTok.** Studenten kennen het ritueel.
- **De native API's bestaan.** De iOS Screen Time-API's en Android UsageStats maken controle mogelijk die er in de tijd van Hold niet was. Opal gebruikt ze al.

## Concurrentie en verdediging

- **Opal en Forest.** Opal heeft "Social Sessions": vrienden blokkeren samen apps en zien wie de sessie verlaat. Forest heeft "Plant Together": verlaat één iemand de app, dan sterft de boom van de hele groep. Beide functies zagen we via zoekresultaten; de pagina's zelf zijn niet geopend.
- **Opal for Schools.** Volgens zoekresultaten lanceerde Opal in september 2025 een aanbod voor scholen (eerste school Harvard-Westlake, Los Angeles): appblokkering, meldingen over naleving, optioneel beloningen en geanonimiseerde ranglijsten. Een aanbod voor universiteiten of voor Nederland is niet gevonden. Pagina's niet geopend, bronnen promotioneel.
- **Zelfbouw.** Een universiteit of een leverancier van studentenwelzijn kan een timer met een ranglijst zelf inbouwen. Een vereniging kan een challenge in WhatsApp organiseren.

Opal en Forest zijn native, controleren sterker dan wij op het web en hebben meer bereik. Squads zijn dus geen verdediging. Verkoop aan instellingen is dat ook niet, want Opal verkoopt al aan scholen.

**Onze verdediging rust op twee dingen:**

1. **Het kanaal.** Wij komen binnen via de studievereniging. Opal for Schools zit daar voor zover wij weten niet. Elke vereniging die meedoet, maakt de ranglijst voor de andere verenigingen in de stad waardevoller.
2. **De rivaliteit.** Verenigingen vergelijken zich op een gedeelde ranglijst op deelnamegraad, later stad tegen stad. Een instellingsapp of een WhatsApp-groep heeft dat niet. Of het studenten vasthoudt, weten we nog niet.

In november noemden we gemeten blijvend gedrag als mogelijke derde pijler. Die is weg. Dat maakt de verdediging smaller. Toont de pilot dat belonen in de tentamenperiode helpt, dan is dat een argument in de verkoop, maar geen bescherming: een concurrent kan ook belonen.

Daarom vragen we elke budgethouder naar Opal for Schools, naar zelfbouw en naar het WhatsApp-alternatief, en leggen we de antwoorden vast. In de pilot meten we hoeveel deelnemers Forest of Opal gebruiken en waarom ze Rewarded ernaast of in plaats daarvan gebruiken. De eerste native stap is Android UsageStats, vóór iOS. Of dat genoeg is om te verkopen, vragen we hun ook.

## Markt, wedge en go-to-market

**Wedge.** We beginnen met de **blokchallenge**: hbo- en wo-studenten in de tentamenperiode van het voorjaar van 2027, via studieverenigingen in twee steden (werkhypothese Utrecht en Groningen). Leden vormen squads, elke vereniging kan een drempel halen voor een collectieve prijs, en het bestuur krijgt een dashboard. Een vereniging telt als toegezegd als ze schriftelijk haar ledental met bron, een promotieverplichting, een contactpersoon in het bestuur en de tentamenkalender heeft vastgelegd. Minstens één vereniging heeft een bestuur dat niet zelf heeft aangedrongen. Een deel van de deelnemers stroomt buiten verenigingen in. We rapporteren per instroomkanaal.

**Betaler.** De student betaalt niet, en de vereniging zelden: 500 seats kosten bij onze prijshypothese €18.000 per jaar. De waarschijnlijke betalers zijn een faculteit, studentenwelzijn of een werkgever die via een vereniging sponsort. Dat is een hypothese; in de stukken staat nog geen betaler die heeft getekend.

**Marktomvang.** Bij €36 per seat per jaar (hypothese) is het theoretische plafond in Nederland ongeveer €27,8 miljoen per jaar (773.270 hbo- en wo-studenten, CBS; rekensom). €1 miljoen ARR vraagt ongeveer 27.800 seats, 3,6% van alle Nederlandse studenten. Hoeveel verenigingsleden in Utrecht en Groningen bereikbaar zijn, weten we niet. De founder vraagt dat uiterlijk 1 februari 2027 op, samen met de kalenders (voorstel strategieteam). Of het in november al is opgevraagd, is niet bekend. Tot die gegevens er zijn, staat er geen getal.

**Pad naar een groter bedrijf.** €5 miljoen ARR vraagt bij €36 ongeveer 139.000 seats, of 280 contracten van 500 seats. Bij €24 is het ongeveer 208.000 seats en 420 contracten (rekensommen). In Nederland alleen is dat niet realistisch: 139.000 seats is ongeveer 18% van alle studenten. Het vraagt minstens één tweede land met een verenigingskanaal: Vlaanderen, het Verenigd Koninkrijk (societies) of Duitsland (Fachschaften). Dat het kanaal daar net zo werkt, is een aanname. Zonder tweede land is het realistische beeld een Nederlandse tool van €1–3 miljoen ARR. Toetreding valt buiten deze ronde; in tranche 2 voeren we wel gesprekken in het VK en Vlaanderen.

**Spanning in de route.** Wij meten inputs: getelde focustijd en gehaalde dagdoelen. Instellingen willen uitkomsten: studiesucces en minder uitval. We vragen daarom elke budgethouder of een instelling op inputs alleen zou verlengen, en of geaggregeerde studievoortgang achteraf beschikbaar is. Richting instellingen heet onze maat "focustijd die telde (Rewarded zichtbaar op het scherm)", met het verificatieniveau bij elk cijfer.

## De pilot

**Vraag.** Halen studenten met punten en catalogus tijdens de tentamenperiode vaker hun dagdoel dan studenten zonder?

| Onderdeel | Opzet |
|---|---|
| Beloonde groep | Punten, een extra bonus voor het gehaalde dagdoel in de tentamenperiodes, en de catalogus **[B]** |
| Niet-beloonde groep | Dezelfde app met dagdoel, streak, squad, ranglijst en Belofte, zonder punten en catalogus **[B]** |
| Voor beide groepen gelijk | De collectieve verenigingsprijs. We meten dus het effect van de individuele beloning, niet van alle beloning samen **[U]** |
| Loting | Per squad; wie alleen meedoet, wordt persoonlijk geloot **[U]** |
| Duur | Van registratie tot en met de junitentamens; daarna krijgt iedereen punten en catalogus **[U]** |
| Hoofdmaat (H1) | Aandeel dagen met een gehaald dagdoel, van registratie tot en met het einde van de voorjaarstentamens |
| Tweede maat (H2, beschrijvend) | Aandeel studenten met minstens één sessiedag in het junivenster, per groep |

Een onafhankelijke analist, niet betaald naar uitkomst, draait de analyse (naam volgt). De precieze maten staan in de voorregistratie, die uiterlijk 1 maart wordt vastgelegd. **[U]**

**Wat de pilot kan aantonen.** Of de individuele beloning tijdens de voorjaarstentamens een fors verschil maakt. Het kleinste verschil dat we met 80% kans zien, is 9,4 procentpunt gehaalde dagdoelen bij 300 deelnemers, 7,0 bij 550 en 5,8 bij 800. Dat rust op aannames die de statisticus nog moet bevestigen. Bij minder dan vijf toegezegde verenigingen start de pilot niet.

**Wat de pilot niet kan aantonen:**

- dat gedrag blijft als de beloning stopt;
- dat een kleiner effect er niet is: geen significant verschil is geen bewijs van geen effect;
- dat belonen studenten in juni laat terugkomen. Voor terugkeer zien we pas verschillen van 10 tot 16 procentpunt, dus H2 is beschrijvend;
- dat studenten meer studeren of betere cijfers halen;
- dat squads, de ranglijst of de rivaliteit werken: beide groepen hebben die;
- of een andere of grotere beloning werkt. We toetsen alleen punten met een kleine catalogus. Wie laat instroomt, kan daar vóór het einde van de voorjaarstentamens nog niets uit halen, want de eerste verzilvering vraagt vijf uur focus en zeven dagen wachttijd.

**Meetvervuiling.** De beloonde groep heeft een reden om een sessie te laten lopen zonder te studeren. Een hoger aandeel gehaalde dagdoelen kan dus deels schijn zijn. We rapporteren de hoofdmaat daarom ook zonder verdachte en frauduleuze accounts, en leggen zelfgerapporteerde studietijd ernaast. Verenigingsgenoten kunnen ook weten in welke groep de ander zit. Dat melden we bij de uitkomst.

| Uitkomst van de hoofdmaat | Gevolg **[U]** |
|---|---|
| Beloonde groep significant hoger | De beloningslaag blijft. We mogen zeggen dat belonen in de tentamenperiode hielp, met grootte en interval |
| Beloonde groep significant lager | De individuele beloningslaag gaat eruit |
| Geen significant verschil | We claimen geen effect van belonen en breiden de beloningslaag niet uit |

De uitkomst bepaalt de vorm van het product, niet de omvang van tranche 2.

**Beloningen in de pilot [U].** Het plafond is €5.000. Daarvan is €3.000 voor verenigingsprijzen: €300 per vereniging per periode, voor vijf verenigingen en twee periodes. De catalogus krijgt hoogstens €2.000, ongeveer €7 per actieve student per periode. Dat is even royaal als het product dat we verkopen (rekensom).

**Kalender [U].** De tentamendata zijn alleen via zoekresultaten gezien en zijn een aanname tot de founder ze op de primaire pagina's heeft bevestigd, uiterlijk 1 februari.

| | Groningen, Ruimtelijke Wetenschappen | Utrecht, bètawetenschappen |
|---|---|---|
| Start pilot | 8 maart | 22 maart |
| Tentamens voorjaar | 22 maart – 2 april | 12 – 16 april |
| Prijsperiode | 22 maart – 4 april | 5 – 18 april |
| Rustige weken na de herkansingen | 12 – 25 april | 26 april – 9 mei |
| Junivenster | 31 mei – 13 juni | 21 juni – 4 juli |

Staat er op 8 maart nog een poort open, dan start alleen de kalender van 22 maart. Lukt dat ook niet, dan is er geen voorjaarspilot en herziet de founder het plan. Een poort wordt nooit omgezet om een datum te halen. **[U]**

**Deelnemersbescherming.** Dit is een experiment met jongeren in hun drukste weken.

- De loting staat vóór het akkoord in de onboarding, met de datum waarop iedereen punten krijgt. Uitstappen kan altijd, zonder nadeel, en geeft niet eerder punten. **[U]**
- 16- en 17-jarigen krijgen beloningen volgens de leeftijdsregels van de catalogus en tellen niet mee in de vergelijking. **[U]** Hun live aanwezigheid staat standaard uit.
- Er is een korte vragenlijst bij instroom, na de voorjaarstentamens en na juni, plus twee vragen per week. Wie 18 of ouder is, krijgt vragen over stress en druk; 16- en 17-jarigen over studietijd en afleiding. **[U]**
- Toont in een week 2% of meer van de actieven een schadesignaal, dan kijkt de onderzoeker. Twee weken op rij blokkeert de uitbreiding tot er een oordeel is. **[B]** De 2% is een werkhypothese tot de onderzoeker heeft bepaald wat in tentamenweken normaal is.
- Heeft de beloonde groep twee weken op rij meer dan twee keer zoveel schadesignalen, bij minstens 40 actieven per groep, dan stoppen punten en catalogus en beoordeelt de onderzoeker. **[U]**
- Een tentamendag schort het dagdoel op. We adverteren niet met schaamte. We vragen een lichte ethische toets aan via een partneruniversiteit.

## Plan en go/no-go

| Moment | Datum | Wat er moet zijn | Gevolg |
|---|---|---|---|
| Gesprekken | 1 januari – 28 februari 2027 **[B]** | 10–15 budgethoudergesprekken, elk met het moment waarop budget wordt toegekend | Voeden het commercieel criterium |
| Basis op orde | Uiterlijk 1 februari **[U]** | Kalenders bevestigd; offertes van advocaat en reviewer; beschrijving van de founder; minimum aan eigen middelen (€12.000, werkhypothese) | Zonder eigen middelen start de pilot niet |
| Bouw en proef | Uiterlijk 15 februari **[U]** | Poweranalyse; red-teamdag; prijslijst; mail, vragenlijst en groep zonder punten gebouwd; toesteltest | Niet af: de start schuift |
| Commercieel criterium | Uiterlijk 1 maart (één keer verschoven **[B]**; datum **[U]**) | ≥ 3 getekende intentieverklaringen, elk ≥ €8 per seat per tentamenperiode (of ≥ €24 per jaar) en ≥ 150 seats; minstens één bij een betaler die niet afhangt van een aandringend bestuur; de 10–15 gesprekken zijn gevoerd | Nul: geen pilot. Eén of twee: de pilot mag door, maar er is geen aangetoonde betaler en geen tranche 2. Geen tweede uitstel, geen draai naar werkgevers |
| Poorten dicht | Uiterlijk 1 maart **[U]** | Rechtspersoon; ondertekende DPIA; advies van de advocaat; code bevroren en gereviewd; A/A-controle; ≥ 5 verenigingen schriftelijk toegezegd; voorregistratie vastgelegd | Eén poort open: de schuifregel geldt |
| Start | 8 maart en 22 maart **[U]** | Alle poorten dicht | — |
| Lanceringsbesluit | Uiterlijk 3 mei **[U]** | D7 ≥ 25% (minstens één sessie op dag 6–8, registratie in de eerste tien dagen); activatie ≥ 60%; bovengrens van de geschatte fraude onder 5%; schadegrens niet geraakt; beloningen binnen het plafond | **D7 < 15%: geen uitbreiding en geen tranche 2.** Tussen 15% en 25%: hoogstens één herhaling, met een nieuw cohort in de vier weken vóór het junivenster |
| Gecontroleerde uitbreiding | Mei – augustus | Nieuwe verenigingen op uitnodiging; hoogstens 3.000 maandelijks actieve gebruikers (werkhypothese), daarboven een wachtlijst | Een kanaal met een fraudebovengrens van 5% of meer stopt |
| Bedrijfsbesluit | 5 – 15 juli **[U]** | Voorwaarden voor tranche 2; uitkomsten H1 en H2; gebruik in de rustige weken; terugkeer van squads; deelnamegraad per vereniging; welzijn | **Gebruik in de rustige weken < 6%: geen tranche 2 en geen opschaling** |

De fraudesteekproef omvat minstens 240 unieke accounts tot het lanceringsbesluit, plus de prijswinnaars. Hoogstens 5 van de 240 mogen frauduleus zijn. **[B]**

## Verdienmodel en unit economics

| Bron | Mechanisme | Rekensom (strategieteam, kostenposten uit rapport 02) |
|---|---|---|
| Instellingen (faculteiten, studentenwelzijn, werkgevers via verenigingen) | Seats per tentamenperiode of semester, met challenge, dashboard, geaggregeerde rapportage en 30% beloningsbudget in de prijs | Hypothese €36 per seat per jaar, ca. €9 per periode; marge ca. €17,82 per jaar (ca. 50%). Bij de ondergrens van €24: ca. €9,96 (ca. 41%) |
| Gratis laag | Punten, status, kleine catalogus | Geen omzet. Kosten hoogstens €0,25 per maandelijks actieve gebruiker per maand; 3.000 gebruikers van mei tot en met augustus kosten hoogstens €3.000 |
| Sponsorchallenges | Een partij betaalt per voltooide challenge (schatting €1–3) | Alleen bij getekende omzet; niet in het model |
| Rewarded Plus | Abonnement; blokkering komt pas met native | Niet in het model. We meten interesse met een aankondiging in de web-app, nooit in een app-build |

Niet in het model: gesponsorde vertoningen, trekkingen en inzet met geld. Nooit: een abonnement dat een prijzenpot vult.

**Actieve seat.** Een seat met minstens twee sessiedagen per week in de tentamenperiode. Het model rekent met vier tentamenperiodes per studiejaar, samen ongeveer twaalf weken, met 30% actief in die weken en 8% daarbuiten (aannames). Dat geeft ongeveer €120 omzet en €59 marge per actieve student per jaar. Is maar 12% actief, dan betaalt de klant ongeveer €300 per actieve student en bestelt hij waarschijnlijk niet opnieuw. Daarom toetsen we ook een prijs per actieve student. Ter vergelijking, voor een ander product: Yondr rekent ongeveer $30 per leerling (rapport 01, niet geverifieerd).

**Verkoopkosten.** De eerste vijf contracten verdienen hun verkoopkosten niet in het eerste jaar terug: ongeveer €22,50 per seat, terugverdiend in ongeveer 15 maanden. Start de commerciële kracht in maand 1, dan is het ca. €25,50 en ca. 17 maanden. Het bedrijf hangt dus aan herhaalorders. We verkopen per tentamenperiode, zodat een klant vóór mei 2028 opnieuw kan bestellen.

**Break-even.** Het financierbare punt van 2.500 seats is geen break-even. **[B]** Die seats dekken ongeveer 27% van de kosten in het zuinigste scenario (ca. €13.840 per maand), bij €36 per seat. Break-even ligt daar bij ongeveer 9.300 seats van €36 of 16.700 seats van €24, als klanten alle vier de periodes bestellen. Bestellen ze er twee, dan is ongeveer het dubbele nodig. Met het volle team ligt break-even hoger. Het punt laat dus vraag zien, geen bedrijf dat zichzelf draagt.

## Groei

Verenigingen brengen de eerste gebruikers, squads de volgende. Onze hypothese is dat wie via een vriend komt, vaker terugkomt. De squad is voor iedereen de standaardingang **[U]**, dus we vergelijken squad en solo alleen beschrijvend. De belangrijkste groeimaat is het aandeel squads dat in juni weer actief is.

Na het lanceringsbesluit groeien we alleen op uitnodiging van nieuwe verenigingen, tot wat het budget draagt. Referrals belonen we in punten, die pas vrijkomen na drie sessies van de genodigde en na zijn wachttijd. Ambassadeurs zijn 18 of ouder, werken met een contract en worden betaald per gebruiker die op dag 14 minstens vijf sessies en een bevestigd instellingsadres heeft (werkhypothese €5 per gebruiker, hoogstens 40 gebruikers per ambassadeur per maand). Zonder fiscale route en getekende overeenkomst betalen we geen ambassadeurs. Vóór elke uitbetaling controleren we vijf accounts per ambassadeur. Studenten delen uren en streaks, nooit bedragen. We staan niet op cashback- of "verdien geld"-platforms.

## Wat het bewijs zegt

Het bewijs voor belonen van inputs is zwak tot matig en tegenstrijdig: de gepubliceerde versie van Fryer 2011 vond in geen enkele stad een statistisch aantoonbaar effect. Belonen voor cijfers pakte voor zwakkere studenten negatief uit (Leuven e.a. 2010). Inputs belonen is dus de voorzichtige keuze, geen bewezen keuze (rapport 08). Beloningen moeten direct volgen. Kleine geldbedragen en een zichtbaar stukloon kunnen slechter werken dan niets. Daarom staan dagdoel en weekprestatie voorop en publiceren we de waarde per punt alleen intern. Openbare individuele ranglijsten kunnen averechts werken, dus vergelijking blijft in de squad.

Verwacht geen groot effect. In Patel e.a. 2016 gaf een gewone winstbeloning 5 punten verschil, en dat was niet significant (rapport 08). Om zo'n verschil met 80% kans te zien, hebben wij ongeveer 1.070 deelnemers nodig. We rekenen op 300 tot 800. Een uitkomst zonder significant verschil is dus een reële mogelijkheid.

## Juridisch

Punten met een vaste ratio en zonder uitbetaling in geld, en verdiende prijzen op een vooraf bekende drempel, zijn volgens onze lijn geen kansspel. Die lijn is nog niet door een advocaat bevestigd. Door de prijs voor de eerste plaats te schrappen, vervalt de juridische vraag over een rangprijs. **[U]**

Vier punten moeten naar de advocaat, met advies uiterlijk 1 maart **[U]**:

- **De loting.** De bestaande vraag gaat uit van groepen met dezelfde maximale beloning. In de nieuwe opzet is dat niet zo: de loting bepaalt wie punten kan verdienen.
- **De verenigingsprijs.** De bestaande vraag noemt een drempelprijs van hoogstens €75. Het nieuwe bedrag is €300.
- **De uitstapregel.** Uitstappen uit het onderzoek kan altijd, maar geeft niet eerder punten.
- **De vragenlijst voor 16- en 17-jarigen.** Kunnen zij zelf toestemming geven voor vragen over welzijn, en geldt de beperking tot studietijd en afleiding ook voor de vragenlijsten op vaste momenten (vragen 9a en 9e)?

De rechtspersoon, de ondertekende DPIA en het advies van de advocaat moeten er uiterlijk op 1 maart zijn. **[U]** Of er in november of december stukken bij de advocaat zijn ingediend, is niet bekend. De conceptvoorwaarden en de DPIA gaan nog uit van de oude opzet en worden aangepast.

## Risico's

De risico's van het experiment zelf (meetvervuiling, te weinig deelnemers, schade voor deelnemers) staan bij "De pilot".

| Risico | Hoe we het begrenzen |
|---|---|
| Niemand betaalt, of alleen symbolisch | Eerst gesprekken, dan de pilot. Nul intentieverklaringen: geen pilot. Tranche 2 vraagt een getekende opdracht van ≥ €4.000 of ≥ 500 seats bij een onafhankelijke betaler, of twee opdrachten |
| De verkoop duurt langer | 21 maanden runway zonder omzet; contracten per periode. Op 1 september 2027 nog geen opdracht: we stoppen met ca. €49.700, min de kosten tot het besluit |
| De bouw of een poort is niet op tijd klaar | Schuifregel: 8 maart, anders 22 maart, anders geen voorjaarspilot |
| De founder is de eerste maanden alleen | Pilotbeheerder van maart tot en met juli. De meeste uren van de founder zijn nog niet geschat; dat gebeurt vóór 1 februari. Bij krapte schuift eerst bouwwerk dat de pilot niet nodig heeft, dan de start volgens de schuifregel, nooit een poort (voorstel strategieteam) |
| Eigen middelen schieten tekort | Minimum €12.000 (werkhypothese); is de ronde op 8 maart niet gesloten, dan ca. €24.500. Is dat er niet, dan start de pilot niet |
| Opal for Schools, zelfbouw of WhatsApp | Kanaal en rivaliteit; antwoorden van budgethouders vastgelegd |
| Fraude rond prijs, catalogus en ambassadeurs | Extern ledental; één account per instellingsadres; steekproef bij alle winnaars; controle op overlappende sessies op één toestel; wachttijd; geen geld op het web |
| Batterij, schermvergrendeling en iOS-gedrag | Toesteltest per platform vóór 15 februari |
| Regels van Apple en Google | Entitlement vroeg aanvragen, ontwerp vooraf voorleggen, beleid lezen vóór de Android-bouw |

## De founder

*Invulkader. De founder vult dit zelf in, uiterlijk 1 februari 2027 **[U]**; het team verzint hier niets. Ongeveer een halve pagina. Ontbreekt ervaring met institutionele verkoop, dan staat dat hier en start de commerciële kracht in maand 1 in plaats van maand 4.*

- **Achtergrond:** [in te vullen door de founder]
- **Netwerk in studieverenigingen en instellingen in Utrecht en Groningen** (wie neemt de telefoon op): [in te vullen door de founder]
- **Eerdere ervaring in bouwen** (wat, met wie, met welk resultaat): [in te vullen door de founder]
- **Eerdere ervaring in verkopen** (aan wie, welke omvang): [in te vullen door de founder]
- **Waarom deze founder voor dit probleem:** [in te vullen door de founder]

**Eigen middelen vóór de ronde.** Het minimum is **€12.000** (werkhypothese) voor DPIA, advocaat, codereview en fraudesteekproef. Is de ronde op 8 maart niet gesloten, dan betaalt de founder ook de pilotbeheerder (€7.500) en de pilotbeloningen (€5.000): samen ca. €24.500. **[U]** Totaal beschikbaar: **[invulkader, door de founder in te vullen]**.

## Team en vraag

**Team.** De founder doet product en verkoop en bouwt in januari en februari af wat nog ontbreekt. Van maart tot en met juli doet een pilotbeheerder de steekproef en het beheer (werkhypothese €1.500 per maand; geen lid van een deelnemende vereniging, geen ambassadeur en geen deelnemer). Vanaf maart werven we een full-stack engineer en een ontwerper in deeltijd, vanaf maand 4 (juni) een commerciële kracht in deeltijd. Een senior native engineer komt er alleen bij de volle tranche 2, vanaf september. Deze mensen zijn er nog niet. De investeerdersvoorwaarde "benoemde mensen" blijft open.

**Financierbaar volgend punt** (werkhypothese, maand 15, mei 2028): ≥ 5 betaalde contracten met samen ≥ 2.500 seats, ≥ 30% actieve seats in de tentamenperiode bij minstens twee klanten, en één herhaalorder van dezelfde klant voor een volgende periode. Dat is ongeveer €22.500 gecontracteerde omzet per tentamenperiode (rekensom). We rapporteren die omzet en het aandeel klanten dat opnieuw bestelt, geen geannualiseerd bedrag.

**Vraag: €560.000 pre-seed in twee tranches**, gelijk aan de begroting over 21 maanden. Maand 1 is maart 2027, maand 21 is november 2028. **[U]**

| Post (21 maanden, aannames) | Bedrag |
|---|---|
| Team: founder, full-stack engineer, ontwerper 0,5 fte, commerciële kracht 0,5 fte vanaf maand 4, native engineer vanaf maand 7 | €391.500 |
| Juridisch en fiscaal | €45.000 |
| Onderzoek en meting | €8.000 |
| Campus, ambassadeurs, creators | €50.000 |
| Gratis laag, zonder pilotprijzen | €13.500 |
| Pilotbeloningen | €5.000 |
| Infrastructuur, tooling, verzekeringen | €21.000 |
| Pilotbeheerder, maart – juli 2027 | €7.500 |
| Buffer (3,3%) | €18.500 |
| **Totaal** | **€560.000** |

De begroting rekent in elk scenario met nul omzet. Na het financierbare punt is er zes maanden runway. De buffer is dun. Start de commerciële kracht in maand 1, dan kost dat €7.500 extra. Gaat dat van de buffer af, dan blijft €11.000 over (ca. 2,0%).

**Salarissen.** Ze zijn aannames, en de founder betaalt in jaar 1 onder de markt. Zijn de teamkosten over de hele periode 20% hoger, dan kost dat ca. €78.300. Na het punt blijft dan ruim drieënhalve maand runway over in plaats van zes (rekensom: ca. €59.800 tekort na de buffer, bij gemiddeld ca. €26.700 kosten per maand).

| Tranche | Bedrag | Dekt | Voorwaarde |
|---|---|---|---|
| 1 | €200.000 | Maart – augustus 2027: pilot, lanceringsbesluit, gecontroleerde uitbreiding, junimeting, juridische trajecten, eerste verkoop | Bij sluiting |
| 2, vol | €360.000 | September 2027 – november 2028: verkoop per tentamenperiode, herhaalorders, native (eerst Android UsageStats, dan iOS), gesprekken over een tweede land | (a) tot en met (d) gehaald, met een opdracht vóór 1 mei 2027; geen stopregel geraakt |
| 2, beperkt | €180.000 | Dezelfde periode en dezelfde verkoop; van native alleen Android UsageStats, door de full-stack engineer **[U]** | (a) tot en met (d) gehaald, met een opdracht tussen 1 mei en 1 september 2027; geen stopregel geraakt |

De eerste zes maanden kosten ca. €150.300. Van tranche 1 blijft dan ca. €49.700 over.

**Als het commercieel criterium op 1 maart niet is gehaald.** Maand 1 valt samen met die datum. Dan geldt:

- Nul intentieverklaringen: er is geen pilot en geen tranche 2.
- Eén of twee: de pilot mag door, maar tranche 2 komt er niet.

Tranche 1 heeft nu geen andere voorwaarde dan de sluiting. Of de sluiting wacht op de uitkomst van 1 maart, en wat er met de €200.000 gebeurt als de pilot niet doorgaat, is niet afgesproken. Dat is een open punt voor de founder vóór de sluiting. Elke regel hierover vraagt instemming van de investeerder. **[I]**

### Voorwaarden voor tranche 2

- **(a) Opdracht.** Minstens één getekende opdracht van ≥ €4.000 of ≥ 500 seats bij een onafhankelijke betaler, of twee getekende opdrachten. De datum bepaalt het bedrag: vóór 1 mei 2027 €360.000, tussen 1 mei en 1 september €180.000, later of niet geen tranche 2.
- **(b) Intentieverklaringen.** Het commercieel criterium van 1 maart is gehaald.
- **(c) Terugkeer in juni.** Minstens 25% van de voorjaarsactieven in de beloonde groep heeft minstens één sessiedag in het junivenster. Voorjaarsactief is wie minstens twee sessiedagen had in de prijsperiode.
- **(d) D7.** Minstens 25% van het eerste cohort, met hoogstens één herhaling bij een uitkomst tussen 15% en 25%.

Daarnaast gelden drie stopregels: D7 onder 15%, gebruik in de rustige weken na de tentamens onder 6%, en de regels voor deelnemersbescherming.

**Voorstel aan de investeerder [I].** Twee voorwaarden uit november vervallen in ons voorstel:

- **20% gebruik buiten het seizoen.** Het product richt zich op tentamenperiodes. We rapporteren dit gebruik nog wel, en de stopregel van 6% blijft.
- **De toets op blijvend gedrag, die de omvang van tranche 2 bepaalde.** Die toets eindigde naar verwachting meestal onbeslist. De omvang hangt nu aan de datum van de opdracht.

Ook deze wijzigingen vragen zijn instemming **[I]**:

- de latere datum van (b), van 19 januari naar 1 maart;
- de meting van (c) in juni, met de nieuwe definitie van voorjaarsactief;
- het latere cohort voor (d).

De investeerder heeft hier nog niet mee ingestemd. De founder vraagt zijn instemming uiterlijk 1 maart 2027 (voorregistratie §11).

**Onzeker en krap.** Voorwaarde (c) is met onze aantallen onzeker. Bij 300 tot 800 deelnemers zijn er ongeveer 52 tot 140 voorjaarsactieven in de beloonde groep (aanname). Is de ware terugkeer precies 25%, dan is halen vrijwel een muntworp. Bij 35% halen we de lat in 95% tot 100% van de gevallen. We rapporteren het interval erbij.

Voorwaarde (a) is krap. Vóór 1 mei heeft een betaler hoogstens de eerste voorjaarscijfers en geen junicijfers. Een opdracht tussen 1 mei en 1 september is waarschijnlijker. Reken dus eerder op de beperkte tranche.

### Scenario's

| Scenario | Eerste omzet (aanname) | Punt in mei 2028 | Conclusie |
|---|---|---|---|
| 1. Basis: opdracht vóór 1 mei 2027 | Op zijn vroegst de junitentamens van 2027 (maand 4) | Haalbaar | Volle tranche; volgende ronde ophalen met zes maanden runway |
| 2. Eerste omzet twee keer zo laat, opdracht wel vóór 1 mei 2027 | September 2027 (maand 7) | Haalbaar met een herhaalorder vóór mei 2028 | Als 1, met minder marge in de tijd |
| 3. Budgetten voor 2027/'28 zijn al verdeeld | September 2028 (maand 19) | Niet haalbaar | Op 1 september 2027 nog geen opdracht: **stoppen**. Wel een opdracht, maar met start in september 2028: **overbruggen** alleen als er vóór mei 2028 opdrachten voor ≥ 2.500 seats liggen, anders stoppen (voorstel strategieteam; besluit founder) |
| 4. Beperkte tranche: opdracht tussen 1 mei en 1 september 2027 | September 2027 of later in studiejaar 2027/'28 | Haalbaar als de eerste periode in het najaar valt; anders blijft alleen het voorjaar van 2028 over voor de herhaalorder | Zes maanden runway na het punt; begroting hieronder |

**Beperkte tranche per post** (maand 7–21, rekensommen en aannames). Beschikbaar: €180.000 plus ca. €49.700 uit tranche 1, samen ca. €229.700.

| Post | Zonder native engineer, ongewijzigd | Beperkte tranche |
|---|---|---|
| Founder en full-stack engineer | €135.000 | €135.000 |
| Commerciële kracht | €37.500 | €37.500 |
| Ontwerper (op projectbasis) | €37.500 | €7.500 |
| Juridisch en fiscaal | €15.000 | €15.000 |
| Campus, ambassadeurs, creators | ca. €35.700 | ca. €700 |
| Gratis laag (geen catalogus voor nieuwe gebruikers) | ca. €10.500 | ca. €1.400 |
| Infrastructuur | €15.000 | €10.500 |
| Buffer | €18.500 | ca. €13.800 |
| **Totaal** | **ca. €304.700** | **ca. €221.400** |

Er blijft ca. €8.300 onbegroot, bedoeld voor juridisch en fiscaal. **[U]** Start de commerciële kracht in maand 1, dan gaat daar €7.500 van af en blijft ca. €800 over.

## Wat ons van gedachten doet veranderen

| Wat we zien | Wat we doen |
|---|---|
| Geen enkele intentieverklaring op 1 maart | Geen pilot |
| Budgethouders kiezen Opal for Schools, zelfbouw of WhatsApp | Kanaal en rivaliteit houden bij de betaler geen stand; we herzien de route |
| Op 22 maart minder dan vijf toegezegde verenigingen | Geen voorjaarspilot; we herzien het plan en de wedge |
| Geen enkele vereniging haalt in de pilot de drempel voor de prijs (gemiddelde deelnamegraad van 25%, werkhypothese) | Het kanaal werkt niet zoals gedacht; we herzien de wedge (voorstel, te bevestigen door de founder) |
| Studenten met beloning halen hun dagdoel significant minder vaak | De individuele beloningslaag gaat eruit |
| Geen significant verschil tussen de groepen | We claimen geen effect en breiden de beloningslaag niet uit |
| Het verschil verdwijnt zonder verdachte accounts, of zelfgerapporteerde studietijd wijst de andere kant op | We melden dat het effect meetvervuiling kan zijn |
| D7 onder 15%, of na één herhaling nog onder 25% | Geen uitbreiding en geen tranche 2 |
| Gebruik in de rustige weken onder 6% | Geen tranche 2 en geen opschaling |
| Terugkeer in juni onder 25% | Geen tranche 2 |
| Op 1 september 2027 nog geen getekende opdracht | Geen tranche 2; we stoppen |
| Fraudebovengrens op of boven 5% | Geen uitbreiding in dat kanaal, of het kanaal stopt |
| Minder dan 30% actieve seats bij de eerste klanten | We stappen over op een prijs per actieve student |
| Minder dan 5% van de studenten die na 30 dagen actief zijn, meldt zich voor Plus | Plus verdwijnt uit deze pitch |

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

**Voorjaarspilot, 28 december 2026.** Herzien volgens `docs/pilot/besluit-voorjaarspilot.md`. Versie v5.

- Eén sectie "Wat er sinds november veranderde" vervangt de drie secties per ronde, met de redenen voor de nieuwe opzet.
- Nieuwe sectie "De pilot": één experiment (met of zonder punten en catalogus) in de voorjaarstentamens, terugkeer gemeten in juni, wat de toets wel en niet kan aantonen, en de meetvervuiling. De vier oude experimenten en de toets op blijvend gedrag zijn uit de tekst.
- "Het inzicht" en de verdediging beloven geen blijvend gedrag meer; de verdediging rust op kanaal en rivaliteit.
- Commercieel criterium van 19 januari naar 1 maart 2027, met dezelfde inhoud. Voorwaarden voor tranche 2 heten nu (a)–(d); het vervallen van twee voorwaarden en de nieuwe meetmomenten zijn een voorstel aan de investeerder.
- Begroting en scenario's met maand 1 in maart 2027; restant tranche 1 ca. €49.700; break-even opgenomen.
- Vier punten benoemd voor de advocaat: de loting met ongelijke beloning, de hoogte van de verenigingsprijs, de uitstapregel en de vragenlijst voor 16- en 17-jarigen.
- Ingekort en waar mogelijk in tabellen gezet.
