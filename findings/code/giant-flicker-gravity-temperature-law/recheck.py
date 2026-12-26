"""Recheck of 2026-12-25: every number of the entry that does not come from reproduce.py.

Usage: python3 recheck.py [FOLDER]      about one minute; the output for the complete samples is in recheck.txt
FOLDER holds full_dr20.csv and full_dr17.csv; without it the attached random subsets are used (part 2 then gives a temperature
power of -4.3 instead of -4.0 for DR17, a 3.5 sigma accident of that subset).

Tables added for this script
  kepler.csv             three new columns: mass_err (APOKASC-3) and logg_dr17, logg_dr20, the gravity the SDSS pipelines give
                         for the same stars, put on the seismic scale as in select_stars.py (S/N > 50)
  kepler_amplitudes.csv  9,795 giants of Yu et al. 2018 (J/ApJS/236/42), matched by KIC number to APOKASC-3 (J/ApJS/276/69):
                         osc = oscillation amplitude, gran = sqrt(granulation power at numax x numax), both in ppm of Kepler light;
                         logg, teff, feh, mass from APOKASC-3 (temperatures from APOGEE); teff_yu = temperature used by Yu et al.
  three_bands.csv        scatter and noise floor in G, BP and RP, made as in select_stars.py from the columns of each band, for the
                         583 Kepler (K) and 7,124 APOGEE DR17 (A) giants whose flicker, expected from gravity alone, is above two
                         floors in every band"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FULL = Path(sys.argv[1]) if len(sys.argv) > 1 else None
rng = np.random.default_rng(20261225)
LAW = 0.38120  # log10 of the constant, from reproduce.py


def prepare(d):
    d = d[(d.numax > 1) & (d.numax < 12) & d.teff.between(3500, 5000, inclusive="neither") & d.feh.notna()].copy()
    d["y"] = 0.5 * np.log10(np.maximum(d.scatter**2 - d.floor**2, (0.3 * d.floor) ** 2))
    d["x"] = d.logg - 1.5
    d["t"] = np.log10(d.teff / 4400)
    d["m"] = np.log10(d.mass) if "mass" in d else np.nan
    return d.reset_index(drop=True)


def flat(d):
    """Weights flat in log numax, no star above four times the mean, as in reproduce.py."""
    b = np.digitize(np.log10(d.numax), np.arange(0, 1.2, 0.2))
    w = 1 / np.bincount(b)[b]
    return np.minimum(w / w.mean(), 4)


def solve(X, y, w):
    """Robust linear fit: the soft_l1 loss with f_scale 0.12 of reproduce.py, by reweighted least squares."""
    u = w.copy()
    for _ in range(60):
        p = np.linalg.solve((X * u[:, None]).T @ X, (X * u[:, None]).T @ y)
        u = w / np.sqrt(1 + w * (y - X @ p) ** 2 / 0.12**2)
    return p


def fit(d, columns, y="y", w=None, n=200):
    """Powers of the listed columns with bootstrap errors."""
    X = np.column_stack([np.ones(len(d)), *[d[c] for c in columns]])
    v, w = d[y].to_numpy(), np.ones(len(d)) if w is None else np.asarray(w)
    boot = [solve(X[i], v[i], w[i]) for i in (rng.integers(0, len(d), len(d)) for _ in range(n))]
    return solve(X, v, w), np.std(boot, 0)


def show(label, d, columns, **k):
    p, e = fit(d, columns, **k)
    names = {"x": "gravity", "t": "temperature", "m": "mass", "feh": "[Fe/H]", "x17": "gravity", "x20": "gravity", "ty": "temperature"}
    print(f"  {label:58s} n {len(d):6d}  " + "  ".join(f"{names[c]} {a:+.3f} +- {b:.3f}" for c, a, b in zip(columns, p[1:], e[1:])))
    return p, e


kepler = prepare(pd.read_csv(HERE / "kepler.csv"))
train = kepler[kepler.mass.notna()].reset_index(drop=True)
other = kepler[kepler.mass.isna()].reset_index(drop=True)
k2 = prepare(pd.read_csv(HERE / "k2.csv").dropna(subset=["mass"]))
dr20 = prepare(pd.read_csv(FULL / "full_dr20.csv" if FULL else HERE / "sdss_dr20_part.csv"))
dr17 = prepare(pd.read_csv(FULL / "full_dr17.csv" if FULL else HERE / "apogee_dr17_part.csv"))
tests = {"K2": k2, "SDSS DR20": dr20, "APOGEE DR17": dr17}

print("1. How close is the single number?  Departure of single giants from the law")
for name, d in {"Kepler (training)": train, **tests}.items():
    r = (d.y - (LAW - 0.5 * d.x - 4 * d.t)).abs()
    print(f"  {name:18s} n {len(d):6d}  within 25%: {100 * (r < np.log10(1.25)).mean():.0f}%   two thirds lie within {100 * (10 ** r.quantile(2 / 3) - 1):.0f}%")

seen = set(train.gaia_dr4_id)
print(f"  {k2.gaia_dr4_id.isin(dr17.gaia_dr4_id).sum()} of the {len(k2)} K2 giants are also in the DR17 sample; training stars in the test samples: {sum(len(seen & set(d.gaia_dr4_id)) for d in tests.values())}")

print("\n2. Powers of gravity and temperature refitted on each sample (every star counts the same)")
for name, d in {"Kepler (training)": train, **tests}.items():
    show(name, d, ["x", "t"])
print("  Kepler stars with the SDSS gravity in place of the seismic one")
for c, name in (("17", "DR17"), ("20", "DR20")):
    d = train[train["logg_dr" + c].notna()].copy()
    d["x" + c] = d["logg_dr" + c] - 1.5
    r = d["x" + c] - d.x
    print(f"  {name}: scatter against seismology {r.std():.3f} dex (robust {1.4826 * np.median(np.abs(r - r.median())):.3f})")
    show("  seismic gravity", d, ["x", "t"])
    show(f"  gravity from {name}", d, ["x" + c, "t"])

print("\n3. Mass and metal content added to the fit (Kepler, weights as in reproduce.py)")
w = flat(train)
good = (train.mass_err / train.mass < 0.10).to_numpy()
print(f"  mass errors: {good.sum()} stars with a median of {100 * (train.mass_err / train.mass)[good].median():.0f}%, {(~good).sum()} stars with {100 * (train.mass_err / train.mass)[~good].median():.0f}%")
for label, k in (("all", np.ones(len(train), bool)), ("masses good to about 4%", good), ("the other masses", ~good)):
    show(label, train[k].reset_index(drop=True), ["x", "t", "m"], w=w[k])
for label, d in (("Kepler, numax 1 to 2.5", kepler[(kepler.numax < 2.5) & (kepler.feh > -1)]), ("Kepler, numax 4 to 12", kepler[(kepler.numax >= 4) & (kepler.feh > -1)])):
    show(label + ", [Fe/H] above -1", d.reset_index(drop=True), ["x", "t", "feh"])

print("  the same fit on giants that were not used for the law")
for name, d in tests.items():
    if name != "K2":
        show(f"{name}, numax 1 to 2.5, [Fe/H] above -1", d[(d.numax < 2.5) & (d.feh > -1)].reset_index(drop=True), ["x", "t", "feh"], n=60)


def latitude(ids):
    """Galactic latitude in degrees, good to an arcminute, from the sky pixel (HEALPix level 12, nested) inside the Gaia number."""
    pix = np.asarray(ids, np.int64) >> 35
    face, p = pix // 4**12, pix % 4**12
    ix, iy = np.zeros_like(p), np.zeros_like(p)
    for b in range(12):
        ix |= ((p >> (2 * b)) & 1) << b
        iy |= ((p >> (2 * b + 1)) & 1) << b
    n = 4096
    ring = np.array([2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4])[face] * n - ix - iy - 1
    near = np.where(ring < n, ring, np.where(ring > 3 * n, 4 * n - ring, n))
    z = np.where(ring < n, 1 - near**2 / (3 * n**2), np.where(ring > 3 * n, near**2 / (3 * n**2) - 1, (2 * n - ring) * 2 / (3 * n)))
    odd = np.where((ring < n) | (ring > 3 * n), 1, (ring - n + 1) % 2)
    ra = ((np.array([1, 3, 5, 7, 0, 2, 4, 6, 1, 3, 5, 7])[face] * near + ix - iy + odd) // 2 - (odd + 1) / 2 + 1) * np.pi / 2 / near
    pole_ra, pole_dec = np.radians(192.85948), np.radians(27.12825)
    return np.degrees(np.arcsin(z * np.sin(pole_dec) + np.sqrt(1 - z**2) * np.cos(pole_dec) * np.cos(ra - pole_ra)))


print("  median departure from the law against distance from the Milky Way's plane (galactic latitude), dex")
for name, d in {"Kepler (training)": train, **tests}.items():
    if name != "K2":
        lat, off = np.abs(latitude(d.gaia_dr4_id)), d.y - (LAW - 0.5 * d.x - 4 * d.t)
        print(f"  {name:20s}" + "  ".join(f"{a}-{b} deg {off[(lat >= a) & (lat < b)].median():+.3f} ({((lat >= a) & (lat < b)).sum()})" for a, b in ((0, 10), (10, 30), (30, 90)) if ((lat >= a) & (lat < b)).sum() > 50))


def partial(d, a, b):
    """Correlation of two columns among giants of equal gravity."""
    X = np.column_stack([np.ones(len(d)), d.x, d.x**2])
    r = [d[c] - X @ np.linalg.lstsq(X, d[c], rcond=None)[0] for c in (a, b)]
    return np.corrcoef(*r)[0, 1]


d = train[good]
print(f"  at equal gravity temperature follows metal content (correlation {partial(d, 't', 'feh'):+.2f}), not mass ({partial(d, 't', 'm'):+.2f})")

print("\n4. The rule turned round: error in log g, rms (68% of the stars). Other lines are straight-line fits to the Kepler giants")


def line(columns):
    X = np.column_stack([np.ones(len(train)), *[train[c] for c in columns]]) * np.sqrt(w)[:, None]
    p = np.linalg.lstsq(X, train.x * np.sqrt(w), rcond=None)[0]
    return lambda d: np.column_stack([np.ones(len(d)), *[d[c] for c in columns]]) @ p


meters = {
    "the law turned round": lambda d: 2 * (LAW - d.y - 4 * d.t),
    "temperature alone": line(["t"]),
    "temperature and [Fe/H]": line(["t", "feh"]),
    "temperature and flicker": line(["t", "y"]),
    "temperature, [Fe/H] and flicker": line(["t", "feh", "y"]),
}
sets = {f"Kepler, not in fit ({len(other)})": other, **{f"{k} ({len(v)})": v for k, v in tests.items()}}
print(f"  {'':34s}" + "".join(f"{k:>28s}" for k in sets))
print(f"  {'natural spread of log g':34s}" + "".join(f"{v.x.std():>28.3f}" for v in sets.values()))
for name, f in meters.items():
    r = [np.asarray(f(v) - v.x) for v in sets.values()]
    print(f"  {name:34s}" + "".join(f"{np.sqrt(np.mean(q**2)):>20.3f} ({np.quantile(np.abs(q), 0.683):.3f})" for q in r))

print("\n5. Is the temperature term in Kepler light curves too?  Published amplitudes, refitted")
a = pd.read_csv(HERE / "kepler_amplitudes.csv")
a = a[a.teff.notna() & a.mass.notna() & a.teff_yu.notna()].copy()
a["x"], a["t"], a["ty"], a["m"] = a.logg - 1.5, np.log10(a.teff / 4400), np.log10(a.teff_yu / 4400), np.log10(a.mass)
a["osc"], a["gran"] = np.log10(a.osc), np.log10(a.gran)
inside = a[a.logg.between(0.9, 1.95) & a.teff.between(3500, 5000) & (a.feh > -1.5)].reset_index(drop=True)
wide = a[a.logg.between(1.3, 3.4)].reset_index(drop=True)
branch = wide[wide.giant_branch == 1].reset_index(drop=True)
for y, name in (("osc", "oscillation"), ("gran", "granulation")):
    show(f"{name}, range of the law", inside, ["x", "t"], y=y)
    show(f"{name}, range of the law, mass added", inside, ["x", "t", "m"], y=y)
    show(f"{name}, range of the law, older temperatures", inside, ["x", "ty"], y=y)
    show(f"{name}, log g 1.3 to 3.4, giant branch, mass added", branch, ["x", "t", "m"], y=y, n=60)
    show(f"{name}, log g 1.3 to 3.4, with clump stars, mass added", wide, ["x", "t", "m"], y=y, n=60)

print("\n6. Three Gaia bands, the same bright giants in each")
b = pd.read_csv(HERE / "three_bands.csv")
b["x"], b["t"] = b.logg - 1.5, np.log10(b.teff / 4400)
for s, name in (("K", "Kepler"), ("A", "APOGEE DR17")):
    d = b[b.survey == s].reset_index(drop=True)
    for c, band in (("bp", "blue, BP"), ("g", "G"), ("rp", "red, RP")):
        d["y"] = 0.5 * np.log10(np.maximum(d[c] ** 2 - d[c + "_floor"] ** 2, (0.3 * d[c + "_floor"]) ** 2))
        show(f"{name}, {band}", d, ["x", "t"])

print("\n7. The constant and the free powers if the noise floor were wrong by 10% (Kepler giants)")
for f in (0.9, 1.0, 1.1):
    y = 0.5 * np.log10(np.maximum(train.scatter**2 - (f * train.floor) ** 2, (0.3 * f * train.floor) ** 2)).to_numpy()
    one = np.ones(len(train))
    c = solve(one[:, None], y + 0.5 * train.x.to_numpy() + 4 * train.t.to_numpy(), w)[0]
    p = solve(np.column_stack([one, train.x, train.t]), y, w)
    print(f"  floor times {f}: {10**c:.3f} mmag; free powers: gravity {p[1]:+.3f}, temperature {p[2]:+.2f}")

print("\n8. What earlier Kepler relations give at log g 1.5 and 4400 K")
mmag = 1.0857e-3  # one ppm
numax = 3076 * 10 ** (1.5 - 4.438) * np.sqrt(5772 / 4400)
mass = train.mass.median()
print(f"  numax {numax:.2f} uHz; median mass of the training stars {mass:.2f} Suns")
print(f"  Hekker+2012, variance 2.4e7 numax^-1.18 ppm^2: {np.sqrt(2.4e7 * numax**-1.18) * mmag:.2f} mmag")
gran = 11054 * 10 ** (-0.556 * 1.5) * mass**-0.24 * (4400 / 5777) ** 0.05
puls = 9344 * 10 ** (-0.657 * 1.5) * mass**-0.35 * (4400 / 5777) ** 0.04
band = (4400 / 5934) ** 0.8  # from the Kepler band to all light
print(f"  Kallinger+2014, Table 2, granulation {gran:.0f} and pulsation {puls:.0f} ppm of all light, together in the Kepler band: {np.hypot(gran, puls) / band * mmag:.2f} mmag")
print(f"  this law, Gaia G band: {10**LAW:.2f} mmag")
print(f"  Kallinger+2014, temperature powers for all light 0.05 +- 0.09 and 0.04 +- 0.08; in the Kepler band {0.05 - 0.8:.2f} and {0.04 - 0.8:.2f}")
