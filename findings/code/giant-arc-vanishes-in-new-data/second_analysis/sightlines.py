# Measurements 2 and 3: observed vs expected Mg II absorbers in the arc volume
import numpy as np, fitsio, time
from geom import *
from lookup import LK, rand_rot
from scipy.spatial import cKDTree

t0 = time.time()
Z1, Z2 = 0.742, 0.862
D1, D2 = dc(Z1), dc(Z2)
AS = np.radians(1.5 / 3600)
P = WORK


def L(f):
    d = np.load(P + f)
    return {k: np.asarray(d[k]).astype(d[k].dtype.newbyteorder("=")) for k in d.files}


def near(a, b, r=AS):
    d, i = cKDTree(b).query(a, distance_upper_bound=r)
    return np.where(np.isfinite(d), i, -1)


def ctrl(ra, dec):
    arc = (ra > 195) & (ra < 232) & (dec > 31) & (dec < 47)
    rm = unit(ra, dec) @ unit(213.7, 53.1) > np.cos(np.radians(2.0))
    return (~arc) & (~rm), rm


def dedupe(iq, z, dz=0.003):
    o = np.lexsort((z, iq))
    d = (iq[o][1:] == iq[o][:-1]) & (np.abs(np.diff(z[o])) < dz)
    k = np.ones(len(iq), bool)
    k[o[1:][d]] = False
    return k


ZB = np.array([0.88, 0.9, 0.95, 1.05, 1.3, 1.6, 1.9, 2.05, 2.15, 2.25, 2.4, 2.7, 2.9, 3.0, 3.1, 3.25, 8])
GB = np.linspace(Z1, Z2, 13)


