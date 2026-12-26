# Measurement 2 and 3
import numpy as np, fitsio, time
from geom import *
from scipy.spatial import cKDTree

t0 = time.time()
Z1, Z2 = 0.742, 0.862
AS = np.radians(1.5 / 3600)
P = WORK


def L(f):
    d = np.load(P + f)
    return {k: np.asarray(d[k]).astype(d[k].dtype.newbyteorder("=")) for k in d.files}


def near(a, b, r=AS):
    """index in b of nearest within r (chord~angle), -1 if none"""
    t = cKDTree(b)
    d, i = t.query(a, distance_upper_bound=r)
    i = np.where(np.isfinite(d), i, -1)
    return i


Dq = L("desi_qso.npz")
Da = L("desi_abs.npz")
Sq = L("sdss_qso.npz")
Sa = L("anand.npz")
sl = []
for f in ("Searched_Quasars_SDSS_DR7_107.fits", "Searched_Quasars_BOSS_DR12_107.fits"):
    x = fitsio.read(DATA + "zm/" + f, columns=["RA", "DEC", "ZQSO", "NABS", "PLATE", "MJD", "FIBER"])
    sl.append(x)
    print(f, len(x), "NABS>0", (x["NABS"] > 0).sum(), "zq", np.percentile(x["ZQSO"], [0, 1, 50, 99, 100]))
su = [unit(np.ravel(x["RA"]), np.ravel(x["DEC"])) for x in sl]
print("overlap of the two searched lists", (near(su[1], su[0]) >= 0).sum())
allsu = np.vstack(su)
tree = cKDTree(allsu)


def isnew(u):
    d, _ = tree.query(u, distance_upper_bound=AS)
    return ~np.isfinite(d)


def ctrl(ra, dec):
    arc = (ra > 195) & (ra < 232) & (dec > 31) & (dec < 47)
    rm = unit(ra, dec) @ unit(213.7, 53.1) > np.cos(np.radians(2.0))
    return (~arc) & (~rm), rm


# --- DESI
Dq["u"] = unit(Dq["ra"], Dq["dec"])
Dq["new"] = isnew(Dq["u"])
Dq["S"] = np.clip(Dq["fg"], 0.01, None) * np.sqrt(Dq["t"])
Dq["ctrl"], Dq["rm"] = ctrl(Dq["ra"], Dq["dec"])
i = np.clip(np.searchsorted(Dq["tid"], Da["tid"]), 0, len(Dq["tid"]) - 1)
ok = Dq["tid"][i] == Da["tid"]
Da["iq"] = np.where(ok, i, -1)
# --- SDSS
Sq["u"] = unit(Sq["ra"], Sq["dec"])
Sq["new"] = isnew(Sq["u"])
Sq["S"] = np.clip(Sq["sn"], 0.01, None)
Sq["ctrl"], Sq["rm"] = ctrl(Sq["ra"], Sq["dec"])
Sa["u"] = unit(Sa["ra"], Sa["dec"])
Sa["iq"] = near(Sa["u"], Sq["u"])
print("Anand absorbers matched to DR16Q by position", (Sa["iq"] >= 0).sum(), "of", len(Sa["iq"]))


def dedupe(iq, z, dz=0.003):
    o = np.lexsort((z, iq))
    d = (iq[o][1:] == iq[o][:-1]) & (np.abs(np.diff(z[o])) < dz)
    k = np.ones(len(iq), bool)
    k[o[1:][d]] = False
    return k


for nm, A in (("DESI", Da), ("SDSS", Sa)):
    k = dedupe(A["iq"], A["zabs"])
    print(nm, "duplicate absorbers (<0.003 in z, same QSO)", (~k).sum())
    for c in list(A):
        A[c] = A[c][k]
    # same quasar re-listed?
np.savez(P + "flags.npz", dnew=Dq["new"], snew=Sq["new"])
print(
    "DESI z>0.88",
    (Dq["z"] > 0.88).sum(),
    "new",
    ((Dq["z"] > 0.88) & Dq["new"]).sum(),
    " SDSS z>.88",
    (Sq["z"] > 0.88).sum(),
    "new",
    ((Sq["z"] > 0.88) & Sq["new"]).sum(),
    time.time() - t0,
    flush=True,
)


# rate vs S and vs zq
def tab(Q, A, label):
    m = (Q["z"] > 0.88) & Q["new"] & Q["ctrl"]
    na = np.zeros(len(Q["z"]))
    s = (A["zabs"] > Z1) & (A["zabs"] < Z2) & (A["iq"] >= 0)
    np.add.at(na, A["iq"][s], 1)
    Q["na"] = na
    print(label, "control quasars", m.sum(), "absorbers in slice", na[m].sum())
    ze = [0.88, 0.9, 0.95, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.1, 2.2, 2.3, 2.4, 2.6, 2.8, 2.9, 3.0, 3.05, 3.1, 3.2, 3.5, 6]
    h, _ = np.histogram(Q["z"][m], ze)
    w, _ = np.histogram(Q["z"][m], ze, weights=na[m])
    ms = [np.median(Q["S"][m & (Q["z"] > a) & (Q["z"] <= b)]) for a, b in zip(ze[:-1], ze[1:])]
    print(" rate per QSO by zq:", " ".join("%.2f:%.4f(%d;S%.0f)" % (a, x / max(y, 1), x, q) for a, x, y, q in zip(ze[:-1], w, h, ms)))
    qe = np.percentile(Q["S"][m], [0, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 98, 99.5, 100])
    h, _ = np.histogram(Q["S"][m], qe)
    w, _ = np.histogram(Q["S"][m], qe, weights=na[m])
    print(" rate by S:", " ".join("%.1f:%.4f" % (a, x / max(y, 1)) for a, x, y in zip(qe[:-1], w, h)), flush=True)


tab(Dq, Da, "DESI")
tab(Sq, Sa, "SDSS")
old = (Sq["plate"] < 3500) & (Sq["z"] > 0.88) & Sq["new"]
print("SDSS new QSOs with old-spectrograph plates", old.sum(), "absorbers", Sq["na"][old].sum())
nk = ~np.isin(Sa["key"], Sq["key"])
print("Anand rows whose spectrum is not the DR16Q primary", nk.sum())
u = (Sa["zabs"] > Z1) & (Sa["zabs"] < Z2)
print(
    "  in slice",
    (nk & u).sum(),
    "of",
    u.sum(),
    " new-QSO only",
    (nk & u & (Sa["iq"] >= 0) & Sq["new"][Sa["iq"]]).sum(),
    "of",
    (u & (Sa["iq"] >= 0) & Sq["new"][Sa["iq"]]).sum(),
)
print(time.time() - t0)
