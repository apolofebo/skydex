# expected cross-spectrum of the lensing map with the red galaxies (third bin): own Eisenstein-Hu + halofit (Takahashi 2012)
import os
import numpy as np
from scipy.integrate import cumulative_trapezoid, quad
from scipy.optimize import brentq

C = 299792.458


class Cosm:
    def __init__(s, h=0.6736, Om=0.3153, Ob=0.0493, ns=0.9649, s8=0.8111):
        s.h, s.Om, s.Ob, s.ns, s.s8 = h, Om, Ob, ns, s8
        s.k = np.geomspace(1e-5, 100, 6000)  # h/Mpc
        s.T = s.eh(s.k)
        P = s.k**ns * s.T**2
        x = s.k * 8
        W = 3 * (np.sin(x) - x * np.cos(x)) / x**3
        A = s8**2 / np.trapezoid(P * W**2 * s.k**3 / (2 * np.pi**2), np.log(s.k))
        s.P0 = A * P
        z = np.linspace(0, 12, 24001)
        E = np.sqrt(Om * (1 + z) ** 3 + 1 - Om)
        s.z = z
        s.E = E
        s.chi = cumulative_trapezoid(C / 100 / E, z, initial=0)  # Mpc/h
        a = np.linspace(0, np.log(1091.0), 200001)
        zz = np.exp(a) - 1
        Or = 4.184e-5 / h**2
        s.chis = np.trapezoid(C / 100 / np.sqrt(Om * (1 + zz) ** 3 + Or * (1 + zz) ** 4 + 1 - Om - Or) * (1 + zz), a)
        zg = np.geomspace(1e-3, 3000, 20000)

        def D(z):
            y = np.linspace(np.log(1 + z), np.log(3000.0), 6000)
            ez = np.sqrt(Om * np.exp(3 * y) + 1 - Om)
            return np.sqrt(Om * (1 + z) ** 3 + 1 - Om) * np.trapezoid(np.exp(2 * y) / ez**3, y)

        g = np.array([D(q) for q in np.linspace(0, 12, 121)])
        s.D = lambda q: np.interp(q, np.linspace(0, 12, 121), g / g[0])

    def eh(s, k):  # Eisenstein & Hu 1998, with baryon wiggles; k in h/Mpc
        h = s.h
        om = s.Om * h * h
        ob = s.Ob * h * h
        fb = ob / om
        fc = 1 - fb
        th = 2.7255 / 2.7
        k = k * h
        zeq = 2.5e4 * om * th**-4
        keq = 7.46e-2 * om * th**-2
        b1 = 0.313 * om**-0.419 * (1 + 0.607 * om**0.674)
        b2 = 0.238 * om**0.223
        zd = 1291 * om**0.251 / (1 + 0.659 * om**0.828) * (1 + b1 * ob**b2)
        Rd = 31.5 * ob * th**-4 * 1000 / zd
        Req = 31.5 * ob * th**-4 * 1000 / zeq
        sd = 2 / (3 * keq) * np.sqrt(6 / Req) * np.log((np.sqrt(1 + Rd) + np.sqrt(Rd + Req)) / (1 + np.sqrt(Req)))
        ks = 1.6 * ob**0.52 * om**0.73 * (1 + (10.4 * om) ** -0.95)
        q = k / (13.41 * keq)
        a1 = (46.9 * om) ** 0.670 * (1 + (32.1 * om) ** -0.532)
        a2 = (12 * om) ** 0.424 * (1 + (45 * om) ** -0.582)
        ac = a1**-fb * a2 ** (-(fb**3))
        bb1 = 0.944 / (1 + (458 * om) ** -0.708)
        bb2 = (0.395 * om) ** -0.0266
        bc = 1 / (1 + bb1 * (fc**bb2 - 1))
        T0 = lambda q, a, b: (lambda L, CC: L / (L + CC * q * q))(np.log(np.e + 1.8 * b * q), 14.2 / a + 386 / (1 + 69.9 * q**1.08))
        f = 1 / (1 + (k * sd / 5.4) ** 4)
        Tc = f * T0(q, 1, bc) + (1 - f) * T0(q, ac, bc)
        y = (1 + zeq) / (1 + zd)
        Gy = y * (-6 * np.sqrt(1 + y) + (2 + 3 * y) * np.log((np.sqrt(1 + y) + 1) / (np.sqrt(1 + y) - 1)))
        ab = 2.07 * keq * sd * (1 + Rd) ** -0.75 * Gy
        bbn = 8.41 * om**0.435
        st = sd / (1 + (bbn / (k * sd)) ** 3) ** (1 / 3)
        bb = 0.5 + fb + (3 - 2 * fb) * np.sqrt((17.2 * om) ** 2 + 1)
        j0 = np.sinc(k * st / np.pi)
        Tb = (T0(q, 1, 1) / (1 + (k * sd / 5.2) ** 2) + ab / (1 + (bb / (k * sd)) ** 3) * np.exp(-((k / ks) ** 1.4))) * j0
        return fb * Tb + fc * Tc

    def plin(s, k, z):
        return np.exp(np.interp(np.log(k), np.log(s.k), np.log(s.P0))) * s.D(z) ** 2

    def pnl(s, k, z):  # Takahashi et al. 2012, w = -1
        kk = s.k
        P = s.P0 * s.D(z) ** 2
        d2 = kk**3 * P / (2 * np.pi**2)
        lk = np.log(kk)
        sig = lambda R: np.trapezoid(d2 * np.exp(-((kk * R) ** 2)), lk)
        if sig(1e-3) < 1:
            return s.plin(k, z)
        R = np.exp(brentq(lambda x: sig(np.exp(x)) - 1, np.log(1e-3), np.log(50)))
        ks = 1 / R
        y2 = (kk * R) ** 2
        g = np.exp(-y2)
        s1 = np.trapezoid(d2 * 2 * y2 * g, lk)
        s2 = np.trapezoid(d2 * (4 * y2 - 4 * y2**2) * g, lk)
        n = s1 - 3
        c = s1**2 + s2
        O = s.Om * (1 + z) ** 3 / (s.Om * (1 + z) ** 3 + 1 - s.Om)
        a = 10 ** (1.5222 + 2.8553 * n + 2.3706 * n**2 + 0.9903 * n**3 + 0.2250 * n**4 - 0.6038 * c)
        b = 10 ** (-0.5642 + 0.5864 * n + 0.5716 * n**2 - 1.5474 * c)
        cc = 10 ** (0.3698 + 2.0404 * n + 0.8161 * n**2 + 0.5869 * c)
        gm = 0.1971 - 0.0843 * n + 0.8460 * c
        al = abs(6.0835 + 1.3373 * n - 0.1959 * n**2 - 5.5274 * c)
        be = 2.0379 - 0.7354 * n + 0.3157 * n**2 + 1.2490 * n**3 + 0.3980 * n**4 - 0.1682 * c
        nu = 10 ** (5.2105 + 3.6902 * n)
        f1, f2, f3 = O**-0.0307, O**-0.0585, O**0.0743
        y = k * R
        dl = k**3 * s.plin(k, z) / (2 * np.pi**2)
        dq = dl * ((1 + dl) ** be / (1 + al * dl)) * np.exp(-(y / 4 + y * y / 8))
        dh = a * y ** (3 * f1) / (1 + b * y**f2 + (cc * f3 * y) ** (3 - gm)) / (1 + nu / y**2)
        return (dq + dh) * 2 * np.pi**2 / k**3


