"""Reversal test on observed spectra and separation from a published secondary period."""

import numpy as np
import pandas as pd
from shift import peaks
from physics import proj
from scipy.signal import find_peaks
from astropy.io import fits
from pathlib import Path
import sys


def ccf(base):
    rows = []
    for f in sorted(base.glob("[1K]*+*.fits")):
        for d in fits.getdata(f, 9):
            a, b = d["x_ccf"], d["ccf"]
            ok = abs(a) < 110
            rows.extend((d["filename"], x, y) for x, y in zip(a[ok], b[ok]))
    pd.DataFrame(rows, columns=["name", "speed", "ccf"]).to_csv(
        "sdss.csv", index=False, float_format="%.8g"
    )


def table():
    v = pd.read_csv("visits.csv")
    a = pd.read_csv("cross.csv").to_numpy().reshape(len(v), 3, -1)
    for j, s in enumerate([a.mean(axis=1), *a.transpose(1, 0, 2)]):
        v[[f"bright{j}", f"faint{j}"]] = [peaks(c) for c in s]
    # SDSS DR17 apStar extension 9 supplies a second, independent extraction algorithm.
    raw = pd.read_csv("sdss.csv")
    rows = []
    for name, z in raw.groupby("name"):
        ix = find_peaks(z.ccf.values, prominence=0.025, height=0.10)[0]
        ix = ix[np.argsort(-z.ccf.values[ix])]
        rows.append(
            dict(
                name=name,
                npeaks=len(ix),
                sdss_primary=z.speed.values[ix[0]],
                sdss_secondary=z.speed.values[ix[1]] if len(ix) > 1 else np.nan,
            )
        )
    v = v.merge(pd.DataFrame(rows), on="name")
    t = v.merge(pd.read_csv("parents.csv"), on="source_id")
    v["DR4"] = proj(t).ravel()
    v["DR4_shape"] = (v.DR4 - t.center_of_mass_velocity) / t.semi_amplitude_primary
    # Illustrative nominal orbit from Kounkel et al. Table 1 for HD 80234.
    h = pd.read_csv("apo1_match.csv").query("source_id==702393458327135360").iloc[0]
    z = t.assign(
        period=h.Per,
        t_periastron=h.T0 - 2457936.875,
        eccentricity=h.e,
        arg_periastron=h.omega,
        semi_amplitude_primary=h.K1 + h.K2,
        center_of_mass_velocity=0.0,
    )
    v["nominal_K21_sep"] = np.where(
        t.source_id == 702393458327135360, abs(proj(z).ravel()), np.nan
    )
    v.to_csv("peaks.csv", index=False, float_format="%.10g")
    a = pd.read_csv("reversals.csv").head(2)
    out = []
    for p in a.itertuples():
        f = v[v.source_id == p.source_id]
        d = f.iloc[[(abs(f.mjd.values - m)).argmin() for m in (p.m1, p.m2)]]
        assert np.max(np.abs(d.mjd.values - [p.m1, p.m2])) < 0.1
        for j in range(5):
            x, y = (
                ["sdss_primary", "sdss_secondary"]
                if j == 4
                else [f"bright{j}", f"faint{j}"]
            )
            v1, v2 = np.abs(np.diff(d[[x, y]].values, axis=0)[0])
            out.append(
                dict(
                    ID=p.ID,
                    method=["combined", "chip0", "chip1", "chip2", "SDSS"][j],
                    MJD1=d.mjd.iloc[0],
                    MJD2=d.mjd.iloc[1],
                    strong=v1,
                    weak=v2,
                    limit=2 * p.K,
                    upper3=2 * (p.K + 3 * p.Kerr),
                )
            )
    b = pd.DataFrame(out)
    b.to_csv("spans.csv", index=False, float_format="%.8g")
    print(b.round(2).to_string(index=False))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        ccf(Path(sys.argv[1]))
    table()
