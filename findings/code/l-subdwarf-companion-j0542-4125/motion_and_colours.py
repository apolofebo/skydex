"""Motion of J054202.8-412537 from its DECam positions, and its colours against known L dwarfs.
Run: python3 motion_and_colours.py   (needs numpy and pandas)"""
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RA0, DE0 = 85.511517, -41.426960
STAR = dict(plx=5.448, pmra=47.259, pmdec=125.693)   # Gaia DR4 4804659620591175168, two-body solution


def parallax_factors(mjd):
    n = mjd - 51544.5
    g = np.radians(357.528 + 0.9856003 * n)
    lon = np.radians(280.46 + 0.9856474 * n + 1.915 * np.sin(g) + 0.02 * np.sin(2 * g))
    eps = np.radians(23.439)
    x, y, z = -np.cos(lon), -np.cos(eps) * np.sin(lon), -np.sin(eps) * np.sin(lon)   # Earth, au
    a, d = np.radians(RA0), np.radians(DE0)
    return x * np.sin(a) - y * np.cos(a), x * np.cos(a) * np.sin(d) + y * np.sin(a) * np.sin(d) - z * np.cos(d)


def motion():
    m = pd.read_csv(os.path.join(HERE, 'positions.csv'))
    t = (m.mjd - 57388.5) / 365.25
    off = dict(pmra=(m.ra - RA0) * np.cos(np.radians(DE0)) * 3.6e6, pmdec=(m.dec - DE0) * 3.6e6)
    err = dict(pmra=m.raerr * 1e3, pmdec=m.decerr * 1e3)
    print(f'{len(m)} positions over {(m.mjd.max() - m.mjd.min()) / 365.25:.1f} years (mas/yr)')
    for k, f in zip(('pmra', 'pmdec'), parallax_factors(m.mjd)):
        e = np.hypot(err[k], 15.)                       # 15 mas floor per image
        A = np.c_[np.ones(len(t)), t] / e.values[:, None]
        b = (off[k] - STAR['plx'] * f) / e
        cov = np.linalg.inv(A.T @ A)
        c = cov @ A.T @ b
        print(f"  {k}: {c[1]:.1f} +- {cov[1, 1] ** .5:.1f}, star {STAR[k]:.1f}, chi2 of the straight line {((b - A @ c) ** 2).sum():.1f}")


def colours():
    d = pd.read_csv(os.path.join(HERE, 'colours.csv'))
    me = d[d.kind == 'this object'].iloc[0]
    MJ = me.J - 5 * np.log10(100 / STAR['plx'])
    print(f"i-z {me.i - me.z:.2f}, z-J {me.z - me.J:.2f}, J-K {me.J - me.K:.2f} +- 0.16, M_J {MJ:.2f} at the distance of the star")
    c = d[d.kind != 'this object'].copy()
    c['chi2'] = sum((((c[a] - c[b]) - (me[a] - me[b])) / s) ** 2 for a, b, s in (('i', 'z', .10), ('z', 'J', .10), ('J', 'K', .18)))
    print('nearest known dwarfs in colour (sd/esd/usd: metal-poor; plain numbers: normal, 10 = L0)')
    print(c.sort_values('chi2')[['name', 'type', 'kind', 'chi2']].head(6).round(1).to_string(index=False))
    print('smallest chi2 of a normal dwarf:', round(c[c.kind == 'normal'].chi2.min(), 1))
    s = np.linspace(8, 17, 901)                         # Zhang et al. 2017, table 5: M_J (MKO) of esd and usd types, rms 0.40
    M = 8.64788 + .317384 * s - .0176459 * s ** 2 + 8.53625e-4 * s ** 3
    print('type from M_J: L%.1f (L%.1f to L%.1f)' % tuple(np.interp([MJ, MJ - .4, MJ + .4], M, s) - 10))


if __name__ == '__main__':
    motion()
    colours()
