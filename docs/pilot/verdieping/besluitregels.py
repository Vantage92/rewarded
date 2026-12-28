"""Doorrekening van de beslisregels in docs/pilot/voorregistratie.md.

Alle invoer hieronder is een AANNAME, tenzij er een verwijzing naar de voorregistratie (VR) staat.
Draaien: pip install numpy scipy && python3 besluitregels.py
"""
import numpy as np
from scipy.stats import beta, binom, norm

rng = np.random.default_rng(20261228)
SIMS = 4000

# ---------- Steigertoets H3b (VR §4) ----------
DELTA = 0.10          # VR: werkhypothese
SQUAD_SHARE = 0.6     # aandeel deelnemers in een squad
SQUAD_SIZE = 4
ICC = 0.2             # samenhang binnen een squad
OFFSEASON_ACTIVE = 0.15   # deel van de deelnemers dat in T+1..T+14 nog focust
OFFSEASON_DAYS = 2.0      # gemiddeld aantal sessiedagen per week onder hen
EARLY_DROP = 0.30         # relatieve daling zonder punten in die twee weken
R2 = 0.25             # variantie die de covariaat instroomactiviteit wegneemt (gunstig)
Z_HOLM, Z_95 = norm.ppf(1 - 0.025 / 2), norm.ppf(1 - 0.05 / 2)


def cluster_prob(p, k):
    """Beta-binomiale kans per squad, met intraclasscorrelatie ICC."""
    a = p * (1 - ICC) / ICC
    b = (1 - p) * (1 - ICC) / ICC
    return rng.beta(a, b, k)


def arm(n, p_april, p_off):
    """(som, som van kwadraten rond het gemiddelde per cluster) voor april en de eerste twee weken."""
    n_sq = int(round(n * SQUAD_SHARE / SQUAD_SIZE))
    sizes = np.r_[np.full(n_sq, SQUAD_SIZE), np.ones(n - n_sq * SQUAD_SIZE, int)]
    y = rng.binomial(sizes, cluster_prob(p_april, len(sizes)))
    act = rng.binomial(sizes, cluster_prob(p_off, len(sizes)))
    # sessiedagen over twee weken onder actieven: minstens 1, gemiddeld 2 * OFFSEASON_DAYS
    d = (act + rng.poisson(act * (2 * OFFSEASON_DAYS - 1))) / 2.0
    return sizes, y, d


def mean_se(sizes, v):
    n = sizes.sum()
    m = v.sum() / n
    k = len(sizes)
    return m, np.sqrt(k / (k - 1) * ((v - m * sizes) ** 2).sum()) / n


