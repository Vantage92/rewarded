"""Doorrekening van de voorjaarspilot (docs/pilot/besluit-voorjaarspilot.md). Alle invoer is een AANNAME tenzij anders vermeld.
Draaien: pip install numpy scipy && python3 voorjaarspilot.py
"""
import numpy as np
from scipy.stats import beta, binom, norm

Z = norm.ppf(.975) + norm.ppf(.8)
DEFF = 1 + (4 - 1) * .2 * .6     # squads van 4, samenhang 0,2, 60% in een squad
SD = .25                         # spreiding per persoon in het aandeel gehaalde dagdoelen

print("== 1. Kleinste detecteerbare verschil, beloond tegenover niet beloond (80% power, tweezijdig 5%) ==")
for n in (300, 550, 800):
    goal = Z * SD * np.sqrt(4 * DEFF / n)
    ret = Z * np.sqrt(.25 * .75 * 4 * DEFF / n)
    print(f"  {n} deelnemers: dagdoelen {goal*100:.1f} procentpunt; terugkeer in juni (basis 25%) {ret*100:.1f} procentpunt")
for d in (.05, .10, .16):
    print(f"  nodig voor {d*100:.0f} procentpunt meer dagdoelen: {4*DEFF*(Z*SD/d)**2:.0f} deelnemers")

print("\n== 2. Terugkeer in juni, lat 25%, beloonde arm (35% van de deelnemers is voorjaarsactief) ==")
for n in (300, 550, 800):
    m = int(n * .35 / 2); k = int(np.ceil(.25 * m))
    lo, hi = beta.ppf(.025, k, m - k + 1), beta.ppf(.975, k + 1, m - k)
    print(f"  {n} deelnemers -> {m} voorjaarsactieven; 95%-interval rond de lat {lo:.0%}-{hi:.0%}; haalt de lat bij ware waarde "
          + ", ".join(f"{t:.0%}: {1-binom.cdf(k-1, m, t):.0%}" for t in (.20, .25, .30, .35)))

print("\n== 3. Fraudesteekproef van 240 unieke accounts (6 weken x 40) ==")
kmax = max(x for x in range(240) if beta.ppf(.975, x + 1, 240 - x) < .05)
print(f"  hoogstens {kmax} fraudeurs; haalt de grens bij ware fraude " + ", ".join(f"{t:.0%}: {binom.cdf(kmax, 240, t):.0%}" for t in (.01, .02, .03)))

print("\n== 4. Schadegrens 2%: kans op een vals alarm in zes weken ==")
def two_in_row(p, w=6):
    ok0, ok1 = 1.0, 0.0           # geen alarm; vorige week onder / boven de grens
    for _ in range(w): ok0, ok1 = (ok0 + ok1) * (1 - p), ok0 * p
    return 1 - ok0 - ok1
for n in (100, 200, 300):
    p = 1 - binom.cdf(int(np.ceil(.02 * n)) - 1, n, .01)
    print(f"  {n} wekelijks actieven, normaal 1%: een week erboven {1-(1-p)**6:.0%}; twee weken op rij {two_in_row(p):.0%}")

print("\n== 5. Beloningsbudget gelijk aan het verkochte product ==")
per = (36 * .30 / 4 * 500 - 300) / 150
print(f"  contract van 500 seats: EUR {36*.30/4*500:.0f} per periode, min EUR 300 verenigingsprijs, gedeeld door 150 actieven = EUR {per:.2f} per actieve student per periode")
print(f"  800 deelnemers: 140 actieven x EUR {per:.0f} x 2 periodes = EUR {140*per*2:.0f} (plafond EUR 2.000); vijf verenigingen x EUR 300 x 2 = EUR 3000")

print("\n== 6. Begroting ==")
team = 73500 + 115500 + 52500 + 45000 + 105000
posts = dict(team=team, juridisch=45000, onderzoek=8000, campus=50000, gratis_laag=13500, pilotbeloningen=5000, infra=21000, pilotbeheerder=7500, buffer=18500)
print("  totaal", sum(posts.values()), posts, f"buffer {18500/560000:.1%}")
m16 = 76500 + 30000 + 8000 + 14300 + 3000 + 5000 + 6000 + 7500
print(f"  maand 1-6: {m16}; restant tranche 1: {200000-m16}; met EUR 180.000: {380000-m16}")
ong = [52500, 82500, 37500, 37500, 15000, 35700, 10500, 15000, 18500]
sc4 = [52500, 82500, 37500, 7500, 15000, 700, 1400, 10500, 13800]
print(f"  maand 7-21 zonder native, ongewijzigd: {sum(ong)}; beperkte tranche: {sum(sc4)}; onbegroot {380000-m16-sum(sc4)}")
print(f"  2.500 seats dekken {2500*17.82/(207600/15*12):.0%} van de kosten bij een beperkte tranche; break-even {207600/15*12/17.82:.0f} seats (EUR 36) of {207600/15*12/9.96:.0f} (EUR 24)")
