"""Stationary injections at the measured fluxes in the i,z exposures on the original sky."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pixels import *
from tempfile import TemporaryDirectory
import json

cache = Path("ht28_cache")
h = pd.read_csv("ht28_positions.csv")
h = h[h.accepted & h.band.isin(["i", "z"])].reset_index(drop=True)
q = pd.read_csv("ht28_controls.csv")
q = (
    q[(abs(q.late) < 3) & (np.hypot(q.east, q.north) > 5)]
    .sample(n=160, random_state=493)
    .reset_index(drop=True)
)
u = h.ra_new.mean()
v = h.de_new.mean()
offset = np.array([h.res_e.mean(), h.res_n.mean()])
out = []
with TemporaryDirectory() as tmp:
    for m in h.itertuples(index=False):
        z = np.load(cache / (m.file + ".npz"))
        data = z["stamp"]
        tpl = z["tpl"]
        r = SimpleNamespace(**dict(zip(names, json.loads(str(z["row"])))))
        cd = np.array([[r.xx, r.xy], [r.yx, r.yy]])
        shift = np.array([(m.ra_new - u) * np.cos(np.radians(v)), m.de_new - v]) * 3600
        orig = (
            np.array([(m.ra_new - r.ra) * np.cos(np.radians(r.dec)), m.de_new - r.dec])
            * 3600
        )
        trialpos = project(r, np.c_[q.east, q.north] + orig) + len(data) // 2
        for j, (x, y) in enumerate(trialpos):
            row = SimpleNamespace(**vars(r))
            row.x, row.y = x, y
            i, k = round(x), round(y)
            stamp = data[k - 27 : k + 28, i - 27 : i + 28].astype(float)
            a, b = np.linalg.solve(cd, offset - shift) + np.array([x - i, y - k])
            stamp[17:38, 17:38] += m.flux * render(tpl, a, b)
            np.savez(Path(tmp) / (row.file + ".npz"), stamp=stamp, tpl=tpl)
            de, dn, sn, _, width, gs, *_ = evalstamp(row, directory=tmp)
            ok = sn >= 5 and gs >= 5 and 0.7 <= width <= 1.3 and np.hypot(de, dn) < 1
            out.append(
                [
                    j,
                    q.east[j],
                    q.north[j],
                    m.key,
                    m.band,
                    de + shift[0],
                    dn + shift[1],
                    sn,
                    width,
                    gs,
                    ok,
                ]
            )
        print(m.file, flush=True)
df = pd.DataFrame(out, columns="id east north key band e n sn width gs ok".split())
df.to_csv("ht28_injections.csv", index=False, float_format="%.7g")
for filtered in [False, True]:
    f = df[df.groupby("id").ok.transform("sum") == 6] if filtered else df
    a, b = [f[f.band == k].groupby("id")[["e", "n"]].mean() for k in ["z", "i"]]
    print(
        filtered,
        len(a),
        (a - b).mean(),
        (a - b).std(),
        (a - b).n.max(),
        sum((a - b).n >= 0.317),
    )
