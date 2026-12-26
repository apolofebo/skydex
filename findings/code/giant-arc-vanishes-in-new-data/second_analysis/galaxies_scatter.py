# Measurement 1 uncertainty: the same volume rotated to other places in the footprint
import numpy as np, time
from geom import *
from lookup import LK, rand_rot
from scipy.spatial import cKDTree

t0 = time.time()
d = np.load(WORK + "lrg_cut.npz")
g = {k: np.asarray(d[k]).astype("f8") for k in ("gra", "gde", "gz", "gw", "rra", "rde", "rz", "rw")}
gn = d["gn"]
rn = d["rn"]
ed = np.arange(0.70, 0.9001, 0.01)
ug = unit(g["gra"], g["gde"])
ur = unit(g["rra"], g["rde"])
dg = dc(g["gz"])
dr = dc(g["rz"])
box = lambda ra, de: (ra > 199) & (ra < 227) & (de > 34) & (de < 44.5)
bg = box(g["gra"], g["gde"])
br = box(g["rra"], g["rde"])
ew = np.zeros(len(ur))
for s in (True, False):
    a = np.histogram(g["gz"][(gn == s) & ~bg], ed, weights=g["gw"][(gn == s) & ~bg])[0]
    b = np.histogram(g["rz"][(rn == s) & ~br], ed, weights=g["rw"][(rn == s) & ~br])[0]
    m = rn == s
    ew[m] = g["rw"][m] * (a / b)[np.clip(np.digitize(g["rz"][m], ed) - 1, 0, len(ed) - 2)]
lk = LK()
tg = cKDTree(ug)
# thin randoms x3 for the rotations
sub = np.arange(len(ur)) % 3 == 0
urs = ur[sub]
drs = dr[sub]
ews = ew[sub] * 3
rns = rn[sub]
tr = cKDTree(urs)
rad = 2 * np.sin(np.arccos(lk.cosr) / 2) + 1e-3


def count(M):
    c = M @ lk.c
    i = np.array(tg.query_ball_point(c, rad), int)
    j = np.array(tr.query_ball_point(c, rad), int)
    if len(j) == 0:
        return None
    a = lk.get(ug[i] @ M)
    b = lk.get(urs[j] @ M)  # rows times M = M^T applied
    ig1 = (dg[i] > a[0]) & (dg[i] < a[1])
    ig2 = (dg[i] > a[2]) & (dg[i] < a[3])
    ir1 = (drs[j] > b[0]) & (drs[j] < b[1])
    ir2 = (drs[j] > b[2]) & (drs[j] < b[3])
    f = (ews[j][ir1 | ir2] * rns[j][ir1 | ir2]).sum()
    return g["gw"][i][ig1].sum(), ews[j][ir1].sum(), g["gw"][i][ig2].sum(), ews[j][ir2].sum(), f, c


x = count(np.eye(3))
print(
    "identity main %.1f %.1f %.4f sub %.1f %.1f %.4f union %.4f"
    % (x[0], x[1], x[0] / x[1] - 1, x[2], x[3], x[2] / x[3] - 1, (x[0] + x[2]) / (x[1] + x[3]) - 1),
    flush=True,
)
E0 = x[1] + x[3]
Em = x[1]
Es = x[3]
rng = np.random.default_rng(5)
res = []
while time.time() - t0 < 75 and len(res) < 1500:
    c = urs[rng.integers(len(urs))]
    M = rand_rot(c, lk.c, rng.uniform(0, 2 * np.pi))
    y = count(M)
    if y is None or y[1] + y[3] < 0.6 * E0:
        continue
    ov = np.degrees(np.arccos(np.clip(c @ lk.c, -1, 1)))
    res.append([y[0], y[1], y[2], y[3], y[4] / (y[1] + y[3]), ov])
r = np.array(res)
np.save(WORK + "m1rot.npy", r)
print("n rotations", len(r), time.time() - t0)


def stat(m, lab):
    a = r[m]
    D = (a[:, 0] + a[:, 2]) / (a[:, 1] + a[:, 3]) - 1
    Dm = a[:, 0] / a[:, 1] - 1
    k = a[:, 3] > 0.6 * Es
    Ds = a[k, 2] / a[k, 3] - 1
    print(
        lab,
        "n",
        m.sum(),
        "union mean %.4f std %.4f | main %.4f %.4f | sub %.4f %.4f" % (D.mean(), D.std(), Dm.mean(), Dm.std(), Ds.mean(), Ds.std()),
        "pct union",
        np.round(np.percentile(D, [2.5, 16, 50, 84, 97.5]), 3),
        "max",
        D.max().round(3),
        "frac>=arc",
        (D >= (x[0] + x[2]) / (x[1] + x[3]) - 1).mean().round(3),
        "median E/E0",
        np.median((a[:, 1] + a[:, 3]) / E0).round(2),
    )


stat(np.ones(len(r), bool), "all")
stat(r[:, 5] > 20, "not overlapping arc")
stat((r[:, 5] > 20) & ((r[:, 1] + r[:, 3]) > 0.85 * E0), "not overlapping, E>0.85E0")
stat((r[:, 4] > 0.9), "mostly N")
stat((r[:, 4] > 0.9) & (r[:, 5] > 15), "mostly N, >15deg away")
stat((r[:, 4] < 0.1), "mostly S")
