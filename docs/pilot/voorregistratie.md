# Rewarded — Voorregistratie gesloten pilot (concept, voorjaarspilot 2027)

*Concept van 28 december 2026. Bindend kader: `docs/pilot/besluit-voorjaarspilot.md` (verder: het besluit). Rekenwerk: `docs/pilot/verdieping/voorjaarspilot.py`. Regels en parameters van de app: `docs/research/05-productspecificatie.md` (spec); techniek: `docs/research/07-architectuur.md` (architectuur). Die twee documenten, de DPIA en de juridische concepten gaan nog uit van een oudere opzet. Bij verschil geldt het besluit, en daarna dit document.*

*De founder legt dit document uiterlijk 1 maart 2027 vast. Daarna wijzigt niets zonder een gedateerde, gemotiveerde regel in het wijzigingslog. Na de eerste registratie wijzigen H1, het analysemodel, de drempels van (a)–(d) en de stopregels niet meer. Wijkt een analyse toch af, dan rapporteren we beide versies en beslist de vastgelegde versie (lezing).*

*Vóór de eerste registratie legt de founder het document ook extern vast met een tijdstempel, bijvoorbeeld bij OSF, en stuurt hij de investeerder een kopie (lezing). Een invulkader dat op 1 maart nog open is, houdt de poort "voorregistratie vastgelegd" open (lezing).*

**Status per onderdeel**

| Teken | Betekenis |
|---|---|
| **[B]** | Besloten door de founder op 28 december 2026 |
| **[U]** | Uitwerking, te bevestigen door de founder |
| **[I]** | Vraagt instemming van de investeerder; niet afgesproken |
| **[in te vullen]** | Getal of naam die nog niet bekend is |
| **Lezing** | Onze invulling waar het besluit niets zegt; de founder bevestigt die vóór de vastlegging |
| **Werkhypothese**, **aanname** | Een voorstel dat nog bevestigd moet worden; iets wat we niet weten |

Onderdelen zonder teken komen uit eerdere besluiten of zijn afspraken over meting en rapportage. De founder bevestigt ze met de vastlegging.

---

## 1. Wat deze pilot is, en wat niet

De pilot beantwoordt één vraag met een experiment: **halen studenten in de tentamenperiode vaker hun dagdoel als ze punten en een catalogus krijgen?** De helft krijgt die wel, de andere helft niet. Het lot bepaalt wie in welke groep komt. **[B]**

De pilot loopt in de eerste tentamenperiode van het voorjaar van 2027. In de junitentamens meten we wie terugkomt. **[B]**

De pilot toetst niet of gedrag blijft staan als de beloning stopt. We beschrijven hooguit wat we zien, en er hangt geen geld aan. **[B]** Terugkeer in juni is geen bewijs van nawerking: in juni zijn er weer tentamens, de beloonde groep krijgt dan nog punten en de verenigingen spelen weer om een prijs.

De pilot meet het effect van de *individuele* beloning. De collectieve verenigingsprijs is voor beide groepen gelijk. **[U]** Over het effect van alle beloning samen zegt de pilot dus niets.

| Besluit | Wanneer | Waarop |
|---|---|---|
| **Start** | Uiterlijk 1 maart 2027 | Alle poorten dicht (§3.3) en minstens één geldige intentieverklaring (§5.3) |
| **Lanceringsbesluit** | Uiterlijk 3 mei 2027 **[U]** | Activatie, D7, fraude, kosten en deelnemersbescherming (§5). Bij een positief besluit volgt een gecontroleerde uitbreiding op uitnodiging, geen open lancering |
| **Bedrijfsbesluit** | 5 – 15 juli 2027 **[U]** | De voorwaarden (a)–(d) en de stopregels (§6) |

H1 bepaalt de vorm van het product, niet de omvang van de tweede tranche.

## 2. Populaties en cohorten

| Groep | Definitie | Gebruikt voor |
|---|---|---|
| **Experimentpopulatie** | Accounts van 18 jaar en ouder die zich registreren van S tot en met T van hun eigen kalender (§3.1). Geen teamaccounts. Wie zich afmeldt voor het onderzoek, telt mee tot de afmelding (§8.1) | H1, H2 en de vergelijking van schadesignalen |
| **Go/no-go-cohort** | Alle accounts die zich registreren van S tot en met S + 9, dus uit beide armen en ook 16- en 17-jarigen (lezing) | D7: §5.1, §5.2 en voorwaarde (d). Gebruik in N: de stopregel in §6.1 |
| **Voorjaarsactieven** | Leden van de experimentpopulatie met ≥ 2 sessiedagen in T − 13 tot en met T | Voorwaarde (c), alleen in de beloonde arm |
| **16- en 17-jarigen** | Leeftijdsklasse 16–17 op de dag van registratie | Beloond, met de leeftijdsregels van de catalogus. Buiten de vergelijking **[U]** en buiten (c) (lezing) |
| **Uitbreidingscohort** | Wie zich na een positief lanceringsbesluit via de uitbreiding registreert | Beloond, buiten de vergelijking **[U]**. Alleen voor de maten van de uitbreiding |
| **Herhalingscohort** | Alleen als D7 tussen 15% en 25% ligt: het nieuwe cohort uit §5.2 | Beloond (lezing), buiten het experiment. Voorwaarde (d) |

**Wanneer registratie open is (lezing).** Registratie opent per kalender op S en sluit na T. Wie eerder komt, ziet de startdatum en kan zich nog niet registreren. Dat geldt ook voor wie geen vereniging heeft: voor hem telt de standaardkalender (§3.1). Tussen T en het lanceringsbesluit is registratie gesloten, behalve voor het herhalingscohort. Voor nieuwe gebruikers in april is namelijk geen beloning begroot. De founder bevestigt deze regel met de statisticus.

**Vaste begrippen**

- **Focusdag**: van 04:00 tot 04:00, Nederlandse tijd.
- **Sessiedag**: een focusdag met minstens één goedgekeurde, voltooide sessie van minstens 25 minuten.
- **Gebruikersdag** (lezing): elke focusdag van de dag na registratie tot en met T, ook een dag zonder sessie. Een dag zonder sessie telt als niet gehaald. Wie zich op T registreert, heeft geen gebruikersdag en telt niet mee in H1.
- **Gehaald dagdoel**: het dagdoel dat de student zelf koos (25, 50, 90 of 120 minuten) is gehaald na de controle van de sessies (`goal_met_final`).
- **D7**: minstens één sessiedag op dag 6, 7 of 8. Dag 0 is de registratiedag.
- **Voorjaarsactief** is een selectie op gedrag ná de loting. We gebruiken die groep voor de lat van (c), niet om de armen te vergelijken. H2 rekent daarom met alle gelote deelnemers.

**Kalender van het go/no-go-cohort**

| Registratie | D7-venster (dag 6–8) |
|---|---|
| 8 maart (Groningen, eerste dag) | 14 – 16 maart |
| 17 maart (Groningen, laatste dag) | 23 – 25 maart |
| 22 maart (Utrecht, eerste dag) | 28 – 30 maart |
| 31 maart (Utrecht, laatste dag) | 6 – 8 april |

Voor wie zich vanaf S + 6 registreert, valt het D7-venster deels of helemaal in de prijsperiode. In Groningen zijn dat ook tentamenweken. We rapporteren D7 daarom ook per registratiedag en per arm. De helft van het cohort krijgt geen punten; de lat van 25% geldt toch voor het hele cohort.

## 3. Kalender van de pilot

### 3.1 De kalenderregel per vereniging

Elke vereniging volgt de tentamenkalender van haar faculteit. **[U]** Daaruit volgen alle data.

| Symbool | Regel |
|---|---|
| **T** | De zondag waarmee de laatste reguliere tentamenweek van het voorjaar eindigt |
| **S** | De start: maandag T − 27. Dat is vier weken vóór het einde van de tentamens |
| **Prijsperiode voorjaar** | T − 13 tot en met T |
| **N** | De eerste twee volle weken na T zonder tentamens of herkansingen |
| **J** | Het junivenster: de 14 dagen die eindigen op de zondag van de laatste reguliere tentamenweek van juni |