def dndz():
    t = np.loadtxt(os.environ["ARC_DATA"] + "/imaging/main_lrg_pz_dndz_iron_v0.4_dz_0.01.txt")
    z = 0.5 * (t[:, 0] + t[:, 1])
    n = t[:, 5]
    return z, n / n.sum() / 0.01


def ckg(L, b, s=1.0, cos=None, nl=True, parts=False, b_evol=False):
    """b: linear bias (constant), s: slope of the counts, magnification term (5s-2)"""
    c = cos or Cosm()
    z, n = dndz()
    zz = np.arange(0.02, 1.6, 0.02)
    chi = np.interp(zz, c.z, c.chi)
    E = np.sqrt(c.Om * (1 + zz) ** 3 + 1 - c.Om)
    H = 100 * E / C  # h/Mpc
    ng = np.interp(zz, z, n, left=0, right=0)
    ng /= np.trapezoid(ng, zz)
    Wk = 1.5 * c.Om * (100 / C) ** 2 * (1 + zz) * chi * (1 - chi / c.chis)  # per Mpc/h
    zs = z
    cs = np.interp(zs, c.z, c.chi)
    q = np.array([np.trapezoid(np.where(cs > x, n * (1 - x / np.maximum(cs, 1e-9)), 0), zs) for x in chi]) / np.trapezoid(n, zs)
    Wm = (5 * s - 2) * 1.5 * c.Om * (100 / C) ** 2 * (1 + zz) * chi * q
    zeff = np.trapezoid(ng**2 * H / chi**2 * zz, zz) / np.trapezoid(ng**2 * H / chi**2, zz)
    bz = b * (c.D(zeff) / c.D(zz) if b_evol else 1)
    Pt = [(c.pnl if nl else c.plin) for _ in [0]][0]
    Pz = np.array([Pt((L + 0.5) / x, q0) for x, q0 in zip(chi, zz)])
    g = np.trapezoid((Wk * bz * ng * H / chi**2 / H)[:, None] * Pz, zz, axis=0)
    m = np.trapezoid((Wk * Wm / chi**2 / H)[:, None] * Pz, zz, axis=0)
    gg = np.trapezoid((bz**2 * ng**2 * H / chi**2)[:, None] * Pz, zz, axis=0)
    return (g, m, gg, zeff) if parts else g + m


if __name__ == "__main__":
    c = Cosm()
    print("chi* %.0f Mpc" % (c.chis / c.h), "growth D(0.79) %.4f" % c.D(0.79))
    R = 8
    print(
        "sigma8 check %.4f"
        % np.sqrt(
            np.trapezoid(
                c.P0 * c.k**3 / 2 / np.pi**2 * (3 * (np.sin(c.k * R) - c.k * R * np.cos(c.k * R)) / (c.k * R) ** 3) ** 2, np.log(c.k)
            )
        )
    )
    for k in (0.01, 0.05, 0.1, 0.2, 0.5, 1.0):
        print(
            "k %.2f  Plin(z=0) %.1f  boost z=0 %.3f  z=0.8 %.3f"
            % (
                k,
                c.plin(np.array([k]), 0)[0],
                c.pnl(np.array([k]), 1e-6)[0] / c.plin(np.array([k]), 1e-6)[0],
                c.pnl(np.array([k]), 0.8)[0] / c.plin(np.array([k]), 0.8)[0],
            )
        )
    L = np.array([10, 30, 50, 100, 200, 300, 400.0])
    g, m, gg, ze = ckg(L, 2.1, parts=True)
    print("zeff", ze)
    print("L", L)
    print("kg gal part", g)
    print("magnification share", m / g)
    print("linear/nonlinear", ckg(L, 2.1, nl=False, parts=True)[0] / g)
    # check of kappa-kappa against Planck signal
