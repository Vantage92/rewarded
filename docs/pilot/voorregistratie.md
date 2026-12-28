# Rewarded — Voorregistratie gesloten pilot (concept, voorjaarspilot 2027)

*Concept van 28 december 2026. Bindend kader: `docs/pilot/besluit-voorjaarspilot.md`, versie 1.3 (verder: het besluit). Rekenwerk: `docs/pilot/verdieping/voorjaarspilot.py`, uitvoer in `uitkomst-voorjaarspilot.txt`. Parameters van de app: `docs/research/05-productspecificatie.md` (spec). De spec, de DPIA en de juridische concepten gaan nog uit van een oudere opzet. Bij verschil geldt het besluit, en daarna dit document.*

*De founder legt dit document uiterlijk 1 maart 2027 vast. **[U]** Daarna wijzigt niets zonder een gedateerde, gemotiveerde regel in het wijzigingslog. Na de eerste registratie wijzigen H1, het analysemodel, de drempels van (a)–(d) en de stopregels niet meer. Wijkt een analyse toch af, dan rapporteren we beide versies en beslist de vastgelegde versie (lezing).*

*Vóór de eerste registratie krijgt het document een extern tijdstempel en de investeerder een kopie (lezing). Een invulkader dat vóór de start ingevuld moet zijn en nog open is, houdt de poort "voorregistratie vastgelegd" open (lezing).*

**Status per onderdeel**

- **[B]**: besloten door de founder op 28 december 2026.
- **[U]**: uitwerking, te bevestigen door de founder.
- **[I]**: vraagt instemming van de investeerder; niet afgesproken.
- **[in te vullen]**: getal of naam die nog niet bekend is.
- **Lezing**: onze invulling waar het besluit niets zegt; de founder bevestigt die vóór de vastlegging.
- **Werkhypothese**: een voorstel dat nog bevestigd moet worden. **Aanname**: iets wat we niet weten.

Onderdelen zonder teken zijn eerdere besluiten of meetafspraken. De founder bevestigt ze met de vastlegging.

---

## 1. Wat deze pilot is, en wat niet

De pilot beantwoordt één vraag met een experiment: **halen studenten in de weken tot en met hun tentamens vaker hun dagdoel als ze punten en een catalogus krijgen?** De ene arm krijgt die wel, de andere niet. **[B]** Het lot bepaalt de arm. **[U]**

De pilot loopt in de eerste tentamenperiode van het voorjaar van 2027. In de junitentamens meten we wie terugkomt. **[B]** Het experiment stopt op T, de laatste dag van de voorjaarstentamens. Vanaf T + 1 verdient iedereen punten. Juni meet dus de terugkeer op het volledige product. **[U]**

De pilot toetst niet of gedrag blijft staan als de beloning stopt. We beschrijven hooguit wat we zien, en er hangt geen geld aan. **[B]**

| Besluit | Wanneer | Waarop |
|---|---|---|
| **Start** | 8 maart of 22 maart 2027 (§3.5) **[B]** | Alle poorten dicht (§3.3), en op 1 maart minstens één geldige intentieverklaring (§5.3) |
| **Lanceringsbesluit** | Uiterlijk 3 mei 2027 **[U]** | De maten in §5, na T van de laatste kalender en na de prijscontrole. Daarna hoogstens een gecontroleerde uitbreiding op uitnodiging |
| **Bedrijfsbesluit** | 5 – 15 juli 2027 **[U]** | De voorwaarden (a)–(d) en de stopregels (§6) |

## 2. Populaties en cohorten

| Groep | Definitie | Gebruikt voor |
|---|---|---|
| **Experimentpopulatie [U]** | 18 jaar of ouder, student aan een faculteit met een van de twee pilotkalenders (§3.2), geloot, registratie van S tot en met T − 14. Geen teamaccounts | H1 en de vergelijking van schadesignalen |
| **Go/no-go-cohort [U]** | Registratie van S tot en met S + 9, ook 16- en 17-jarigen | Gebruik in N (§6.1). D7 alleen voor gelote deelnemers in de beloonde arm (§5.1) |
| **Voorjaarsactieven [U]** | 18 jaar of ouder, geloot, en ≥ 2 sessiedagen in T − 13 tot en met T. Uit beide armen | Voorwaarde (c) |
| **Late instroom [U]** | Registratie van T − 13 tot en met T | Loot niet, telt niet mee in H1. Tot en met T geen punten, en daarna geen vast tegoed. Vanaf T + 1 gewoon punten |
| **16- en 17-jarigen [U]** | Leeftijdsklasse 16–17 op de dag van registratie | Loten niet mee. Beloond, met de leeftijdsregels van de catalogus, ook bij late instroom (lezing) |
| **Uitbreidingscohort [U]** | Registratie na T | Loot niet mee. Beloond, uit de gratis laag |

**Wanneer registratie open is.** Registratie opent per kalender op S. Heeft een van beide armen 400 deelnemers, dan stopt de loting en gaat nieuwe instroom naar de wachtlijst. **[U]** Ook tussen T en het lanceringsbesluit komen nieuwe aanmeldingen op de wachtlijst, want de gratis laag is pas vanaf mei begroot (lezing).

**Vaste begrippen**

- **Focusdag**: van 04:00 tot 04:00, Nederlandse tijd.
- **Sessiedag**: een focusdag met minstens één goedgekeurde, voltooide sessie van minstens 25 minuten.
- **Gebruikersdag**: elke focusdag van de dag na registratie (lezing) tot en met T, ook een dag zonder sessie.
- **Startdoel [U]**: het dagdoel (25, 50, 90 of 120 minuten) dat de student kiest vóór hij zijn arm hoort.
- **Gehaald startdoel**: de goedgekeurde minuten van die dag zijn minstens gelijk aan het startdoel, ook als de student zijn dagdoel later wijzigde. Een dag zonder sessie telt als niet gehaald.
- **D7**: minstens één sessiedag op dag 6, 7 of 8. Dag 0 is de registratiedag.

Voorjaarsactief is een selectie op gedrag ná de loting. Daarom vergelijken we de armen niet binnen die groep.

Voor wie zich vanaf S + 6 registreert, valt het D7-venster deels of helemaal in de prijsperiode. We rapporteren D7 daarom ook per registratiedag.

**Welke accounts tellen [U].** Bevestigd frauduleuze accounts gaan uit teller en noemer van (c), D7 en het gebruik in N. Verdachte accounts blijven erin; we rapporteren het cijfer ook zonder hen. Wie uit het onderzoek stapt, blijft in de noemer, als niet actief (§8.1).

## 3. Kalender van de pilot

### 3.1 De kalenderregel per vereniging

Elke vereniging volgt de tentamenkalender van haar faculteit. **[U]** Daaruit volgen alle data.

| Symbool of moment | Regel |
|---|---|
| **T** | De zondag waarmee de laatste reguliere tentamenweek van het voorjaar eindigt |
| **S** | De start: maandag T − 27, vier weken vóór het einde van de tentamens |
| **N** | De eerste twee volle weken na T zonder tentamens of herkansingen |
| **J** | Junivenster: de 14 dagen die eindigen op de zondag van de laatste reguliere tentamenweek |
| Prijsperiodes | T − 13 tot en met T **[U]**, en J (lezing) |
| Doelbonus | S tot en met T, en J (lezing) |