| Moment | Regel |
|---|---|
| Registratie voor het experiment | S tot en met T |
| Go/no-go-cohort | Registratie S tot en met S + 9 |
| Belofte-aanbod, voor iedereen gelijk **[U]** | T − 6 |
| Doelbonus beloonde arm | Alleen in de tentamenperiodes. Lezing: S tot en met T, en J |
| Primaire meting H1 | Registratie tot en met T |
| Prijsperiode juni | J (lezing) |
| Terugkeermeting H2 en voorwaarde (c) | J |
| Punten en catalogus voor iedereen **[U]** | Vanaf de dag na J |

**Welke kalender geldt.** Een squad volgt de kalender van haar vereniging. Heeft de squad geen vereniging, dan geldt die van de vereniging van de maker. Een solo-gebruiker volgt zijn eigen vereniging. Wie geen vereniging heeft, volgt de standaardkalender. Werkhypothese: dat is de laatst eindigende pilotkalender **[in te vullen]**.

Een vereniging zonder bevestigde kalender krijgt geen code.

### 3.2 De pilotkalenders

De data hieronder zijn **alleen via zoekresultaten gezien**. De pagina's zelf zijn niet geopend. Ze zijn een **aanname** tot de founder ze op de primaire pagina's heeft bevestigd, uiterlijk 1 februari 2027. **[U]**

| | Groningen, Ruimtelijke Wetenschappen | Utrecht, bètawetenschappen |
|---|---|---|
| Tentamens voorjaar | 22 maart – 2 april | 12 – 16 april |
| **S** | 8 maart | 22 maart |
| Go/no-go-cohort | 8 – 17 maart | 22 – 31 maart |
| Prijsperiode | 22 maart – 4 april | 5 – 18 april |
| Belofte-aanbod (T − 6) | 29 maart | 12 april |
| **T** | 4 april | 18 april |
| Herkansingen | 5 – 9 april | 19 – 23 april |
| **N** | 12 – 25 april | 26 april – 9 mei |
| Tentamens juni | 7 – 11 juni | 28 juni – 2 juli |
| **J** | 31 mei – 13 juni | 21 juni – 4 juli |
| Punten voor iedereen vanaf | 14 juni | 5 juli |
| Bevestigd op de primaire pagina (datum, bron) | [in te vullen] | [in te vullen] |
| Verenigingen | [in te vullen] | [in te vullen] |

