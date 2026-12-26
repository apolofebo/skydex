# all estimators at one or many places. usage: place.py random seed n | place.py true
import os
import numpy as np, healpy as hp, sys, time
from rot import *

O = os.environ["ARC_WORK"] + "/second_weighing/"
VOL = ["Giant Arc", "Huge-LQG", "U1.28", "U1.11", "Big Ring", "Giant Ring"]
FIL = ["MF8", "MF15", "MF30", "MF8_100", "MF8_200", "AP3", "AP6"]
MAPS = ["pr4mv", "pr3mv", "pr4tt", "pr4pp", "pr4mvdm", "pr3mvdm", "mask", "gal_E", "gmask_E"]
Tm = {n: dict(np.load(O + "t_" + n.replace(" ", "_") + ".npz")) for n in VOL}
A = [np.load(O + f"mk_{m}.npy") for m in MAPS]


def look(R, vols=VOL):
    """R: local -> galactic. Returns numerators [vol,fil,map] and coverages"""
    B = []
    for i in range(0, len(A), 3):
        x = [a.astype(np.complex128).copy() for a in A[i : i + 3]]
        hp.rotate_alm(x, lmax=LM, matrix=R.T)
        B += x
    num = np.zeros((len(vols), len(FIL), 6))
    nrm = np.zeros((len(vols), len(FIL)))
    cov = nrm.copy()
    g = nrm.copy()
    gn = nrm.copy()
    for i, n in enumerate(vols):
        t = Tm[n]
        for j, f in enumerate(FIL):
            for k in range(6):
                num[i, j, k] = dot(t["F_" + f], B[k])
            nrm[i, j] = dot(t["FT_" + f], B[6])
            cov[i, j] = dot(t["FF_" + f], B[6]) / (t["FF_" + f][0].real * np.sqrt(4 * np.pi))
            g[i, j] = dot(t["F_" + f], B[7])
            gn[i, j] = dot(t["FT_" + f], B[8])
    return num, nrm, cov, g, gn


if __name__ == "__main__":
    if sys.argv[1] == "random":
        seed, n = int(sys.argv[2]), int(sys.argv[3])
        rng = np.random.default_rng(1000 + seed)
        t0 = time.time()
        eq = lambda ra, de: np.array(
            [np.cos(np.radians(de)) * np.cos(np.radians(ra)), np.cos(np.radians(de)) * np.sin(np.radians(ra)), np.sin(np.radians(de))]
        )
        avoid = [G @ eq(214.5, 45), G @ eq(163, 8)]
        out = []
        pos = []
        while len(out) < n:
            s = rng.choice([-1, 1]) * rng.uniform(np.sin(np.radians(35)), 1)
            p = rng.uniform(0, 2 * np.pi)
            c = np.array([np.sqrt(1 - s * s) * np.cos(p), np.sqrt(1 - s * s) * np.sin(p), s])
            if max(c @ a for a in avoid) > np.cos(np.radians(25)):
                continue
            psi = rng.uniform(0, 2 * np.pi)
            out.append(look(frame(c, psi)))
            pos.append((*c, psi))
        np.savez(
            O + f"rand_{seed}.npz",
            num=np.array([o[0] for o in out]),
            nrm=np.array([o[1] for o in out]),
            cov=np.array([o[2] for o in out]),
            g=np.array([o[3] for o in out]),
            gn=np.array([o[4] for o in out]),
            pos=np.array(pos),
        )
        print("chunk", seed, len(out), "%.0f s" % (time.time() - t0), flush=True)
