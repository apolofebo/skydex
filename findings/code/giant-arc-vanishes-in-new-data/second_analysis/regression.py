# Measurement 2, second calibration: Poisson regression in flux, depth, z_qso and imaging region
import sightlines
from sightlines import *
from astropy.coordinates import SkyCoord
import astropy.units as un


def glm(Q, iq, zabs, X, Y, usenorth=True, label="", ridge=1e-3):
    sightlines.build(Q, iq, zabs)  # sets na, iz, grp, G (and a binned lam, replaced below)
    na = Q["na"]
    m = Q["use"] & Q["ctrl"]
    x = (X - X[m].mean()) / X[m].std()
    y = (Y - Y[m].mean()) / Y[m].std()
    x = np.clip(x, -3, 4)
    y = np.clip(y, -4, 4)
    nz = len(ZB) - 1
    no = Q["north"].astype(int)

    def F(x, y, iz, no):
        c = [np.ones_like(x), x, x**2, x**3, x**4, y, y**2, y**3, x * y, x**2 * y, x * y**2]
        if usenorth:
            c += [no, no * x]
        c = np.stack(c, 1)
        d = np.zeros((len(x), nz))
        d[np.arange(len(x)), iz] = 1
        ref = 3
        return np.concatenate([c, np.delete(d, ref, 1)], 1)

    bx = np.round(x / 0.12).astype(int) + 100
    by = np.round(y / 0.12).astype(int) + 100
    k = ((bx * 1000 + by) * 100 + Q["iz"]) * 2 + no
    u, inv = np.unique(k[m], return_inverse=True)
    h = np.bincount(inv).astype(float)
    w = np.bincount(inv, weights=na[m])
    xc = np.bincount(inv, weights=x[m]) / h
    yc = np.bincount(inv, weights=y[m]) / h
    ic = np.zeros(len(u), int)
    ic[inv] = Q["iz"][m]
    nc = np.zeros(len(u))
    nc[inv] = no[m]
    A = F(xc, yc, ic, nc)
    be = np.zeros(A.shape[1])
    be[0] = np.log(w.sum() / h.sum())
    for it in range(40):
        eta = np.clip(A @ be, -25, 1)
        mu = h * np.exp(eta)
        H = (A * mu[:, None]).T @ A + ridge * np.eye(A.shape[1])
        st = np.linalg.solve(H, A.T @ (w - mu) - ridge * be)
        st *= min(1, 3 / np.abs(st).max())
        be += st
        if np.abs(st).max() < 1e-6:
            break
    lam = np.zeros(len(x))
    s = Q["use"]
    for i in range(0, 1):
        idx = np.where(s)[0]
        for a in range(0, len(idx), 200000):
            j = idx[a : a + 200000]
            lam[j] = np.exp(np.clip(F(x[j], y[j], Q["iz"][j], no[j]) @ be, -25, 1))
    Q["lam"] = lam


def setup():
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
    diq, dz = diq[k], dz[k]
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
    siq, sz = siq[k], sz[k]
    for Q in (D, S):
        b = SkyCoord(Q["ra"] * un.deg, Q["dec"] * un.deg).galactic.b.deg
        Q["b"] = b
        Q["north"] = (Q["dec"] > 32.375) & (b > 0)
        Q["box"] = (Q["ra"] > 195) & (Q["ra"] < 232) & (Q["dec"] > 31) & (Q["dec"] < 47)
    return D, diq, dz, S, siq, sz


if __name__ == "__main__":
    t0 = time.time()
    D, diq, dz, S, siq, sz = setup()
    arcn = lk
    XD = np.log10(np.clip(D["fg"], 0.02, None))
    YD = np.log10(np.clip(D["t"], 1, None))
    XS = np.log10(np.clip(S["sn"], 0.1, None))
    g = S["mag"][:, 1].astype(float)
    YS = np.where((g > 14) & (g < 26), g, 21.5)
    f = lambda Q, s: "%d/%.0f=%.3f+-%.3f" % (
        Q["na"][s].sum(),
        Q["lam"][s].sum(),
        Q["na"][s].sum() / Q["lam"][s].sum(),
        np.sqrt(Q["na"][s].sum()) / Q["lam"][s].sum(),
    )
    zb = [0.45, 0.60, 0.742, 0.862, 1.0, 1.15]
    for nm, Q, iq, za, X, Y in (("DESI", D, diq, dz, XD, YD), ("SDSS", S, siq, sz, XS, YS)):
        keep = Q["use"].copy()
        for lo, hi in zip(zb[:-1], zb[1:]):
            sightlines.Z1, sightlines.Z2 = lo, hi
            sightlines.GB = np.linspace(lo, hi, 13)
            Q["use"] = keep & (Q["z"] > hi + 0.03 if hi > 0.87 else True)
            glm(Q, iq, za, X, Y)
            u = Q["use"]
            c = Q["ctrl"]
            print(
                nm,
                "z %.3f-%.3f" % (lo, hi),
                "box",
                f(Q, u & Q["box"]),
                "N ctrl",
                f(Q, u & c & Q["north"]),
                "S ctrl",
                f(Q, u & c & ~Q["north"]),
                "NGC Dec25-31",
                f(Q, u & c & (Q["b"] > 0) & (Q["dec"] > 22) & (Q["dec"] < 31)),
                end=" | ",
            )
            if nm == "DESI":
                for a, b in ((1, 1), (2, 2), (3, 9)):
                    s = u & Q["box"] & (Q["nt"] >= a) & (Q["nt"] <= b)
                    print("nt%d" % a, f(Q, s), end=" ")
            print("", flush=True)
        Q["use"] = keep
    print(time.time() - t0)