**Welke kalender geldt (lezing).** De student geeft bij registratie zijn faculteit op, vóór de loting. De kalender van die faculteit bepaalt zijn S, T, N en J en ligt daarna vast. Verenigingsprijs en klassement volgen de kalender van de vereniging. Squadmaten volgen de vereniging van de squad, en anders de kalender van de maker.

### 3.2 De pilotkalenders

De data hieronder zijn **alleen via zoekresultaten gezien**. Ze zijn een **aanname** tot de founder ze op de primaire pagina's heeft bevestigd, uiterlijk 1 februari 2027. **[U]**

| | Groningen, Ruimtelijke Wetenschappen | Utrecht, bètawetenschappen |
|---|---|---|
| Tentamens voorjaar | 22 maart – 2 april | 12 – 16 april |
| **S** | 8 maart | 22 maart |
| Go/no-go-cohort | 8 – 17 maart | 22 – 31 maart |
| Laatste lotingsdag (T − 14) | 21 maart | 4 april |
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

**Alleen deze twee kalenders [U].** Een student van een faculteit met een andere kalender komt op de wachtlijst en kan meedoen vanaf het lanceringsbesluit. Of twee faculteiten genoeg verenigingen (≥ 5) en deelnemers (300 tot 800) leveren, is niet onderbouwd. De founder toetst dat vóór 1 februari.

Eerste paasdag (28 maart) valt in de prijsperiode van Groningen. In N van Utrecht vallen Koningsdag, Bevrijdingsdag en Hemelvaartsdag. We melden dat bij de cijfers.

### 3.3 Termijnen en poorten

De stand van DPIA, advocaat, rechtspersoon en verenigingen is niet bekend.

| Datum | Wat |
|---|---|
| Uiterlijk 1 februari | Rechtspersoon opgericht; kalenders bevestigd; offertes van de advocaat en de reviewer; beschrijving van de founder; minimum eigen middelen (€12.000, werkhypothese) **[U]** |
| Uiterlijk 15 februari | Poweranalyse; red-teamdag; prijslijst; mail, vragenlijst en arm zonder punten gebouwd; toesteltest **[U]** |
| Uiterlijk 1 maart | Commercieel criterium; schriftelijke reactie van de investeerder op [I]; DPIA ondertekend; advies advocaat; code bevroren en onafhankelijk gereviewd; A/A-controle; ≥ 5 verenigingen schriftelijk toegezegd; deze voorregistratie vastgelegd **[U]** |

**Bewaartermijn.** Ruwe events worden uiterlijk 15 augustus 2027 samengevat. **[U]** Dezelfde datum geldt voor schadesignalen en antwoorden op vragenlijsten (lezing). DPIA en privacyverklaring moeten dat volgen.

**Poorten [U].** Een poort is elk punt uit de rijen van 1 februari, 15 februari en 1 maart, behalve deze vier:

- **Commercieel criterium.** Eén meting op 1 maart (§5.3).
- **Reactie van de investeerder.** Zonder reactie kan de pilot starten, maar is tranche 2 niet afgesproken (§6.1).
- **Advies over de loting.** Negatief of afwezig: geen loting (hieronder).
- **Advies over de verenigingsprijs.** Negatief of afwezig: een drempelprijs van hoogstens €75 (§5.4).

Voor beide adviezen telt de stand op 1 maart, voor beide kalenders. Het overige advies van de advocaat blijft een poort.

**Juridische poort voor de loting [U].** Vraag 2c in `docs/juridisch/vragen-advocatenopinie.md` gaat ervan uit dat loten geen kansbepaling is zolang geen arm een hogere maximale beloning geeft (§4.1). Een advocaat heeft dit niet bevestigd. Is het antwoord op 1 maart negatief of afwezig, dan:

- wordt er niet geloot en krijgt iedereen punten;
- vervalt H1 en claimt de pitch geen effect van belonen;
- vervalt de vergelijking van schadesignalen tussen de armen, maar niet de grens van 2%;
- gelden (c) en (d) voor alle deelnemers van 18 jaar en ouder **[I]**;
- gaat de €2.000 voor het vaste tegoed naar de voorjaarscatalogus.

Of dan ook de grens van €5 per persoon en een maximum aantal deelnemers gelden: **[in te vullen door de founder]**.

**Volgorde van uitgaven [U].** In januari gaan twee kleine opdrachten uit: de advocaat over de loting en de verenigingsprijs, en de statisticus voor de poweranalyse. DPIA-ondersteuning, het overige advies en de codereview volgen na de eerste geldige intentieverklaring. Komt die na 10 februari, dan is 8 maart niet haalbaar en start alleen de kalender van 22 maart.

**Eigen middelen [U].** Is de investeringsronde op 8 maart niet gesloten, dan is met pilotbeheerder, pilotbeloningen en de reserves daarvoor hoogstens ca. €28.750 nodig (besluit, §7). Zonder dat bedrag start de pilot niet.

### 3.4 Prijsperiode van de verenigingschallenge

De score van een vereniging is het gemiddelde van de twee weken van haar prijsperiode. Van S tot en met T − 14 loopt een aanloopklassement zonder prijs (lezing). Elke vereniging speelt om een drempel (§5.4); verschillende kalenders raken de prijs dus niet.

### 3.5 Schuifregel **[U]**

| Situatie | Regel |
|---|---|
| Op 1 maart is er geen geldige intentieverklaring | Geen pilot **[B]**, ook niet op 22 maart |
| Op 8 maart zijn alle poorten dicht | Beide kalenders starten op hun eigen S |
| Op 8 maart staat een poort open, op 22 maart is alles dicht | Alleen de kalender met S op 22 maart start. De ≥ 5 toegezegde verenigingen moeten dan op die kalender zitten (lezing) |
| Ook op 22 maart staat een poort open | Geen voorjaarspilot. De founder herziet het plan |

Een poort wordt nooit omgezet om een datum te halen. De vier weken tussen S en T korten we niet in (lezing).

## 4. Het experiment

### 4.0 Opdracht aan de statisticus (uiterlijk 15 februari)

1. Bevestig de poweranalyse (§4.3). Reken haar ook uit voor alleen de kalender van 22 maart.
2. Leg het analysemodel voor H1 vast: gebruikersdag, weging, covariaten, en het cluster van wie met een eigen arm bij een squad kwam.
3. Reken de intervallen uit rond de lat van 25% bij (c) en D7.
4. Controleer de vergelijking van schadesignalen (§8.3) en het minimum per fraudekanaal (§7.7).
5. Fraudesteekproef (§7.1): controleer of het ongewogen exacte interval bij deze trekking geschikt is. Leg de weging, de weekomvang in de uitbreiding en de rekenregel bij minder dan 240 accounts of hercontrole vast.
6. Stel de drie grenzen vast waarbij H1 beschrijvend wordt (§4.4).

### 4.1 De twee armen

