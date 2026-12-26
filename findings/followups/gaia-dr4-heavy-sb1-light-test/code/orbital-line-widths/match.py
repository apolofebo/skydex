from physics import *
from astropy.io import fits
from scipy.spatial import cKDTree


def xyz(r, d):
    a, b = np.radians(r), np.radians(d)
    return np.c_[np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)]


def build(g, t):
    ra = g.ra + (t - 2017.5) * g.pmra.fillna(0) / (3600000 * np.cos(np.radians(g.dec)))
    dec = g.dec + (t - 2017.5) * g.pmdec.fillna(0) / 3600000
    return cKDTree(xyz(ra, dec)), cKDTree(
        xyz(ra + 30 / 3600 / np.cos(np.radians(dec)), dec)
    )


def query(m, z):
    q = xyz(z.ra, z.dec)
    r, i = m[0].query(q, distance_upper_bound=1 / 206265)
    f = np.isfinite(r)
    off = np.isfinite(m[1].query(q, distance_upper_bound=1 / 206265)[0])
    o = z[f].copy()
    o["idx"] = i[f]
    o["sep"] = r[f] * 206265
    return o, off.sum()


def annotate(g, y):
    y = y.merge(g, on="source_id")
    y["pred"] = proj(y).ravel()
    y["K"] = y.semi_amplitude_primary
    y["mf"] = fmass(y)
    y["R"] = ratio(y)
    y["Rmax"] = ratio(y, 3)
    return y