Bronnen, niet geopend: [RUG, Ruimtelijke Wetenschappen](https://www.rug.nl/frw/education/introduction/academic-calendar) en [UU, bètawetenschappen](https://students.uu.nl/beta/praktische-informatie/jaarkalender).

Andere faculteiten wijken af. Rechten in Groningen heeft volgens zoekresultaten tentamens en herkansingen op 22 maart – 9 april en tentamens op 7 – 18 juni. Doet zo'n faculteit mee, dan krijgt ze een eigen kolom met data volgens §3.1.

Eerste paasdag is 28 maart 2027 en valt in de prijsperiode van Groningen. In N van Utrecht vallen Koningsdag, Bevrijdingsdag en Hemelvaartsdag. We melden dat bij de cijfers. De grenzen blijven gelijk.

### 3.3 Termijnen en poorten

De startdata in december 2026 zijn voorbij. Of de stappen die voor november en december 2026 waren gepland buiten de repository zijn gezet, is niet bekend. Dat geldt voor de DPIA, het advies van de advocaat, de rechtspersoon en de toezeggingen van verenigingen. Voor alles gelden de termijnen hieronder.

| Datum | Wat |
|---|---|
| 1 januari – 28 februari 2027 | 10–15 budgethoudergesprekken **[B]** |
| Uiterlijk 1 februari | Kalenders bevestigd; offertes van de advocaat en de codereviewer; minimum eigen middelen beschikbaar (€12.000, werkhypothese) **[U]** |
| Uiterlijk 15 februari | Poweranalyse; red-teamdag; prijslijst met vrijgaveschema; mail, vragenlijst en arm zonder punten gebouwd; toesteltest op iPhone en Android **[U]** |
| Uiterlijk 1 maart | Commercieel criterium; rechtspersoon; DPIA ondertekend; advies advocaat; code bevroren en onafhankelijk gereviewd; A/A-controle; ≥ 5 verenigingen schriftelijk toegezegd; deze voorregistratie vastgelegd **[U]** |
| 8 maart / 22 maart | Start per kalender **[U]** |
| Vóór 1 mei | Getekende opdracht voor de volle tweede tranche **[B]** |
| Uiterlijk 3 mei | Lanceringsbesluit, na T van de laatste kalender en na de prijscontrole **[U]** |
| 5 – 15 juli | Bedrijfsbesluit, na J van de laatste kalender **[U]** |
| 1 september | Uiterste datum voor een late opdracht |
| [in te vullen: founder, in de DPIA] | Ruwe events, schadesignalen (S1–S4) en antwoorden op vragenlijsten samengevat. De aanzet voor de DPIA (`docs/dpia/verwerkingen.md`) noemt voor alle drie 15 juni 2027. Dat is vóór het einde van J in Utrecht (4 juli). De datum moet naar na de analyse |

**Poorten.** Een kalender start pas als alles uit de rijen 1 februari, 15 februari en 1 maart klaar is, behalve het commercieel criterium. Daarnaast is de pilotbeheerder geworven (§7.1).

**Commercieel criterium.** Dit is geen poort en het schuift niet nog een keer. De founder meet het op 1 maart. Zonder geldige intentieverklaring is er geen pilot (§5.3).

**Advies van de advocaat (lezing).** De poort is dicht als het advies er ligt en de loting, de uitstapregel (§8.1) en de verenigingsprijs (§5.4) toelaat. Wijst de advocaat een van die drie af, dan start de pilot niet in deze vorm en besluit de founder opnieuw.

**Eigen middelen.** **[U]** Is de investeringsronde op 8 maart niet gesloten, dan betalen we ook de pilotbeheerder (€7.500) en de pilotbeloningen (€5.000) uit eigen middelen. Samen met het minimum is dat ca. €24.500. Is dat bedrag er niet, dan start de pilot niet.

### 3.4 Prijsperiode van de verenigingschallenge

De prijsperiode van een vereniging loopt van T − 13 tot en met T van haar kalender. De score is het gemiddelde van de twee weken. Van S tot T − 14 loopt een aanloopklassement zonder prijs (lezing). Verenigingen spelen om een drempel, niet tegen elkaar (§5.4). Verschillende kalenders op één ranglijst raken de prijs dus niet.

### 3.5 Schuifregel **[U]**

| Situatie | Regel |
|---|---|
| Op 1 maart is er geen geldige intentieverklaring | Geen pilot. De schuifregel geldt niet (§5.3) |
| Alle poorten dicht vóór 8 maart | Beide kalenders starten op hun eigen S |
| Op 8 maart staat een poort open, op 22 maart is alles dicht | Alleen de kalender met S op 22 maart start. Verenigingen met een eerdere S doen niet mee aan het experiment. De ≥ 5 toegezegde verenigingen moeten dan op die kalender zitten (lezing) |
| Ook op 22 maart staat een poort open | Geen voorjaarspilot. De founder herziet het plan |

Een poort wordt nooit omgezet om een datum te halen. De vier weken tussen S en T korten we niet in (lezing). Start alleen de kalender van 22 maart, dan zijn er minder deelnemers en ziet de toets minder (§4.3).

## 4. Het experiment

### 4.0 Opdracht aan de statisticus (uiterlijk 15 februari)

1. Bevestig de poweranalyse in §4.3, met clustering op de toewijzingseenheid en zonder 16- en 17-jarigen. Reken haar ook uit voor alleen de kalender van 22 maart.
2. Bevestig vóór de poweranalyse de definitie van gebruikersdag (§2) en de weging (§4.2). Leg daarna het analysemodel voor H1 vast, met de covariaten.
3. Reken de intervallen uit rond de lat van 25% bij (c) en bij D7. Stel een minimumaantal voorjaarsactieven voor (c) voor (§6.1).
4. Bepaal de correctie voor herhaald kijken bij de wekelijkse vergelijking van schadesignalen (§8.3). Beoordeel ook of het minimum van 40 actieven per arm genoeg is: bij zulke aantallen kan één persoon de verhouding bepalen.
5. Leg de weging van de fraudesteekproef vast, en de rekenregel als er minder dan 240 accounts zijn (§7.1).
6. Adviseer over de loting van wie solo begint en daarna zelf een squad maakt (§9.1).
7. Stel de drie grenzen vast waarbij H1 beschrijvend wordt (§4.4): het minimumaantal gelote deelnemers, het verschil in uitstap en de scheve instroom via squadlinks.
8. Leg de weekomvang van de fraudesteekproef in de uitbreiding vast, en het minimum per kanaal (§7.1, §7.7).

### 4.1 De twee armen

| Onderdeel | Beloond | Niet beloond |
|---|---|---|
| Dagdoel, streak, squad, ranglijst | Ja | Ja |
| Belofte-aanbod op T − 6 en de standaardingang naar een squad **[U]** | Ja | Ja |
| Collectieve verenigingsprijs **[U]** | Ja | Ja |
| Punten per geverifieerde minuut | Ja | Nee |
| Doelbonus, als gewone bijschrijving in de tentamenperiodes | Ja | Nee |
| Catalogus | Ja | Nee |

De verdeling is **[B]**, behalve de regels met **[U]**.

- **Duur.** Van registratie tot en met J van de eigen kalender. Daarna krijgt iedereen punten en catalogus. **[U]** Lezing: niet met terugwerkende kracht.
- **Loting.** Per squad bij het aanmaken, solo per persoon. **[U]** De uitwerking staat in §9.
- **Geen andere individuele prijzen.** Tot en met J zijn er geen individuele prestatiechallenges met een prijs en geen beloning voor uitnodigen (lezing). Anders krijgt de niet-beloonde arm langs een omweg toch een individuele beloning.
- **Modus zonder punten.** Een beloonde deelnemer kan punten en catalogus zelf verbergen. Hij blijft in de beloonde arm.

### 4.2 Hypotheses

**H1 (primair)**

| Onderdeel | Inhoud |
|---|---|
| Formulering, ook voor de pitch | "Studenten met punten en catalogus halen tijdens de tentamenperiode vaker hun dagdoel dan studenten zonder." |
| Maat | Aandeel gebruikersdagen met een gehaald dagdoel, van registratie tot en met T (definities in §2) |
| Weging | Per deelnemer berekenen we één aandeel. Elke deelnemer telt even zwaar (lezing) |
| Toets | Op toewijzing (ITT), geclusterd op squad, tweezijdig, 5% |
| Eenheid | De squad, of de solo-gebruiker. Strata uit de loting (§9.1) in het model |
| Tentamendagen | Een dag waarop de student zijn dagdoel opschort, telt als niet gehaald. In een gevoeligheidsanalyse laten we die dagen weg |

**H2 (secundair, beschrijvend)**

| Onderdeel | Inhoud |
|---|---|
| Vraag | Komt de beloonde arm in juni vaker terug dan de niet-beloonde arm? |
| Maat | Aandeel met ≥ 1 sessiedag in J, per arm. Noemer: alle gelote deelnemers (lezing) |
| Rapportage | Verschil met 95%-interval. Er hangt geen besluit aan |

**Overig, beschrijvend:** focusminuten, D7 per arm, squad tegenover solo, reactivering van squads in J, gebruik in N en zelfgerapporteerde studietijd. De vergelijking van squad met solo meet vooral wie voor een squad kiest, niet wat een squad doet.

Alle andere vergelijkingen zijn verkennend, en zo noemen we ze ook.

### 4.3 Wat de toets kan zien

| Deelnemers | Kleinste verschil H1 (80% power) | Kleinste verschil H2 (80% power, basis 25%) |
|---|---|---|
| 300 | 9,4 procentpunt | 16 procentpunt |
| 550 | 7,0 procentpunt | 12 procentpunt |
| 800 | 5,8 procentpunt | 10 procentpunt |

**Aannames:** spreiding 0,25 per persoon, squads van vier, samenhang binnen squads 0,2 en 60% van de deelnemers in een squad. Ook het aantal van 300 tot 800 deelnemers is een aanname. De statisticus bevestigt de berekening.

Bij 150 deelnemers is het kleinste verschil voor H1 ca. 13 procentpunt (rekensom met dezelfde aannames).

De toets ziet dus alleen een fors effect. "Geen significant verschil" betekent niet dat belonen niets doet. Bij H2 zijn de verschillen zo groot dat we haar alleen beschrijven.

### 4.4 De beslistabel **[U]**

| Uitkomst H1 | Gevolg |
|---|---|
| **Beloond significant hoger** | De beloningslaag blijft. De pitch mag zeggen dat belonen in de tentamenperiode hielp, met grootte en interval, en alleen in deze woorden (lezing): "Studenten met punten en catalogus haalden in de weken tot en met de tentamens vaker hun dagdoel in de app" |
| **Beloond significant hoger, maar een controle spreekt dat tegen** (lezing) | De beloningslaag blijft. De pitch maakt geen effectclaim. Dit geldt als het verschil zonder verdachte en frauduleuze accounts niet meer significant is, of als de zelfgerapporteerde studietijd in de beloonde arm lager is |
| **Beloond significant lager** | De individuele beloningslaag gaat eruit |
| **Geen significant verschil** | De pitch claimt geen effect van belonen. De beloningslaag wordt niet uitgebreid |

**Wanneer de tabel niet geldt (lezing).** We rapporteren H1 dan alleen beschrijvend:

- de punten stoppen vóór T door de beschermingsregel (§8.3); we rapporteren dan tot dat moment;
- er zijn minder dan **[in te vullen door de statisticus]** gelote deelnemers;
- het verschil in uitstap tussen de armen is groter dan **[in te vullen door de statisticus]** (§8.1);
- de instroom via squadlinks verschilt tussen de armen meer dan **[in te vullen door de statisticus]** (§9.1).

### 4.5 Zwakke plekken: meetvervuiling en scheve instroom

De app meet hoe lang ze zichtbaar op het scherm stond. Ze meet niet of iemand studeert. Dat raakt de vergelijking.

- **Valse sessies.** De beloonde arm heeft een reden om een sessie te laten lopen zonder te studeren. Een hoger aandeel gehaalde dagdoelen kan dus deels meetvervuiling zijn.
- **Studeren zonder sessie.** Wie geen punten krijgt, heeft minder reden om de app te openen als hij studeert. Dan lijkt het verschil in studeren groter dan het is.
- **Een laag dagdoel.** Studenten kiezen hun dagdoel zelf. De beloonde arm kan een lager doel kiezen omdat elk gehaald doel een bonus geeft.
- **Kennis van de andere arm.** Verenigingsgenoten kunnen elkaars arm kennen en daarop reageren.
- **Scheve instroom.** Een squad heeft al een arm als nieuwe leden zich via haar link registreren. Een beloonde squad kan makkelijker leden werven, en andere leden. Dan zijn de armen niet meer vergelijkbaar.

Daarom rapporteren we naast H1 altijd:

1. H1 zonder accounts die de steekproef of de fraudewachtrij als verdacht of frauduleus aanmerkt. De steekproef ziet niet alle accounts, dus deze correctie is onvolledig;
2. zelfgerapporteerde studietijd per arm (§8.4);
3. het gekozen dagdoel per arm, en het aandeel sessiedagen, dat niet van het gekozen doel afhangt;
4. H1 met alleen deelnemers die zich niet via een squadlink registreerden: solo-gebruikers en squadmakers.

Wijzen deze cijfers een andere kant op dan H1, dan zeggen we dat in dezelfde alinea als de uitkomst. We schrijven nooit dat studenten meer *studeerden*, alleen dat ze vaker hun dagdoel haalden in de app.

## 5. Lanceringsbesluit (uiterlijk 3 mei 2027)

### 5.1 Maten en drempels

| Maat | Definitie | Drempel |
|---|---|---|
| Activatie | Accounts met een goedgekeurde sessie van ≥ 25 minuten binnen 24 uur na registratie, gedeeld door alle registraties van S tot en met T. De oefensessie telt niet | ≥ 60% |
| D7 | Aandeel van het go/no-go-cohort met ≥ 1 sessiedag op dag 6, 7 of 8 | **≥ 25%** |
| Geschatte fraude | Onafhankelijke steekproef van minstens 240 unieke accounts (§7.1) | **Bovengrens van het 95%-interval < 5%** |
| Kosten | Uitgaven tegen de posten in §5.4 | Binnen de posten |
| Deelnemersbescherming | Vergelijking tussen de armen en schadegrens (§8.3) | Geen regel geraakt |

### 5.2 Stopregels en besluit per uitkomst

| Uitkomst | Besluit |
|---|---|
| D7 < 15% | **Stopregel:** geen uitbreiding en geen tweede tranche |
| D7 tussen 15% en 25% | **Hoogstens één herhaling**, met een nieuw cohort in de vier weken vóór J, buiten het experiment (zie onder de tabel). Tot die uitslag is er geen uitbreiding (lezing). Haalt de herhaling geen 25%, dan is (d) niet gehaald: geen uitbreiding en geen tweede tranche |
| Bovengrens geschatte fraude ≥ 5% | Geen uitbreiding in het kanaal met de hoogste geschatte fraude. Of andere kanalen dan wel mogen uitbreiden: **[in te vullen door de founder]**. De steekproef per kanaal is klein, dus de volgorde van de kanalen is onzeker. De beloningen voor nieuwe gebruikers gaan omlaag tot native verificatie er is (voorstel: europlafonds en vrijgave halveren). Voor de deelnemers aan het experiment verandert niets |
| Activatie < 60% | Uitbreiding uitgesteld tot de onboarding is aangepast en een nieuw cohort ≥ 60% haalt |
| Kosten boven een post | Geen nieuwe catalogusitems zonder geboekte dekking. De vrijgave verlagen mag niet tijdens het experiment: dat verandert de behandeling midden in de meting |
| Schadesignalen in de beloonde arm te hoog | Punten en catalogus stoppen. De onderzoeker beoordeelt (§8.3) **[U]** |
| Schadegrens van 2% twee weken op rij overschreden | Geen uitbreiding tot de onderzoeker heeft geoordeeld (§8.3) **[B]** |

**De herhaling van D7 (lezing, behalve de vier weken vóór J).**

| | Groningen | Utrecht |
|---|---|---|
| D7 van het go/no-go-cohort bekend na | 25 maart | 8 april |
| De vier weken vóór J | 3 – 30 mei | 24 mei – 20 juni |
| Registratie herhalingscohort: de eerste tien dagen daarvan | 3 – 12 mei | 24 mei – 2 juni |
| D7 van het herhalingscohort bekend na | 20 mei | 10 juni |

De founder beslist direct na 8 april over de herhaling en wacht niet op het lanceringsbesluit. Zo blijven er ruim drie weken over om het product aan te passen. Dat gebeurt alleen voor nieuwe gebruikers, niet voor de deelnemers aan het experiment. Het herhalingscohort is geheel beloond, het go/no-go-cohort voor ongeveer de helft. We melden dat verschil bij de uitslag.

### 5.3 Commercieel criterium **[B]**

De founder meet dit criterium op **1 maart 2027** (de datum is **[U]**; dat hij één keer schuift is **[B]**). De reden: de pilot schuift en de gesprekken moeten nog beginnen. De eisen:

- ≥ 3 getekende intentieverklaringen van budgethouders;
- elke verklaring noemt ≥ €8 per seat per tentamenperiode, of ≥ €24 per seat per jaar, en ≥ 150 seats;
- minstens één verklaring komt van een betaler die niet afhangt van een aandringend bestuur;
- 10–15 budgethoudergesprekken zijn vastgelegd volgens de gespreksleidraad in het businessplan §7, elk met het moment waarop het budget wordt toegekend. Een gesprek zonder dat moment telt niet.

Een verklaring is **geldig** als ze getekend is en de minimumprijs en het minimumaantal seats noemt. Een verklaring onder die grenzen telt niet, ook niet voor de start (lezing).

| Geldige verklaringen op 1 maart | Gevolg |
|---|---|
| Nul | Geen pilot |
| Eén of twee | De pilot mag door. Er is geen aangetoonde betaler en geen tweede tranche |
| Drie of meer, maar geen onafhankelijke betaler of minder dan 10 vastgelegde gesprekken met toekenningsmoment | De pilot mag door. Het criterium en voorwaarde (b) zijn niet gehaald: geen tweede tranche (lezing) |
| Drie of meer, en aan alle eisen is voldaan | Het criterium is gehaald, en daarmee voorwaarde (b) |

Een tweede uitstel is er niet. De schuifregel (§3.5) geldt niet voor dit criterium.

### 5.4 Beloningsbudget, vrijgaveschema en schaarste

Het principe is **[B]**: één duidelijke collectieve prijs per vereniging en een kleine catalogus in de beloonde arm. De bedragen en regels zijn **[U]**.

| Post | Bedrag | Regel |
|---|---|---|
| Verenigingsprijs | €300 per vereniging per periode. Vijf verenigingen, twee periodes: **€3.000** | Elke vereniging die de drempel haalt, krijgt dezelfde prijs. Er is geen hoofdprijs voor de eerste plaats |
| Catalogus beloonde arm | €7 per actieve student per periode, plafond **€2.000** | Even royaal als het product dat we verkopen (berekening in het besluit §4) |
| **Totaal** | **€5.000** | |

**Verenigingsprijs.**

- De twee periodes zijn het voorjaar (T − 13 tot en met T) en juni (J, lezing).
- De drempel is een gemiddelde deelnamegraad van 25% (werkhypothese, challengevoorwaarden A6).
- De prijs is in natura en is voor de vereniging, niet voor een lid.
- Leden uit beide armen tellen op dezelfde manier mee: de score telt gehaalde dagdoelen, geen punten.
- De ranglijst blijft bestaan, zonder prijs voor de eerste plaats. Volgens het besluit vervalt daarmee de juridische vraag over de rangprijs. Een advocaat heeft dat niet bevestigd.
- De challengevoorwaarden noemen nog een hoogste drempelprijs van €75. Het juridische team past dat aan.
- Het budget is berekend op vijf verenigingen. Bij meer verenigingen stelt de founder vóór de vastlegging een nieuw budget vast **[in te vullen]**.

**Catalogus.** Uiterlijk 15 februari ligt de prijslijst vast, met per week het aantal vouchers per item, de puntenprijzen en het deel dat gereserveerd is voor accounts met een bevestigd instellingsadres **[in te vullen]**. Voor het schema gelden deze regels:

- Puntenprijzen en vrijgave veranderen niet tussen S en het einde van J.
- Niet-verzilverde vouchers blijven in dezelfde post beschikbaar.
- De catalogus toont per week de voorraad naast het aantal studenten dat mag verzilveren. In de onboarding staat dat de voorraad beperkt is.
- Beloningen voor het uitbreidingscohort en het herhalingscohort (lezing) komen uit de gratis laag. Die is begroot vanaf mei 2027. Ze hebben een eigen voorraad en kosten hoogstens €0,06 per wekelijks actieve gebruiker per week (**aanname**).
- Uit welke post de catalogus voor 16- en 17-jarigen komt, en die voor alle deelnemers na J, is niet besloten **[in te vullen door de founder]**.

**Waarde per punt.** We rekenen deze waarden uit bij de prijslijst en publiceren ze in de voorregistratie:

| Grootheid | Formule | Waarde |
|---|---|---|
| Budgetwaarde per punt | Catalogusbudget ÷ verwachte geverifieerde minuten in de beloonde arm | [in te vullen] |
| Focusuren per goedkoopste item | Puntenprijs ÷ 60, bij 1 punt per geverifieerde minuut | [in te vullen] |
| Gerechtigden zonder verzilvering, per week | Studenten die mochten verzilveren maar geen voorraad vonden, gedeeld door alle gerechtigden | Rapportage, geen drempel |

De eerste verzilvering kan pas na 300 geverifieerde minuten en een wachttijd van zeven dagen (spec §4.2). Wie laat instroomt, kan dus vóór T niets verzilveren. We rapporteren hoeveel beloonde deelnemers dat betreft.

## 6. Bedrijfsbesluit (5 – 15 juli 2027)

### 6.1 Voorwaarden voor de tweede tranche

De tweede tranche komt alleen vrij als (a) tot en met (d) gehaald zijn en geen stopregel geraakt is.

| | Voorwaarde | Meting |
|---|---|---|
| **(a) Opdracht** | Een getekende opdracht van ≥ €4.000 of ≥ 500 seats bij een onafhankelijke betaler, of twee getekende opdrachten. Vóór 1 mei 2027: **€360.000**. Tussen 1 mei en 1 september 2027: **€180.000**. Later of niet: geen tweede tranche | Getekend document met datum en opdrachtwaarde of seats |
| **(b) Intentieverklaringen** | Het commerciële criterium | §5.3 |
| **(c) Terugkeer in juni** | Minstens 25% van de voorjaarsactieven in de beloonde arm komt terug | Aandeel met ≥ 1 sessiedag in J. Voorjaarsactief: ≥ 2 sessiedagen in T − 13 tot en met T |
| **(d) D7** | ≥ 25% van het go/no-go-cohort, met hoogstens één herhaling tussen 15% en 25% | §5.1 en §5.2 |

**Stopregels.**

- D7 < 15%.
- Gebruik in N < 6%: het aandeel van het go/no-go-cohort met ≥ 1 sessiedag in N. Dit is de D30 buiten de tentamenweken; N ligt voor dit cohort op dag 26 tot en met 48.
- Deelnemersbescherming. Lezing: deze stopregel is geraakt als de punten door §8.3 zijn gestopt, of als de onderzoeker na de schadegrens "geen uitbreiding" oordeelt.

**Status tegenover de investeerder [I].** Twee eerdere voorwaarden vervallen in deze opzet: 20% gebruik buiten het seizoen, en een toets op nawerking die de omvang van de tranche bepaalde. De omvang hangt nu aan de datum van de opdracht. Dat verandert de afspraak met de investeerder. Zijn instemming staat niet in de stukken. Tot hij instemt, is deze tabel een voorstel en geen afspraak. Gebruik buiten de tentamens rapporteren we nog wel.

**Onzekerheid bij (c).** We verwachten 52, 96 of 140 voorjaarsactieven in de beloonde arm bij 300, 550 of 800 deelnemers (**aanname**: 35% is voorjaarsactief). Is de ware terugkeer precies 25%, dan is de uitkomst vrijwel een muntworp. Bij een ware terugkeer van 35% haalt de pilot de lat in 95% tot 100% van de gevallen.

De puntschatting beslist: 25% of hoger is gehaald, zonder naar boven af te ronden. Het 95%-interval is toelichting (lezing). Bij weinig voorjaarsactieven kan één student de uitkomst bepalen. Daarom leggen we de investeerder een minimumaantal voor, en wat er gebeurt als het aantal lager is: **[in te vullen] [I]**.

**Wat (c) niet zegt.** Voorwaarde (c) meet terugkeer mét punten, mét een verenigingsprijs en in een nieuwe tentamenperiode. Ze toont niet dat de beloning de terugkeer veroorzaakte en ook niet dat gedrag blijft zonder beloning. We rapporteren de terugkeer ook apart voor deelnemers zonder vereniging.

**Volgorde.** Vóór 1 mei heeft een betaler hoogstens de eerste voorjaarscijfers en geen junicijfers. Een opdracht tussen 1 mei en 1 september is daardoor waarschijnlijker dan een vroege. Is (a) bij het bedrijfsbesluit nog open, dan legt de founder vast of (b), (c) en (d) gehaald zijn. De tranche volgt pas als er uiterlijk 1 september een opdracht is (lezing).

**Native bouw [U].** Bij €360.000 eerst Android UsageStats, daarna iOS. Bij €180.000 alleen Android UsageStats.

### 6.2 Overige vooraf vastgelegde regels

| Onderwerp | Regel |
|---|---|
| Actieve seat | Een seat met ≥ 2 sessiedagen per week in de tentamenperiode. Dezelfde definitie in dashboard, contract en dit document |
| Reactivering van squads | Aandeel squads met ≥ 2 actieve leden in J, onder de squads die in T − 13 tot en met T ≥ 2 actieve leden hadden. Beschrijvend |
| Interesse in Plus | Toont minder dan 5% van het go/no-go-cohort met een sessiedag in N interesse in de betaalde versie, dan verdwijnt Plus als inkomstenbron uit de pitch |
| Gesprek met Hold | De founder vraagt een oud-medewerker of founder van Hold waarom instellingen niet betaalden. Of dit gesprek in november 2026 is gevoerd, is niet bekend. Verandert de uitkomst iets aan (a) of (b), dan komt dat vóór de vastlegging in het wijzigingslog **[in te vullen door de founder]** |

## 7. Fraude

De fraudesignalen in dit hoofdstuk heten in de spec (§6.3) H1 tot en met H12. Ze hebben niets te maken met de hypotheses H1 en H2. We schrijven hier daarom "signaal H12".

### 7.1 Onafhankelijke steekproef

| Onderdeel | Inhoud |
|---|---|
| Omvang **[B]** | Minstens **240 unieke accounts** tot het lanceringsbesluit: ongeveer 40 per week, of alle accounts als er minder zijn. De controle van prijswinnaars (§7.3) komt daarbovenop |
| Omvang na het lanceringsbesluit | **[in te vullen door de statisticus]** accounts per week, zolang de uitbreiding loopt (lezing) |
| Grens | De bovengrens van het 95%-interval blijft onder 5%. Dat betekent hoogstens 5 frauduleuze accounts op 240 |
| Trekking | Elke maandag, willekeurig uit de accounts met ≥ 1 voltooide sessie in de afgelopen week die nog niet zijn gecontroleerd. Gestratificeerd per vereniging, met "geen vereniging" en later het uitbreidingscohort als eigen stratum. De trekking gebruikt de seed (§9.2) en het weeknummer, zodat ze na te rekenen is |
| Uitvoering | De pilotbeheerder, met de founder als tweede beoordelaar. De pilotbeheerder is geen lid van een deelnemende vereniging, geen ambassadeur en geen deelnemer. Heeft hij bij een account een persoonlijk belang, dan meldt hij dat en gaat het account naar de tweede beoordelaar |
| Lichte controle | (1) Bevestigd instellingsadres of mobiel nummer; (2) nummertype; (3) sessiepatroon: tijden, duur, late claims, toestel en signaal H12; (4) kort contact met de vraag om squad of vereniging te bevestigen |
| Contact | Heeft het account een bevestigd instellingsadres, dan bevestigt de student dat adres opnieuw met een code. We vergelijken alleen de versleutelde vingerafdruk (§7.8). Anders gaat het contact via het accountadres |
| Schatting | Aandeel "frauduleus", en apart "frauduleus of verdacht", met 95%-interval, gewogen naar strata. Per week, cumulatief en per arm. Het uitbreidingscohort apart |
| Gevolg voor de student | De steekproef zelf verandert niets aan punten. Een oordeel "verdacht" of "frauduleus" gaat naar de fraudewachtrij, met recht op beroep (spec §6.4–6.5) |

Is de werkelijke fraude 1%, dan haalt de pilot de grens in 97% van de gevallen. Bij 2% is dat 65%, bij 3% nog 27%. De lichte controle mist een deel van de fraude. We rapporteren de schatting daarom als ondergrens, naast de uitkomst van de red-teamdag.

### 7.2 Criteria per oordeel

Voorstel; de founder bevestigt na de red-teamdag. Een mens oordeelt en legt een redencode vast.

| Oordeel | Criteria |
|---|---|
| **Geen aanwijzing** | Het anker is bevestigd of het contact bevestigt squad of vereniging, en geen van de criteria hieronder geldt |
| **Verdacht** (één criterium is genoeg) | Geen anker én geen reactie op het contact binnen 7 dagen. Een open signaal H2, H7, H9, H10, H11 of H12 in die week. Een sterk afwijkend sessiepatroon zonder verklaring: 's nachts (H6) of veel late claims (H9). Een geweigerde poging om een instellingsadres te bevestigen dat al bij een ander account hoort |
| **Frauduleus** | Een bevestigde blokkade, of minstens twee van deze: telefoonnummer gedeeld met een ander account; signaal H12 samen met een account dat al frauduleus is; het contact ontkent lidmaatschap van de opgegeven squad of vereniging; het toestel van de sessies wijkt af van dat bij registratie en inloggen; de herbevestiging geeft een ander instellingsadres |

Een **anker** is een bevestigd instellingsadres of een geverifieerd mobiel nummer.

### 7.3 Prijscontrole

Voor elke vereniging die de drempel haalt, trekken we 20 leden die meetelden in de score, of allemaal bij minder dan 20. Ze krijgen de lichte controle uit §7.1 plus twee stappen:

1. **Toestelvergelijking.** We vergelijken het toestel en het soort browser van de sessies in de prijsperiode met die van registratie en inloggen.
2. **Oefensessie.** Het lid start vanaf zijn eigen telefoon één sessie van één minuut. Die telt alleen als controle.

Wie in de prijscontrole niet reageert, telt niet mee in de score van de vereniging. In de wekelijkse steekproef verandert niet reageren niets aan punten of score. De uitslag is pas definitief na deze controle, in het voorjaar én in juni.

### 7.4 Steekproef vóór een ambassadeursuitbetaling

Vóór elke uitbetaling controleert de pilotbeheerder per ambassadeur vijf meegetelde accounts, of allemaal bij minder dan vijf. Een account met oordeel "verdacht" of "frauduleus" telt niet mee voor de vergoeding. Er is geen uitbetaling zonder uniek instellingsanker (§7.8), zonder fiscale route of zonder getekende overeenkomst. Deze steekproef telt niet mee in de schatting van §7.1.

### 7.5 Red-teamdag (uiterlijk 15 februari 2027) **[U]**

Twee mensen proberen op één dag de testomgeving te misleiden, met de instellingen van de pilot:

- tien accounts door de inverdienperiode en één verenigingsweek krijgen met een geautomatiseerde browser, een hotspot en e-mailaliassen;
- zes echte accounts op één laptop op eduroam laten lopen, één keer tegelijk gestart en één keer om de drie minuten;
- tien accounts met één instellingsadres bevestigen.

Per account leggen we vast wat lukte, welk signaal het zag en hoeveel tijd het kostte. **Uitkomst: [in te vullen na de red-teamdag].**

### 7.6 Drempels voor campus, mobiel netwerk en signaal H12

Adressen van een campusnetwerk of een gedeeld mobiel netwerk tellen bij signaal H2, H7 en H10 mee met een hogere drempel. Signaal H12 telt accounts met sessies die tegelijk lopen vanaf hetzelfde netwerk en hetzelfde soort toestel, gemeten over de hele sessieduur. Werkhypothese: minstens 3 accounts met minstens 40 minuten overlap op minstens 2 dagen per week, met computers apart geteld. Signaal H12 geldt ook op campusnetwerken.

**Drempels: [in te vullen na de red-teamdag, vóór de codebevriezing].** De toets op testdata: twintig eerlijke studenten in één universiteitsbibliotheek geven geen signaal. De scenario's uit §7.5 met zes accounts op één laptop en tien accounts achter één hotspot geven dat wel.

### 7.7 Eén fraudegrens

In de pilot en in de uitbreiding geldt dezelfde grens: de bovengrens van het 95%-interval ligt onder 5%. In de uitbreiding stopt een kanaal zodra de bovengrens voor dat kanaal 5% of meer is.

**Minimum per kanaal (lezing).** De kanaalregel geldt pas vanaf **[in te vullen door de statisticus, minstens 72]** gecontroleerde accounts in dat kanaal. Ook zonder één frauduleus account komt de bovengrens pas vanaf 72 accounts onder 5% (rekensom). Met een lager minimum zou elk nieuw kanaal meteen stoppen. Tot het minimum is bereikt:

- geldt de grens voor alle gecontroleerde accounts van pilot en uitbreiding samen;
- krijgt het kanaal hoogstens **[in te vullen door de founder]** nieuwe accounts.

### 7.8 Instellingsanker uniek per adres

Eén instellingsadres kan maar één account bevestigen. We bewaren het domein en een versleutelde vingerafdruk (HMAC) van het adres, niet het adres zelf. Dit werkt vóór de eerste start (lezing: uiterlijk bij de codebevriezing). Bij verwijdering van het account wissen we de vingerafdruk. Na een bevestigde blokkade bewaren we die 2 jaar (voorstel juridisch team). De grondslag staat in de DPIA: gerechtvaardigd belang, fraudebestrijding.

## 8. Deelnemersbescherming

### 8.1 Geïnformeerde deelname

De onboarding legt vóór het akkoord uit **[U]**:

- dat de pilot een onderzoek is en dat het lot bepaalt of je punten en catalogus krijgt;
- wat er in beide groepen gelijk is: dagdoel, streak, squad, ranglijst, Belofte en verenigingsprijs;
- de datum waarop iedereen punten en catalogus krijgt: de dag na J van je kalender;
- dat je de groep van de squad krijgt als je je via een squadlink registreert (lezing);
- dat je groep bij jou hoort, ook als je van squad wisselt;
- dat de voorraad in de catalogus beperkt is;
- dat we punten en catalogus kunnen stoppen of later laten beginnen als de onderzoeker risico's voor deelnemers ziet (lezing);
- wat we meten, waarvoor, en hoe je uitstapt.

Na de registratie ziet de deelnemer in welke groep hij zit.

**Uitstappen.** **[U]** Een deelnemer kan altijd uit het onderzoek stappen, in zijn profiel en zonder nadeel. Hij verliest geen punten die hij al had. Uitstappen geeft niet eerder punten: wie niet beloond is, krijgt punten op dezelfde datum als de rest van zijn groep. Anders zouden vooral niet-beloonde deelnemers uitstappen en trekt dat de vergelijking scheef. De founder legt deze regel voor aan de advocaat.

Vanaf de afmelding gebruiken we de gegevens niet meer voor het onderzoek. Wie bezwaar maakt op grond van artikel 21 AVG, kan dat altijd doen. We rapporteren de uitstap per arm. Is het verschil groter dan de grens in §4.4, dan is H1 beschrijvend. In een gevoeligheidsanalyse tellen uitstappers vanaf hun afmelding als "dagdoel niet gehaald"; daarvoor is alleen het feit van de afmelding nodig.

### 8.2 Minderjarigen

16- en 17-jarigen loten niet mee. Ze zijn beloond, met de leeftijdsregels van de catalogus. **[U]** Hun live aanwezigheid in de squad staat standaard uit en ze spelen alleen duels binnen de eigen squad.

De wekelijkse vragen gaan voor hen alleen over **studietijd en afleiding**, niet over stress en ervaren druk. **[U]** Of zij zelf toestemming kunnen geven voor welzijnsvragen, is vraag 9a aan de advocaat. Er staat geen antwoord in de stukken. Of dezelfde beperking geldt voor de vragenlijsten op de vaste momenten, besluit de founder vóór de vastlegging (§11). Tot dat besluit krijgen 16- en 17-jarigen ook daar geen welzijnsvragen (lezing).

### 8.3 Schadesignalen en grenzen

| Code | Signaal (werkhypothese) | Reactie |
|---|---|---|
| **S1** | Sessies gestart tussen 01:00 en 04:00 op ≥ 3 nachten binnen 7 dagen | Rustig bericht met de studentenpsycholoog en studentendecaan van de eigen instelling. Geen sanctie |
| **S2** | Meer dan 360 geverifieerde minuten per dag op ≥ 3 dagen binnen 7 dagen | Idem |
| **S3** | Na een gebroken squadstreak van ≥ 7 dagen geen voltooide sessie in de 7 dagen erna, terwijl de student in de 7 dagen ervoor op ≥ 5 dagen een sessie deed | Idem |
| **S4** | Supportbericht met het label "welzijn" | Persoonlijk antwoord van een teamlid, met hulpbronnen |

Een student krijgt hoogstens één bericht per signaal per 14 dagen. Het bericht hangt niet van de arm af. S1 tot en met S3 zijn profilering zonder rechtsgevolg en staan met een belangenafweging in de DPIA. Het label bij S4 behandelen we als gezondheidsgegeven.

**Schadegrens [B].** Elke week delen we het aantal gebruikers met ≥ 1 signaal door het aantal gebruikers met ≥ 1 goedgekeurde sessie. Dat doen we over alle gebruikers samen: beide armen, 16- en 17-jarigen, het uitbreidingscohort en een eventueel herhalingscohort (lezing). We rapporteren elke groep ook apart, zodat een grote groep geen signalen in een kleine groep verbergt.

| Situatie | Gevolg |
|---|---|
| Eén week ≥ 2% | De onderzoeker kijkt. De uitbreiding loopt door |
| Twee weken op rij ≥ 2% | De uitbreiding is geblokkeerd tot de onderzoeker heeft geoordeeld |

De grens geldt ook tijdens de uitbreiding. De reden voor twee weken: bij 200 wekelijks actieven en 1% normaal voorkomen daalt de kans op een vals alarm in zes weken van 60% naar 9%. Bij 100 actieven is die laatste kans 27%. De 2% is een werkhypothese. De onderzoeker bepaalt vóór de start welk aandeel in tentamenweken normaal is **[methode in te vullen door de onderzoeker]**.

**Vergelijking tussen de armen [U].**

| Onderdeel | Regel |
|---|---|
| Maat | Aandeel wekelijks actieven met ≥ 1 signaal, beloond tegenover niet beloond (lezing: aandelen, geen aantallen) |
| Criterium | Twee weken op rij is het aandeel in de beloonde arm meer dan twee keer zo groot |
| Minimum | Minstens 40 actieven per arm in beide weken |
| Toetsmoment | Elke maandag vanaf week 2, tot en met J van de laatste kalender (lezing) |
| Correctie voor herhaald kijken | [in te vullen door de statisticus] |
| Gevolg | Punten en catalogus stoppen. De onderzoeker beoordeelt |
| Voor wie (lezing) | Voor iedereen met punten, ook 16- en 17-jarigen en het uitbreidings- en herhalingscohort. Al verdiende punten blijven staan |
| Start van punten na J (lezing) | Wacht op het oordeel van de onderzoeker |

**Beoordeling door de onderzoeker** (criteria: voorstel, de onderzoeker stelt ze vast): de trend over minstens twee weken; de verdeling per arm en per kalender; elke code apart; of de stijging samenvalt met tentamenweken; en of het om dezelfde personen gaat. De onderzoeker legt de uitkomst schriftelijk vast: doorgaan, doorgaan met een maatregel, of geen uitbreiding.

### 8.4 Vragenlijsten

De vragenlijsten zijn kort. Deelnemers kunnen elke vraag overslaan en krijgen er geen punten voor, zodat antwoorden niet van de arm afhangt. De onderzoeker kiest het welzijnsinstrument en de items **[in te vullen]**.

| Moment **[U]** | Inhoud |
|---|---|
| Instroom | Welzijn (18+), studietijd, telefoonafleiding, gebruik van Forest of Opal |
| Wekelijks, vanaf de tweede week tot en met J (lezing) | 18+: stress en ervaren druk. 16 en 17 jaar: studietijd en afleiding |
| Na T, in T + 1 tot en met T + 7 (lezing) | Welzijn (18+), studietijd, afleiding, studeren zonder Rewarded, en hoe het was om wel of geen punten te krijgen |
| Na J, in de zeven dagen erna (lezing) | Dezelfde vragen als na T |

De studietijd en de vraag naar studeren zonder Rewarded hebben we nodig om H1 te lezen (§4.5). Zelfrapportage bewijst geen studietijd: de arm kan ook het antwoord beïnvloeden. We rapporteren de respons per arm.

Aan de vragen over stress en ervaren druk hangt geen stopregel. De onderzoeker ziet de antwoorden wekelijks per arm en betrekt ze bij zijn oordeel (§8.3) (lezing).

De welzijnsvragen kunnen gezondheidsgegevens zijn (artikel 9 AVG). Ze staan daarom achter een aparte toestemmingsvraag. Wie die niet geeft, krijgt de overige vragen. De grondslag is voorlopig, tot de advocaat vraag 9 heeft beantwoord.

### 8.5 Overige maatregelen

- Een student kan op een tentamendag zijn dagdoel opschorten zonder zijn streak te verliezen.
- Punten stoppen bij 300 geverifieerde minuten per dag. Het dagdoel is hoogstens 120 minuten.
- Een sessie die tussen 01:00 en 04:00 start, telt, maar geeft geen doelbonus.
- Buiten de tentamenperiodes krijgt een stilgevallen squad geen aansporing om te herstellen.
- We maken geen reclame die op schaamte speelt.
- Lichte ethische toets via een partneruniversiteit: **[status in te vullen]**.

## 9. Toewijzing en randomisatie

### 9.1 De loting **[U]**

| Onderdeel | Regel |
|---|---|
| Factor | Eén: beloond of niet beloond, 50/50 |
| Eenheid | Een squad loot bij het aanmaken. Een solo-gebruiker loot bij registratie. Wie zich via een squadlink registreert, krijgt de arm van die squad (lezing) |
| Blokken en strata | Blokken van vier, per vereniging × instroomkanaal |
| Wisselen | Wie van squad wisselt, houdt zijn arm. Dat geldt ook als squads samengaan (lezing) |
| Wie niet meeloot | 16- en 17-jarigen, het uitbreidingscohort en het herhalingscohort: altijd beloond, ook in een niet-beloonde squad |
| Analyse | Altijd op de eerst toegewezen arm |

**Nog niet geregeld.** Wie zich solo registreert, heeft al een arm als hij daarna een squad maakt. Het besluit laat de squad opnieuw loten en laat de maker zijn arm houden. Dan kan een squad vanaf dag één gemengd zijn. De founder kiest met de statisticus vóór de codebevriezing: de squad neemt de arm van de maker over, of gemengde squads blijven toegestaan **[in te vullen]**.

We rapporteren het aandeel gemengde squads, en H1 ook zonder die squads.

**Instroom via squadlinks (lezing).** De uitnodiging en de registratie tonen niet in welke arm een squad zit. De nieuwe deelnemer ziet zijn arm pas na zijn registratie. Een squadgenoot kan het hem wel vertellen. Daarom tellen we per arm hoeveel deelnemers via een squadlink binnenkomen. Is het verschil groter dan de grens in §4.4, dan is H1 beschrijvend. Een bestaande deelnemer die van squad wisselt, houdt zijn arm; dat ziet hij vóór hij wisselt.

### 9.2 Seedprocedure

1. Uiterlijk 1 maart 2027 (lezing) maakt de founder een seed van 32 willekeurige bytes op een apart toestel, in het bijzijn van een tweede persoon.
2. De SHA-256-hash van de seed komt hier: **[in te vullen]**. De seed zelf staat in de geheimenmap van de server, niet in de repository.
3. De toewijzing is deterministisch: `arm = f(HMAC-SHA256(seed, factor ‖ stratum ‖ bloknummer))`. Elk blok heeft twee plekken beloond en twee plekken niet beloond, in willekeurige volgorde.
4. Na het bedrijfsbesluit publiceren we de seed, zodat een derde de loting kan narekenen.

### 9.3 Codebevriezing, review en A/A-controle

**Wat er nog gebouwd moet worden** (stand 28 december 2026): een werkende mailer in productie, de vragenlijst, de loting beloond of niet beloond, de schermen voor de arm zonder punten, het junivenster in de kalender en de A/A-controle op deze opzet. Zonder mailer kan niemand inloggen. Er bestaat een instelling `no_points_mode` waar de arm zonder punten op kan voortbouwen. Die instelling verbergt punten nu alleen, terwijl ze in het grootboek doorlopen (spec §4.10). In de niet-beloonde arm mogen er geen punten worden geboekt (lezing).

**Bevriezing en review.** Uiterlijk 1 maart bevriezen we de code voor toewijzing, kalender, grootboek, dagafsluiting en KPI-query's. **[U]** Een onafhankelijke reviewer leest die code **[naam in te vullen]**. De reviewer controleert ook dat alle data uit de kalender per vereniging komen en niet vast in de code staan. Alleen de standaardkalender heeft vaste data.

**A/A-controle.** Daarna draaien we een A/A-controle op de bevroren code en de echte KPI-query's, met een andere testseed. Het gesimuleerde cohort heeft 800 fictieve gebruikers (werkhypothese) op beide pilotkalenders en de standaardkalender. We controleren:

- de verdeling over de armen per stratum;
- dat geen 16- of 17-jarige en niemand uit het uitbreidings- of herhalingscohort in de loting zit;
- dat registratie vóór S en na T niet lukt, ook niet voor iemand zonder vereniging (§2);
- dat de niet-beloonde arm geen punten, bonus of catalogus krijgt tot en met J, en wel vanaf de dag erna;
- dat een squadwissel of uitstap de arm niet verandert;
- dat de uitnodiging en de registratie de arm van een squad niet tonen;
- dat S, T, N en J per kalender kloppen, met de hand nagerekend;
- dat voorjaarsactieven, D7, gebruik in N en terugkeer in J kloppen met de definities in dit document;
- dat er geen significant verschil is op een maat waar geen verschil kan zijn.

Een wijziging aan de bevroren code vraagt een nieuwe review en een nieuwe A/A-controle. **Uitkomst: [in te vullen].**

## 10. Rapportage

- **Volgorde.** Eerst H1 met effect en 95%-interval, direct gevolgd door de controles uit §4.5. Daarna H2, (c), D7 en de beschrijvende maten.
- **Uitsplitsing.** Per arm, kalender, vereniging en instroomkanaal. Minstens één vereniging waarvan het bestuur niet zelf om de challenge vroeg, dient als referentie.
- **Zonder verdachte accounts.** Activatie, D7, gebruik in N, (c) en H2 rapporteren we ook zonder verdachte en frauduleuze accounts. De drempels gelden voor het cijfer met alle accounts (lezing).
- **Kalendertijd.** Retentie staat er ook op kalendertijd, naast D7 en het gebruik in N.
- **Uitstap en wissels.** Uitstap uit het onderzoek, squadwissels, gemengde squads en instroom via squadlinks, per arm.
- **Modus zonder punten.** Het aandeel beloonde deelnemers dat deze modus kiest (§4.1).
- **Deelnamegraad per vereniging.** Leden met ≥ 2 sessiedagen per week, gedeeld door het externe ledental, in de laatste tentamenweek van het voorjaar en in J. Dit is een andere maat dan de score op de ranglijst. Die telt leden met een anker die op ≥ 3 dagen per week hun dagdoel haalden (challengevoorwaarden A4). Rewarded vraagt het ledental zelf op bij een externe bron.
- **Schade.** Signalen per code en per arm, en de wekelijkse vragen per arm.
- **Beloning.** Kosten per post en gerechtigden zonder verzilvering, per week.
- **Groei.** Nieuwe gebruikers per bestaande gebruiker, alleen uit uitnodigingen tussen studenten. Squads met ≥ 2 actieve leden in week 4 en week 8.
- **Niet meegeteld.** Teamaccounts en afgekeurde sessies.
- **Woordkeus.** Voor instellingen en besturen heet de tijd "focustijd die telde (Rewarded zichtbaar op het scherm)", met het verificatieniveau bij elk cijfer. De rapportage noemt terugkeer in juni nooit "blijvend gedrag".

Een **onafhankelijke analist** voert de analyse uit: een onderzoeker die niet naar uitkomst wordt betaald en geen belang heeft bij het slagen van de pilot **[naam in te vullen, uiterlijk 1 maart]**. De analist krijgt pas na de vastlegging van dit document toegang tot uitkomstdata.

**Wie ziet wat, en wanneer (lezing).** Het experiment loopt tot en met J. Bekende uitkomsten kunnen het gedrag in juni beïnvloeden, en dus ook (c).

- De analist berekent H1 op **[in te vullen door de founder: datum na 18 april]**. De uitkomst gaat naar **[in te vullen door de founder]**.
- Tot die datum ziet het team geen uitkomsten per arm, ook niet voor D7. Het lanceringsbesluit gebruikt cijfers over beide armen samen.
- Schadecijfers en vragenlijstantwoorden per arm gaan tijdens het experiment alleen naar de onderzoeker. Raakt een grens uit §8.3, dan meldt hij dat aan de founder.
- Tot en met J van de laatste kalender krijgen betalers en deelnemers geen uitkomsten per arm. Een betaler ziet dan alleen cijfers over beide armen samen, zoals activatie, D7 en deelnamegraad per vereniging.

## 11. Open punten vóór de vastlegging

Data volgen de termijnen in het besluit §2. Waar het besluit een punt niet noemt, is de datum een lezing.

| # | Punt | Eigenaar | Uiterlijk |
|---|---|---|---|
| 1 | Kalenders per faculteit en de standaardkalender bevestigen op de primaire pagina's (§3.2) | Founder | 1 februari |
| 2 | Offertes van advocaat en reviewer; minimum eigen middelen (§3.3) | Founder | 1 februari |
| 3 | Alle onderdelen met **[U]** en "lezing" bevestigen of veranderen | Founder | 1 maart |
| 4 | Instemming vragen voor de voorwaarden met **[I]**, ook het minimumaantal bij (c) (§6.1) | Founder, investeerder | 1 maart |
| 5 | Opdracht aan de statisticus uitvoeren (§4.0) | Statisticus | 15 februari |
| 6 | Prijslijst, vrijgaveschema en waarde per punt; budget bij meer dan vijf verenigingen; post voor 16- en 17-jarigen en voor de periode na J (§5.4) | Founder | 15 februari |
| 7 | Red-teamdag; daarna criteria per oordeel en drempels vaststellen (§7.2, §7.5, §7.6) | Founder, productteam | 15 februari |
| 8 | Mailer, vragenlijst, loting en arm zonder punten bouwen; toesteltest (§9.3) | Productteam | 15 februari |
| 9 | Loting van solo-gebruikers die een squad maken (§9.1) | Founder, statisticus | 15 februari |
| 10 | Doelbonusperiode, junivenster als prijsperiode en geen terugwerkende kracht na J (§3.1, §4.1) | Founder | 15 februari |
| 11 | Advies over de loting, de uitstapregel, de verenigingsprijs van €300 en de vragen 9a en 9e (§5.4, §8.1, §8.2) | Founder, advocaat | 1 maart |
| 12 | Welzijnsvragen op de vaste momenten voor 16- en 17-jarigen (§8.2) | Founder | 1 maart |
| 13 | Welzijnsinstrument, normaal niveau van de schadesignalen en beoordelingscriteria (§8.3, §8.4) | Onderzoeker | 1 maart |
| 14 | DPIA aanpassen aan deze opzet en ondertekenen, met een nieuwe bewaartermijn voor ruwe events, schadesignalen en vragenlijsten (§3.3) | Founder | 1 maart |
| 15 | Rechtspersoon; ≥ 5 schriftelijke toezeggingen van verenigingen (§3.3) | Founder | 1 maart |
| 16 | Namen van de onderzoeker, statisticus, analist, reviewer en pilotbeheerder (§4.0, §7.1, §8.3, §9.3, §10) | Founder | 1 februari; analist en pilotbeheerder 1 maart |
| 17 | Codebevriezing, review, seed en A/A-controle (§9) | Productteam, reviewer, founder | 1 maart |
| 18 | Gesprek met Hold en het gevolg voor (a) en (b) (§6.2) | Founder | 1 maart |
| 19 | Status van de ethische toets (§8.5) | Founder | 1 maart |
| 20 | Registratieregel vóór S en na T (§2); uitbreiding in andere kanalen als de fraudegrens geraakt is (§5.2); plafond per nieuw kanaal (§7.7) | Founder, statisticus | 15 februari |
| 21 | Datum van de H1-analyse en wie de uitkomst krijgt (§10) | Founder, analist | 1 maart |
| 22 | Dit document extern vastleggen met een tijdstempel; kopie aan de investeerder (kop) | Founder | Vóór de eerste registratie |
| 23 | Spec, architectuur, UX-ontwerp en juridische concepten aanpassen aan deze opzet | Productteam, juridisch team | 1 maart |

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

**Voorjaarspilot, 28 december 2026.** Volledig herschreven volgens `docs/pilot/besluit-voorjaarspilot.md`. Bij verschil met oudere entries geldt de tekst hierboven.

- **Kalender:** start op 8 of 22 maart 2027 in plaats van december of januari; regel met S, T, N en J; terugkeer gemeten in juni; nieuwe schuifregel en termijnen (§3).
- **Experiment:** één factor, met of zonder punten en catalogus, met H1 (dagdoelen) en H2 (terugkeer, beschrijvend), een beslistabel, grenzen waarbij H1 beschrijvend wordt, en de zwakke plekken meetvervuiling en scheve instroom (§4). Vervallen: arm B, Belofte vroeg of laat, rustperiode en steigertoets (H3a, H3b), squadprompt als experiment.
- **Tranche 2:** voorwaarden (a)–(d); de omvang hangt aan de datum van de opdracht. Vraagt instemming van de investeerder (§6.1).
- **Commercieel criterium:** één keer verschoven, van 19 januari naar 1 maart 2027; inhoud gelijk; geen poort in de schuifregel (§3.3, §5.3).
- **Beloningen:** €5.000 in totaal, €300 per vereniging per periode zonder hoofdprijs, en een catalogus van hoogstens €2.000 (§5.4).
- **Bescherming en fraude:** blokkade pas na twee weken boven 2%, een vergelijking tussen de armen, en minstens 240 gecontroleerde accounts (§7.1, §8.3).
- **Registratie en geheimhouding:** registratie alleen van S tot en met T; geen uitkomsten per arm voor het team vóór de H1-analyse (§2, §10).
- **Open punten:** nieuwe lijst met eigenaar en datum (§11).