| Onderdeel | Beloond | Niet beloond |
|---|---|---|
| Dagdoel, streak, squad, ranglijst, Belofte **[B]** | Ja | Ja |
| Belofte-aanbod op T − 6, standaardingang naar een squad, verenigingsprijs **[U]** | Ja | Ja |
| Punten, doelbonus en catalogus, tot en met T **[B]** | Ja | Nee |
| Maximum over de periode tot en met T **[U]** | Hoogstens **€5** aan catalogus te verdienen | Na T een **vast tegoed van €5**, los van hoeveel de student focuste |
| Bevestigd instellingsanker (§7.8) **[U]** | Verplicht | Verplicht |
| Wachttijd van zeven dagen **[U]** | Ja, volgens spec §4.2 | Ja, vanaf T + 1, of vanaf de bevestiging van het anker als die later is |
| Inverdienperiode van 300 geverifieerde minuten **[U]** | Ja | Niet voor het vaste tegoed |
| Punten, doelbonus en catalogus vanaf T + 1 **[U]** | Ja | Ja, zonder terugwerkende kracht |

- **Gelijk maximum [U].** Geen arm levert een hoger maximum op. We meten of *verdienen* helpt, niet of een cadeau helpt. Hoe de app de grens van €5 in punten toepast, staat in de prijslijst (§5.4).
- **Geen individuele extra's [U].** Tot en met T zijn er in geen van beide armen prestatiechallenges met een prijs of punten voor uitnodigen.
- **Modus zonder punten.** Wie beloond is en punten zelf verbergt, blijft in de beloonde arm.

### 4.2 Hypothese en beschrijvende maten

**H1 (primair) [U]**

- **Formulering.** "Studenten met punten en catalogus halen in de weken tot en met hun voorjaarstentamens vaker hun dagdoel dan studenten zonder."
- **Maat.** Aandeel gebruikersdagen waarop het startdoel gehaald is, van registratie tot en met T.
- **Weging.** Per deelnemer één aandeel. Elke deelnemer telt even zwaar (lezing).
- **Toets.** Op toewijzing (ITT), geclusterd op squad, tweezijdig, 5%. Strata uit de loting (§9.1) in het model.
- **Uitstappers.** Blijven in de noemer. Vanaf hun afmelding telt elke dag als niet gehaald (§8.1).
- **Tentamendagen.** Een dag waarop de student zijn dagdoel opschort, telt als niet gehaald. In een gevoeligheidsanalyse laten we die dagen weg.

**Beschrijvend [U]:** focusminuten en sessiedagen per arm, het gekozen dagdoel, D7 per arm, terugkeer in juni naar oorspronkelijke arm, squad tegenover solo, reactivering van squads in J, gebruik in N en zelfgerapporteerde studietijd.

- Bij terugkeer in juni is de noemer alle gelote deelnemers (lezing). We geven het verschil met een 95%-interval. Er hangt geen besluit aan.
- Squad tegenover solo meet vooral wie voor een squad kiest. Alle andere vergelijkingen zijn verkennend.

### 4.3 Wat de toets kan zien

Het kleinste verschil in gehaalde dagdoelen dat we bij 80% power kunnen zien, is **9,4 procentpunt** bij 300 deelnemers, **7,0** bij 550 en **5,8** bij 800. Voor 5 procentpunt zijn ongeveer 1.070 deelnemers nodig. Dat is meer dan de ongeveer 800 die hoogstens meeloten. Bij terugkeer in juni is het 10 tot 16 procentpunt. Daarom beschrijven we die maat alleen.

**Aannames:** spreiding 0,25 per persoon, squads van vier, samenhang binnen squads 0,2 en 60% van de deelnemers in een squad. De statisticus bevestigt de berekening. "Geen significant verschil" is dus een reële uitkomst, en geen bewijs dat belonen niets doet.

### 4.4 De beslistabel **[U]**

| Uitkomst H1 | Gevolg |
|---|---|
| **Beloond significant hoger, ook zonder verdachte accounts** | De beloningslaag blijft. De pitch mag zeggen: "studenten met punten haalden in de app vaker hun dagdoel, in de weken tot en met de tentamens", met grootte en interval |
| **Beloond significant hoger, maar niet zonder verdachte accounts** | Geldt als geen significant verschil |
| **Beloond significant lager** | De individuele beloningslaag gaat er vanaf het najaar uit. De voorwaarden van tranche 2 gaan opnieuw naar de investeerder, omdat juni een ander product mat. De uitbetaling wacht tot de investeerder schriftelijk beslist, uiterlijk 1 september |
| **Geen significant verschil** | De pitch claimt geen effect van belonen. De beloningslaag wordt niet uitgebreid |

Gevolgen gaan pas in na het bedrijfsbesluit in juli. Tot dan gebruikt niemand uitkomsten per arm, ook niet in de verkoop, behalve de twee cijfers in §10. Behalve bij "significant lager" heeft H1 geen invloed op tranche 2.

**Wanneer H1 beschrijvend is.** Dat geldt als punten en catalogus stoppen door de vergelijking in §8.3, ook als de punten later terugkomen. **[U]** Het geldt ook als (lezing):

- er minder dan **[in te vullen door de statisticus]** gelote deelnemers zijn;
- het verschil in uitstap tussen de armen groter is dan **[in te vullen door de statisticus]** (§8.1);
- de instroom via squadlinks tussen de armen meer verschilt dan **[in te vullen door de statisticus]** (§9.1).

Dan geldt de rij "geen significant verschil", ook als het beschreven verschil gunstig is. **[U]**

### 4.5 Zwakke plekken die we melden

De app meet hoe lang ze zichtbaar op het scherm stond. Ze meet niet of iemand studeert.

- De beloonde arm heeft een reden om een sessie te laten lopen zonder te studeren.
- De niet-beloonde arm kan studeren zonder de app te openen. Dan lijkt het verschil in studeren groter dan het is.
- Verenigingsgenoten kunnen elkaars arm kennen.
- Een beloonde squad kan makkelijker leden werven, en andere leden.
- Wie de grens van €5 bereikt, kan tot en met T niets meer verdienen. Dat kan het verschil verkleinen.

Daarom rapporteren we naast H1 altijd:

1. H1 zonder verdachte en frauduleuze accounts (§7). De steekproef ziet niet alle accounts, dus deze correctie is onvolledig;
2. zelfgerapporteerde studietijd per arm (§8.4);
3. het gekozen dagdoel per arm, en het aandeel sessiedagen;
4. H1 met alleen deelnemers die zelf lootten.

Wijzen deze cijfers een andere kant op, dan zeggen we dat direct bij de uitkomst. We schrijven nooit dat studenten meer *studeerden*.

## 5. Lanceringsbesluit (uiterlijk 3 mei 2027)

### 5.1 Maten en drempels

| Maat | Definitie | Drempel |
|---|---|---|
| Activatie | Accounts met een goedgekeurde sessie van ≥ 25 minuten binnen 24 uur na registratie, gedeeld door alle registraties van S tot en met T. De oefensessie telt niet | ≥ 60% **[U]** |
| D7 | Aandeel van het go/no-go-cohort **in de beloonde arm** met ≥ 1 sessiedag op dag 6, 7 of 8 **[U] [I]** | **≥ 25%** |
| Geschatte fraude | Onafhankelijke steekproef van minstens 240 unieke accounts (§7.1) **[B]** | **Bovengrens van het 95%-interval < 5%** |
| Kosten | Uitgaven tegen de posten in §5.4 | Binnen de posten, met de aanvulling uit de buffer |
| Deelnemersbescherming | Schadegrens en vergelijking tussen de armen (§8.3) | Geen open blokkade of stop |

