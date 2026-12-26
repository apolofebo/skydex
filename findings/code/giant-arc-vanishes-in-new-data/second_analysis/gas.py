# Measurement 2 final: regression-calibrated expectation, combined sample, rotated copies, same sightlines shifted in redshift
import sightlines
from regression import *

t0 = time.time()
D, diq, dz, S, siq, sz = setup()


def XY():
    g = S["mag"][:, 1].astype(float)
    return (
        np.log10(np.clip(D["fg"], 0.02, None)),
        np.log10(np.clip(D["t"], 1, None)),
        np.log10(np.clip(S["sn"], 0.1, None)),
        np.where((g > 14) & (g < 26), g, 21.5),
    )


XD, YD, XS, YS = XY()
A1, A2 = 0.742, 0.862
dA = dc(A2) - dc(A1)


def slab(lo, hi):
    sightlines.Z1, sightlines.Z2 = lo, hi
    sightlines.GB = np.linspace(lo, hi, 13)


def fit():
    glm(D, diq, dz, XD, YD)
    glm(S, siq, sz, XS, YS)


def sh(ch, d):
    return tuple(c + d for c in ch)


slab(A1, A2)
fit()
sd, cd = chords(D)
ss, cs = chords(S)
a, E1 = summary(D, diq, dz, cd, sd, "GLM DESI new, all")
b, E2 = summary(S, siq, sz, cs, ss, "GLM SDSS new, all")
# overlap handling
j = near(D["u"], S["u"])
both = (j >= 0) & D["use"]
both[both] = S["use"][j[both]]
jd = np.where(both)[0]
js = j[jd]
better = D["lam"][jd] >= S["lam"][js]
Dall = D["use"].copy()
Sall = S["use"].copy()
D["use"][jd[~better]] = False
S["use"][js[better]] = False
fit()
sd, cd = chords(D)
ss, cs = chords(S)
a, E1 = summary(D, diq, dz, cd, sd, "GLM comb DESI part")
b, E2 = summary(S, siq, sz, cs, ss, "GLM comb SDSS part")
O = len(a) + len(b)
E = E1 + E2
print("GLM COMBINED OBS %d EXP %.1f excess %+.3f +- %.3f" % (O, E, O / E - 1, np.sqrt(O) / E), time.time() - t0, flush=True)
# inside the box but outside the volume, same slice
for nm, Q, n, e in (("DESI part", D, len(a), E1), ("SDSS part", S, len(b), E2)):
    s = Q["use"] & Q["box"]
    oo = Q["na"][s].sum() - n
    ee = Q["lam"][s].sum() - e
    print("  same slice, box minus volume", nm, "%d/%.1f = %.3f +- %.3f" % (oo, ee, oo / ee, np.sqrt(oo) / ee))
r = rotations([(S, siq, sz), (D, diq, dz)], E, 28, 21, lab="GLM combined")
np.save(P + "m2rot_glm.npy", r)
print("  fraction of copies with excess >= arc", np.mean(r[:, 0] / r[:, 1] >= O / E), " <= arc", np.mean(r[:, 0] / r[:, 1] <= O / E), flush=True)
rn = rotations([(D, diq, dz)], E1, 8, 22, lab="DESI part only", minfrac=0.8)
rs = rotations([(S, siq, sz)], E2, 8, 23, lab="SDSS part only", minfrac=0.8)
# same sightlines, volume shifted in distance by one slab thickness
for lab, k in (("nearer", -1), ("farther", 1), ("farther2", 2)):
    lo = zofd(dc(A1) + k * dA)
    hi = zofd(dc(A2) + k * dA)
    slab(lo, hi)
    ud, us = D["use"].copy(), S["use"].copy()
    if k > 0:
        D["use"] &= D["z"] > hi + 0.03
        S["use"] &= S["z"] > hi + 0.03
    fit()
    q1, p1 = chords(D)
    q2, p2 = chords(S)
    c1, e1 = summary(D, diq, dz, sh(p1, k * dA), q1, "  shifted %s DESI z%.2f-%.2f" % (lab, lo, hi))
    c2, e2 = summary(S, siq, sz, sh(p2, k * dA), q2, "  shifted %s SDSS" % lab)
    print("    shifted %s combined %d/%.1f = %.3f" % (lab, len(c1) + len(c2), e1 + e2, (len(c1) + len(c2)) / (e1 + e2)), flush=True)
    D["use"], S["use"] = ud, us
print(time.time() - t0)
