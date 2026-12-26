# all volumes together, in the galactic frame, templates drawn directly there (independent check of the rotation code)
import os
import numpy as np, healpy as hp, sys, time
from vol import *
from rot import *

A_rho = A.rho
O = os.environ["ARC_WORK"] + "/second_weighing/"
NS = 512
l = np.arange(LM + 1)
hp8 = (l >= 8).astype(float)
S = np.load(O + "spec.npz")["S"]
dO = hp.nside2pixarea(NS)
VOL = ["Giant Arc", "Huge-LQG", "U1.28", "U1.11", "Big Ring", "Giant Ring"]
cl = np.array([CLAIM[v] for v in VOL])


def build():
    v = np.stack(hp.pix2vec(NS, np.arange(hp.nside2npix(NS))), 1) @ G  # galactic pixel -> equatorial direction
    V = volumes()
    Ts = [V[n].los(v)[0] for n in VOL]
    cut = V["Giant Ring"]
    old = cut.ins
    cut.ins = lambda Q: old(Q) & ~V["Giant Arc"].ins(Q) & ~V["Big Ring"].ins(Q)
    Ts.append(cut.los(v)[0])
    a = [hp.map2alm(T, lmax=LM, iter=1) for T in Ts]
    np.savez(O + "joint_t.npz", a=np.array(a), T=np.array(Ts, dtype=np.float32))
    return a


def filt(a, lo):
    return hp.almxfl(a, np.where(l >= lo, 1 / S, 0))


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
        sys.exit()
    a = list(np.load(O + "joint_t.npz")["a"])
    lo = int(sys.argv[2])
    M = np.load(O + "mask_512.npy")
    F = [filt(x, lo) for x in a]
    T8 = [hp.alm2map(hp.almxfl(x, hp8), NS, lmax=LM) for x in a]
    fm = [hp.alm2map(x, NS, lmax=LM) for x in F]
    sets = {
        "claims added up": (list(range(6)), cl),
        "arc cut out of the Giant Ring": ([0, 1, 2, 3, 4, 6], cl),
        "quasar groups only": ([1, 2, 3], cl[1:4]),
        "arc and rings only": ([0, 4, 6], cl[[0, 4, 5]]),
    }
    if sys.argv[1] == "true":
        W = np.where(np.arange(len(l)) >= lo, 1 / S, 0)
        N = np.array([[(fm[i] * M * T8[j]).sum() * dO for j in range(7)] for i in range(7)])
        C = np.array([[((2 * l + 1) * S * hp.alm2cl(F[i], F[j])).sum() for j in range(7)] for i in range(7)])
        q = list(range(6))
        sg = np.sqrt(np.diag(C)) / np.diag(N)
        print("correlation of the single errors\n", np.round((C / np.sqrt(np.outer(np.diag(C), np.diag(C))))[:6, :6], 2))
        vol = np.array([4.1589e7, 6.9743e7, 3.9924e7, 5.1358e7, 2.1801e7, 5.5330e7])
        cov1 = C / np.outer(np.diag(N), np.diag(N))
        for t in ("pr4mv", "pr3mv", "pr4tt", "pr4pp", "pr4mvdm"):
            k = np.load(O + f"map_{t}.npy") * M
            x = np.array([(fm[i] * k).sum() * dO for i in range(7)])
            d1 = x / np.diag(N)
            print("\n" + t, "single:", " ".join(f"{n} {d1[i]:+.3f}+-{sg[i]:.3f}" for i, n in enumerate(VOL + ["Ring w/o arc, Big Ring"])))
            inv = np.linalg.inv(N[:6, :6])
            dj = inv @ x[:6]
            cj = inv @ C[:6, :6] @ inv.T
            print("   fitted together:", " ".join(f"{n} {dj[i]:+.3f}+-{np.sqrt(cj[i,i]):.3f}" for i, n in enumerate(VOL)))
            for nm, (ii, c) in sets.items():
                A = c @ x[ii] / (c @ N[np.ix_(ii, ii)] @ c)
                e = np.sqrt(c @ C[np.ix_(ii, ii)] @ c) / (c @ N[np.ix_(ii, ii)] @ c)
                print(f"   share of the claims, {nm}: {A:+.3f}+-{e:.3f}")
            m = vol * d1[:6]
            mc = vol * cl
            print(
                "   mass excess sum %.3e +- %.1e of claimed %.3e = %.3f+-%.3f"
                % (
                    m.sum() * A_rho,
                    np.sqrt(vol @ cov1[:6, :6] @ vol) * A_rho,
                    mc.sum() * A_rho,
                    m.sum() / mc.sum(),
                    np.sqrt(vol @ cov1[:6, :6] @ vol) / mc.sum(),
                )
            )
    else:  # random places of the whole set, turned rigidly
        seed, n = int(sys.argv[3]), int(sys.argv[4])
        rng = np.random.default_rng(7000 + seed)
        ii, c = sets["arc cut out of the Giant Ring"]
        Ft = sum(q * F[i] for i, q in zip(ii, c))
        Tt = sum(q * T8[i] for i, q in zip(ii, c))
        fmt = hp.alm2map(Ft, NS, lmax=LM)
        FT = hp.map2alm(fmt * Tt, lmax=LM, iter=1)
        FF = hp.map2alm(fmt**2, lmax=LM, iter=1)
        n0 = FT[0].real * np.sqrt(4 * np.pi)
        f0 = FF[0].real * np.sqrt(4 * np.pi)
        e = np.sqrt(((2 * l + 1) * S * hp.alm2cl(Ft)).sum()) / n0
        ce = [G @ s.c for s in volumes().values()]
        mid = sum(ce)
        mid /= np.linalg.norm(mid)
        mk = np.load(O + "mk_mask.npy")
        ks = [np.load(O + f"mk_{t}.npy") for t in ("pr4mv", "pr3mv", "pr4tt", "pr4pp", "pr4mvdm")]
        out = []
        t0 = time.time()
        tr = 0
        F0 = frame(mid)
        while len(out) < n and time.time() - t0 < 105:
            tr += 1
            s = rng.choice([-1, 1]) * rng.uniform(np.sin(np.radians(35)), 1)
            p = rng.uniform(0, 2 * np.pi)
            R = frame(np.array([np.sqrt(1 - s * s) * np.cos(p), np.sqrt(1 - s * s) * np.sin(p), s]), rng.uniform(0, 2 * np.pi)) @ F0.T
            nc = [R @ x for x in ce]
            if min(abs(x[2]) for x in nc) < np.sin(np.radians(33)) or max(x @ y for x in nc for y in ce) > np.cos(np.radians(15)):
                continue
            m = to_local(mk, R)
            cv, cf = dot(FT, m) / n0, dot(FF, m) / f0
            if min(cv, cf) < 0.8:
                continue
            out.append([dot(Ft, to_local(k, R)) / dot(FT, m) for k in ks] + [cv, cf])
        np.save(O + f"jrand_{lo}_{seed}.npy", np.array(out))
        o = np.array(out)
        print(
            "seed",
            seed,
            "tries",
            tr,
            "accepted",
            len(o),
            "gauss %.3f" % e,
            "mean",
            o[:, :5].mean(0).round(3),
            "sd",
            o[:, :5].std(0, ddof=1).round(3),
            "%.0fs" % (time.time() - t0),
        )
