# templates and filters in the frame of each volume (pole = centre, local x axis = towards increasing RA, psi=0)
import os
import numpy as np, healpy as hp, time
from scipy.spatial import cKDTree
from vol import *
from rot import *

NS = 512
O = os.environ["ARC_WORK"] + "/second_weighing/"
t0 = time.time()
M = np.load(O + "mask_512.npy")
l = np.arange(LM + 1)


def pcl(tag):
    a = np.load(O + f"mk_{tag}.npy")
    return hp.alm2cl(a) / np.mean(M**2)


cl = {t: pcl(t) for t in ("pr4mv", "pr4tt", "pr4pp", "pr3mv")}
nl = np.loadtxt(os.environ["ARC_DATA"] + "/planck/pr3/COM_Lensing_4096_R3.00/MV/nlkk.dat")


def smooth(c):  # running mean in L, width ~ 0.25 L
    out = np.zeros(LM + 1)
    for L in range(LM + 1):
        a, b = max(8, int(L * 0.85)), min(LM, int(np.ceil(L * 1.15)) + 2)
        q = np.arange(a, max(a + 4, b + 1))
        q = q[q <= LM]
        out[L] = ((2 * q + 1) * c[q]).sum() / (2 * q + 1).sum()
    return out


S = smooth(cl["pr4mv"])
np.savez(O + "spec.npz", S=S, **cl, nl=nl)
for L in (8, 10, 15, 20, 30, 50, 80, 120, 200, 300, 400):
    print(
        L,
        "PR4 total %.2e  TT %.2e PP %.2e PR3 %.2e | PR3 file S+N %.2e N %.2e"
        % (S[L], smooth(cl["pr4tt"])[L], smooth(cl["pr4pp"])[L], smooth(cl["pr3mv"])[L], nl[L, 2], nl[L, 1]),
    )
v = np.stack(hp.pix2vec(NS, np.arange(hp.nside2npix(NS))), 1)
dO = hp.nside2pixarea(NS)
hp8 = (l >= 8).astype(float)
out = {}
for n, s in volumes().items():
    R = frame(s.c)
    T, len_ = s.los(v @ R.T)  # local pixel -> sky direction
    ta = hp.map2alm(T, lmax=LM, iter=1)
    T8 = hp.alm2map(hp.almxfl(ta, hp8), NS, lmax=LM)
    F = {}
    for lm in (8, 15, 30):
        F[f"MF{lm}"] = hp.almxfl(ta, np.where(l >= lm, 1 / S, 0))
    F["MF8_100"] = hp.almxfl(ta, np.where((l >= 8) & (l <= 100), 1 / S, 0))
    F["MF8_200"] = hp.almxfl(ta, np.where((l >= 8) & (l <= 200), 1 / S, 0))
    foot = T > 0.0
    d = 2 * np.degrees(np.arcsin(cKDTree(v[foot]).query(v, distance_upper_bound=0.25)[0].clip(0, 2) / 2))
    d[foot] = 0
    for a, b, k in ((0.5, 3.0, "AP3"), (1.0, 6.0, "AP6")):
        ring = (d > a) & (d < b)
        g = np.where(foot, 1 / foot.sum(), 0) - np.where(ring, 1 / ring.sum(), 0)
        F[k] = hp.almxfl(hp.map2alm(g, lmax=LM, iter=1), hp8)
    r = dict(R=R, c=s.c, ta=ta)
    msg = []
    for k, f in F.items():
        fm = hp.alm2map(f, NS, lmax=LM)
        r["F_" + k] = f
        r["FT_" + k] = hp.map2alm(fm * T8, lmax=LM, iter=1)
        r["FF_" + k] = hp.map2alm(fm * fm, lmax=LM, iter=1)
        nrm = (fm * T8).sum() * dO
        sig = np.sqrt((S * (2 * l + 1) * hp.alm2cl(f)).sum()) / nrm
        r["N_" + k] = nrm
        r["sig_" + k] = sig
        msg.append(f"{k} {sig:.3f}")
    sn = np.cumsum((2 * l + 1) * hp.alm2cl(ta) * np.where(l >= 8, 1 / S, 0))
    print(
        f"{n:12s} footprint {foot.sum()*dO*3282.8:.0f} deg2, longest chord {len_.max():.0f} Mpc, T max {T.max():.4f}, mean {T[foot].mean():.4f} | Gaussian sigma of delta:",
        "  ".join(msg),
        "| share of (S/N)^2 below L=30,60,100,200: ",
        np.round(sn[[30, 60, 100, 200]] / sn[-1], 3),
        "%.0fs" % (time.time() - t0),
        flush=True,
    )
    np.savez(O + "t_" + n.replace(" ", "_") + ".npz", **r)
    np.save(O + "T_" + n.replace(" ", "_") + ".npy", T.astype(np.float32))