D7 telt de beloonde arm, want dat is het product dat we verkopen. Is de ware waarde precies 25%, dan haalt de pilot de lat in ongeveer de helft van de gevallen. Bij 30% is dat 84% tot 91%, met 75 tot 150 deelnemers in de beloonde arm. We rapporteren het interval erbij.

### 5.2 Stopregels en besluit per uitkomst

| Uitkomst | Besluit |
|---|---|
| D7 < 15% | **Stopregel:** geen uitbreiding en geen tweede tranche |
| D7 van 15% tot 25% | **Hoogstens één herhaling** (hieronder), en tot die uitslag geen uitbreiding |
| Bovengrens geschatte fraude ≥ 5% | **Nergens uitbreiding** tot een nieuwe steekproef de grens haalt (§7.7) **[U]** |
| Activatie < 60% | Uitbreiding uitgesteld tot de onboarding is aangepast en een nieuw cohort ≥ 60% haalt |
| Kosten boven een post | Geen nieuwe catalogusitems zonder geboekte dekking |

**De herhaling van D7 [U].** Alleen als er tijd is om het product aan te passen. De eisen:

- minstens 100 nieuwe, beloonde deelnemers via de wachtlijst, buiten het experiment;
- registratie in tien dagen, uiterlijk begonnen op 31 mei 2027;
- de aanpassing geldt alleen voor nieuwe deelnemers, niet voor wie al meedoet (lezing).

Lukt dat niet, dan geldt de eerste uitkomst. Wordt D7 niet herhaald of opnieuw niet gehaald, dan is er geen uitbreiding en is (d) niet vervuld. Begint de herhaling op 31 mei, dan is de uitslag na 17 juni bekend.

### 5.3 Commercieel criterium

De datum schuift één keer **[B]**, van 19 januari naar **1 maart 2027** **[U]**, omdat de pilot schuift. Aantal, prijs en seats blijven gelijk. De eisen **[B]**:

- ≥ 3 geldige intentieverklaringen van budgethouders;
- minstens één verklaring van een betaler die niet afhangt van een aandringend bestuur;
- 10–15 budgethoudergesprekken in januari en februari, elk met het moment waarop het budget wordt toegekend. Een gesprek zonder dat moment telt niet.

Een verklaring is **geldig** als ze getekend is en minstens €8 per seat per tentamenperiode (of €24 per jaar) en minstens 150 seats noemt. **[U]**

| Stand op 1 maart | Gevolg |
|---|---|
| Geen geldige verklaring | Geen pilot **[B]**, ook niet op 22 maart |
| Eén of twee geldige, of drie of meer terwijl een andere eis niet gehaald is | De pilot mag door. Er is geen aangetoonde betaler en geen tweede tranche **[U]** |
| Alles gehaald | Voorwaarde (b) is vervuld |

### 5.4 Beloningsbudget en catalogus

Het principe is **[B]**: één duidelijke collectieve prijs per vereniging en een kleine catalogus in de beloonde arm. De bedragen en regels zijn **[U]**.

| Post | Bedrag | Regel |
|---|---|---|
| Verenigingsprijs | **€3.000** | €300 per vereniging per periode **[B]**. Vijf verenigingen, twee periodes |
| Catalogus beloonde arm, tot en met T | **€1.000** | Hoogstens €5 per persoon. Genoeg voor 200 deelnemers die het maximum halen. Is de post op, dan vult de buffer aan met hoogstens €1.000. Zo krijgt iedereen die €5 verdient ze ook |
| Vast tegoed niet-beloonde arm, na T | **€2.000** | €5 per persoon, voor hoogstens 400 deelnemers |
| Catalogus van T + 1 tot en met J, alle deelnemers | **€2.000** | €7 per voorjaarsactieve deelnemer (berekening in het besluit, §4) |
| **Totaal** | **€8.000** | |

De beloningen van 16- en 17-jarigen tot en met T kosten hoogstens €250. Ze komen uit de €3.000 van de gratis laag, net als die van wie na T instroomt.

**Verenigingsprijs.**

- Elke vereniging die de drempel haalt, krijgt dezelfde prijs in natura. De drempel is 25% deelname (werkhypothese uit de challengevoorwaarden).
- Er is geen hoofdprijs **[B]**. De ranglijst blijft bestaan. De score telt gehaalde dagdoelen, geen punten.
- Een zesde vereniging kan alleen meedoen als €600 extra vooraf gedekt is.
- De conceptvoorwaarden (A6, A13) begrenzen de drempelprijs op €75. De €300 is nieuw en moet naar de advocaat. Zonder positief antwoord op 1 maart geldt hoogstens €75.

**Catalogus.** Uiterlijk 15 februari ligt de prijslijst vast **[in te vullen]**. Daarin staan de vouchers per item, het vrijgaveschema, de puntenprijzen, de werking van de grens van €5 en de grens voor 16- en 17-jarigen.

- De voorraad per periode ligt vast vóór die periode begint en verandert daarna niet. De mogelijke aanvulling uit de buffer hoort bij die vooraf vastgelegde voorraad (lezing).
- Puntenprijzen veranderen niet tussen S en het einde van J (lezing).

**Waarde per punt [in te vullen bij de prijslijst].** Budgetwaarde per punt: catalogusbudget ÷ verwachte geverifieerde minuten in de beloonde arm. Focusuren per goedkoopste item: puntenprijs ÷ 60, bij 1 punt per geverifieerde minuut.

We rapporteren hoeveel beloonde deelnemers vóór T nog niets konden verzilveren, en hoeveel gerechtigden na T geen voorraad vonden.

## 6. Bedrijfsbesluit (5 – 15 juli 2027)

### 6.1 Voorwaarden voor de tweede tranche

De tweede tranche komt alleen vrij als (a) tot en met (d) gehaald zijn en geen stopregel geraakt is. Welke accounts tellen, staat in §2. Tot de investeerder instemt, is deze tabel een voorstel. **[I]**

| | Voorwaarde |
|---|---|
| **(a) Opdracht** | Eén opdracht van ≥ €4.000 of ≥ 500 seats bij een onafhankelijke betaler. Of twee opdrachten van samen ≥ €4.000, elk ≥ 150 seats, waarvan minstens één bij een onafhankelijke betaler. Elke opdracht heeft een prijs van minstens €8 per seat per tentamenperiode (of €24 per jaar). Onvoorwaardelijk getekend; de laatste benodigde handtekening telt. Vóór 1 mei 2027: **€360.000**. Van 1 mei tot en met 1 september 2027: **€180.000**. Later of niet: geen tweede tranche |
| **(b) Intentieverklaringen** | Het commercieel criterium (§5.3) |
| **(c) Terugkeer in juni** | Minstens 25% van de voorjaarsactieven, uit beide armen, heeft ≥ 1 sessiedag in J |
| **(d) D7** | ≥ 25% van het go/no-go-cohort in de beloonde arm, met hoogstens één herhaling (§5.2) |

**Stopregels.**

