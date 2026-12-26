"""Compare the MPC OBS80 reports downloaded on Dec 26 against the Skydex inputs."""

import pandas as pd, numpy as np, json
from pathlib import Path
from datetime import date

for name, t in pd.read_csv("arc.csv").query("site=='X05'").groupby("name"):
    obs = []
    for l in json.loads(Path("prior", name + "_MPC.txt").read_text())[0][
        "OBS80"
    ].splitlines():
        assert l[77:80] == "X05"
        mjd = (
            (date(int(l[15:19]), int(l[20:22]), 1) - date(1858, 11, 17)).days
            + float(l[23:32])
            - 1
        )
        ra = (int(l[32:34]) + int(l[35:37]) / 60 + float(l[38:44]) / 3600) * 15
        dec = (-1 if l[44] == "-" else 1) * (
            int(l[45:47]) + int(l[48:50]) / 60 + float(l[51:56]) / 3600
        )
        obs.append([mjd, ra, dec])
    np.testing.assert_allclose(
        t.sort_values("mjd")[["mjd", "ra", "dec"]].values,
        sorted(obs),
        rtol=0,
        atol=1e-8,
    )
    print(name, len(obs), "reports match")
