# Rewarded — Voorregistratie gesloten pilot (concept, voorjaarspilot 2027)

*Concept van 28 december 2026. Bindend kader: `docs/pilot/besluit-voorjaarspilot.md`, versie 1.1 (verder: het besluit). Rekenwerk: `docs/pilot/verdieping/voorjaarspilot.py`, uitvoer in `uitkomst-voorjaarspilot.txt`. Parameters van de app: `docs/research/05-productspecificatie.md` (spec). De spec, de DPIA en de juridische concepten gaan nog uit van een oudere opzet. Bij verschil geldt het besluit, en daarna dit document.*

*De founder legt dit document uiterlijk 1 maart 2027 vast. Daarna wijzigt niets zonder een gedateerde, gemotiveerde regel in het wijzigingslog. Na de eerste registratie wijzigen H1, het analysemodel, de drempels van (a)–(d) en de stopregels niet meer. Wijkt een analyse toch af, dan rapporteren we beide versies en beslist de vastgelegde versie (lezing).*

*Vóór de eerste registratie legt de founder het document ook extern vast met een tijdstempel en krijgt de investeerder een kopie (lezing). Een invulkader dat op 1 maart nog open is, houdt de poort "voorregistratie vastgelegd" open (lezing).*

**Status per onderdeel**

| Teken | Betekenis |
|---|---|
| **[B]** | Besloten door de founder op 28 december 2026 |
| **[U]** | Uitwerking, te bevestigen door de founder |
| **[I]** | Vraagt instemming van de investeerder; niet afgesproken |
| **[in te vullen]** | Getal of naam die nog niet bekend is |
| **Lezing** | Onze invulling waar het besluit niets zegt; de founder bevestigt die vóór de vastlegging |
| **Werkhypothese**, **aanname** | Een voorstel dat nog bevestigd moet worden; iets wat we niet weten |

Onderdelen zonder teken zijn eerdere besluiten of meetafspraken. De founder bevestigt ze met de vastlegging.

---

## 1. Wat deze pilot is, en wat niet

De pilot beantwoordt één vraag met een experiment: **halen studenten in de weken tot en met hun tentamens vaker hun dagdoel als ze punten en een catalogus krijgen?** De helft krijgt die wel, de andere helft niet. **[B]** Het lot bepaalt de groep. **[U]**

De pilot loopt in de eerste tentamenperiode van het voorjaar van 2027. In de junitentamens meten we wie terugkomt. **[B]** Het experiment stopt op T, de laatste dag van de voorjaarstentamens. Vanaf T + 1 verdient iedereen punten. Juni meet dus de terugkeer op het volledige product. **[U]**

De pilot toetst niet of gedrag blijft staan als de beloning stopt. We beschrijven hooguit wat we zien, en er hangt geen geld aan. **[B]** Terugkeer in juni is geen bewijs van nawerking.

Beide groepen kunnen tot en met T hetzelfde maximum krijgen. We meten of *verdienen* helpt, niet of een cadeau helpt. De verenigingsprijs is voor beide groepen gelijk. **[U]**

| Besluit | Wanneer | Waarop |
|---|---|---|
| **Start** | Streefdatum voor de poorten: 1 maart 2027. Beslismoment: 8 maart en, met de schuifregel, 22 maart (§3.5) **[U]** | Alle poorten dicht (§3.3) en op 1 maart minstens één geldige intentieverklaring (§5.3) |
| **Lanceringsbesluit** | Uiterlijk 3 mei 2027 **[U]** | Activatie, D7, fraude, kosten en deelnemersbescherming (§5). Daarna hoogstens een gecontroleerde uitbreiding op uitnodiging, geen open lancering |
| **Bedrijfsbesluit** | 5 – 15 juli 2027 **[U]** | De voorwaarden (a)–(d) en de stopregels (§6) |

Drie punten stellen we op 1 maart vast: het commercieel criterium, het antwoord over de loting en de reactie van de investeerder (§3.3). De schuifregel geeft daarvoor geen uitstel.

## 2. Populaties en cohorten

| Groep | Definitie | Gebruikt voor |
|---|---|---|
| **Experimentpopulatie** | 18 jaar of ouder, student aan een van de twee pilotfaculteiten (§3.2), geloot, registratie van S tot en met T. Geen teamaccounts | H1 en de vergelijking van schadesignalen |
| **Go/no-go-cohort** | Registratie van S tot en met S + 9. Alle accounts, ook 16- en 17-jarigen (lezing) | Gebruik in N (§6.1). D7 alleen voor gelote deelnemers in de beloonde arm (§5.1) |
| **Voorjaarsactieven [U]** | 18 jaar of ouder, geloot, en ≥ 2 sessiedagen in T − 13 tot en met T. Uit beide armen | Voorwaarde (c) |
| **16- en 17-jarigen [U]** | Leeftijdsklasse 16–17 op de dag van registratie | Loten niet mee. Beloond, met de leeftijdsregels van de catalogus |
| **Uitbreidingscohort [U]** | Registratie na T | Loot niet mee. Beloond |
| **Herhalingscohort [U]** | Alleen als D7 tussen 15% en 25% ligt: minstens 100 nieuwe, beloonde deelnemers (§5.2) | Voorwaarde (d). Buiten het experiment |

**Wanneer registratie open is (lezing).** Registratie opent per kalender op S. Tussen T en het lanceringsbesluit komen nieuwe aanmeldingen op de wachtlijst, want voor april is geen gratis laag begroot.

**Vaste begrippen**

- **Focusdag**: van 04:00 tot 04:00, Nederlandse tijd.
- **Sessiedag**: een focusdag met minstens één goedgekeurde, voltooide sessie van minstens 25 minuten.
- **Gebruikersdag** (lezing): elke focusdag van de dag na registratie tot en met T, ook een dag zonder sessie. Wie zich op T registreert, heeft geen gebruikersdag en telt niet mee in H1.
- **Startdoel [U]**: het dagdoel (25, 50, 90 of 120 minuten) dat de student kiest vóór hij zijn arm hoort.
- **Gehaald startdoel**: de goedgekeurde minuten van die dag zijn minstens gelijk aan het startdoel, ook als de student zijn dagdoel later wijzigde. Anders kan een arm hoger uitkomen met een lager doel. Een dag zonder sessie telt als niet gehaald.
- **D7**: minstens één sessiedag op dag 6, 7 of 8. Dag 0 is de registratiedag.

Voorjaarsactief is een selectie op gedrag ná de loting. Daarom vergelijken we de armen niet binnen die groep.

Het D7-venster loopt in Groningen van 14 tot en met 25 maart en in Utrecht van 28 maart tot en met 8 april. Voor wie zich vanaf S + 6 registreert, valt het deels of helemaal in de prijsperiode. We rapporteren D7 daarom ook per registratiedag.

## 3. Kalender van de pilot

### 3.1 De kalenderregel per vereniging

Elke vereniging volgt de tentamenkalender van haar faculteit. **[U]** Daaruit volgen alle data.

| Symbool of moment | Regel |
|---|---|
| **T** | De zondag waarmee de laatste reguliere tentamenweek van het voorjaar eindigt |
| **S** | De start: maandag T − 27, vier weken vóór het einde van de tentamens |
| **N** | De eerste twee volle weken na T zonder tentamens of herkansingen |
| **J** | Junivenster: de 14 dagen die eindigen op de zondag van de laatste reguliere tentamenweek |
| Experiment en meting van H1 **[U]** | Registratie tot en met T |
| Belofte-aanbod, voor iedereen gelijk **[U]** | T − 6 |
| Punten en catalogus voor iedereen, en het vaste tegoed **[U]** | Vanaf T + 1 |
| Prijsperiodes van de verenigingen | Voorjaar: T − 13 tot en met T. Juni: J (lezing) |
| Doelbonus | Alleen in tentamenperiodes: S tot en met T, en J (lezing) |

**Welke kalender geldt (lezing).**

- **Per persoon.** De student geeft bij registratie zijn faculteit op, vóór de loting. De kalender van die faculteit bepaalt zijn S, T, N en J, ook als zijn vereniging of squad een andere kalender heeft. Ze ligt vast bij registratie en verandert niet als hij van squad wisselt.
- **Per vereniging of squad.** De verenigingsprijs en het klassement volgen de kalender van de vereniging. Squadmaten volgen de vereniging van de squad, en anders de kalender van de maker.

### 3.2 De pilotkalenders

De data hieronder zijn **alleen via zoekresultaten gezien**. Ze zijn een **aanname** tot de founder ze op de primaire pagina's heeft bevestigd, uiterlijk 1 februari 2027. **[U]**

| | Groningen, Ruimtelijke Wetenschappen | Utrecht, bètawetenschappen |
|---|---|---|
| Tentamens voorjaar | 22 maart – 2 april | 12 – 16 april |
| **S** | 8 maart | 22 maart |
| Go/no-go-cohort | 8 – 17 maart | 22 – 31 maart |
| Prijsperiode voorjaar | 22 maart – 4 april | 5 – 18 april |
| Belofte-aanbod (T − 6) | 29 maart | 12 april |
| **T**, einde van het experiment | 4 april | 18 april |
| Punten voor iedereen vanaf (T + 1) | 5 april | 19 april |
| Herkansingen | 5 – 9 april | 19 – 23 april |
| **N** | 12 – 25 april | 26 april – 9 mei |
| Tentamens juni | 7 – 11 juni | 28 juni – 2 juli |
| **J** | 31 mei – 13 juni | 21 juni – 4 juli |
| Bevestigd op de primaire pagina (datum, bron) | [in te vullen] | [in te vullen] |
| Verenigingen | [in te vullen] | [in te vullen] |

