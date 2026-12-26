"""Propagate a barycentric orbit with frozen JPL geometry and fit to subsets."""

import ctypes as c
import numpy as np
import pandas as pd
from pathlib import Path
import subprocess, tempfile

with tempfile.TemporaryDirectory() as stage:
    lib = Path(stage) / "particle.so"
    subprocess.run(
        ["c++", "-O3", "-std=c++17", "-fPIC", "-shared", "engine.cpp", "-o", str(lib)],
        check=True,
    )
    eng = c.CDLL(str(lib)).integrate
arr = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
eng.argtypes = [arr, c.c_double, c.c_int, c.c_int, arr, arr, c.c_int, arr, arr, arr]
eng.restype = None
import json

from scipy.optimize import least_squares
import seed, os

au = 149597870.7
gm = 0.0002959122082855911
sec = 206264.806247


def norm(v):
    return np.linalg.norm(v, axis=-1)


def unit(v):
    return v / norm(v)[..., None]


def axes(ra, dec):
    a, d = np.deg2rad([ra, dec])
    c, s = np.cos, np.sin
    return [
        np.stack(l, axis=-1)
        for l in [
            [c(a) * c(d), s(a) * c(d), s(d)],
            [-s(a), c(a), 0 * a],
            [-c(a) * s(d), -s(a) * s(d), c(d)],
        ]
    ]


def ang(v):
    u = unit(v)
    return np.rad2deg(np.arctan2(u[..., 1], u[..., 0])) % 360, np.rad2deg(
        np.arcsin(u[..., 2])
    )


step = 10.0
lo = -460
hi = 32
pp = np.vstack([np.loadtxt("knots%d.csv" % i, delimiter=",") for i in range(3)])
gmarr = seed.GM.copy()
assert pp.shape == ((hi - lo) * 2 + 1, 27)


def calc(s, t, ob):
    z = np.zeros(ob.shape)
    eng(
        np.ascontiguousarray(s),
        step,
        lo,
        hi,
        pp,
        gmarr,
        len(t),
        np.ascontiguousarray(t - 61200),
        np.ascontiguousarray(ob),
        z,
    )
    return z


def fit(q, start, sig=0.13, prior=False):
    tm = q.tdb.to_numpy()
    ob = q[["ox", "oy", "oz"]].to_numpy()
    x, y, z = axes(q.ra.values, q.dec.values)

    def cost(s, res=False):
        p = calc(s, tm, ob) - x
        r = np.c_[(p * y).sum(1), (p * z).sum(1)] * sec
        if res:
            return r
        c = (r / np.broadcast_to(sig, len(r))[:, None]).flatten()
        return (
            np.r_[c, (s - start) / np.r_[5, 5, 5, 0.00045, 0.00045, 0.00045]]
            if prior
            else c
        )

    a = least_squares(cost, start, x_scale="jac", max_nfev=90, xtol=1.0e-12)
    return a.x, cost(a.x, True), a.jac


def seeds():
    d = pd.read_csv("mpc.csv")
    w = d[(d.H < 5.7) & (d.opp <= 2) & (d.H > 1)].sort_values("H").copy()
    st = (seed.start(w).reshape(-1, 3) @ seed.ROT).reshape(-1, 6)
    return dict(zip(w.name.str.replace(" ", ""), st))


def elements(s):
    # Barycentric osculating elements in the mean ecliptic of J2000.
    c, b = np.cos(np.deg2rad(84381.448 / 3600)), np.sin(np.deg2rad(84381.448 / 3600))
    r, v = s.reshape(2, 3) @ np.array([[1, 0, 0], [0, c, -b], [0, b, c]])
    mu = sum(gmarr)
    norm = np.linalg.norm
    h = np.cross(r, v)
    node = np.cross([0, 0, 1], h)
    eccentric = np.cross(v, h) / mu - r / norm(r)
    a = 1 / (2 / norm(r) - v @ v / mu)
    e = norm(eccentric)
    u = np.arctan2(r @ v / np.sqrt(a * mu), 1 - norm(r) / a)
    angle = lambda p: np.degrees(p) % 360
    peri = angle(np.arctan2(np.cross(node, eccentric) @ h / norm(h), node @ eccentric))
    return dict(
        a=a,
        e=e,
        q=a * (1 - e),
        r=norm(r),
        i=angle(np.arccos(h[2] / norm(h))),
        node=angle(np.arctan2(node[1], node[0])),
        peri=peri,
        M0=angle(u - e * np.sin(u)),
        n=angle(np.sqrt(mu / a**3)),
    )
