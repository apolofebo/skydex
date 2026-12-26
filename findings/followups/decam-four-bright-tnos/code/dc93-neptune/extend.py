import sim
import dynamics as D
import pandas as pd, numpy as np

initial = sim.initial


def perturbed(clones):
    d = initial(0)
    d = d[d["mode"] == "joint"].copy()
    arc = pd.read_csv("arc.csv")
    rows = []
    for i, r in d.iterrows():
        x = (r.iloc[4:].to_numpy(float).reshape(2, 3) @ sim.ROT).ravel()
        a = arc[arc.name == r["name"]]
        w = 0.13 * np.sqrt(
            np.where(
                a.site.eq("W84"), a.groupby(["date", "site"]).date.transform("size"), 1
            )
        )
        y, err, j = D.fit(a, x, sig=w)
        _, v, h = np.linalg.svd(j, full_matrices=False)
        factor = h / v[:, None]
        grad = np.array(
            [(D.elements(y + t)["a"] - D.elements(y - t)["a"]) / 2 for t in factor]
        )
        dr = grad @ factor / np.linalg.norm(grad)
        rows.append(r.copy())
        for sign in [-1, 1]:
            b = r.copy()
            b["mode"] = "extreme%+d" % (3 * sign)
            b.iloc[4:] = sim.ecliptic(y + 3 * sign * dr)
            rows.append(b)
    return pd.DataFrame(rows).reset_index(drop=True)


sim.initial = perturbed
sim.run(0.5, 2, 10000000, 100)