- D7 < 15%.
- Gebruik in N < 6%: het aandeel van het go/no-go-cohort met ≥ 1 sessiedag in N. Dit is de D30 buiten de tentamenweken; N ligt voor dit cohort op dag 26 tot en met 48.
- Deelnemersbescherming: de onderzoeker oordeelt schriftelijk zoals in §8.3 staat. **[U]**

**Instemming van de investeerder [I].** Er is geen instemming vastgelegd. We vragen haar vóór 1 maart, schriftelijk, voor alle wijzigingen samen:

1. twee eerdere voorwaarden vervallen: 20% gebruik buiten het seizoen en de toets op nawerking;
2. de omvang van tranche 2 hangt aan de datum van de opdracht (ook **[U]**);
3. (b) schuift van 19 januari naar 1 maart, met de tabel in §5.3;
4. (c) meet juni in plaats van april, bij beide armen en met een nieuwe definitie van actief;
5. (d) beslist op de beloonde arm;
6. alle opdrachten onder (a) krijgen een prijsondergrens, en twee opdrachten samen een minimum van €4.000;
7. wordt er niet geloot, dan gelden (c) en (d) voor alle deelnemers van 18 jaar en ouder;
8. scoort de beloonde arm significant lager, dan wacht de uitbetaling op een schriftelijk besluit van de investeerder, uiterlijk 1 september;
9. bevestigd frauduleuze accounts tellen niet mee in (c), (d) en het gebruik in N.

Een open vraag aan de investeerder: sluit tranche 1 pas na het commercieel criterium, en wat gebeurt er met de €200.000 als er geen pilot komt?

Zonder instemming op 1 maart zijn de voorwaarden van tranche 2 niet afgesproken, en zegt de pitch dat.

**Onzekerheid bij (c).** We verwachten ongeveer 105, 192 of 280 voorjaarsactieven bij 300, 550 of 800 deelnemers (**aanname**: 35% is voorjaarsactief). Is de ware terugkeer precies 25%, dan haalt de pilot de lat in ongeveer de helft van de gevallen. Bij 30% is dat ongeveer 86% tot 97%. De puntschatting beslist, zonder naar boven af te ronden (lezing). We rapporteren het 95%-interval erbij.

(c) meet terugkeer mét punten, een verenigingsprijs en nieuwe tentamens. Ze toont niet dat de beloning de terugkeer veroorzaakte, en ook geen blijvend gedrag.

Is (a) bij het bedrijfsbesluit nog open, dan legt de founder vast of (b), (c) en (d) gehaald zijn (lezing).

### 6.2 Overige vooraf vastgelegde regels

- **Actieve seat.** Een seat met ≥ 2 sessiedagen per week in de tentamenperiode.
- **Reactivering van squads.** Aandeel squads met ≥ 2 actieve leden in J, onder de squads die dat in T − 13 tot en met T ook hadden. Beschrijvend.
- **Interesse in Plus.** Toont minder dan 5% van het go/no-go-cohort met een sessiedag in N interesse, dan verdwijnt Plus als inkomstenbron uit de pitch.
- **Gesprek met Hold.** De founder vraagt een oud-medewerker of founder van Hold waarom instellingen niet betaalden. Een gevolg voor (a) of (b) komt vóór de vastlegging in het wijzigingslog **[in te vullen]**

## 7. Fraude

De fraudesignalen heten in de spec (§6.3) H1 tot en met H12 en staan los van de hypothese H1.

### 7.1 Onafhankelijke steekproef

- **Omvang.** **[B]** Minstens **240 unieke accounts** tot het lanceringsbesluit: ongeveer 40 per week, of alle accounts als er minder zijn. De controle van prijswinnaars (§7.3) komt daarbovenop. Start alleen de kalender van 22 maart, dan zijn er vijf trekkingen, tot en met 26 april, en minstens 48 accounts per week nodig. In de uitbreiding: **[in te vullen door de statisticus]** accounts per week.
- **Grens.** **[B]** De bovengrens van het 95%-interval blijft onder 5%: hoogstens 5 frauduleuze accounts op 240. Hiervoor telt het ongewogen exacte interval (lezing).
- **Trekking.** Elke maandag, willekeurig uit de accounts met ≥ 1 voltooide sessie in de afgelopen week die nog niet zijn gecontroleerd. Gestratificeerd per vereniging, met "geen vereniging" en het uitbreidingscohort als eigen stratum. Basis: de seed (§9.2) en het weeknummer.
- **Uitvoering.** De pilotbeheerder, met de founder als tweede beoordelaar. De pilotbeheerder is geen lid van een deelnemende vereniging, ambassadeur of deelnemer. Bij een persoonlijk belang oordeelt de tweede beoordelaar.
- **Lichte controle.** (1) Bevestigd instellingsadres of mobiel nummer; (2) nummertype; (3) sessiepatroon: tijden, duur, late claims, toestel en signaal H12; (4) kort contact met de vraag om squad of vereniging te bevestigen.
- **Contact.** Een bevestigd instellingsadres wordt opnieuw bevestigd met een code (§7.8). Anders gaat het contact via het accountadres.
- **Schatting.** Daarnaast het aandeel "frauduleus", en apart "frauduleus of verdacht", met 95%-interval, gewogen naar strata. Per week en cumulatief; per arm pas bij het bedrijfsbesluit.
- **Gevolg voor de student.** Een oordeel "verdacht" of "frauduleus" gaat naar de fraudewachtrij, met recht op beroep (spec §6.4–6.5).

Is de werkelijke fraude 1%, dan haalt de pilot de grens in 97% van de gevallen. Bij 2% is dat 65%, bij 3% nog 27%. De lichte controle mist een deel; de schatting is dus een ondergrens.

### 7.2 Criteria per oordeel

Voorstel; de founder bevestigt na de red-teamdag. Een mens oordeelt.

| Oordeel | Criteria |
|---|---|
| **Geen aanwijzing** | Het anker is bevestigd of het contact bevestigt squad of vereniging, en geen van de criteria hieronder geldt |
| **Verdacht** (één criterium is genoeg) | Geen anker én geen reactie op het contact binnen 7 dagen. Een open signaal H2, H7, H9, H10, H11 of H12 in die week. Een sterk afwijkend sessiepatroon zonder verklaring: 's nachts (H6) of veel late claims (H9). Een geweigerde poging om een instellingsadres te bevestigen dat al bij een ander account hoort |
| **Frauduleus** | Een bevestigde blokkade, of minstens twee van deze: telefoonnummer gedeeld met een ander account; signaal H12 samen met een account dat al frauduleus is; het contact ontkent lidmaatschap van de opgegeven squad of vereniging; het toestel van de sessies wijkt af van dat bij registratie en inloggen; de herbevestiging geeft een ander instellingsadres |

Een **anker** is een bevestigd instellingsadres of een geverifieerd mobiel nummer. Een **instellingsanker** is alleen het eerste.

### 7.3 Prijscontrole

Voor elke vereniging die de drempel haalt, trekken we 20 leden die meetelden in de score, of allemaal bij minder dan 20. Ze krijgen de lichte controle uit §7.1. We vergelijken het toestel en de browser van hun sessies met die van registratie en inloggen. Ze starten vanaf hun eigen telefoon één oefensessie van één minuut, alleen als controle.

Wie niet reageert, telt niet mee in de score van de vereniging. De uitslag is pas definitief na deze controle, in het voorjaar én in juni.

