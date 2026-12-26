# control: PR4 / PR3 lensing x imaging red galaxies, third bin; full forward model of the masked cross-spectrum
import os
import numpy as np, healpy as hp
from scipy.special import eval_legendre
from theory import *

O = os.environ["ARC_WORK"] + "/second_weighing/"
LM = 400
l = np.arange(LM + 1)
x, wt = np.polynomial.legendre.leggauss(1300)
P = np.zeros((LM + 1, len(x)))
P[0] = 1
P[1] = x
for i in range(2, LM + 1):
    P[i] = ((2 * i - 1) * x * P[i - 1] - (i - 1) * P[i - 2]) / i
xi = lambda c: ((2 * l + 1) * c / (4 * np.pi)) @ P
back = lambda f: 2 * np.pi * (P * wt) @ f


def pseudo(c, wl):
    return back(xi(c) * xi(wl))  # expected cross pseudo-spectrum with masks of cross-spectrum wl


gm = np.load(O + "mk_gmask_E.npy")
gd = np.load(O + "mk_gal_E.npy")
km = np.load(O + "mk_mask.npy")
wl = hp.alm2cl(km, gm)
f2 = ((2 * l + 1) * wl).sum() / (4 * np.pi)
Mgal = hp.alm2map(gm, 512, lmax=LM)
M = np.load(O + "mask_512.npy")
print("overlap fsky %.4f" % ((Mgal * M).mean()))
L = np.arange(LM + 1).astype(float)
b = 2.1
s = 1.0
g, m, gg, ze = ckg(np.maximum(L, 1), b, s=s, parts=True)
g[:8] = 0
m[:8] = 0
hp8 = l >= 8
tg, tm = pseudo(g, wl), pseudo(m, wl)
fg = hp.alm2cl(gm).dot(2 * l + 1) / (4 * np.pi)
cgg = hp.alm2cl(gd) / fg
sp = np.load(O + "spec.npz")
print(
    "galaxy auto at L=100,200: %.2e %.2e, theory with b=2.1 %.2e %.2e (plus shot noise)"
    % (cgg[80:120].mean(), cgg[180:220].mean(), gg[100], gg[200])
)
for t in ("pr4mv", "pr3mv", "pr4tt", "pr4pp", "pr4mvdm"):
    k = np.load(O + f"mk_{t}.npy")
    c = hp.alm2cl(k, gd)
    ck = hp.alm2cl(k) / np.mean(M**2)
    out = []
    v = (ck * cgg + (c / f2) ** 2) / ((2 * l + 1) * f2) * f2**2
    for a, z in ((8, 20), (21, 50), (51, 100), (101, 200), (201, 400), (8, 100), (8, 400)):
        q = np.arange(a, z + 1)
        T = (tg + tm)[q]
        A = (T * c[q] / v[q]).sum() / (T**2 / v[q]).sum()
        e = 1 / np.sqrt((T**2 / v[q]).sum())
        out.append(f"L{a}-{z}: {A:.3f}+-{e:.3f}")
    print(t, "  ".join(out))
q = np.arange(8, 401)
print(
    "magnification share of expected signal, L 8-20, 51-100, 201-400:",
    (tm / (tg + tm))[8:21].mean(),
    (tm / (tg + tm))[51:101].mean(),
    (tm / (tg + tm))[201:].mean(),
)
np.savez(O + "ckg.npz", g=g, m=m)
