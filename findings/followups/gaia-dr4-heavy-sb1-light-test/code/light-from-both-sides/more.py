"""Measure the other two time series. File I/O for QLP is isolated in extract()."""

import numpy as np
import pandas as pd
from astropy.io import fits
import replay as r
from pathlib import Path

peers = {464394545: (5255675137099638400, 90), 67408138: (6070900092095308416, 64)}


def extract(tic):
    for row in pd.read_csv("sources.csv").itertuples():
        if str(tic) + "_" not in row.path:
            continue
        with fits.open(row.path) as hd:
            assert int(hd[0].header["TICID"]) == tic
            d = hd[1].data
            t = d.TIME.astype(float)
            x = d["KSPSAP_FLUX" if "KSPSAP_FLUX" in d.names else "DET_FLUX"].astype(
                float
            )
            m = (d.QUALITY == 0) & np.isfinite(t + x)
            t, x = t[m], x[m] / np.median(x[m])
            m = abs(x - 1) < 0.3
            yield int(hd[0].header["SECTOR"]), t[m], x[m]


def timings():
    rows = []
    for tic, (sid, cut) in peers.items():
        r.F = float(r.readtab(f"gaia_{sid}.tsv")[0]["Freq"])
        r.P = 1 / r.F
        for s, t, x in extract(tic):
            for h in [6, 8, 10, 12]:
                b, d1, d2 = r.measure(t, x, h)
                rows.append(
                    dict(
                        tic=tic,
                        sector=s,
                        btjd=t.mean(),
                        n=len(t),
                        harmonics=h,
                        raw_s=b,
                        period=r.P,
                        d1=d1,
                        d2=d2,
                    )
                )
    pd.DataFrame(rows).to_csv("timings.csv", index=False)


def run():
    obs = pd.read_csv("timings.csv")
    rows = []
    for (tic, h), g in obs.groupby(["tic", "harmonics"]):
        sid, cut = peers[tic]
        r.G = r.targets().query("source_id==@sid").iloc[0]
        g = g.sort_values("sector").copy()
        g["offset_sec"] = np.unwrap(g.raw_s, period=0.5 * g.period.iloc[0] * 86400)
        train = g[g.sector <= cut]
        hold = g[g.sector > cut].copy()
        for m in ["delay", "linear", "quadratic"]:
            hold[m + "_s"] = r.predict(train, hold.btjd, m)
            hold[m + "_resid_s"] = hold.offset_sec - hold[m + "_s"]
            hold[m + "_train_rms_s"] = np.sqrt(
                np.mean((train.offset_sec - r.predict(train, train.btjd, m)) ** 2)
            )
        hold["A"] = np.linalg.lstsq(
            r.matrix(train.btjd, "delay"), train.offset_sec, rcond=None
        )[0][2]
        rows.append(hold)
    out = pd.concat(rows)
    print(out.round(4).to_string(index=False))
    out.to_csv("later.csv", index=False)
    print(
        out.groupby(["tic", "harmonics"])[
            ["delay_resid_s", "linear_resid_s", "quadratic_resid_s"]
        ].agg(lambda x: np.sqrt((x * x).mean()))
    )


if __name__ == "__main__":
    import sys

    if "--extract" in sys.argv:
        timings()
    run()
