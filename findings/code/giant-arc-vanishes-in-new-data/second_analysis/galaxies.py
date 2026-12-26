# Measurement 1: DESI LRG in the arc volume
import numpy as np, fitsio, time
from geom import *

t0 = time.time()
D = DATA + "desi/"


def rd(f):
    x = fitsio.read(D + f, columns=["RA", "DEC", "Z", "WEIGHT", "PHOTSYS"])
    ps = x["PHOTSYS"].astype("U1")
    k = (x["Z"] > 0.70) & (x["Z"] < 0.90)
    return x["RA"][k].astype("f8"), x["DEC"][k].astype("f8"), x["Z"][k].astype("f8"), x["WEIGHT"][k].astype("f8"), ps[k] == "N"


g = rd("LRG_NGC_clustering.dat.fits")
print("gal", len(g[0]), g[4].sum(), time.time() - t0, flush=True)
r0 = rd("LRG_NGC_0_clustering.ran.fits")
r1 = rd("LRG_NGC_1_clustering.ran.fits")
r = [np.concatenate([a, b]) for a, b in zip(r0, r1)]
del r0, r1
print("ran", len(r[0]), r[4].sum(), time.time() - t0, flush=True)
np.savez(
    WORK + "lrg_cut.npz",
    gra=g[0],
    gde=g[1],
    gz=g[2],
    gw=g[3],
    gn=g[4],
    rra=r[0].astype("f4"),
    rde=r[1].astype("f4"),
    rz=r[2].astype("f4"),
    rw=r[3].astype("f4"),
    rn=r[4],
)
hs, (mra, mde, mz, main, p) = load_arc()


def box(ra, de):
    return (ra > 199) & (ra < 227) & (de > 34) & (de < 44.5)


bg = np.where(box(g[0], g[1]) & g[4])[0]
br = np.where(box(r[0], r[1]) & r[4])[0]
print("any S-photometry points in arc box?", (box(r[0], r[1]) & ~r[4]).sum(), "N:", len(br))
xg = xyz(g[0][bg], g[1][bg], g[2][bg])
xr = xyz(r[0][br], r[1][br], r[2][br])
ig = [h.inside(xg) for h in hs]
ir = [h.inside(xr) for h in hs]
print("inside", [i.sum() for i in ig], [i.sum() for i in ir], time.time() - t0, flush=True)
# normalisation: alpha(z) per dz bin in the N region
edges = np.arange(0.70, 0.9001, 0.01)


def meas(selg, selr, dz=0.01, zcut=None, label=""):
    ed = np.arange(0.70, 0.9001, dz)

    def norm(mg, mr):
        a = np.histogram(g[2][mg], ed, weights=g[3][mg])[0]
        b = np.histogram(r[2][mr], ed, weights=r[3][mr])[0]
        return a / b

    al = norm(selg, selr)
    res = []
    for m in (0, 1, 2):
        a = ig[m] if m < 2 else (ig[0] | ig[1])
        b = ir[m] if m < 2 else (ir[0] | ir[1])
        jg = bg[a]
        jr = br[b]
        if zcut:
            jg = jg[(g[2][jg] > zcut[0]) & (g[2][jg] < zcut[1])]
            jr = jr[(r[2][jr] > zcut[0]) & (r[2][jr] < zcut[1])]
        No = g[3][jg].sum()
        Ne = (r[3][jr] * al[np.clip(np.digitize(r[2][jr], ed) - 1, 0, len(ed) - 2)]).sum()
        res.append((len(jg), No, Ne, No / Ne - 1, np.sqrt((g[3][jg] ** 2).sum()) / Ne, len(jr)))
    print(label)
    for nm, x in zip(("main", "sub", "union"), res):
        print("   %-6s raw %d  weighted %.1f  expected %.1f  excess %+.4f  poisson %.4f  nran %d" % ((nm,) + x))
    return res


ug = unit(g[0], g[1])
ur = unit(r[0], r[1])
c = unit(213.0, 39.3)
Ng = g[4]
Nr = r[4]
outg = ~(box(g[0], g[1]))
outr = ~(box(r[0], r[1]))
meas(Ng, Nr, label="norm: all N, dz=0.01")
meas(Ng & outg, Nr & outr, label="norm: N outside arc box, dz=0.01")
meas(Ng & outg, Nr & outr, dz=0.02, label="norm: N outside arc box, dz=0.02")
meas(Ng & outg, Nr & outr, dz=0.2, label="norm: N outside arc box, single bin 0.7-0.9")
meas(Ng & outg, Nr & outr, zcut=(0.742, 0.862), label="norm: N outside arc box, dz=.01, 0.742<z<0.862")
# area of N footprint
import healpy as hp

for nm, s in (("N", Nr), ("S", ~Nr)):
    pix = np.unique(hp.vec2pix(64, *ur[s].T))
    print("area", nm, len(pix) * hp.nside2pixarea(64, degrees=True))
s = box(r[0], r[1]) & Nr
pix = np.unique(hp.vec2pix(64, *ur[s].T))
print("area in arc box", len(pix) * hp.nside2pixarea(64, degrees=True), "box", 28 * (np.degrees(np.sin(np.radians(44.5)) - np.sin(np.radians(34)))))
# local shell comparison: same z range within arc box but outside hull
print(time.time() - t0)
