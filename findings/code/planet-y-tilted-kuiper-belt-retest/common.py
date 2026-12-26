"""Shared pieces: file locations, planet positions, orbital elements, and the fast integrator in integrator.c.

Needs gcc and a processor with AVX-512.  Planet positions come from JPL's DE440 (de440s.bsp in ./data, from
https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp ).
"""
import ctypes, os, subprocess
import numpy as np
from numpy.ctypeslib import ndpointer

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("BELT_DATA", os.path.join(HERE, "data"))
AU, YEAR = 149597870.700, 365.25 * 86400
KM3 = np.array([132712440041.93938 + 22031.868551 + 324858.592 + 398600.435507 + 4902.800118 + 42828.375816,
                126712764.10, 37940584.8418, 5794556.4, 6836527.10058])   # Sun with inner planets, J, S, U, N
GM = KM3 / AU**3 * YEAR**2                                                 # au^3 / yr^2
MU, SUN, EARTH = GM.sum(), 132712440041.93938 / AU**3 * YEAR**2, 398600.435507 / AU**3 * YEAR**2
NEAR = np.array([3.0, 1.2, 1.5, 1.6, 2.6])   # au: closer than this to a body, a careful adaptive step takes over
D = np.pi / 180


def library(name):
    """compile name.c once and load it"""
    os.makedirs(DATA, exist_ok=True)
    so, src = os.path.join(DATA, name + ".so"), os.path.join(HERE, name + ".c")
    if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
        part = "%s.%d" % (so, os.getpid())                  # several programs may start at once: compile aside, then rename
        subprocess.check_call(["gcc", "-O3", "-march=native", "-fPIC", "-shared", "-o", part, src, "-lm"])
        os.replace(part, so)
    return ctypes.CDLL(so)


def array(t=np.float64):
    return ndpointer(t, flags="C")


_kernel, _integrator = None, None


def planets(jd):
    """barycentric ecliptic J2000 positions (au) and velocities (au/yr) of the Sun, J, S, U and N"""
    global _kernel
    from jplephem.spk import SPK
    if _kernel is None:
        _kernel = SPK.open(os.path.join(DATA, "de440s.bsp"))
    c, s = np.cos(84381.448 / 3600 * D), np.sin(84381.448 / 3600 * D)
    R, r, v = np.array([[1, 0, 0], [0, c, s], [0, -s, c]]), [], []
    for body in (10, 5, 6, 7, 8):
        p, w = _kernel[0, body].compute_and_differentiate(jd)
        r.append(R @ p / AU)
        v.append(R @ w / AU * 365.25)
    r, v = np.array(r), np.array(v)
    return r - (GM[:, None] * r).sum(0) / MU, v - (GM[:, None] * v).sum(0) / MU


def integrate(X, r, v, T, dt=0.4, times=None, gm=GM, near=NEAR, rmax=5000.0, rmin=3.0):
    """massless objects X (n x 6) in the field of the planets.  Returns times, states, planet states, flags"""
    global _integrator
    if _integrator is None:
        _integrator = library("integrator")
        d = array()
        _integrator.run.argtypes = [ctypes.c_int, d, d, d, d, ctypes.c_int, d, ctypes.c_double, ctypes.c_long, array(np.int64), ctypes.c_int,
                                    d, ctypes.c_void_p, ctypes.c_double, ctypes.c_double, d]
    X, steps = np.ascontiguousarray(X, dtype=float).copy(), int(round(T / dt))
    k = np.array(sorted({0, steps} if times is None else set(np.rint(np.asarray(times) / dt).astype(int))), dtype=np.int64)
    out, po, flag = np.empty((len(k), len(X), 6)), np.empty((len(k), len(gm), 6)), np.zeros(len(X))
    c = np.ascontiguousarray
    _integrator.run(len(gm) - 1, c(gm), c(r), c(v), c(near), len(X), X, dt, steps, k, len(k), out, po.ctypes.data, rmax, rmin, flag)
    return k * dt, out, po, flag


def elements(S, mu=MU):
    """a, e, i, node, argument of perihelion, mean anomaly (radians) from states [..., 6]"""
    r, v = S[..., :3], S[..., 3:]
    R, rv = np.sqrt((r * r).sum(-1)), (r * v).sum(-1)
    a = 1 / (2 / R - (v * v).sum(-1) / mu)
    h = np.cross(r, v)
    i, O = np.arccos(np.clip(h[..., 2] / np.sqrt((h * h).sum(-1)), -1, 1)), np.arctan2(h[..., 0], -h[..., 1])
    ec, es = 1 - R / a, rv / np.sqrt(mu * np.abs(a))
    e, E = np.sqrt(ec**2 + es**2), np.arctan2(es, ec)
    nu = np.arctan2(np.sqrt(np.clip(1 - e * e, 0, None)) * np.sin(E), np.cos(E) - e)
    c, s = np.cos(O), np.sin(O)
    u = np.arctan2((-r[..., 0] * s + r[..., 1] * c) * np.cos(i) + r[..., 2] * np.sin(i), r[..., 0] * c + r[..., 1] * s)
    T = 2 * np.pi
    return a, e, i, O % T, (u - nu) % T, (E - es) % T


def states(a, e, i, O, w, M, mu=MU):
    """states [..., 6] from elements (radians)"""
    a, e, i, O, w, M = map(np.asarray, (a, e, i, O, w, M))
    M = np.mod(M + np.pi, 2 * np.pi) - np.pi
    E = M + 0.85 * e * np.sign(np.sin(M))
    for _ in range(60):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    r, n, f = a * (1 - e * np.cos(E)), np.sqrt(mu / a**3), np.sqrt(1 - e * e)
    x, y, vx, vy = a * (np.cos(E) - e), a * f * np.sin(E), -a * a * n * np.sin(E) / r, a * a * n * f * np.cos(E) / r
    cO, sO, cw, sw, ci, si = np.cos(O), np.sin(O), np.cos(w), np.sin(w), np.cos(i), np.sin(i)
    P = np.stack([cO * cw - sO * sw * ci, sO * cw + cO * sw * ci, sw * si], -1)
    Q = np.stack([-cO * sw - sO * cw * ci, -sO * sw + cO * cw * ci, cw * si], -1)
    return np.concatenate([P * x[..., None] + Q * y[..., None], P * vx[..., None] + Q * vy[..., None]], -1)