### 7.4 Steekproef vóór een ambassadeursuitbetaling

Vóór elke uitbetaling controleert de pilotbeheerder per ambassadeur vijf meegetelde accounts, of allemaal bij minder dan vijf. Verdachte en frauduleuze accounts tellen niet mee. Er is geen uitbetaling zonder uniek instellingsanker (§7.8), fiscale route en getekende overeenkomst.

### 7.5 Red-teamdag (uiterlijk 15 februari 2027) **[U]**

Twee mensen proberen op één dag de testomgeving te misleiden:

- tien accounts door de inverdienperiode en één verenigingsweek krijgen met een geautomatiseerde browser, een hotspot en e-mailaliassen;
- zes echte accounts op één laptop op eduroam laten lopen, één keer tegelijk gestart en één keer om de drie minuten;
- tien accounts met één instellingsadres bevestigen.

**Uitkomst: [in te vullen na de red-teamdag].**

### 7.6 Drempels voor campus, mobiel netwerk en signaal H12

Adressen van een campusnetwerk of gedeeld mobiel netwerk krijgen bij signaal H2, H7 en H10 een hogere drempel. Signaal H12 telt accounts met gelijktijdige sessies vanaf hetzelfde netwerk en soort toestel. Werkhypothese: minstens 3 accounts met minstens 40 minuten overlap op minstens 2 dagen per week, met computers apart geteld.

**Drempels: [in te vullen na de red-teamdag, vóór de codebevriezing].** De toets op testdata: twintig eerlijke studenten in één universiteitsbibliotheek geven geen signaal. Zes accounts op één laptop en tien achter één hotspot wel.

### 7.7 Eén fraudegrens **[U]**

In de pilot en in de uitbreiding geldt dezelfde grens (§7.1).

- **Pilot.** Wordt de grens overschreden, dan is er nergens uitbreiding tot een nieuwe steekproef van minstens 240 accounts de grens haalt. Hercontrole van eerder gecontroleerde accounts op nieuwe sessies telt daarvoor mee. Zijn er minder dan 240 actieve accounts, dan controleren we ze allemaal.
- **Uitbreiding.** De grens geldt per kanaal vanaf 150 gecontroleerde accounts. Dan zijn hoogstens 2 frauduleuze accounts toegestaan. Een kanaal dat de grens overschrijdt, stopt.

### 7.8 Instellingsanker uniek per adres

Eén instellingsadres kan maar één account bevestigen. We bewaren het domein en een versleutelde vingerafdruk (HMAC) van het adres, niet het adres zelf. Dit werkt uiterlijk bij de codebevriezing. Bij verwijdering van het account wissen we de vingerafdruk; na een bevestigde blokkade pas na 2 jaar (voorstel juridisch team).

## 8. Deelnemersbescherming

### 8.1 Geïnformeerde deelname

De onboarding legt vóór het akkoord uit:

- dat de pilot een onderzoek is, dat het lot bepaalt of je tot en met T punten en catalogus krijgt, en wat er in beide armen gelijk is **[U]**;
- dat je zonder punten na T een vast tegoed van €5 krijgt, onder welke voorwaarden, en vanaf welke datum iedereen punten verdient **[U]**;
- dat je via een squadlink de arm van de squad krijgt en die daarna houdt;
- dat we punten kunnen stoppen als deelnemers er last van hebben **[U]**, en dat de voorraad na T beperkt is;
- wat we meten, waarvoor, en hoe je uitstapt.

Daarna kiest de student zijn dagdoel. Pas dan ziet hij in welke arm hij zit. **[U]** Late instroom (§2) krijgt vóór het akkoord te zien dat er tot en met T geen punten zijn en daarna geen vast tegoed (lezing).

**Uitstappen [U].** Een deelnemer kan altijd uit het onderzoek stappen, zonder nadeel. Het vaste tegoed blijft. Uitstappen geeft niet eerder punten. Een beloonde deelnemer houdt zijn punten (lezing). Uitstappers blijven in de noemer. Vanaf de afmelding gebruiken we hun sessies niet meer voor het onderzoek en tellen ze als niet actief. Bezwaar op grond van artikel 21 AVG kan altijd.

### 8.2 Minderjarigen

16- en 17-jarigen loten niet mee en zijn beloond (§2). Hun live aanwezigheid in de squad staat standaard uit en ze spelen alleen duels binnen de eigen squad.

De wekelijkse vragen gaan voor hen alleen over **studietijd en afleiding**. **[U]** Ook op de vaste momenten krijgen ze geen welzijnsvragen (lezing), tot de advocaat vraag 9a heeft beantwoord en de founder besluit.

### 8.3 Schadesignalen en grenzen

| Code | Signaal (werkhypothese) | Reactie |
|---|---|---|
| **S1** | Sessies gestart tussen 01:00 en 04:00 op ≥ 3 nachten binnen 7 dagen | Rustig bericht met de studentenpsycholoog en studentendecaan van de eigen instelling. Geen sanctie |
| **S2** | Meer dan 360 geverifieerde minuten per dag op ≥ 3 dagen binnen 7 dagen | Idem |
| **S3** | Na een gebroken squadstreak van ≥ 7 dagen geen voltooide sessie in de 7 dagen erna, terwijl de student in de 7 dagen ervoor op ≥ 5 dagen een sessie deed | Idem |
| **S4** | Supportbericht met het label "welzijn" | Persoonlijk antwoord van een teamlid, met hulpbronnen |

Een student krijgt hoogstens één bericht per signaal per 14 dagen. S1 tot en met S3 zijn profilering zonder rechtsgevolg en staan met een belangenafweging in de DPIA. Het label bij S4 behandelen we als gezondheidsgegeven.

**Eén telling voor beide regels hieronder.** Het aandeel wekelijks actieven met een schadesignaal is één breuk:

- **Teller:** gebruikers met ≥ 1 signaal (S1 tot en met S4) in die week, ook als ze die week geen sessie hadden.
- **Noemer:** gebruikers met ≥ 1 goedgekeurde sessie in die week, plus wie zonder sessie in de teller zit. Zo telt S3 altijd mee.
- **Week:** maandag tot en met zondag. Een signaal telt in de week waarin het aan de definitie voldoet; S3 dus op de zevende dag zonder sessie.

**Schadegrens [B].** We berekenen het aandeel elke week, over alle gebruikers samen.

- Eén week 2% of meer: de onderzoeker kijkt.
- Twee weken op rij 2% of meer: de uitbreiding is geblokkeerd tot er een oordeel van de onderzoeker is.

Een alarm is geen bewijs van schade. Bij 200 wekelijks actieven en 1% normaal voorkomen is de kans op twee weken op rij vals alarm 9% in zes weken en 23% in vijftien. Bij 100 actieven is dat 27% en 57%.

De onderzoeker bepaalt vóór de start welk aandeel in tentamenweken normaal is **[methode in te vullen door de onderzoeker]**.

**Vergelijking tussen de armen, tot en met T [U].**

