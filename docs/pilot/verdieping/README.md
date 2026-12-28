# Verdieping: kan deze pilot de vragen beantwoorden waar het geld aan hangt?

*28 december 2026. De founder keurde het voorstel in §4 dezelfde dag goed. De geldende uitwerking staat in `docs/pilot/besluit-voorjaarspilot.md`; bij verschil geldt dat besluit. Hieronder staat de analyse zoals ze was toen er nog gekozen moest worden. Rekenwerk: `besluitregels.py`, uitvoer in `uitkomst.txt`.*

## Conclusie

1. **De pilot kan niet op 4 januari starten**, en dat was de laatste startdatum in de schuifregel. In de stand van deze repository kan een student in productie niet eens inloggen.
2. **De steigertoets is te klein voor het besluit dat eraan hangt.** Is de steigerhypothese waar, dan herkent de toets haar in 9% tot 34% van de gevallen. Toch bepaalt de uitkomst of tranche 2 €360.000 of €180.000 wordt.
3. **De belangrijkste vraag wordt niet getoetst**: doet belonen iets, vergeleken met niet belonen? Geen enkele arm heeft tijdens de tentamenperiode geen beloning.
4. **Het financierbare punt ligt ver onder break-even.** 2.500 seats dekken ongeveer 27% van de kosten in het zuinigste scenario.

Voorstel: verplaats de pilot naar de tentamens in het voorjaar, maak hem eenvoudiger, en gebruik januari en februari om te toetsen of iemand betaalt. Voor die gesprekken is de app niet nodig.

## 1. Waarom 4 januari niet haalbaar is

De startdata 2 en 9 december zijn voorbij. Voor de januarivariant (voorregistratie §3.5) moeten alle poorten dicht zijn. In de repository, laatst bijgewerkt op 6 november:

| Poort of voorwaarde | Stand in de repository |
|---|---|
| Inloggen in productie | Kan niet: inloggen loopt via een mailcode, en de productieserver gebruikt een mailer die altijd een fout geeft (`apps/api/src/platform/system.ts:45`) |
| Welzijnsmeting en stopregel arm B | `/surveys/*` is niet gebouwd; criterium 1 van de stopregel is dus niet te meten |
| Voorregistratie vastgelegd | 52 open invulkaders, waaronder alle tentamenkalenders, de reviewer, de analist en de grenzen van de statisticus |
| Toesteltest | Niet gedaan op iPhone en Android |

Wat buiten de repository is gebeurd (DPIA, advocaat, rechtspersoon, toezeggingen van verenigingen), is hier niet zichtbaar. Ook als dat allemaal rond is, blijven de eerste drie punten staan.

## 2. Wat de beslisregels opleveren

### Steigertoets (H3b)

"Steiger ondersteund" vraagt twee dingen tegelijk: de rustarm blijft in april binnen 10 procentpunt, en in de eerste twee weken na de tentamens is een verschil aantoonbaar. Dat tweede moet blijken in de rustigste weken van het jaar.

| Wat er werkelijk aan de hand is | 300 deelnemers | 550 | 800 |
|---|---|---|---|
| Steiger is waar → uitkomst "steiger ondersteund" | 9% | 21% | 34% |
| Steiger is waar → "onbeslist" | 86% | 73% | 61% |
| Punten doen niets → "onbeslist" | 92% | 91% | 91% |

*Aannames: 25% keert in april terug, 15% is na de tentamens nog actief, zonder punten daalt dat met 30%, 60% zit in een squad van vier, samenhang binnen squads 0,2. Er zijn ongeveer 2.400 deelnemers nodig voor 80% kans op herkenning.*

De uitkomst hangt sterk af van hoeveel studenten na de tentamens actief blijven. Is dat 45% in plaats van 15%, dan stijgt de kans bij 800 deelnemers van ongeveer een derde naar 72%. Het eigen model van het businessplan rekent buiten de tentamens juist met 8% actieve seats.

Gevolg: €180.000 is bij deze opzet de verwachte uitkomst, ook als het product doet wat het belooft. Een investeerder die dit narekent, leest de volle tranche als een kleine kans.

### De andere grenzen

- **Fraude.** De bovengrens van het interval moet onder 5% blijven. Met drie weken steekproef (90 accounts) mag er geen enkele fraudeur in zitten. Is de werkelijke fraude 1%, dan haalt de pilot de grens maar in 40% van de gevallen. Bij 240 gecontroleerde accounts is dat 97%.
- **Schadegrens.** Met 100 wekelijks actieven gaat het alarm bij twee personen af. Vertoont normaal 1% van de studenten zo'n signaal, dan komt de pilot in 22% van de gevallen vijf weken door zonder alarm. De grens meet dan vooral toeval.
- **Terugkeer (voorwaarde d).** Bij 800 deelnemers blijven ongeveer 140 januari-actieven in de doorlopende arm over. Is de werkelijke terugkeer precies 25%, dan is halen of niet halen vrijwel een muntworp.

### De vraag die ontbreekt

H2 vergelijkt twee vormen van dezelfde bonus. H3b haalt punten pas na de tentamens weg. Of studenten tijdens de tentamens meer focussen *omdat* ze beloond worden, blijft dus onbekend, terwijl het hele bedrijf daarop rust.

