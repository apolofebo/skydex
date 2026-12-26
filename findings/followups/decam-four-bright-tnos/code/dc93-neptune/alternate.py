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
        early = a[a.site == "W84"]
        for mode, sel in [
            ("MPC_only", a[a.site == "X05"]),
            ("DECam_only", early),
            ("omit_two_dates", a[~a.date.isin(sorted(early.date.unique())[:2])]),
            ("joint", a),
        ]:
            w = 0.13 * np.sqrt(
                np.where(
                    sel.site.eq("W84"),
                    sel.groupby(["date", "site"]).date.transform("size"),
                    1,
                )
            )
            y, err, j = D.fit(sel, x, sig=w)
            _, v, h = np.linalg.svd(j, full_matrices=False)
            factor = h / v[:, None]
            grad = np.array(
                [(D.elements(y + t)["a"] - D.elements(y - t)["a"]) / 2 for t in factor]
            )
            b = r.copy()
            b["mode"] = mode
            b.iloc[4:] = sim.ecliptic(y)
            a0 = D.elements(y)["a"]
            print(
                r["name"],
                mode,
                len(sel),
                round(a0, 5),
                round(np.linalg.norm(grad), 6),
                round(np.mean(D.norm(err) ** 2) ** 0.5, 5),
                flush=True,
            )
            if 32 < a0 < 95:
                rows.append(b)
    return pd.DataFrame(rows).reset_index(drop=True)


sim.initial = perturbed
sim.run(0.5, 3, 1000000, 50)