- **Criterium.** Het *aandeel* wekelijks actieven met een schadesignaal is in de beloonde arm twee weken op rij meer dan twee keer zo hoog als in de niet-beloonde arm.
- **Minimum.** Minstens 40 wekelijks actieven per arm en minstens 3 personen met een signaal in de beloonde arm, in beide weken. We tellen alleen gelote deelnemers van wie T nog niet voorbij is (lezing).
- **Gevolg.** Punten en catalogus stoppen, ook voor 16- en 17-jarigen (lezing). H1 wordt beschrijvend, ook als de punten later terugkomen. Het vaste tegoed blijft. Al verdiende punten blijven staan (lezing).
- **Oordeel.** De onderzoeker oordeelt binnen zeven dagen. Is het toeval, dan gaan de punten weer aan. Tot het oordeel wachten ook de punten vanaf T + 1.

**Stopregel deelnemersbescherming [U].** Die is geraakt als de onderzoeker na een van deze twee grenzen schriftelijk oordeelt dat het product schade veroorzaakt of dat er geen uitbreiding mag komen. Een alarm dat de onderzoeker als toeval beoordeelt, raakt de stopregel niet.

**Beoordeling** (voorstel, de onderzoeker stelt vast): de trend, de verdeling per arm, kalender en code, samenloop met tentamenweken, en of het om dezelfde personen gaat.

### 8.4 Vragenlijsten **[U]**

De vragenlijsten zijn kort. Deelnemers kunnen elke vraag overslaan en krijgen er geen punten voor. De onderzoeker kiest het welzijnsinstrument en de items **[in te vullen]**.

| Moment | Inhoud |
|---|---|
| Instroom | Welzijn (18+), studietijd, telefoonafleiding. Gebruik je Forest of Opal, of deed je dat eerder, en waarom Rewarded ernaast of in plaats daarvan? |
| Wekelijks, vanaf de tweede week tot en met J (lezing) | Twee items. 18+: stress en ervaren druk. 16 en 17 jaar: studietijd en afleiding |
| Na T, in de zeven dagen erna (lezing) | Welzijn (18+), studietijd, afleiding, studeren zonder Rewarded, en hoe het was om wel of geen punten te krijgen |
| Na J, in de zeven dagen erna (lezing) | Dezelfde vragen als na T |

Zelfrapportage bewijst geen studietijd: de arm kan ook het antwoord beïnvloeden. De onderzoeker ziet de antwoorden over stress en druk wekelijks per arm en betrekt ze bij zijn oordeel. Er hangt geen stopregel aan (lezing).

De welzijnsvragen kunnen gezondheidsgegevens zijn (artikel 9 AVG). Ze staan daarom achter een aparte toestemmingsvraag. De grondslag is voorlopig, tot de advocaat vraag 9 heeft beantwoord.

### 8.5 Overige maatregelen

- Een student kan op een tentamendag zijn dagdoel opschorten zonder zijn streak te verliezen.
- Punten stoppen bij 300 geverifieerde minuten per dag. Het dagdoel is hoogstens 120 minuten.
- Een sessie die tussen 01:00 en 04:00 start, telt, maar geeft geen doelbonus.
- Een stilgevallen squad krijgt alleen in tentamenperiodes een aansporing.
- Lichte ethische toets via een partneruniversiteit: **[status in te vullen]**.

## 9. Toewijzing en randomisatie

### 9.1 De loting **[U]**

- **Factor.** Eén: beloond of niet beloond, 50/50.
- **Periode.** S tot en met T − 14, of tot een van beide armen 400 deelnemers heeft.
- **Persoon.** Eén persoon loot nooit twee keer. Wie zich solo registreert, loot dan.
- **Squad.** Maakt hij een squad, dan neemt de squad zijn arm over voor wie zich via de squadlink registreert.
- **Wisselen.** Wie al een arm heeft, houdt die, ook in een andere squad. Een squad kan daardoor gemengd zijn.
- **Wie niet meeloot.** Zie §2, ook als zij via een squadlink komen.
- **Squad van een maker die niet lootte.** (lezing) Wie zich via die link registreert en wel mag loten, loot zelf.
- **Blokken en strata.** (lezing) Blokken van vier, per vereniging × instroomkanaal.
- **Analyse.** Altijd op de eerst toegewezen arm.

We rapporteren het aandeel gemengde squads, H1 zonder die squads, en de instroom via squadlinks per arm. De uitnodiging en de registratie tonen niet in welke arm een squad zit (lezing).

### 9.2 Seedprocedure

1. Uiterlijk 1 maart 2027 maakt de founder een seed van 32 willekeurige bytes op een apart toestel, in het bijzijn van een tweede persoon.
2. De SHA-256-hash van de seed komt hier: **[in te vullen]**. De seed zelf staat in de geheimenmap van de server, niet in de repository.
3. De toewijzing is deterministisch: `arm = f(HMAC-SHA256(seed, factor ‖ stratum ‖ bloknummer))`. Elk blok heeft twee plekken per arm, in willekeurige volgorde.
4. Na het bedrijfsbesluit publiceren we de seed, zodat een derde de loting kan narekenen.

### 9.3 Codebevriezing, review en A/A-controle

**Nog te bouwen** (stand 28 december 2026): een werkende mailer in productie (zonder mail kan niemand inloggen), de vragenlijst, de loting, het startdoel vóór de loting, het vaste tegoed na T, de schermen voor de arm zonder punten, het junivenster in de kalender en de A/A-controle op deze opzet. Nodig zijn ook de vraag naar de faculteit, de laatste lotingsdag, het maximum per arm en de grens van €5. De toesteltest op iPhone en Android staat nog open.

De bestaande instelling `no_points_mode` verbergt punten alleen; in het grootboek lopen ze door (spec §4.10). In de niet-beloonde arm en bij late instroom mogen tot en met T geen punten worden geboekt.

**Bevriezing en review [U].** Uiterlijk 1 maart bevriezen we de code voor toewijzing, kalender, grootboek, dagafsluiting en KPI-query's. Een onafhankelijke reviewer leest die code **[naam in te vullen]**. Die controleert ook dat er geen vaste data in staan.

**A/A-controle [U].** Daarna, ook uiterlijk 1 maart, draaien we een A/A-controle op de bevroren code en de echte KPI-query's, met een andere testseed en 800 fictieve gebruikers (werkhypothese) op beide kalenders. We controleren:

- de verdeling per stratum, en alle regels uit §9.1;
- dat het startdoel vastligt vóór de arm zichtbaar is, en dat H1 ermee rekent na een wijziging;
- dat punten, de grens van €5, de wachttijd en het vaste tegoed werken zoals in §4.1;
- dat S, T, N, J en de maten van (c), (d) en gebruik in N per kalender kloppen;
- dat er geen significant verschil is op een maat waar geen verschil kan zijn.

Een wijziging aan de bevroren code vraagt een nieuwe review en een nieuwe A/A-controle. **Uitkomst: [in te vullen].**

## 10. Rapportage