Bronnen, niet geopend: [RUG, Ruimtelijke Wetenschappen](https://www.rug.nl/frw/education/introduction/academic-calendar) en [UU, bètawetenschappen](https://students.uu.nl/beta/praktische-informatie/jaarkalender).

**Alleen deze twee kalenders [U].** Een faculteit met een andere S doet niet mee aan het experiment. Alleen studenten van de twee pilotfaculteiten loten dus mee, ook als zij geen vereniging hebben (lezing). Wat iemand van een andere faculteit kan, bijvoorbeeld als lid van een deelnemende vereniging: wachtlijst, of meedoen zonder loting **[in te vullen door de founder]**. Een vereniging zonder bevestigde kalender krijgt geen code.

Eerste paasdag is 28 maart 2027 en valt in de prijsperiode van Groningen. In N van Utrecht vallen Koningsdag, Bevrijdingsdag en Hemelvaartsdag. We melden dat bij de cijfers.

### 3.3 Termijnen en poorten

De stand van de DPIA, het advies van de advocaat, de rechtspersoon en de toezeggingen van verenigingen is niet bekend. De volledige lijst met termijnen staat in het besluit, §2.

| Datum | Wat |
|---|---|
| 1 januari – 28 februari 2027 | 10–15 budgethoudergesprekken **[B]** |
| Uiterlijk 1 februari | Rechtspersoon opgericht; kalenders bevestigd; offertes van de advocaat en de codereviewer; minimum eigen middelen (€12.000, werkhypothese) **[U]** |
| Uiterlijk 15 februari | Poweranalyse; red-teamdag; prijslijst; mail, vragenlijst en arm zonder punten gebouwd; toesteltest op iPhone en Android **[U]** |
| Uiterlijk 1 maart | Commercieel criterium; schriftelijke reactie van de investeerder op [I]; DPIA ondertekend; advies advocaat; code bevroren en onafhankelijk gereviewd; A/A-controle; ≥ 5 verenigingen schriftelijk toegezegd; deze voorregistratie vastgelegd **[U]** |
| 8 maart / 22 maart | Start per kalender **[U]** |
| Vóór 1 mei | Getekende opdracht voor de volle tweede tranche **[B]** |
| Uiterlijk 3 mei | Lanceringsbesluit, na T van de laatste kalender en na de prijscontrole **[U]** |
| 5 – 15 juli | Bedrijfsbesluit, na J van de laatste kalender **[U]** |
| Uiterlijk 15 augustus | Ruwe events samengevat **[U]**. Dezelfde datum voor schadesignalen en antwoorden op vragenlijsten (lezing). DPIA en privacyverklaring moeten dat volgen |
| 1 september | Uiterste datum voor een late opdracht |

**Poorten.** Een kalender start pas als alles uit de rijen 1 februari, 15 februari en 1 maart klaar is en de pilotbeheerder geworven is (lezing). Drie punten tellen anders:

- **Commercieel criterium.** De founder meet het één keer, op 1 maart (§5.3).
- **Reactie van de investeerder.** Geen instemming houdt de start niet tegen (lezing); dan geldt §6.1.
- **Advies van de advocaat.** Voor de loting geldt de juridische poort hieronder. Voor de verenigingsprijs en de uitstapregel is de poort pas dicht als het advies ze toelaat (lezing).

**Juridische poort voor de loting [U].** Vraag 2c in `docs/juridisch/vragen-advocatenopinie.md` gaat ervan uit dat loten geen kansbepaling is zolang geen arm een hogere maximale beloning geeft. Daarom hebben de armen een gelijk maximum (§4.1). Een advocaat heeft dit niet bevestigd. Is het antwoord op 1 maart negatief of afwezig, dan:

- wordt er niet geloot en krijgt iedereen punten;
- vervalt H1 en claimt de pitch geen effect van belonen;
- vervalt ook de vergelijking van schadesignalen tussen de armen; de grens van 2% blijft (lezing);
- gelden (c) en (d) voor alle deelnemers van 18 jaar en ouder (lezing, **[I]**);
- beslist de founder waar de €1.000 en de €2.000 uit §5.4 naartoe gaan **[in te vullen]**.

**Volgorde van uitgaven [U].** De advocaat krijgt eerst alleen de vragen over de loting en de verenigingsprijs. De opdrachten voor DPIA-ondersteuning, codereview en de statisticus gaan pas uit na de eerste geldige intentieverklaring. Komt die te laat voor de termijnen, dan geldt §3.5.

**Eigen middelen [U].** Is de investeringsronde op 8 maart niet gesloten, dan komen ook de pilotbeheerder (€7.500) en de pilotbeloningen (€8.000) uit eigen middelen. Samen met het minimum is dat hoogstens ca. €27.500. Zonder dat bedrag start de pilot niet.

### 3.4 Prijsperiode van de verenigingschallenge

De score van een vereniging is het gemiddelde van de twee weken van haar prijsperiode. Van S tot T − 14 loopt een aanloopklassement zonder prijs (lezing). Elke vereniging speelt om een drempel (§5.4). Verschillende kalenders op één ranglijst raken de prijs dus niet.

### 3.5 Schuifregel **[U]**

| Situatie | Regel |
|---|---|
| Op 1 maart is er geen geldige intentieverklaring | Geen pilot, ook niet op 22 maart **[B]** |
| Alle poorten dicht vóór 8 maart | Beide kalenders starten op hun eigen S |
| Op 8 maart staat een poort open, op 22 maart is alles dicht | Alleen de kalender met S op 22 maart start. De ≥ 5 toegezegde verenigingen moeten dan op die kalender zitten (lezing) |
| Ook op 22 maart staat een poort open | Geen voorjaarspilot. De founder herziet het plan |

Een poort wordt nooit omgezet om een datum te halen. De vier weken tussen S en T korten we niet in (lezing).

## 4. Het experiment

### 4.0 Opdracht aan de statisticus (uiterlijk 15 februari)

1. Bevestig de poweranalyse (§4.3). Reken haar ook uit voor alleen de kalender van 22 maart.
2. Leg het analysemodel voor H1 vast: gebruikersdag, weging, covariaten, en het cluster van wie met een eigen arm bij een squad kwam.
3. Reken de intervallen uit rond de lat van 25% bij (c) en D7.
4. Controleer de vergelijking van schadesignalen (§8.3) en het minimum per fraudekanaal (§7.7).
5. Fraudesteekproef (§7.1): controleer of het ongewogen exacte interval bij deze trekking geschikt is voor de grens. Leg de weging voor de schatting ernaast vast, de weekomvang in de uitbreiding, en de rekenregel als er in totaal minder dan 240 accounts zijn.
6. Stel de drie grenzen vast waarbij H1 beschrijvend wordt (§4.4).

### 4.1 De twee armen

| Onderdeel | Beloond | Niet beloond |
|---|---|---|
| Dagdoel, streak, squad, ranglijst, Belofte **[B]** | Ja | Ja |
| Belofte-aanbod op T − 6 en de standaardingang naar een squad **[U]** | Ja | Ja |
| Collectieve verenigingsprijs **[U]** | Ja | Ja |
| Punten, doelbonus en catalogus, tot en met T **[B]** | Ja | Nee |
| Maximum tot en met T **[U]** | Hoogstens **€5** aan catalogus te verdienen | Na T een **vast tegoed van €5**, los van hoeveel de student focuste |
| Punten, doelbonus en catalogus vanaf T + 1 **[U]** | Ja | Ja, zonder terugwerkende kracht |

- **Gelijk maximum [U].** Geen arm levert een hoger maximum op. De grens van €5 geldt voor wat een deelnemer tot en met T verdient, ook als hij het later verzilvert (lezing). Hoe de app de grens in punten toepast, staat in de prijslijst (§5.4).
- **Voorwaarde voor het vaste tegoed [U].** Een bevestigd instellingsanker (§7.8) en de gewone wachttijd van zeven dagen. Zo levert een leeg account niets op. Vanaf welk moment de zeven dagen lopen: **[in te vullen door de founder]**.
- **Geen individuele extra's [U].** Tot en met T zijn er in geen van beide armen prestatiechallenges met een prijs of punten voor uitnodigen.
- **Modus zonder punten.** Wie beloond is en punten zelf verbergt, blijft in de beloonde arm.

### 4.2 Hypothese en beschrijvende maten

**H1 (primair) [U]**

| Onderdeel | Inhoud |
|---|---|
| Formulering | "Studenten met punten en catalogus halen in de weken tot en met hun voorjaarstentamens vaker hun dagdoel dan studenten zonder." |
| Maat | Aandeel gebruikersdagen waarop het startdoel gehaald is, van registratie tot en met T |
| Weging | Per deelnemer berekenen we één aandeel. Elke deelnemer telt even zwaar (lezing) |
| Toets | Op toewijzing (ITT), geclusterd op squad, tweezijdig, 5%. Strata uit de loting (§9.1) in het model |
| Tentamendagen | Een dag waarop de student zijn dagdoel opschort, telt als niet gehaald. In een gevoeligheidsanalyse laten we die dagen weg |

**Beschrijvend [U]:** focusminuten en sessiedagen per arm, het gekozen dagdoel, D7 per arm, terugkeer in juni naar oorspronkelijke arm, squad tegenover solo, reactivering van squads in J, gebruik in N en zelfgerapporteerde studietijd.

- Bij terugkeer in juni is de noemer alle gelote deelnemers (lezing). We geven het verschil met een 95%-interval. Er hangt geen besluit aan: beide armen hebben dan al weken hetzelfde product.
- Squad tegenover solo meet vooral wie voor een squad kiest, niet wat een squad doet.
- Alle andere vergelijkingen noemen we verkennend.

### 4.3 Wat de toets kan zien

| Deelnemers | Kleinste verschil in gehaalde dagdoelen (80% power) |
|---|---|
| 300 | 9,4 procentpunt |
| 550 | 7,0 procentpunt |
| 800 | 5,8 procentpunt |

Voor 5 procentpunt zijn ongeveer 1.070 deelnemers nodig. Bij terugkeer in juni is het kleinste verschil 10 tot 16 procentpunt. Daarom beschrijven we die maat alleen.

**Aannames:** spreiding 0,25 per persoon, squads van vier, samenhang binnen squads 0,2 en 60% van de deelnemers in een squad. Ook het aantal van 300 tot 800 deelnemers is een aanname. De statisticus bevestigt de berekening.

"Geen significant verschil" is dus een reële uitkomst, en geen bewijs dat belonen niets doet.

### 4.4 De beslistabel **[U]**

| Uitkomst H1 | Gevolg |
|---|---|
| **Beloond significant hoger, ook zonder verdachte accounts** | De beloningslaag blijft. De pitch mag zeggen: "studenten met punten haalden in de app vaker hun dagdoel, in de weken tot en met de tentamens", met grootte en interval |
| **Beloond significant hoger, maar niet zonder verdachte accounts** | Geldt als geen significant verschil |
| **Beloond significant lager** | De individuele beloningslaag gaat er vanaf het najaar uit. De voorwaarden van tranche 2 gaan opnieuw naar de investeerder, omdat juni een ander product mat |
| **Geen significant verschil** | De pitch claimt geen effect van belonen. De beloningslaag wordt niet uitgebreid |

Gevolgen gaan pas in na het bedrijfsbesluit in juli. Dat geldt ook voor de zin in de pitch. H1 bepaalt de vorm van het product, niet de omvang van tranche 2.

**Wanneer de tabel niet geldt.** Zonder loting vervalt H1 (§3.3) **[U]**. Stoppen punten en catalogus door de vergelijking in §8.3, dan is H1 beschrijvend **[U]**. H1 is ook beschrijvend als (lezing):

- er minder dan **[in te vullen door de statisticus]** gelote deelnemers zijn;
- het verschil in uitstap tussen de armen groter is dan **[in te vullen door de statisticus]** (§8.1);
- de instroom via squadlinks tussen de armen meer verschilt dan **[in te vullen door de statisticus]** (§9.1).

Is H1 beschrijvend of vervallen, dan geldt het gevolg van "geen significant verschil": de pitch claimt geen effect van belonen en de beloningslaag wordt niet uitgebreid (lezing). Dat geldt ook als het beschreven verschil gunstig is.

### 4.5 Zwakke plekken die we melden

De app meet hoe lang ze zichtbaar op het scherm stond. Ze meet niet of iemand studeert.

- **Valse sessies.** De beloonde arm heeft een reden om een sessie te laten lopen zonder te studeren.
- **Studeren zonder sessie.** De niet-beloonde arm kan studeren zonder de app te openen. Dan lijkt het verschil in studeren groter dan het is.
- **Kennis van de andere arm.** Verenigingsgenoten kunnen elkaars arm kennen.
- **Scheve instroom.** Een beloonde squad kan makkelijker leden werven, en andere leden.
- **Grens van €5.** Wie die grens bereikt, kan tot en met T niets meer verdienen. Dat kan het verschil tussen de armen verkleinen (lezing).

Daarom rapporteren we naast H1 altijd:

1. H1 zonder verdachte en frauduleuze accounts (§7). Deze correctie is onvolledig, want de steekproef ziet niet alle accounts;
2. zelfgerapporteerde studietijd per arm (§8.4);
3. het gekozen dagdoel per arm, en het aandeel sessiedagen;
4. H1 met alleen deelnemers die zelf lootten, dus zonder instroom via een squadlink.

Wijzen deze cijfers een andere kant op, dan zeggen we dat direct bij de uitkomst. We schrijven nooit dat studenten meer *studeerden*.

## 5. Lanceringsbesluit (uiterlijk 3 mei 2027)

### 5.1 Maten en drempels

| Maat | Definitie | Drempel |
|---|---|---|
| Activatie | Accounts met een goedgekeurde sessie van ≥ 25 minuten binnen 24 uur na registratie, gedeeld door alle registraties van S tot en met T. De oefensessie telt niet | ≥ 60% |
| D7 | Aandeel van het go/no-go-cohort **in de beloonde arm** met ≥ 1 sessiedag op dag 6, 7 of 8 **[U] [I]** | **≥ 25%** |
| Geschatte fraude | Onafhankelijke steekproef van minstens 240 unieke accounts (§7.1) **[B]** | **Bovengrens van het 95%-interval < 5%** |
| Kosten | Uitgaven tegen de posten in §5.4 | Binnen de posten |
| Deelnemersbescherming | Schadegrens en vergelijking tussen de armen (§8.3) | Geen blokkade en geen stop |

D7 telt de beloonde arm, want dat is het product dat we verkopen. Is de ware waarde precies 25%, dan haalt de pilot de lat in ongeveer de helft van de gevallen. Bij 30% is dat 84% tot 91%, met 75 tot 150 deelnemers in de beloonde arm. We rapporteren het interval erbij.

### 5.2 Stopregels en besluit per uitkomst

| Uitkomst | Besluit |
|---|---|
| D7 < 15% | **Stopregel:** geen uitbreiding en geen tweede tranche |
| D7 tussen 15% en 25% | **Hoogstens één herhaling** (zie onder de tabel). Tot die uitslag is er geen uitbreiding (lezing) |
| Bovengrens geschatte fraude ≥ 5% | **Nergens uitbreiding** tot een nieuwe steekproef van minstens 240 accounts de grens haalt **[U]** |
| Activatie < 60% | Uitbreiding uitgesteld tot de onboarding is aangepast en een nieuw cohort ≥ 60% haalt |
| Kosten boven een post | Geen nieuwe catalogusitems zonder geboekte dekking. De voorraad van een lopende periode verandert niet |
| Grens voor schadesignalen geraakt | De gevolgen staan in §8.3 |

**De herhaling van D7 [U].** Alleen als er tijd is om het product aan te passen. De eisen:

- minstens 100 nieuwe, beloonde deelnemers via de wachtlijst, buiten het experiment;
- registratie in tien dagen, uiterlijk begonnen op 31 mei 2027;
- de aanpassing geldt alleen voor nieuwe deelnemers, niet voor wie al meedoet (lezing).

Lukt dat niet, dan geldt de eerste uitkomst. Dan is (d) niet gehaald, net als bij een herhaling onder 25%. Begint de herhaling op 31 mei, dan is de uitslag na 17 juni bekend.

### 5.3 Commercieel criterium

De datum schuift één keer **[B]**, van 19 januari naar **1 maart 2027** **[U]**, omdat de pilot schuift. Aantal, prijs en seats blijven gelijk. De eisen **[B]**:

- ≥ 3 geldige intentieverklaringen van budgethouders;
- minstens één verklaring van een betaler die niet afhangt van een aandringend bestuur;
- 10–15 budgethoudergesprekken, vastgelegd volgens de gespreksleidraad in het businessplan, elk met het moment waarop het budget wordt toegekend. Een gesprek zonder dat moment telt niet.

Een verklaring is **geldig** als ze getekend is en minstens €8 per seat per tentamenperiode (of €24 per jaar) en minstens 150 seats noemt. **[U]**

| Stand op 1 maart | Gevolg |
|---|---|
| Geen geldige verklaring | Geen pilot, ook niet op 22 maart **[B]** |
| Eén of twee geldige, of drie of meer terwijl een andere eis niet gehaald is | De pilot mag door. Er is geen aangetoonde betaler en geen tweede tranche **[U]** |
| Alles gehaald | Voorwaarde (b) is vervuld |

### 5.4 Beloningsbudget en catalogus

Het principe is **[B]**: één duidelijke collectieve prijs per vereniging en een kleine catalogus in de beloonde arm. De bedragen en regels zijn **[U]**.

| Post | Bedrag | Regel |
|---|---|---|
| Verenigingsprijs | **€3.000** | €300 per vereniging per periode. Vijf verenigingen, twee periodes |
| Catalogus beloonde arm, tot en met T | **€1.000** | Hoogstens €5 per persoon. Genoeg voor 200 deelnemers die het maximum halen |
| Vast tegoed niet-beloonde arm, na T | **€2.000** | €5 per persoon. Genoeg voor 400 deelnemers, bij een pilot van 800 |
| Catalogus na T tot en met juni, alle deelnemers | **€2.000** | €7 per voorjaarsactieve deelnemer (berekening in het besluit, §4). Dat de post ook de weken tussen T en J dekt, is een lezing |
| **Totaal** | **€8.000** | |

**Verenigingsprijs.**

- Elke vereniging die de drempel haalt, krijgt dezelfde prijs. De drempel is 25% deelname (werkhypothese uit de challengevoorwaarden).
- De prijs is in natura en voor de vereniging. Er is geen hoofdprijs; de ranglijst blijft bestaan.
- Leden uit beide armen tellen gelijk mee: de score telt gehaalde dagdoelen, geen punten.
- Een zesde vereniging kan alleen meedoen als €600 extra vooraf gedekt is.
- De conceptvoorwaarden (A6, A13) begrenzen de drempelprijs op €75. De €300 is nieuw en moet naar de advocaat.

**Catalogus.** Uiterlijk 15 februari ligt de prijslijst vast **[in te vullen]**. Daarin staan de vouchers per item, het vrijgaveschema, de puntenprijzen, het deel voor accounts met een bevestigd instellingsadres, en hoe de grens van €5 werkt. Regels:

- De voorraad per periode ligt vast vóór die periode begint en verandert daarna niet.
- Puntenprijzen veranderen niet tussen S en het einde van J (lezing).
- Beloningen voor 16- en 17-jarigen en voor wie na T instroomt, komen uit de gratis laag. Die is begroot vanaf mei. Waaruit de beloningen van 16- en 17-jarigen in maart en april komen: **[in te vullen door de founder]**.
- Bij meer dan 800 gelote deelnemers is het vaste tegoed niet gedekt. Maximumaantal deelnemers of extra dekking: **[in te vullen door de founder]**.

**Waarde per punt [in te vullen bij de prijslijst].** Budgetwaarde per punt: catalogusbudget ÷ verwachte geverifieerde minuten in de beloonde arm. Focusuren per goedkoopste item: puntenprijs ÷ 60, bij 1 punt per geverifieerde minuut.

De eerste verzilvering kan pas na 300 geverifieerde minuten en een wachttijd van zeven dagen (spec §4.2). We rapporteren hoeveel beloonde deelnemers daardoor vóór T niets konden verzilveren, en hoeveel gerechtigden geen voorraad vonden.

## 6. Bedrijfsbesluit (5 – 15 juli 2027)

### 6.1 Voorwaarden voor de tweede tranche

De tweede tranche komt alleen vrij als (a) tot en met (d) gehaald zijn en geen stopregel geraakt is. Tot de investeerder instemt, is deze tabel een voorstel. **[I]**

| | Voorwaarde |
|---|---|
| **(a) Opdracht** | Eén opdracht van ≥ €4.000 of ≥ 500 seats bij een onafhankelijke betaler. Of twee opdrachten die elk aan de ondergrens van een geldige verklaring voldoen (§5.3), waarvan minstens één bij een onafhankelijke betaler. Onvoorwaardelijk getekend; de laatste benodigde handtekening telt. Vóór 1 mei 2027: **€360.000**. Van 1 mei tot en met 1 september 2027: **€180.000**. Later of niet: geen tweede tranche |
| **(b) Intentieverklaringen** | Het commercieel criterium (§5.3) |
| **(c) Terugkeer in juni** | Minstens 25% van de voorjaarsactieven, uit beide armen, heeft ≥ 1 sessiedag in J |
| **(d) D7** | ≥ 25% van het go/no-go-cohort in de beloonde arm, met hoogstens één herhaling tussen 15% en 25% (§5.2) |

**Stopregels.**

- D7 < 15%.
- Gebruik in N < 6%: het aandeel van het go/no-go-cohort met ≥ 1 sessiedag in N. Dit is de D30 buiten de tentamenweken; N ligt voor dit cohort op dag 26 tot en met 48.
- Deelnemersbescherming: de onderzoeker oordeelt schriftelijk zoals in §8.3 staat. **[U]**

**Instemming van de investeerder [I].** Er is geen instemming vastgelegd. We vragen haar vóór 1 maart, schriftelijk, voor alle wijzigingen samen:

1. twee eerdere voorwaarden vervallen: 20% gebruik buiten het seizoen en de toets op nawerking;
2. de omvang van tranche 2 hangt aan de datum van de opdracht (ook **[U]**);
3. (b) schuift van 19 januari naar 1 maart, met de tabel in §5.3;
4. (c) meet juni in plaats van april, bij beide armen en met een nieuwe definitie van actief. Wordt er niet geloot, dan telt (c) alle voorjaarsactieven van 18 jaar en ouder (lezing, §3.3);
5. (d) beslist op de beloonde arm. Wordt er niet geloot, dan telt (d) iedereen van 18 jaar en ouder in het go/no-go-cohort (lezing, §3.3);
6. twee opdrachten onder (a) krijgen een ondergrens.

Zonder instemming op 1 maart zijn de voorwaarden van tranche 2 niet afgesproken, en zegt de pitch dat.

**Onzekerheid bij (c).** We verwachten ongeveer 105, 192 of 280 voorjaarsactieven bij 300, 550 of 800 deelnemers (**aanname**: 35% is voorjaarsactief). Is de ware terugkeer precies 25%, dan haalt de pilot de lat in ongeveer de helft van de gevallen. Bij 30% is dat ongeveer 86% tot 97%. De puntschatting beslist, zonder naar boven af te ronden (lezing). We rapporteren het 95%-interval erbij.

**Wat (c) niet zegt.** Voorwaarde (c) meet terugkeer mét punten, een verenigingsprijs en nieuwe tentamens. Ze toont niet dat de beloning de terugkeer veroorzaakte, en ook geen blijvend gedrag.

**Volgorde.** Vóór 1 mei heeft een betaler geen junicijfers. Een opdracht tussen 1 mei en 1 september is daardoor waarschijnlijker dan een vroege. Is (a) bij het bedrijfsbesluit nog open, dan legt de founder vast of (b), (c) en (d) gehaald zijn (lezing).

**Native bouw [U].** Bij €360.000 eerst Android UsageStats, daarna iOS. Bij €180.000 alleen Android UsageStats.

### 6.2 Overige vooraf vastgelegde regels

| Onderwerp | Regel |
|---|---|
| Actieve seat | Een seat met ≥ 2 sessiedagen per week in de tentamenperiode |
| Reactivering van squads | Aandeel squads met ≥ 2 actieve leden in J, onder de squads die dat in T − 13 tot en met T ook hadden. Beschrijvend |
| Interesse in Plus | Toont minder dan 5% van het go/no-go-cohort met een sessiedag in N interesse, dan verdwijnt Plus als inkomstenbron uit de pitch |
| Gesprek met Hold | De founder vraagt een oud-medewerker of founder van Hold waarom instellingen niet betaalden. Of dit gesprek is gevoerd, is niet bekend. Een gevolg voor (a) of (b) komt vóór de vastlegging in het wijzigingslog **[in te vullen]** |

## 7. Fraude

De fraudesignalen heten in de spec (§6.3) H1 tot en met H12. Ze staan los van de hypothese H1. We schrijven daarom "signaal H12".

### 7.1 Onafhankelijke steekproef

| Onderdeel | Inhoud |
|---|---|
| Omvang **[B]** | Minstens **240 unieke accounts** tot het lanceringsbesluit: ongeveer 40 per week, of alle accounts als er minder zijn. De controle van prijswinnaars (§7.3) komt daarbovenop. Start alleen de kalender van 22 maart, dan zijn er vijf trekkingen, van 29 maart tot en met 26 april. We trekken dan minstens 48 accounts per week (lezing) |
| Omvang in de uitbreiding | **[in te vullen door de statisticus]** accounts per week (lezing) |
| Grens **[B]** | De bovengrens van het 95%-interval blijft onder 5%: hoogstens 5 frauduleuze accounts op 240. Hiervoor telt het ongewogen exacte interval (lezing). Bij een andere omvang beslist de bovengrens, niet het aantal van 5. Bij 200 accounts zijn het er hoogstens 3 |
| Trekking | Elke maandag, willekeurig uit de accounts met ≥ 1 voltooide sessie in de afgelopen week die nog niet zijn gecontroleerd. Gestratificeerd per vereniging, met "geen vereniging" en het uitbreidingscohort als eigen stratum. De trekking gebruikt de seed (§9.2) en het weeknummer |
| Uitvoering | De pilotbeheerder, met de founder als tweede beoordelaar. De pilotbeheerder is geen lid van een deelnemende vereniging, ambassadeur of deelnemer. Bij een persoonlijk belang oordeelt de tweede beoordelaar |
| Lichte controle | (1) Bevestigd instellingsadres of mobiel nummer; (2) nummertype; (3) sessiepatroon: tijden, duur, late claims, toestel en signaal H12; (4) kort contact met de vraag om squad of vereniging te bevestigen |
| Contact | Een student met een bevestigd instellingsadres bevestigt dat opnieuw met een code. We vergelijken alleen de versleutelde vingerafdruk (§7.8). Anders gaat het contact via het accountadres |
| Schatting | Naast de grens rapporteren we het aandeel "frauduleus", en apart "frauduleus of verdacht", met 95%-interval, gewogen naar strata. Per week, cumulatief en per arm. Dit gewogen interval beslist niet over de grens (lezing) |
| Gevolg voor de student | De steekproef zelf verandert niets aan punten. Een oordeel "verdacht" of "frauduleus" gaat naar de fraudewachtrij, met recht op beroep (spec §6.4–6.5) |

Is de werkelijke fraude 1%, dan haalt de pilot de grens in 97% van de gevallen. Bij 2% is dat 65%, bij 3% nog 27%. De lichte controle mist een deel van de fraude; de schatting is dus een ondergrens.

### 7.2 Criteria per oordeel

Voorstel; de founder bevestigt na de red-teamdag. Een mens oordeelt.

| Oordeel | Criteria |
|---|---|
| **Geen aanwijzing** | Het anker is bevestigd of het contact bevestigt squad of vereniging, en geen van de criteria hieronder geldt |
| **Verdacht** (één criterium is genoeg) | Geen anker én geen reactie op het contact binnen 7 dagen. Een open signaal H2, H7, H9, H10, H11 of H12 in die week. Een sterk afwijkend sessiepatroon zonder verklaring: 's nachts (H6) of veel late claims (H9). Een geweigerde poging om een instellingsadres te bevestigen dat al bij een ander account hoort |
| **Frauduleus** | Een bevestigde blokkade, of minstens twee van deze: telefoonnummer gedeeld met een ander account; signaal H12 samen met een account dat al frauduleus is; het contact ontkent lidmaatschap van de opgegeven squad of vereniging; het toestel van de sessies wijkt af van dat bij registratie en inloggen; de herbevestiging geeft een ander instellingsadres |

Een **anker** is een bevestigd instellingsadres of een geverifieerd mobiel nummer. Een **instellingsanker** is alleen het eerste.

### 7.3 Prijscontrole

Voor elke vereniging die de drempel haalt, trekken we 20 leden die meetelden in de score, of allemaal bij minder dan 20. Ze krijgen de lichte controle uit §7.1. Daarnaast vergelijken we het toestel en de browser van hun sessies met die van registratie en inloggen. En ze starten vanaf hun eigen telefoon één oefensessie van één minuut, die alleen als controle telt.

Wie in de prijscontrole niet reageert, telt niet mee in de score van de vereniging. De uitslag is pas definitief na deze controle, in het voorjaar én in juni.

### 7.4 Steekproef vóór een ambassadeursuitbetaling

Vóór elke uitbetaling controleert de pilotbeheerder per ambassadeur vijf meegetelde accounts, of allemaal bij minder dan vijf. Verdachte en frauduleuze accounts tellen niet mee voor de vergoeding. Er is geen uitbetaling zonder uniek instellingsanker (§7.8), fiscale route en getekende overeenkomst.

### 7.5 Red-teamdag (uiterlijk 15 februari 2027) **[U]**

Twee mensen proberen op één dag de testomgeving te misleiden, met de instellingen van de pilot:

- tien accounts door de inverdienperiode en één verenigingsweek krijgen met een geautomatiseerde browser, een hotspot en e-mailaliassen;
- zes echte accounts op één laptop op eduroam laten lopen, één keer tegelijk gestart en één keer om de drie minuten;
- tien accounts met één instellingsadres bevestigen.

**Uitkomst: [in te vullen na de red-teamdag].**

### 7.6 Drempels voor campus, mobiel netwerk en signaal H12

Adressen van een campusnetwerk of gedeeld mobiel netwerk krijgen bij signaal H2, H7 en H10 een hogere drempel. Signaal H12 telt accounts met gelijktijdige sessies vanaf hetzelfde netwerk en soort toestel. Werkhypothese: minstens 3 accounts met minstens 40 minuten overlap op minstens 2 dagen per week, met computers apart geteld.

**Drempels: [in te vullen na de red-teamdag, vóór de codebevriezing].** De toets op testdata: twintig eerlijke studenten in één universiteitsbibliotheek geven geen signaal. Zes accounts op één laptop en tien accounts achter één hotspot geven dat wel.

### 7.7 Eén fraudegrens **[U]**

In de pilot en in de uitbreiding geldt dezelfde grens: de bovengrens van het 95%-interval ligt onder 5%. Wordt de grens in de pilot overschreden, dan geldt §5.2. In de uitbreiding geldt de grens per kanaal vanaf 100 gecontroleerde accounts. Een kanaal dat haar overschrijdt, stopt.

Rekensom: bij precies 100 accounts en één frauduleus account is de bovengrens al 5,4%. Een kanaal stopt dan dus bij één geval. De statisticus controleert of dat de bedoelde strengheid is (§4.0).

### 7.8 Instellingsanker uniek per adres

Eén instellingsadres kan maar één account bevestigen. We bewaren het domein en een versleutelde vingerafdruk (HMAC) van het adres, niet het adres zelf. Dit werkt uiterlijk bij de codebevriezing (lezing). Bij verwijdering van het account wissen we de vingerafdruk; na een bevestigde blokkade pas na 2 jaar (voorstel juridisch team).

## 8. Deelnemersbescherming

### 8.1 Geïnformeerde deelname

De onboarding legt vóór het akkoord uit:

- dat de pilot een onderzoek is en dat het lot bepaalt of je tot en met T punten en catalogus krijgt **[U]**;
- dat je zonder punten na T een vast tegoed van €5 krijgt, en onder welke voorwaarden **[U]**;
- de datum waarop iedereen punten verdient: T + 1 van je kalender **[U]**;
- wat er in beide groepen gelijk is (§4.1);
- dat je de groep van de squad krijgt als je je via een squadlink registreert, en dat je je groep daarna houdt;
- dat de voorraad in de catalogus beperkt is;
- dat we punten en catalogus kunnen stoppen als de onderzoeker risico's voor deelnemers beoordeelt (lezing);
- wat we meten, waarvoor, en hoe je uitstapt.

Daarna kiest de student zijn dagdoel. Pas dan ziet hij in welke groep hij zit. **[U]**

**Uitstappen [U].** Een deelnemer kan altijd uit het onderzoek stappen, zonder nadeel. Het vaste tegoed blijft. Uitstappen geeft niet eerder punten. Een beloonde deelnemer houdt zijn punten (lezing).

Vanaf de afmelding gebruiken we de gegevens niet meer voor het onderzoek. Bezwaar op grond van artikel 21 AVG kan altijd. We rapporteren de uitstap per arm. In een gevoeligheidsanalyse tellen uitstappers vanaf hun afmelding als "startdoel niet gehaald".

### 8.2 Minderjarigen

16- en 17-jarigen loten niet mee en zijn beloond, met de leeftijdsregels van de catalogus. **[U]** Hun live aanwezigheid in de squad staat standaard uit en ze spelen alleen duels binnen de eigen squad.

De wekelijkse vragen gaan voor hen alleen over **studietijd en afleiding**. **[U]** Vraag 9a aan de advocaat, of zij zelf toestemming kunnen geven voor welzijnsvragen, is nog niet beantwoord. Tot de founder anders besluit, krijgen ze ook op de vaste momenten geen welzijnsvragen (lezing).

### 8.3 Schadesignalen en grenzen

| Code | Signaal (werkhypothese) | Reactie |
|---|---|---|
| **S1** | Sessies gestart tussen 01:00 en 04:00 op ≥ 3 nachten binnen 7 dagen | Rustig bericht met de studentenpsycholoog en studentendecaan van de eigen instelling. Geen sanctie |
| **S2** | Meer dan 360 geverifieerde minuten per dag op ≥ 3 dagen binnen 7 dagen | Idem |
| **S3** | Na een gebroken squadstreak van ≥ 7 dagen geen voltooide sessie in de 7 dagen erna, terwijl de student in de 7 dagen ervoor op ≥ 5 dagen een sessie deed | Idem |
| **S4** | Supportbericht met het label "welzijn" | Persoonlijk antwoord van een teamlid, met hulpbronnen |

Een student krijgt hoogstens één bericht per signaal per 14 dagen. S1 tot en met S3 zijn profilering zonder rechtsgevolg en staan met een belangenafweging in de DPIA. Het label bij S4 behandelen we als gezondheidsgegeven.

**Eén telling voor beide regels hieronder (lezing).** Het aandeel wekelijks actieven met een schadesignaal is één breuk:

- **Teller:** gebruikers met ≥ 1 signaal (S1 tot en met S4) in die week, ook als ze die week geen sessie hadden.
- **Noemer:** gebruikers met ≥ 1 goedgekeurde sessie in die week, plus wie zonder sessie in de teller zit. Zo telt S3 altijd mee.
- **Week:** maandag tot en met zondag. Een signaal telt in de week waarin het aan de definitie voldoet. S3 telt dus in de week van de zevende dag zonder sessie.

**Schadegrens [B].** We berekenen het aandeel elke week, over alle gebruikers samen (lezing).

| Situatie | Gevolg |
|---|---|
| Eén week 2% of meer | De onderzoeker kijkt |
| Twee weken op rij 2% of meer | De uitbreiding is geblokkeerd tot er een oordeel van de onderzoeker is |

Een alarm is geen bewijs van schade. Bij 200 wekelijks actieven en 1% normaal voorkomen is de kans op een vals alarm van twee weken op rij 9% in zes weken en 23% in vijftien weken. Bij 100 actieven is dat 27% en 57%.

De onderzoeker bepaalt vóór de start welk aandeel in tentamenweken normaal is **[methode in te vullen door de onderzoeker]**.

**Vergelijking tussen de armen, tot en met T [U].**

| Onderdeel | Regel |
|---|---|
| Criterium | Het *aandeel* wekelijks actieven met een schadesignaal is in de beloonde arm twee weken op rij meer dan twee keer zo hoog als in de niet-beloonde arm |
| Minimum | In beide weken (lezing) minstens 40 wekelijks actieven per arm (de noemer hierboven) en minstens 3 personen met een signaal in de beloonde arm |
| Gevolg | Punten en catalogus stoppen. De onderzoeker beoordeelt. H1 wordt beschrijvend |
| Voor wie (lezing) | Voor iedereen met punten, ook 16- en 17-jarigen. Verdiende punten en het vaste tegoed blijven |
| Punten vanaf T + 1 (lezing) | Wachten op het oordeel van de onderzoeker |

**Stopregel deelnemersbescherming [U].** Die is geraakt als de onderzoeker na een van deze twee grenzen schriftelijk oordeelt dat het product schade veroorzaakt of dat er geen uitbreiding mag komen. Een alarm dat de onderzoeker als toeval beoordeelt, raakt de stopregel niet.

**Beoordeling** (voorstel, de onderzoeker stelt vast): de trend, de verdeling per arm, kalender en code, samenloop met tentamenweken, en of het om dezelfde personen gaat.

### 8.4 Vragenlijsten **[U]**

De vragenlijsten zijn kort. Deelnemers kunnen elke vraag overslaan en krijgen er geen punten voor. De onderzoeker kiest het welzijnsinstrument en de items **[in te vullen]**.

| Moment | Inhoud |
|---|---|
| Instroom | Welzijn (18+), studietijd, telefoonafleiding. Gebruik je Forest of Opal, of deed je dat eerder? Waarom gebruik je Rewarded ernaast of in plaats daarvan? |
| Wekelijks, vanaf de tweede week tot en met J (lezing) | Twee items. 18+: stress en ervaren druk. 16 en 17 jaar: studietijd en afleiding |
| Na T, in de zeven dagen erna (lezing) | Welzijn (18+), studietijd, afleiding, studeren zonder Rewarded, en hoe het was om wel of geen punten te krijgen |
| Na J, in de zeven dagen erna (lezing) | Dezelfde vragen als na T |

Zelfrapportage bewijst geen studietijd: de arm kan ook het antwoord beïnvloeden. We rapporteren de respons per arm.

De onderzoeker ziet de antwoorden over stress en druk wekelijks per arm en betrekt ze bij zijn oordeel. Er hangt geen stopregel aan (lezing).

De welzijnsvragen kunnen gezondheidsgegevens zijn (artikel 9 AVG). Ze staan daarom achter een aparte toestemmingsvraag. De grondslag is voorlopig, tot de advocaat vraag 9 heeft beantwoord.

### 8.5 Overige maatregelen

- Een student kan op een tentamendag zijn dagdoel opschorten zonder zijn streak te verliezen.
- Punten stoppen bij 300 geverifieerde minuten per dag. Het dagdoel is hoogstens 120 minuten.
- Een sessie die tussen 01:00 en 04:00 start, telt, maar geeft geen doelbonus.
- Een stilgevallen squad krijgt alleen in tentamenperiodes een aansporing.
- Lichte ethische toets via een partneruniversiteit: **[status in te vullen]**.

## 9. Toewijzing en randomisatie

### 9.1 De loting **[U]**

| Onderdeel | Regel |
|---|---|
| Factor | Eén: beloond of niet beloond, 50/50 |
| Hoofdregel | Eén persoon loot nooit twee keer |
| Solo | Wie zich solo registreert, loot dan |
| Squad | Maakt hij een squad, dan neemt de squad zijn arm over voor wie zich via de squadlink registreert |
| Wisselen | Wie al een arm heeft, houdt die, ook in een andere squad. Een squad kan daardoor gemengd zijn |
| Wie niet meeloot | 16- en 17-jarigen en wie na T instroomt: beloond, ook in een niet-beloonde squad. Voor studenten van een andere faculteit: zie §3.2 |
| Squad van een maker die niet lootte (lezing) | Wie zich via die link registreert en wel mag loten, loot zelf |
| Blokken en strata (lezing) | Blokken van vier, per vereniging × instroomkanaal |
| Analyse | Altijd op de eerst toegewezen arm |

We rapporteren het aandeel gemengde squads, en H1 ook zonder die squads.

**Instroom via squadlinks (lezing).** De uitnodiging en de registratie tonen niet in welke arm een squad zit. We tellen per arm hoeveel deelnemers via een squadlink binnenkomen.

### 9.2 Seedprocedure

1. Uiterlijk 1 maart 2027 (lezing) maakt de founder een seed van 32 willekeurige bytes op een apart toestel, in het bijzijn van een tweede persoon.
2. De SHA-256-hash van de seed komt hier: **[in te vullen]**. De seed zelf staat in de geheimenmap van de server, niet in de repository.
3. De toewijzing is deterministisch: `arm = f(HMAC-SHA256(seed, factor ‖ stratum ‖ bloknummer))`. Elk blok heeft twee plekken beloond en twee plekken niet beloond, in willekeurige volgorde.
4. Na het bedrijfsbesluit publiceren we de seed, zodat een derde de loting kan narekenen.

### 9.3 Codebevriezing, review en A/A-controle

**Nog te bouwen** (stand 28 december 2026): een werkende mailer in productie (zonder mail kan niemand inloggen), de vragenlijst, de loting, het startdoel vóór de loting, het vaste tegoed na T, de schermen voor de arm zonder punten, het junivenster in de kalender en de A/A-controle op deze opzet. Daar komt de vraag naar de faculteit bij registratie bij, met de kalender per persoon (lezing). Ook de toesteltest staat nog open. De bestaande instelling `no_points_mode` verbergt punten alleen; in het grootboek lopen ze door (spec §4.10). In de niet-beloonde arm mogen tot en met T geen punten worden geboekt (lezing).

**Bevriezing en review [U].** Uiterlijk 1 maart bevriezen we de code voor toewijzing, kalender, grootboek, dagafsluiting en KPI-query's. Een onafhankelijke reviewer leest die code **[naam in te vullen]**. De reviewer controleert ook dat er geen vaste data in de code staan.

**A/A-controle [U].** Daarna draaien we een A/A-controle op de bevroren code en de echte KPI-query's, met een andere testseed en 800 fictieve gebruikers (werkhypothese) op beide kalenders. We controleren:

- de verdeling per stratum, en alle regels uit §9.1;
- dat het startdoel vastligt vóór de arm zichtbaar is, en dat H1 ermee rekent na een wijziging;
- dat punten, de grens van €5 en het vaste tegoed per arm werken zoals in §4.1;
- dat S, T, N en J per kalender kloppen en na een squadwissel gelijk blijven, en ook voorjaarsactieven, D7, gebruik in N en terugkeer in J;
- dat er geen significant verschil is op een maat waar geen verschil kan zijn.

Een wijziging aan de bevroren code vraagt een nieuwe review en een nieuwe A/A-controle. **Uitkomst: [in te vullen].**

## 10. Rapportage

- **Volgorde.** Eerst H1 met effect en 95%-interval, direct gevolgd door de controles uit §4.5. Daarna (c), D7 en de beschrijvende maten.
- **Uitsplitsing.** Per arm, kalender, vereniging en instroomkanaal. Referentie: minstens één vereniging waarvan het bestuur niet zelf om de challenge vroeg.
- **Zonder verdachte accounts.** Activatie, D7, gebruik in N en (c) rapporteren we ook zonder verdachte en frauduleuze accounts. De drempels gelden voor het cijfer met alle accounts (lezing).
- **Per arm ook:** uitstap, squadwissels en de modus zonder punten.
- **Forest en Opal.** Het aandeel deelnemers dat een van beide gebruikt of eerder gebruikte, en waarom ze Rewarded ernaast of in plaats daarvan gebruiken.
- **Deelnamegraad per vereniging.** Leden met ≥ 2 sessiedagen per week, gedeeld door het externe ledental, in de laatste tentamenweek van het voorjaar en in J. Dit is een andere maat dan de score op de ranglijst (challengevoorwaarden A4).
- **Schade en beloning.** Signalen per code en arm, wekelijkse vragen per arm, kosten per post en uitgekeerde vaste tegoeden.
- **Groei.** Nieuwe gebruikers per bestaande gebruiker, uit uitnodigingen tussen studenten. Squads met ≥ 2 actieve leden in week 4 en week 8.
- **Woordkeus.** Voor instellingen en besturen heet de tijd "focustijd die telde (Rewarded zichtbaar op het scherm)". De rapportage noemt terugkeer in juni nooit "blijvend gedrag".

Een **onafhankelijke analist** voert de analyse uit. Hij wordt niet naar uitkomst betaald en heeft geen belang bij het slagen van de pilot **[naam in te vullen, uiterlijk 1 maart]**. Hij krijgt pas na de vastlegging toegang tot uitkomstdata.

**Wie ziet wat, en wanneer (lezing).**

- Tot en met T van de laatste kalender (18 april) ziet het team geen uitkomsten per arm, ook niet voor D7. Schadecijfers en vragenlijsten per arm gaan alleen naar de onderzoeker. Hij meldt de founder als een grens uit §8.3 geraakt is.
- Na 18 april krijgt de founder D7 van de beloonde arm voor het lanceringsbesluit en een mogelijke herhaling.
- De analist berekent H1 één keer, op **[in te vullen: datum na de vragenlijst na T, dus na 25 april, en na de fraudecontrole]**.
- Tot het bedrijfsbesluit gaat geen uitkomst van H1 naar betalers of deelnemers. De founder gebruikt H1 dus ook niet bij de verkoop in mei en juni.

## 11. Open punten vóór de vastlegging

Data volgen het besluit, §2. Waar het besluit een punt niet noemt, is de datum een lezing. De bouwlijst staat in §9.3.

| # | Punt | Eigenaar | Uiterlijk |
|---|---|---|---|
| 1 | Kalenders bevestigen; beslissen over studenten van een andere faculteit (§3.2) | Founder | 1 februari |
| 2 | Rechtspersoon; offertes; minimum eigen middelen (§3.3) | Founder | 1 februari |
| 3 | Namen van onderzoeker, statisticus en reviewer; analist en pilotbeheerder uiterlijk 1 maart | Founder | 1 februari |
| 4 | Opdracht aan de statisticus uitvoeren (§4.0) | Statisticus | 15 februari |
| 5 | Prijslijst en werking van de grens van €5; begin van de wachttijd bij het vaste tegoed; dekking boven 800 deelnemers en voor 16- en 17-jarigen in maart en april (§4.1, §5.4) | Founder | 15 februari |
| 6 | Red-teamdag; daarna criteria en drempels vaststellen (§7.2, §7.5, §7.6) | Founder, productteam | 15 februari |
| 7 | Alle onderdelen met **[U]** en "lezing" bevestigen of veranderen | Founder | 1 maart |
| 8 | Instemming vragen voor de wijzigingen met **[I]** (§6.1) | Founder, investeerder | 1 maart |
| 9 | Advies over de loting en de verenigingsprijs; daarna over de uitstapregel en de vragen 9a en 9e (§3.3, §5.4, §8.1, §8.2) | Founder, advocaat | 1 maart |
| 10 | Besteding van de posten als er niet wordt geloot (§3.3); welzijnsvragen op de vaste momenten voor 16- en 17-jarigen (§8.2) | Founder | 1 maart |
| 11 | Welzijnsinstrument, normaal niveau van de schadesignalen en beoordelingscriteria (§8.3, §8.4) | Onderzoeker | 1 maart |
| 12 | DPIA en privacyverklaring aanpassen, ook aan de bewaartermijn van 15 augustus en de vraag naar de faculteit; DPIA ondertekenen (§3.3) | Founder | 1 maart |
| 13 | Gesprek met Hold (§6.2); ethische toets (§8.5); datum van de H1-analyse (§10) | Founder | 1 maart |
| 14 | Spec, architectuur, UX-ontwerp en juridische concepten aanpassen | Productteam, juridisch team | 1 maart |

## Wijzigingslog

**Ronde 1 — 5 november 2026.** Eerste concept, opgesteld door het productteam volgens `docs/pitch/ronde-1-founder-reactie.md` (M4, G1–G4, GS2, GS3, GS7, GS8, GS10, GS11, J1, J2, S10). Bevat per hypothese primaire maat, analyse-eenheid, MDE (in te vullen), beslisregel en stopregel; go/no-go-cohort; kalender; fraudesteekproef; seedprocedure en A/A-controle.

**Ronde 1, eindredactie — 5 november 2026.** Bijgewerkt volgens de aanvulling van de founder na de samenhangcontrole: lanceringsbesluit op 19 januari 2027; D30 buiten de tentamenweken in 1–14 februari; kostenplafond €0,06 per wekelijks actieve gebruiker per week; Belofte-aanbod op 11 januari voor iedereen; rustperiode van 19 januari tot en met 31 maart; stopregel arm B met werkhypothese; welzijnsitems achter een aparte toestemming; open punten 5 en 6.

**Ronde 2 — 5 november 2026.** Herzien door het productteam volgens de bindende besluiten in `docs/pitch/ronde-2-founder-reactie.md`, gelijk met het businessplan v3.

- Kalenderregel per instelling in plaats van vaste data (besluit 1, G1): T, N en A per kalender; bonusstop aan het einde van de laatste tentamenweek, Belofte-aanbod zeven dagen eerder, rustperiode vanaf de bonusstop, reflectie in de week erna, na-seizoensmaten en D30 in N; tentamenkalender per vereniging als parameter; kalenders bevestigd uiterlijk 18 november; prijsperiode per kalender (§1, §2, §3, §4, §6). Lanceringsbesluit na de laatste tentamenweek van het laatst eindigende pilotcohort, gevolgd door een gecontroleerde uitbreiding; "publieke lancering" en "lanceringsgebruikers" vervangen door "uitbreiding" en "uitbreidingscohort" (besluit 2, S1).
- Rustperiode tot en met het aprilvenster, aprilchallenge voor beide armen gelijk op deelnamegraad, squadregel voor het uitbreidingscohort, samenvoegen binnen de arm, gescheiden uitweg uit de rustperiode en uit het onderzoek met de uitweg in het bericht zelf, uitstap per arm als uitkomst, drempel voor differentiële uitstap (besluit 3, G2, J2). De secundaire maat "terugkeer in 25–31 maart" is algemeen gemaakt naar de week vóór A-start.
- Bindende voorwaarden (a)–(f) voor de tweede tranche in getallen; D7 ≥ 25% als vaste lat met hoogstens één herhaling; encouragement-vergelijking alleen gerapporteerd; commercieel criterium met ondergrens voor prijs en seats, onafhankelijke betaler en toekenningsmoment; januari-actieven gedefinieerd (MF1, G-S2). Botsing tussen voorwaarde (c) en de kalenderregel als open punt 2.
- Kostenmaat in de pilot als pilottotaal; aparte posten voor catalogus februari–april (€4.000) en aprilchallenge (€2.500), gescheiden van de voorraad voor nieuwe gebruikers; vast vrijgaveschema en vaste puntenprijzen voor alle armen; puntwaarde in de doorlopende arm vast tot en met A; impliciete waarde per punt intern; weekmaat pas vanaf de uitbreiding; "weekvrijgave verlagen" niet toegestaan (G3, MF5, J10).
- Stopregel arm B op een wekelijkse meting van twee items vanaf week 2 plus de schadesignalen, met correctie voor herhaald kijken, minimum van 40 per arm en weigeraars als ontbrekend met gevoeligheidsanalyse; open punt 6 van ronde 1 gesloten (G4). Absolute schadegrens van 2% (G-S7).
- H1 met ITT als hoofdresultaat en IV als bovengrens, schatting van het aantal solo-gebruikers (G-S1); H3 primair binair met instroomactiviteit als covariaat (G-S9); Belofte-hernieuwing bij de reflectie en dosis (G-S4); interactie Belofte en rustperiode als verkennend (G-S5); reactivering van squads en pauze van de hersamenstelroute (G-S6); deelnamegraad per vereniging (G-S3); H2 draagt geen bedrijfsbesluit (G-S10); onafhankelijke analist met profiel (G-S11); codebevriezing en onafhankelijke review vóór de A/A-controle op de echte code (G-S12); uitbreidingscohort, open punt 5 van ronde 1 gesloten (G-S14).
- Fraude: beslisregel op de bovengrens van het interval, criteria per oordeel, contact via het instellingsadres, schatting als ondergrens (J4); H12, toestelvergelijking en oefensessie in de prijssteekproef, red-teamscenario met zes accounts op één laptop (J1); S1–S3 als profilering en S4 als gezondheidsgegeven (J8).
- Actieve seat en Plus-drempel van 5% vooraf vastgelegd (S5, S7); Hold-gesprek als open punt (S4).
- Nieuwe voorstellen van het productteam, als zodanig gemarkeerd: definitie van N, kalender voor eenheden zonder vereniging, prijsperiode per kalender, geen individuele prestatiechallenges in A voor het onderzoekscohort, opzet van de D7-herhaling, lezing van het nulresultaat bij (f), criteria per fraudeoordeel, werkhypothesen 15 procentpunt (differentiële uitstap) en ≥ 3 accounts (H12), wekelijkse meting na de bonusstop tot en met A.

**Ronde 2, eindredactie — 5 november 2026.** Gelijkgetrokken met de spec (versie 1.2), de juridische concepten en de besluiten in `docs/pitch/ronde-2-founder-reactie.md` na een onafhankelijke samenhangcontrole. Kopregel en ronde-2-log gedateerd op 5 november, de datum van de founder-reactie.

- §3.1: T is de zondag waarmee de laatste reguliere tentamenweek eindigt, zodat de bonusstop om 04:00 op T + 1 een maandag is en samenvalt met het einde van de prijsperiode (besluit 1).
- §6.1 (b): "Elke meetellende intentieverklaring" wordt "Elke intentieverklaring", in de woorden van de founder (MF1b); een verklaring onder de ondergrens laat (b) dus falen.
- §6.1 (c), §3.2 en open punt 2: venster per kalender uitgewerkt volgens besluit 1: 1–14 februari, of N als dat venster overlapt met de laatste tentamenweek of de herkansingen; het getal blijft; nieuwe kolom "Venster (c)" in de pilotkalenders.
- §4 H3b en open punt 13: geen individuele prestatiechallenges voor het onderzoekscohort in de hele rustperiode, zoals challengevoorwaarden B7; **voorstel**, ter bevestiging door de founder.
- §8.2, §8.3, §8.4 en open punt 14: welzijnsitems en wekelijkse meting ook voor 16- en 17-jarigen met aparte toestemming (G4); de uitsluiting uit privacyverklaring §6.1.3 alleen na vraag advocaat 9a; antwoorden van 16- en 17-jarigen tellen niet voor het minimum van 40 per arm (lezing eindredactie, te bevestigen door de statisticus).

**Ronde 3 — 5 november 2026.** Herzien door het productteam volgens de bindende besluiten in `docs/pitch/ronde-3-founder-reactie.md` (de founder-reactie draagt de datum 5 november), gelijk met het businessplan v4, het productplan v4, de spec (versie 1.3), het UX-ontwerp (versie 1.4) en de architectuur (versie 1.4).

- §1, §4 H3b, §6.1 (f): H3b als non-inferioriteitstoets met marge δ (werkhypothese 10 procentpunten op de binaire maat; de statisticus stelt vast), een gevoeligheidstoets in T + 1 tot en met T + 14 met N als gevoeligheidsanalyse (voorstel productteam), Holm over H3a en H3b, en vier uitkomsten met een vast gevolg voor (f); "nulresultaat" vervallen; rangorde bij overlap en "H3b vervallen = onbeslist" als lezing productteam; H3a bepaalt de omvang van tranche 2 niet (G-MF1, investeerder MF1).
- §2, §3.1, §6.1: januari-actieven op T − 13 tot en met T − 7; (c) en (d) beslissen op de doorlopende arm, de rustarm apart; intervallen door de statisticus, bevestiging door de investeerder (G-MF2).
- §1, §3.1, §3.2, §9.3: tentamenkalender per vereniging (per faculteit waar die verschilt) als bron van T, N en A; standaardkalender voor eenheden zonder vereniging als enige plek met vaste data (vervangt de kalender van de instellingsmail); vaste data uit de parameters; A/A-controle met twee kalenders met een verschillende T; review controleert de kalenderregel (G-MF3).
- Nieuwe §3.5: schuifregel (uiterste start 9 december, go/no-go-cohort tot 13 december; anders 4 januari met een verkort seizoen, uitgewerkt als voorstel productteam) en schrapvolgorde (eerst arm B) (G-MF3, investeerder MF2).
- §2, §4 H3b, §9.1: rustperiode-arm per persoon vast vanaf T − 6; overstap naar een doorlopende squad telt als `rest_period_exit`; 16- en 17-jarigen en het uitbreidingscohort in een rustsquad verdienen persoonlijk doorlopend; aandeel gemengde rustsquads en gevoeligheidsanalyse zonder hen (G-S2, jurist should-fix 3).
- §8.3: bewakingsregel voor de rustarm op de schadesignalen van T + 1 tot en met A-einde, met het criterium als werkhypothese productteam; de vlag gaat uit bij overschrijding (G-S1). Schadegrens per code gerapporteerd, met beoordelingscriteria (voorstel productteam) en 2% als werkhypothese tot de ijking (G-S5).
- §8.4: korte meting van intrinsieke motivatie en een vraag naar niet-beloond studeren in N en na A, per arm (G-S3).
- §5.4, §10: impliciete puntwaarde met formules, de inschatting van de gedragswetenschapper en een rekensom op die inschatting; nieuwe maat "gerechtigden zonder verzilvering" per arm (G-S4).
- §3.1, §4, §6.1: A per faculteit; herkansingsdagen in A buiten de nawerkingsmaat en apart gerapporteerd (G-S6). (c) als bewuste keuze van de investeerder benoemd (G-S7).
- §2, §4 H1, §5.1, §6.1 (e): D7 op dag 6–8; de lat van 25% blijft; D7 ook per registratieweekdag (G-S8).
- §4.0: opdracht aan de statisticus met clustering, uitsluitingen en halve noemer; interactie vooraf als niet-informatief benoemd (G-S9).
- §3.1, §4 H3a: tweede Belofte-aanbod in de vroege arm op A-start − 7 (moment als voorstel productteam) (G-S10). §6.2: reactivering van squads in A per rustperiode-arm als KPI (G-S11).
- §6.1 (a): ≥ €4.000 opdrachtwaarde of ≥ 500 seats bij een onafhankelijke betaler, of twee getekende opdrachten; variant "te laat maar echt" tussen 1 mei en 1 september 2027 voor een beperkte tranche (investeerder S1, S3). (d) ook voor deelnemers zonder vereniging (S5). Hold-gesprek met gevolg voor (a) en (b) (S8).
- §7: instellingsanker uniek per adres met HMAC vóór 4 januari, herbevestiging van bestaande ankers (voorstel juridisch team), contact in de steekproef via HMAC-vergelijking, criterium "instellingsdomein met overlappend patroon" vervangen (§7.1, §7.2, §7.8); H12 op overlap over de hele sessieduur met de werkhypothese van de jurist en het gespreide scenario (§7.5, §7.6); één fraudegrens en het uitbreidingscohort als eigen stratum (§7.1, §7.7); pilotbeheerder onafhankelijk, met melding van een belang per item (§7.1); gerichte steekproef van vijf accounts per ambassadeur vóór elke uitbetaling, geen uitbetaling zolang het anker niet uniek is (§7.4); red-teamscenario "één instellingsadres, tien accounts" (§7.5) (jurist should-fix 1, 2, 5, 6, 7).
- §8.1, §4 H3b: de uitweg "Ik wil weer punten verdienen" één keer herhaald op de eerste dag van A, als vast onderdeel van de behandeling (jurist should-fix 4).
- §8.2, §8.4: weekitems voor 16- en 17-jarigen alleen over studietijd en afleiding zolang vraag 9a niet positief is beantwoord, met één beslismoment vóór de eerste uitnodiging (voorstel juridisch team); vervangt het besluit uit ronde 2; de vaste momenten als open punt 14 (jurist should-fix 8).
- §3.3: nieuwe termijnen (eigen middelen 18 november, pilotbeheerder en vraag 9a vóór 1 december, HMAC en H12 vóór 4 januari, extern ledental vóór de aprilchallenge, "te laat maar echt").
- §11: open punten herschreven; nieuwe punten 2, 6–10, 14 en 17. Het bestand bestond al sinds ronde 1; de map `docs/pilot/` hoefde niet te worden aangemaakt.

**Ronde 3, eindredactie — 5 november 2026.** Gelijkgetrokken met het businessplan v4, de pitch, de spec (versie 1.3) en de juridische concepten na een onafhankelijke samenhangcontrole, volgens `docs/pitch/ronde-3-founder-reactie.md`. Kopregel en ronde-3-log gedateerd op 5 november, de datum van de founder-reactie.

- §3.5, januarivariant: één regel voor de prijsperiode. Geen ingekorte prijsperiode: ligt T − 13 vóór 4 januari, dan doet de vereniging in januari niet om een prijs mee en alleen aan de aprilchallenge; het verkorte seizoen geldt voor de doelbonus. Gelijk met challengevoorwaarden A2; voorstel productteam, bevestiging founder vóór 2 december (G-MF3; open punt 4).
- §5.4: de rekensom voor de schaarste nu gemaakt, zoals de founder vroeg ("nu berekenen", G-S4): bij vijf verenigingen in één poule ten hoogste €525 aan verenigingsprijzen en €975 aan catalogus, ongeveer €1,20 tot €3,25 per gebruiker over het seizoen; ter vergelijking €300 bij tien verenigingen in drie poules. Dit vervangt de inschatting van de gedragswetenschapper en het verschil met de rekensom van de jurist; de gebruiksvoorwaarden §5.5 en de challengevoorwaarden A7 nemen dit getal over. De budgetwaarde per punt en de focusuren per goedkoopste item blijven **[in te vullen bij de prijslijst]**: ze vragen de verwachte geverifieerde minuten en de puntenprijzen, en die bestaan nog niet.
- §4 H1, §5.1 en §10: "D7 ook per registratieweekdag" geschrapt; de founder koos dag 6–8 in plaats daarvan (G-S8).
- §10: de deelnamegraad per vereniging (KPI) uitdrukkelijk onderscheiden van de challengescore uit challengevoorwaarden A4.1.

**Voorjaarspilot, 28 december 2026.** Volledig herschreven volgens `docs/pilot/besluit-voorjaarspilot.md`, versie 1.1. Bij verschil met oudere entries geldt de tekst hierboven.

- **Kalender:** start op 8 of 22 maart 2027 in plaats van december of januari; regel met S, T, N en J; alleen twee kalenders; kalender per persoon volgens de eigen faculteit, zonder standaardkalender; terugkeer gemeten in juni; nieuwe schuifregel, termijnen en volgorde van uitgaven (§3).
- **Experiment:** één factor, met of zonder punten en catalogus, van registratie tot en met T; vanaf T + 1 verdient iedereen punten. Gelijk maximum van €5 per persoon, met een vast tegoed voor de niet-beloonde arm. H1 rekent met het startdoel van vóór de loting. Terugkeer in juni per arm is alleen beschrijvend (§4). Vervallen: arm B, Belofte vroeg of laat, rustperiode en steigertoets (H3a, H3b), squadprompt als experiment.
- **Loting:** niemand loot twee keer; een squad neemt de arm van de maker over (§9.1). Zonder positief advies van de advocaat op 1 maart wordt er niet geloot en vervalt H1 (§3.3). Is H1 beschrijvend of vervallen, dan geldt het gevolg van "geen significant verschil" (§4.4).
- **Tranche 2:** voorwaarden (a)–(d); de omvang hangt aan de datum van de opdracht; (c) telt beide armen, (d) de beloonde arm. Zes wijzigingen vragen instemming van de investeerder, met de regel voor (c) en (d) als er niet wordt geloot (§6.1).
- **Commercieel criterium:** één keer verschoven, van 19 januari naar 1 maart 2027; aantal, prijs en seats gelijk; "geldige verklaring" gedefinieerd; buiten de schuifregel (§5.3).
- **Beloningen:** €8.000 in totaal: €3.000 verenigingsprijzen zonder hoofdprijs, €1.000 catalogus tot en met T, €2.000 vast tegoed en €2.000 catalogus daarna (§5.4).
- **Bescherming en fraude:** blokkade bij twee weken op rij 2% of meer; één telling voor beide schaderegels, waarin S3 altijd meetelt; een vergelijking tussen de armen met minstens 40 actieven per arm en 3 personen met een signaal; de stopregel vraagt een schriftelijk oordeel van de onderzoeker (§8.3). Minstens 240 gecontroleerde accounts, met het ongewogen interval voor de grens; bij overschrijding nergens uitbreiding; per kanaal vanaf 100 accounts (§7).
- **Overig:** ruwe events samengevat uiterlijk 15 augustus 2027 (§3.3); instroomvraag naar Forest en Opal met de reden om Rewarded te gebruiken (§8.4); geen uitkomsten per arm voor het team tot en met 18 april, en geen uitkomst van H1 naar betalers of deelnemers tot het bedrijfsbesluit (§10); nieuwe lijst met open punten (§11).