def build(Q, iq, zabs, nS=18, cls=None, nT=1):
    """per-QSO expected number for the full slice (Q['lam']) and G(z|zq), calibrated on control QSOs of the same kind (Q['use']&Q['ctrl'])"""
    n = len(Q["z"])
    na = np.zeros(n)
    s = (zabs > Z1) & (zabs < Z2) & (iq >= 0)
    np.add.at(na, iq[s], 1)
    Q["na"] = na
    cls = np.zeros(n, int) if cls is None else cls
    lam = np.zeros(n)
    iz = np.clip(np.digitize(Q["z"], ZB) - 1, 0, len(ZB) - 2)
    Q["iz"] = iz
    for c in np.unique(cls[Q["use"]]):
        mc = Q["use"] & (cls == c)
        m = mc & Q["ctrl"]
        # S bins: equal numbers of absorbers per bin
        det = np.repeat(Q["S"][m], na[m].astype(int))
        nb = min(nS, max(2, len(det) // 60))
        qe = np.concatenate([[-np.inf], np.percentile(det, np.linspace(0, 100, nb + 1)[1:-1]), [np.inf]])
        # split the faintest bin further, by number of QSOs
        lowb = Q["S"][m][Q["S"][m] < qe[1]]
        qe = np.concatenate([[-np.inf], np.percentile(lowb, [30, 50, 65, 80, 90]), qe[1:]])
        iS = np.digitize(Q["S"], qe) - 1
        nq = len(qe) - 1
        k = iS * (len(ZB) - 1) + iz
        N = nq * (len(ZB) - 1)
        h = np.bincount(k[m], minlength=N).astype(float).reshape(nq, -1)
        w = np.bincount(k[m], weights=na[m], minlength=N).reshape(nq, -1)
        # shrink cells towards separable prediction (prior weight 5 absorbers)
        rs = w.sum(1) / np.maximum(h.sum(1), 1)
        f = w.sum(0) / np.maximum((h * rs[:, None]).sum(0), 1e-9)
        sep = rs[:, None] * f[None]
        pr = 5.0
        r = np.where(sep > 0, (w + pr) / (h + pr / np.maximum(sep, 1e-12)), 0.0)
        # preserve totals per zq column
        tot = (r * h).sum(0)
        r = r * np.where(tot > 0, w.sum(0) / np.maximum(tot, 1e-12), 0)
        lam[mc] = r[iS[mc], iz[mc]]
    Q["lam"] = lam
    if nT > 1:  # extra correction factor in bins of depth at fixed prediction
        m = Q["use"] & Q["ctrl"]
        te = np.percentile(Q["t"][m], np.linspace(0, 100, nT + 1))
        te[0] = -np.inf
        te[-1] = np.inf
        it = np.digitize(Q["t"], te) - 1
        fc = np.array([na[m & (it == i)].sum() / lam[m & (it == i)].sum() for i in range(nT)])
        print("    depth-bin correction", np.round(fc, 3))
        Q["lam"] = lam * fc[it]
    # g(z|zq group)
    grp = np.where(iz <= 6, 0, iz - 6)
    Q["grp"] = grp
    ng = grp.max() + 1
    mu = (iq >= 0) & s
    mu[mu] = (Q["use"] & Q["ctrl"])[iq[mu]]
    G = np.zeros((ng, len(GB)))
    base = np.histogram(zabs[mu], GB)[0] + 0.0
    base /= base.sum()
    for q in range(ng):
        x = mu.copy()
        x[mu] = grp[iq[mu]] == q
        hh = np.histogram(zabs[x], GB)[0] + 3 * base
        G[q, 1:] = np.cumsum(hh / hh.sum())
    Q["G"] = G


def Gz(Q, idx, z):
    z = np.clip(z, Z1, Z2)
    x = (z - Z1) / (Z2 - Z1) * (len(GB) - 1)
    i = np.clip(x.astype(int), 0, len(GB) - 2)
    f = x - i
    g = Q["grp"][idx]
    return Q["G"][g, i] * (1 - f) + Q["G"][g, i + 1] * f


def expect(Q, idx, lo, hi):
    """expected number per QSO for entry/exit distances"""
    k = np.isfinite(lo)
    e = np.zeros(len(idx))
    e[k] = Q["lam"][idx[k]] * np.maximum(Gz(Q, idx[k], zofd(hi[k])) - Gz(Q, idx[k], zofd(lo[k])), 0)
    return e


def summary(Q, iq, zabs, ch, sel, lab, ew=None):
    """ch: chord arrays for each QSO in index list sel (exact)"""
    E = [expect(Q, sel, ch[0], ch[1]), expect(Q, sel, ch[2], ch[3])]
    pos = np.full(len(Q["z"]), -1)
    pos[sel] = np.arange(len(sel))
    s = (zabs > Z1) & (zabs < Z2) & (iq >= 0)
    s[s] = pos[iq[s]] >= 0
    j = pos[iq[s]]
    d = dc(zabs[s])
    i1 = (d > ch[0][j]) & (d < ch[1][j])
    i2 = (d > ch[2][j]) & (d < ch[3][j])
    path = [np.nansum(np.clip(zofd(ch[1]), Z1, Z2) - np.clip(zofd(ch[0]), Z1, Z2)), np.nansum(np.clip(zofd(ch[3]), Z1, Z2) - np.clip(zofd(ch[2]), Z1, Z2))]
    nsl = (np.isfinite(ch[0]) | np.isfinite(ch[2])).sum()
    O = (i1 | i2).sum()
    T = (E[0] + E[1]).sum()
    print(
        "%-34s sightlines %5d dz-path %.1f | main %d/%.1f sub %d/%.1f | OBS %d EXP %.1f  excess %+.3f +- %.3f(Poisson)"
        % (lab, nsl, sum(path), i1.sum(), E[0].sum(), i2.sum(), E[1].sum(), O, T, O / T - 1, np.sqrt(max(O, 1)) / T),
        flush=True,
    )
    full = Q["lam"][sel].sum()
    return np.where(s)[0][i1 | i2], T


hs, (mra, mde, mz, main, mp) = load_arc()
lk = LK()
rad = 2 * np.sin(np.arccos(lk.cosr) / 2) + 1e-3


def chords(Q):
    sel = np.where(Q["use"] & (Q["ra"] > 199) & (Q["ra"] < 227) & (Q["dec"] > 34) & (Q["dec"] < 44.5) & (Q["lam"] >= 0))[0]
    a = hs[0].chord(Q["u"][sel])
    b = hs[1].chord(Q["u"][sel])
    return sel, (a[0], a[1], b[0], b[1])


def rotations(sets, Eref, T, seed, minfrac=0.6, mind=20, lab="", nmax=1500):
    """sets: list of (Q,iq,zabs). rotated copies of the arc"""
    rng = np.random.default_rng(seed)
    tt = time.time()
    tr = []
    ab = []
    for Q, iq, zabs in sets:
        us = np.where(Q["use"] & ~Q["rm"] & (Q["lam"] > 0))[0]
        s = (zabs > Z1) & (zabs < Z2) & (iq >= 0)
        s[s] = (Q["use"] & ~Q["rm"])[iq[s]]
        ai = np.where(s)[0]
        tr.append((us, cKDTree(Q["u"][us])))
        ab.append((ai, cKDTree(Q["u"][iq[ai]]), dc(zabs[ai])))
    out = []
    Q0 = sets[0][0]
    us0 = tr[0][0]
    while time.time() - tt < T and len(out) < nmax:
        c = Q0["u"][us0[rng.integers(len(us0))]]
        if np.degrees(np.arccos(np.clip(c @ lk.c, -1, 1))) < mind:
            continue
        M = rand_rot(c, lk.c, rng.uniform(0, 2 * np.pi))
        cc = M @ lk.c
        O = E = 0
        for (Q, iq, zabs), (us, t), (ai, ta, da) in zip(sets, tr, ab):
            i = us[np.array(t.query_ball_point(cc, rad), int)] if True else None
            if len(i) == 0:
                continue
            a = lk.get(Q["u"][i] @ M)
            E += expect(Q, i, a[0], a[1]).sum() + expect(Q, i, a[2], a[3]).sum()
            j = np.array(ta.query_ball_point(cc, rad), int)
            if len(j):
                b = lk.get(Q["u"][iq[ai[j]]] @ M)
                d = da[j]
                O += (((d > b[0]) & (d < b[1])) | ((d > b[2]) & (d < b[3]))).sum()
        if E > minfrac * Eref:
            out.append((O, E))
    r = np.array(out, float)
    x = r[:, 0] / r[:, 1] - 1
    pv = np.mean(1 / r[:, 1])
    tot = x.var()
    print(
        "  rotated copies %s: n %d  mean %+.3f  std %.3f  (Poisson part %.3f, extra LSS+calib %.3f)  EXP median %.1f; pct 2.5/16/50/84/97.5 %s max %.2f"
        % (
            lab,
            len(r),
            x.mean(),
            x.std(),
            np.sqrt(pv),
            np.sqrt(max(tot - pv, 0)),
            np.median(r[:, 1]),
            np.round(np.percentile(x, [2.5, 16, 50, 84, 97.5]), 3),
            x.max(),
        ),
        flush=True,
    )
    return r


if __name__ == "__main__":
    fl = L("flags.npz")
    D = L("desi_qso.npz")
    Da = L("desi_abs.npz")
    D["u"] = unit(D["ra"], D["dec"])
    D["S"] = np.clip(D["fg"], 0.01, None) * np.sqrt(D["t"])
    D["ctrl"], D["rm"] = ctrl(D["ra"], D["dec"])
    D["new"] = fl["dnew"]
    D["use"] = (D["z"] > 0.88) & D["new"] & ~D["rm"]
    i = np.clip(np.searchsorted(D["tid"], Da["tid"]), 0, len(D["tid"]) - 1)
    diq = np.where(D["tid"][i] == Da["tid"], i, -1)
    dz = Da["zabs"]
    k = dedupe(diq, dz)
    diq, dz, dew = diq[k], dz[k], Da["ew"][k]
    S = L("sdss_qso.npz")
    Sa = L("anand.npz")
    S["u"] = unit(S["ra"], S["dec"])
    S["S"] = np.clip(S["sn"], 0.01, None)
    S["ctrl"], S["rm"] = ctrl(S["ra"], S["dec"])
    S["new"] = fl["snew"]
    S["use"] = (S["z"] > 0.88) & S["new"] & ~S["rm"]
    S["t"] = S["sn"]
    o = np.argsort(S["key"])
    i = np.clip(np.searchsorted(S["key"][o], Sa["key"]), 0, len(o) - 1)
    siq = np.where(S["key"][o][i] == Sa["key"], o[i], -1)
    sz = Sa["zabs"]
    k = dedupe(siq, sz) | (siq < 0)
    siq, sz, sew = siq[k], sz[k], Sa["ew"][k]
    build(D, diq, dz)
    build(S, siq, sz, cls=(S["plate"] < 3500).astype(int))
    print("built", time.time() - t0, flush=True)
    for nm, Q in (("DESI", D), ("SDSS", S)):
        m = Q["use"] & Q["ctrl"]
        print(nm, "control obs/exp", Q["na"][m].sum(), Q["lam"][m].sum())
        a = Q["use"] & ~Q["ctrl"]
        print("   arc box (RA195-232,Dec31-47) full slice obs/exp", Q["na"][a].sum(), Q["lam"][a].sum())
    sd, cd = chords(D)
    ss, cs = chords(S)
    ad, Ed = summary(D, diq, dz, cd, sd, "DESI new, all")
    as_, Es = summary(S, siq, sz, cs, ss, "SDSS DR16 new, all")
    # combined: each quasar once, keep the survey with the larger expected rate
    j = near(D["u"], S["u"])
    both = (j >= 0) & D["use"]
    both[both] = S["use"][j[both]]
    jd = np.where(both)[0]
    js = j[jd]
    better = D["lam"][jd] >= S["lam"][js]
    print("QSOs in both", len(jd), "DESI kept", better.sum())
    D0 = D["use"].copy()
    S0 = S["use"].copy()
    # recalibrate on the retained populations (same selection in control and arc)
    D["use"][jd[~better]] = False
    S["use"][js[better]] = False
    build(D, diq, dz)
    build(S, siq, sz, cls=(S["plate"] < 3500).astype(int))
    sd, cd = chords(D)
    ss, cs = chords(S)
    ad, Ed = summary(D, diq, dz, cd, sd, "combined: DESI part")
    as_, Es = summary(S, siq, sz, cs, ss, "combined: SDSS part")
    O = len(ad) + len(as_)
    E = Ed + Es
    print("COMBINED  OBS %d EXP %.1f excess %+.3f +- %.3f (Poisson)" % (O, E, O / E - 1, np.sqrt(O) / E))
    np.savez(P + "m2_obs.npz", O=O, E=E, Ed=Ed, Es=Es)
    r = rotations([(S, siq, sz), (D, diq, dz)], E, 45, 11, lab="combined")
    np.save(P + "m2rot.npy", r)
    print("  fraction of copies with excess >= arc", np.mean(r[:, 0] / r[:, 1] >= O / E))
    print(time.time() - t0)