Dezelfde deelnemers kunnen dat wel toetsen: punten en catalogus tegenover alleen squad, streak en dagdoel. Het kleinste verschil dat dan zichtbaar wordt, is ongeveer 6 procentpunt gehaalde dagdoelen bij 800 deelnemers en 9 bij 300. In Patel e.a. 2016 gaf een gewone winstbeloning 5 punten verschil (niet significant) en een verliesvariant 16 (rapport 08). De toets ziet dus alleen een fors effect. Voor een betaler is dat ook het effect dat telt.

## 3. Geld

| | €36 per seat per jaar | €24 per seat per jaar |
|---|---|---|
| Marge per seat (businessplan §6) | €17,82 | €9,96 |
| Break-even in scenario 4 (ca. €13.840 per maand) | ca. 9.300 seats | ca. 16.700 seats |
| Break-even met het volle team (ca. €21.000 salarissen) | ca. 14.100 seats | ca. 25.300 seats |

Dit gaat uit van klanten die alle vier de tentamenperiodes bestellen. Bij twee bestellingen per jaar verdubbelt het aantal seats ongeveer. Het financierbare punt van 2.500 seats laat zien dat er vraag is, niet dat het bedrijf zichzelf kan dragen. De pitch noemt dat nu niet.

**De beloning zelf is klein geworden.** In de pilot is er €975 voor vouchers: €1,20 tot €3,25 per deelnemer over het hele seizoen. Dat ligt ver van het oorspronkelijke idee van geldprijzen. Het zit ook in het gebied waar kleine beloningen volgens een deel van het (lab)onderzoek slechter werken dan geen (rapport 08, Gneezy en Rustichini 2000).

## 4. Voorstel

| Onderdeel | Nu | Voorstel |
|---|---|---|
| Start | 4 januari | Eerste tentamenperiode in het voorjaar; terugkeer meten in juni |
| Experiment | Vier factoren | Eén: met of zonder punten en catalogus |
| Omvang tranche 2 | Hangt aan de steigertoets | Hangt aan getekende opdrachten en terugkeer in juni; nawerking alleen beschrijven |
| Beloning in de pilot | Losse vouchers van een paar euro | Eén duidelijke collectieve prijs per vereniging, plus een kleine catalogus in de beloonde arm |
| Fraudesteekproef | 30 per week | Alle prijswinnaars en minstens 240 accounts in totaal |
| Schadegrens 2% | Blokkeert de uitbreiding tot de onderzoeker heeft beoordeeld | Aanleiding om te kijken; blokkeren pas bij een trend over twee weken |
| Commercieel criterium 19 januari | Drie intentieverklaringen | De datum schuift één keer, met reden vastgelegd; aantal, prijs en seats blijven gelijk |

**Volgorde.** Januari en februari: 10 tot 15 budgethoudergesprekken, met Opal for Schools, zelfbouw en prijs per actieve student als vaste vragen. Tegelijk mail, toesteltest en de korte vragenlijst. Tekent niemand een intentie, dan is een pilot met prijzen en advocaatkosten niet te verantwoorden.

**Kalender.** De tentamens verschillen sterk. Volgens zoekresultaten heeft de Groningse faculteit Ruimtelijke Wetenschappen tentamens op 22 maart–2 april en 7–11 juni 2027. In Utrecht loopt periode 3 tot en met 16–25 april, afhankelijk van de faculteit. De pagina's zelf waren vanuit deze omgeving niet te openen. Controleer ze per faculteit vóór er een datum vastligt.

**Wat dit kost.** De pilot levert geen uitspraak over blijvend gedrag meer op. Die uitspraak gaf de oude opzet waarschijnlijk ook niet, maar de pitch verliest haar mooiste belofte. Schuiven naar het voorjaar maakt de eis van een getekende opdracht vóór 1 mei ook krapper: betalers hebben dan nog geen junicijfers.

## 5. Wat deze conclusie zou veranderen

- **Meer deelnemers.** Vanaf ongeveer 2.400 wordt de steigertoets zinvol.
- **Hoge activiteit na de tentamens.** Blijft bijna de helft actief, dan is de toets bij 800 deelnemers redelijk bruikbaar.
- **Een betaler die om nawerking vraagt.** Dan is een grotere, later te houden steigertoets het geld waard.

## Beperkingen

De simulatie rust op aannames, omdat er nog geen gebruikersdata zijn. Ze zijn eerder gunstig dan streng gekozen: de gevoeligheidstoets hoeft alleen nul uit te sluiten, en uitstappers zijn niet meegerekend. De exacte percentages zijn dus indicatief; dat de toets bij 300 tot 800 deelnemers meestal onbeslist eindigt, houdt stand tenzij veel studenten na de tentamens actief blijven of de daling zonder punten groot is (tabel 1b in `uitkomst.txt`). Een statisticus moet dit bevestigen.

Bronnen kalender en Opal (alleen zoekresultaten gezien): [RUG, Ruimtelijke Wetenschappen](https://www.rug.nl/frw/education/introduction/academic-calendar), [UU, bètawetenschappen](https://students.uu.nl/beta/praktische-informatie/jaarkalender), [UU, Diergeneeskunde](https://students.uu.nl/dgk/diergeneeskunde-ba/mijn-studie/jaarkalender), [Opal for Schools](https://opalapp.com/blog/opal-for-schools-2025).