- **Volgorde.** Eerst H1 met effect en 95%-interval, dan de controles uit §4.5, dan (c), D7 en de beschrijvende maten.
- **Uitsplitsing.** Per arm, kalender, vereniging en instroomkanaal. Minstens één vereniging waarvan het bestuur niet zelf om de challenge vroeg, is referentie.
- **Accounts.** (c), D7 en gebruik in N volgens §2. Bij activatie tellen alle accounts; we rapporteren haar ook zonder verdachte en frauduleuze (lezing).
- **Forest en Opal.** Het gebruik nu en eerder, en de reden om Rewarded te gebruiken.
- **Deelnamegraad per vereniging.** Leden met ≥ 2 sessiedagen per week, gedeeld door het externe ledental, in de laatste tentamenweek van het voorjaar en in J. Dit is een andere maat dan de score op de ranglijst (challengevoorwaarden A4).
- **Per arm ook:** uitstap, respons, squadwissels, modus zonder punten, schadesignalen per code en wekelijkse vragen. Verder de kosten per post en de uitgekeerde vaste tegoeden.
- **Groei.** Nieuwe gebruikers per bestaande gebruiker, uit uitnodigingen tussen studenten. Squads met ≥ 2 actieve leden in week 4 en week 8.
- **Woordkeus.** Voor instellingen heet de tijd "focustijd die telde (Rewarded zichtbaar op het scherm)". Terugkeer in juni heet nooit "blijvend gedrag".

Een **onafhankelijke analist** voert de analyse uit. Hij wordt niet naar uitkomst betaald en heeft geen belang bij het slagen van de pilot **[naam in te vullen, uiterlijk 1 maart]**. Hij krijgt pas na de vastlegging toegang tot uitkomstdata.

**Wie ziet wat, en wanneer.** Tot het bedrijfsbesluit gebruikt niemand uitkomsten per arm, ook niet in de verkoop. **[U]** Twee cijfers zijn eerder nodig **[U]**:

- Schadecijfers en vragenlijsten per arm gaan alleen naar de onderzoeker. Hij meldt de founder als een grens uit §8.3 geraakt is.
- Na 18 april krijgt de founder D7 van de beloonde arm, zonder vergelijking met de andere arm, voor het lanceringsbesluit en een mogelijke herhaling.

De analist berekent H1 één keer, na de vragenlijst na T en de fraudecontrole, op **[datum in te vullen]**. Hij geeft de uitkomst pas bij het bedrijfsbesluit vrij (lezing).

## 11. Open punten vóór de vastlegging

Naast de poorten (§3.3) en de bouwlijst (§9.3) is dit open. Waar het besluit geen datum noemt, is de datum een lezing.

| Punt | Eigenaar | Uiterlijk |
|---|---|---|
| Toetsen of twee faculteiten genoeg verenigingen en deelnemers leveren (§3.2) | Founder | 1 februari |
| Namen van onderzoeker, statisticus en reviewer; analist en pilotbeheerder uiterlijk 1 maart | Founder | 1 februari |
| Opdracht aan de statisticus (§4.0) | Statisticus | 15 februari |
| Prijslijst (§5.4); criteria en drempels na de red-teamdag (§7.2, §7.6) | Founder | 15 februari |
| Onderdelen met **[U]** en "lezing" bevestigen of veranderen | Founder | 1 maart |
| Instemming voor **[I]**, en de vraag over tranche 1 (§6.1) | Founder, investeerder | 1 maart |
| Advies, ook over de vragen 9a en 9e (§3.3, §8.2) | Founder, advocaat | 1 maart |
| Grens van €5 en maximum aantal zonder loting (§3.3); welzijnsvragen voor 16- en 17-jarigen op de vaste momenten (§8.2) | Founder | 1 maart |
| Welzijnsinstrument, normaal niveau van de schadesignalen en beoordelingscriteria (§8.3, §8.4) | Onderzoeker | 1 maart |
| Gesprek met Hold (§6.2); ethische toets (§8.5); datum van de H1-analyse (§10) | Founder | 1 maart |
| DPIA, privacyverklaring, spec, architectuur, UX-ontwerp en juridische concepten aanpassen | Founder, teams | 1 maart |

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

**Voorjaarspilot, 28 december 2026.** Volledig herschreven volgens `docs/pilot/besluit-voorjaarspilot.md`, versie 1.3. Bij verschil met oudere entries geldt de tekst hierboven. De founder bevestigde de startdata, de verenigingsprijs van €300 zonder hoofdprijs en maand 1 in maart 2027.

- **Kalender:** start op 8 of 22 maart 2027 in plaats van december of januari; regel met S, T, N en J; alleen twee kalenders, andere faculteiten op de wachtlijst tot het lanceringsbesluit; kalender per persoon volgens de eigen faculteit, zonder standaardkalender; terugkeer gemeten in juni; poorten met vier uitzonderingen; nieuwe schuifregel, termijnen en volgorde van uitgaven (§3).
- **Experiment:** één factor, met of zonder punten en catalogus, van registratie tot en met T; vanaf T + 1 verdient iedereen punten. Gelijk maximum van €5 per persoon, met een vast tegoed voor de niet-beloonde arm en voor beide armen een instellingsanker en zeven dagen wachttijd. H1 rekent met het startdoel van vóór de loting; uitstappers blijven in de noemer. Terugkeer in juni per arm is alleen beschrijvend (§4). Vervallen: arm B, Belofte vroeg of laat, rustperiode en steigertoets (H3a, H3b), squadprompt als experiment.
- **Loting:** van S tot en met T − 14, met hoogstens 400 deelnemers per arm; niemand loot twee keer; een squad neemt de arm van de maker over (§9.1). Zonder positief advies van de advocaat op 1 maart wordt er niet geloot, vervalt H1 en gaat het vaste tegoed naar de voorjaarscatalogus (§3.3). Is H1 beschrijvend, dan geldt het gevolg van "geen significant verschil" (§4.4).
- **Tranche 2:** voorwaarden (a)–(d); de omvang hangt aan de datum van de opdracht; prijsondergrens voor elke opdracht; (c) telt beide armen, (d) de beloonde arm; bevestigd frauduleuze accounts tellen niet mee. Negen wijzigingen vragen instemming van de investeerder (§2, §6.1).
- **Commercieel criterium:** één keer verschoven, van 19 januari naar 1 maart 2027; aantal, prijs en seats gelijk; "geldige verklaring" gedefinieerd; buiten de schuifregel (§5.3).
- **Beloningen:** €8.000 in totaal: €3.000 verenigingsprijzen zonder hoofdprijs, €1.000 catalogus tot en met T met hoogstens €1.000 aanvulling uit de buffer, €2.000 vast tegoed en €2.000 catalogus daarna. Zonder positief advies is de drempelprijs hoogstens €75 (§5.4).
- **Bescherming en fraude:** blokkade bij twee weken op rij 2% of meer; één telling voor beide schaderegels, waarin S3 altijd meetelt; een vergelijking tussen de armen met minstens 40 actieven per arm en 3 personen met een signaal, met een oordeel binnen zeven dagen; de stopregel vraagt een schriftelijk oordeel van de onderzoeker (§8.3). Minstens 240 gecontroleerde accounts, met het ongewogen interval voor de grens; bij overschrijding nergens uitbreiding, met hercontrole; per kanaal vanaf 150 accounts (§7).
- **Overig:** ruwe events samengevat uiterlijk 15 augustus 2027 (§3.3); instroomvraag naar Forest en Opal met de reden om Rewarded te gebruiken (§8.4); niemand gebruikt uitkomsten per arm vóór het bedrijfsbesluit, met twee uitzonderingen (§10); ingekort, met een nieuwe lijst van open punten (§11).