def steigertoets(n_total, p0, rel_april, early_drop=EARLY_DROP, z=Z_HOLM, sims=SIMS):
    """Kans per uitkomst. rel_april: relatieve daling in april in de rustarm."""
    out = dict(verdringing=0, afhankelijkheid=0, steiger=0, onbeslist=0)
    ni = sens = 0
    for _ in range(sims):
        s1, y1, d1 = arm(n_total // 2, p0 * (1 - rel_april), OFFSEASON_ACTIVE * (1 - early_drop))
        s0, y0, d0 = arm(n_total // 2, p0, OFFSEASON_ACTIVE)
        (m1, e1), (m0, e0) = mean_se(s1, y1), mean_se(s0, y0)
        diff, se = m1 - m0, np.hypot(e1, e0) * np.sqrt(1 - R2)
        (q1, f1), (q0, f0) = mean_se(s1, d1), mean_se(s0, d0)
        # gunstigst mogelijke gevoeligheidsgrens: het interval hoeft alleen 0 uit te sluiten
        sens_ok = (q0 - q1) - Z_95 * np.hypot(f1, f0) * np.sqrt(1 - R2) > 0
        lo, hi = diff - z * se, diff + z * se
        ni += lo > -DELTA
        sens += sens_ok
        if lo > 0: out['verdringing'] += 1
        elif hi < 0: out['afhankelijkheid'] += 1
        elif lo > -DELTA and sens_ok: out['steiger'] += 1
        else: out['onbeslist'] += 1
    r = {k: v / sims for k, v in out.items()}
    r['binnen_delta'], r['gevoeligheid'] = ni / sims, sens / sims
    return r


def show(title, r):
    print(f"{title:58s}" + "  ".join(f"{k}={v:4.0%}" for k, v in r.items()))


print("== 1. Steigertoets: kans per uitkomst (Holm, eerste stap) ==")
for n in (300, 550, 800):
    print(f"-- {n} deelnemers samen, 25% terugkeer in april in de doorlopende arm")
    show("  steiger is WAAR (april gelijk, begin -30%)", steigertoets(n, .25, 0))
    show("  punten doen NIETS (april gelijk, begin gelijk)", steigertoets(n, .25, 0, early_drop=0))
    show("  rustarm verliest 30% van de terugkeerders", steigertoets(n, .25, .30))
    show("  rustarm verliest HELFT van de terugkeerders", steigertoets(n, .25, .50))
print("-- Absolute marge bij lage terugkeer: 12% in de doorlopende arm, 800 deelnemers")
show("  rustarm verliest 50% van de terugkeerders", steigertoets(800, .12, .50))
print("-- Gunstiger: 95%-interval zonder Holm, 800 deelnemers")
show("  steiger is WAAR", steigertoets(800, .25, 0, z=Z_95))
print("-- Omvang waarbij een ware steiger herkend wordt")
for n in (1600, 2400, 3200, 4800, 6400):
    r = steigertoets(n, .25, 0, sims=1500)
    print(f"  {n:5d} deelnemers: steiger={r['steiger']:.0%} (gevoeligheid {r['gevoeligheid']:.0%})")

print("\n== 1b. Gevoeligheid voor de aannames (800 deelnemers, steiger is waar) ==")
for act in (.15, .30, .45):
    for drop in (.30, .50):
        OFFSEASON_ACTIVE = act
        r = steigertoets(800, .25, 0, early_drop=drop, sims=2000)
        print(f"  {act:.0%} actief na de tentamens, daling {drop:.0%}: steiger={r['steiger']:.0%} gevoeligheid={r['gevoeligheid']:.0%}")
OFFSEASON_ACTIVE = .15

print("\n== 2. Voorwaarden (c) en (d) op de doorlopende arm ==")
for n in (300, 550, 800):
    m = int(n * .35 / 2)   # aanname: 35% is januari-actief
    f = lambda true, bar: 1 - binom.cdf(int(np.ceil(bar * m)) - 1, m, true)
    print(f"  {n} deelnemers -> {m} januari-actieven doorlopend; (d) lat 25%: "
          + ", ".join(f"ware waarde {t:.0%} -> haalt {f(t, .25):.0%}" for t in (.20, .25, .30, .35)))

print("\n== 3. Fraudegrens: bovengrens 95%-interval < 5% (VR §7.1: 30 accounts per week) ==")
upper = lambda x, n: beta.ppf(.975, x + 1, n - x)
for label, weeks in (("start 2 dec, 8 steekproefweken", 8), ("start 4 jan, 5 steekproefweken", 5), ("start 4 jan, 3 steekproefweken", 3)):
    n = 30 * weeks
    kmax = max([x for x in range(n) if upper(x, n) < .05], default=-1)
    print(f"  {label}: n={n}, hoogstens {kmax} fraudeurs ({max(kmax,0)/n:.1%}); "
          + ", ".join(f"ware fraude {t:.0%} -> haalt {binom.cdf(kmax, n, t):.0%}" for t in (.01, .02, .03)))

print("\n== 4. Schadegrens < 2% per week, elke pilotweek (VR §5.1) ==")
for n in (100, 200, 300):
    for base in (.005, .01, .02):
        ok = binom.cdf(int(np.ceil(.02 * n)) - 1, n, base)
        print(f"  {n} wekelijks actieven, normaal {base:.1%}: 5 weken zonder alarm {ok**5:.0%}, 8 weken {ok**8:.0%}")

print("\n== 5. H2: kleinste detecteerbare verschil in aandeel gehaalde dagdoelen (80% power) ==")
deff = 1 + (SQUAD_SIZE - 1) * ICC * SQUAD_SHARE
for n in (300, 550, 800):
    print(f"  {n} deelnemers: {(norm.ppf(.975)+norm.ppf(.8))*.25*np.sqrt(4*deff/n):.1%}-punt (sd per persoon 0,25)")

print("\n== 6. Break-even in seats (vier bestellingen per jaar; businessplan §6 en §10) ==")
full = 3500 + 5500 + 2500 + 2500 + 7000   # team met native engineer
lean = 207600 / 15                          # scenario 4, zonder buffer
for label, cost in (("volledig team (alleen salarissen)", full), ("scenario 4", lean)):
    for price, margin in ((36, 17.82), (24, 9.96)):
        print(f"  {label}, EUR {cost:,.0f}/mnd, EUR {price}/seat: {cost*12/margin:,.0f} seats")
print(f"  bijdrage bij 2.500 seats: EUR {2500*17.82:,.0f} per jaar (EUR 36), dekt {2500*17.82/(lean*12):.0%} van scenario 4")
