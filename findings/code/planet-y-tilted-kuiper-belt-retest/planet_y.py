"""The paper's own experiment for kept AND left-out objects: random nodes, the known planets plus "Planet Y", 500 Myr.

python3 planet_y.py run <part> <parts> [mass in Earths, default 0.1] [inclination, default 10]     (0 = no hidden planet)
python3 planet_y.py show [mass] [inclination]
The entry used 4 parts, about half an hour each.  Planet: a 130 au, q 120 au, the example orbit of the 2025 paper.  Elements are saved every 5 Myr.
"""
import glob, os, sys, time
import numpy as np
import common as C
from tilt_test import FLAT, pole, read

D, DT, STEP, COPIES = C.D, 1.0, 5e6, {"A": 6, "B": 2, "C": 2}
NODE = 120.0


def rows():
    R = read(os.path.join(C.HERE, "catalog.csv"))
    return [r for r in R if r["group"] == "A" or (r["group"] in "BC" and r["pole_err_deg"] < 1 and r["share_inside"] >= 0.9)]


def run(part, parts, mass, inc, T=5e8):
    R, rng, L = rows(), np.random.default_rng(11), []
    for k, r in enumerate(R):
        for _ in range(COPIES[r["group"]]):
            L.append((k, rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi)))
    L, (r, v), gm, near = L[part::parts], C.planets(2461200.5), C.GM, C.NEAR
    if mass > 0:
        # orbit measured from the plane of the known planets
        e3, e1 = FLAT, np.cross([0, 0, 1.0], FLAT)
        e1 /= np.sqrt(e1 @ e1)
        B, x = np.stack([e1, np.cross(e3, e1), e3], 1), C.states(130.0, 1 - 120 / 130.0, inc * D, NODE * D, 40 * D, 200 * D)
        gm, near = np.append(gm, mass * C.EARTH), np.append(near, 3 * 130 * (mass * C.EARTH / C.GM[0] / 3) ** (1 / 3))
        r, v = np.vstack([r, B @ x[:3]]), np.vstack([v, B @ x[3:]])
    X = np.array([C.states(R[k]["a_au"], R[k]["e"], R[k]["i_deg"] * D, o, R[k]["peri_deg"] * D, m) for k, o, m in L])
    out, t, t0 = [], 0.0, time.time()
    while t < T - 1:
        _, o, po, flag = C.integrate(X, r, v, 2 * STEP, dt=DT, times=[0, STEP, 2 * STEP], gm=gm, near=near, rmax=20000.0)
        for q in (1, 2):
            a, e, i, O, w, M = C.elements(o[q], gm.sum())
            pl = pole(np.degrees(C.elements(po[q][5], gm.sum())[3]), np.degrees(C.elements(po[q][5], gm.sum())[2])) if mass > 0 else FLAT
            out.append(np.concatenate([np.stack([a, e, i, O], -1), np.tile(pl, (len(a), 1))[:, :3]], -1).astype(np.float32))
        X, r, v, t = o[-1].copy(), po[-1][:, :3], po[-1][:, 3:], t + 2 * STEP
        if round(t / 1e6) % 20 == 0:
            np.savez(os.path.join(C.DATA, "planet_y_%g_%g_%d.npz" % (mass, inc, part)), out=np.array(out), k=[x[0] for x in L], group=[R[x[0]]["group"] for x in L],
                     share=[R[x[0]]["resonant_share"] for x in L], t=t)
            print("%.0f Myr, %.0f s" % (t / 1e6, time.time() - t0), flush=True)


def show(mass, inc):
    Z = [np.load(f) for f in sorted(glob.glob(os.path.join(C.DATA, "planet_y_%g_%g_*.npz" % (mass, inc))))]
    n = min(len(z["out"]) for z in Z)
    E, g, s = np.concatenate([z["out"][:n] for z in Z], 1), np.concatenate([z["group"] for z in Z]), np.concatenate([z["share"] for z in Z])
    ok = np.isfinite(E[..., 0]) & (E[..., 0] > 80) & (E[..., 0] < 400) & (E[..., 0] * (1 - E[..., 1]) > 30)
    J, late, P = pole(np.degrees(E[..., 3]), np.degrees(E[..., 2])), np.arange(n) >= n // 5, E[:, 0, 4:7].astype(float)
    x = P - (P @ FLAT)[:, None] * FLAT                       # direction towards the hidden planet's pole at each time
    x /= np.sqrt((x * x).sum(1))[:, None] if mass > 0 else 1
    print("%g Earth masses, inclination %g deg, %.0f Myr; means over the last 80 percent of the time" % (mass, inc, n * STEP / 1e6))
    for name, m in (("all objects together", g != ""), ("the 46 kept objects", g == "A"), ("left out or found later", g != "A"), ("  mostly resonant", (g != "A") & (s > 0.5)), ("  mostly not resonant", (g != "A") & (s <= 0.5))):
        tilt, turn = [], []
        for q in np.flatnonzero(late):
            u = ok[q] & m
            c = J[q][u].mean(0)                             # mean pole; its lean is measured against the mean height above the plane
            c = c / (c @ FLAT)
            tilt.append(np.degrees(np.arctan(c @ x[q])) if mass > 0 else np.degrees(np.arctan(np.sqrt((c * c).sum() - 1))))
            turn.append(c)
        b = np.array(tilt).reshape(-1)
        blocks = np.array([v.mean() for v in np.array_split(b, 8)])
        print("%-26s %4d orbits: lean towards the planet's plane %+.2f +- %.2f deg" % (name, m.sum(), b.mean(), blocks.std(ddof=1) / np.sqrt(8)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("run", "show"):
        sys.exit(__doc__)
    if a[0] == "run":
        run(int(a[1]), int(a[2]), float(a[3]) if len(a) > 3 else 0.1, float(a[4]) if len(a) > 4 else 10.0)
    else:
        show(float(a[1]) if len(a) > 1 else 0.1, float(a[2]) if len(a) > 2 else 10.0)
