"""Optional refresh. See README for the three parent tables. Use a fresh directory."""

import numpy as np, pandas as pd
from pathlib import Path
from dynamics import pilot
import sys


def project(g):
    cols = "source_id ra dec pmra pmdec nplx nplxerr center_of_mass_velocity period eccentricity t_periastron arg_periastron inclination semi_major_axis semi_amplitude_primary semi_major_axis_error semi_amplitude_primary_error tentative_parallax_bias phot_g_mean_mag teff logg".split()
    g = g[cols].sort_values("source_id")
    for j, i in enumerate(np.array_split(np.arange(len(g)), 9)):
        g.iloc[i].to_csv(f"sample{j}.csv", index=False, float_format="%.10g")


def select():
    x = pd.read_csv("orbits.csv")
    g = pilot(x[x.nplx > 5 * x.nplxerr])
    assert len(g) == 171714
    assert len(g[g.v_raw > 500]) == 11
    g = g[g.pilot | (g.nplx < 0.30)]
    assert len(g) == 15102
    g.to_csv("v.csv", index=False)
    ids = g.source_id.sort_values().astype(str).values
    for j, s in enumerate(np.array_split(ids, 7)):
        Path(f"part{j}.adql").write_text(
            "SELECT source_id,tentative_parallax_bias,phot_g_mean_mag,teff,logg FROM gaiadr4.gaia_source WHERE source_id IN ("
            + ",".join(s)
            + ")"
        )


def join():
    g = pd.read_csv("v.csv")
    t = pd.concat([pd.read_csv(f"part{j}.csv") for j in range(7)])
    q = g.merge(t, on="source_id", validate="1:1")
    assert len(q) == 15102
    project(q)


def compact():
    from glob import glob

    d = pd.concat([pd.read_csv(f) for f in sorted(glob("2M*.csv"))], ignore_index=True)
    assert d.source_id.nunique() == 158
    d.to_csv("visits.csv", index=False)
    z = pd.concat(
        [pd.read_csv(f) for f in sorted(glob("*_RvsEpochParametersSingle.csv"))],
        ignore_index=True,
    )
    z = z[z.rv_validity_flag][
        ["source_id", "obs_time_rv", "radial_velocity", "radial_velocity_error"]
    ]
    assert z.source_id.nunique() == 11
    z.to_csv("gaia.csv", index=False)


def epoch():
    from remoteparq import download

    for sid in pd.read_csv("v.csv").query("v_raw>500").source_id:
        download(int(sid), "RvsEpochParametersSingle")


if __name__ == "__main__":
    {"select": select, "join": join, "compact": compact, "epoch": epoch}[sys.argv[1]]()
