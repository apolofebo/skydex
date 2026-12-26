from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
import orbit as o
import numpy as np
import pandas as pd
import tracks, reverse

q = o.q
site = q.site
v = pd.read_csv("visits.csv")
tests = site.isin(["F51", "Q55"])
assert len(q) == 200 and (q.label[tests].values == v.id.values).all()
for k, train in enumerate(
    [
        (site == "X05") | ((site == "W84") & (q.mjd > 57000)),
        site.isin(["X05", "W84"]),
        (site == "X05") | q.label.str.startswith("2019"),
    ]
):
    assert train.sum() == [55, 58, 52][k]
    s = o.solve(train.to_numpy())
    t = o.sky(s)[tests]
    ra, dec = np.radians(v["ra" + str(k)]), np.radians(v["dec" + str(k)])
    pred = np.c_[np.cos(ra) * np.cos(dec), np.sin(ra) * np.cos(dec), np.sin(dec)]
    dr = np.linalg.norm(t - pred, axis=1) * o.sec
    print(
        "Positions",
        train.sum(),
        "a (au)",
        o.elements(s)["a"],
        "largest prediction mismatch (arcsec)",
        dr.max(),
    )
    assert dr.max() < 0.001
tracks.main()
reverse.main()
import masks

masks.edges()
