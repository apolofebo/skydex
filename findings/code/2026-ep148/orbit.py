"""Propagate a barycentric orbit with frozen JPL geometry and fit to subsets."""

import ctypes as c
import numpy as np
import pandas as pd
from pathlib import Path
import subprocess, tempfile

with tempfile.TemporaryDirectory() as stage:
    lib = Path(stage) / "particle.so"
    subprocess.run(
        [
            "c++",
            "-O3",
            "-std=c++17",
            "-fPIC",
            "-shared",
            str(Path(__file__).with_name("engine.cpp")),
            "-o",
            str(lib),
        ],
        check=True,
    )
    eng = c.CDLL(str(lib)).integrate
arr = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
eng.argtypes = [arr, c.c_double, c.c_int, c.c_int, arr, arr, c.c_int, arr, arr, arr]
eng.restype = None
import json

z = json.loads(Path("states.json").read_text())
z["planet"] = np.vstack(
    [np.loadtxt(f"planets{i}.csv", delimiter=",") for i in range(2)]
)
q = pd.read_csv("observations.csv", dtype={"site": str, "label": str})
z.update(
    observer=np.ascontiguousarray(q[["observer_x", "observer_y", "observer_z"]]),
    t=q.time.to_numpy(),
)
for name in ("gm", "seed", "frozen"):
    z[name] = np.asarray(z[name])
sec = 206264.806247


def sky(s):
    out = np.zeros_like(z["observer"])
    eng(
        np.ascontiguousarray(s),
        float(z["step"]),
        int(z["lo"]),
        int(z["hi"]),
        z["planet"],
        z["gm"],
        len(out),
        z["t"],
        z["observer"],
        out,
    )
    return out


a, d = np.deg2rad(q.ra.values), np.deg2rad(q.dec.values)
c0 = np.c_[np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)]
e = np.c_[-np.sin(a), np.cos(a), 0 * a]
n = np.cross(c0, e)


def res(s):
    v = sky(s)[: len(q)] - c0
    return np.c_[(v * e).sum(1), (v * n).sum(1)] * sec


def solve(mask, sig=None):
    if sig is None:
        sig = np.ones(len(q))
    w = mask / sig
    s = z["seed"].copy()
    eps = np.array([1e-6] * 3 + [2e-10] * 3)
    for i in range(14):
        jac = np.stack(
            [(res(s + h) - res(s - h)) / (2 * b) for h, b in zip(np.diag(eps), eps)],
            axis=-1,
        )
        delta = np.linalg.lstsq(
            (jac * w[:, None, None]).reshape(-1, 6),
            -(res(s) * w[:, None]).ravel(),
            rcond=1e-13,
        )[0]
        s += delta
        if np.linalg.norm(delta[:3]) < 1e-7:
            break
    return s


def elements(s):
    # Barycentric osculating elements in the mean ecliptic of J2000.
    c, b = np.cos(np.deg2rad(84381.448 / 3600)), np.sin(np.deg2rad(84381.448 / 3600))
    r, v = s.reshape(2, 3) @ np.array([[1, 0, 0], [0, c, -b], [0, b, c]])
    mu = sum(z["gm"])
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
