"""Does the S99–101 drift depend on the QLP aperture or on which eclipse is used?"""

import numpy as np
import pandas as pd
from astropy.io import fits
import replay as r


def extract():
    rows = []
    for row in pd.read_csv("sources.csv").itertuples():
        if "67408138_" not in row.path:
            continue
        with fits.open(row.path) as hd:
            s = int(hd[0].header["SECTOR"])
            if s < 99:
                continue
            d = hd[1].data
            r.F = float(r.readtab("gaia_6070900092095308416.tsv")[0]["Freq"])
            r.P = 1 / r.F
            for k in ["DET_FLUX", "DET_FLUX_SML", "DET_FLUX_LAG"]:
                if k not in d.names:
                    print(d.names)
                    continue
                t, x = d.TIME.astype(float), d[k].astype(float)
                m = (d.QUALITY == 0) & np.isfinite(t + x)
                t, x = t[m], x[m] / np.median(x[m])
                m = abs(x - 1) < 0.3
                t, x = t[m], x[m]
                phase = ((t - 2000) * r.F + 0.25) % 1 - 0.25
                for e in ["both", "first", "second"]:
                    use = {
                        "both": np.ones(len(t), bool),
                        "first": phase < 0.25,
                        "second": phase >= 0.25,
                    }[e]
                    b = r.measure(t[use], x[use], 10 if e == "both" else 6)[0]
                    rows.append(
                        dict(sector=s, aperture=k, eclipse=e, btjd=t[use].mean(), b=b)
                    )
    pd.DataFrame(rows).to_csv("drift.csv", index=False)


def main():
    b = pd.read_csv("drift.csv")
    g = r.targets().query("source_id==6070900092095308416").iloc[0]
    tr = pd.read_csv("later.csv").query("tic==67408138 and harmonics==10")
    A = tr.A.iloc[0]
    w = np.deg2rad(g.arg_periastron)
    drift = (
        abs(A)
        * 86400
        * g.semi_amplitude_primary
        * (1 + g.eccentricity * np.cos(w))
        / 299792.458
    )
    rows = []
    for (k, e), z in b.groupby(["aperture", "eclipse"]):
        z = z.sort_values("sector")
        slope = (z.b.iloc[-1] - z.b.iloc[0]) / (z.btjd.iloc[-1] - z.btjd.iloc[0])
        rows.append(dict(aperture=k, eclipse=e, slope_s_d=slope))
    print(pd.DataFrame(rows))
    print(
        "Fitted linear term included, BTJD drift at S99–101",
        np.diff(tr.delay_s.values[[0, -1]]) / np.diff(tr.btjd.values[[0, -1]]),
    )
    r.G = g
    q = pd.read_csv("timings.csv").query(
        "tic==67408138 and harmonics==10 and sector<99"
    )
    b = np.linalg.lstsq(r.matrix(q.btjd, "delay"), q.raw_s, rcond=None)[0]
    print(
        "Linear trend",
        b[1] / 1000,
        "max negative rate incl. trend",
        b[1] / 1000 - drift,
    )


if __name__ == "__main__":
    import sys

    if "--extract" in sys.argv:
        extract()
    main()
