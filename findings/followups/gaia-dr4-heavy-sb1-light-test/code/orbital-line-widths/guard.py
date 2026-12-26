"""Exploratory single-epoch velocity test in the replication sample."""

import pandas as pd
import numpy as np


def main():
    cat = pd.read_csv("catalog.csv").query('sample=="validation" and rho==rho')
    x = cat.merge(
        pd.read_csv("parents.csv"), on="source_id", suffixes=("", "_b")
    ).merge(pd.read_csv("apo1_match.csv"), on="source_id")
    x = x.query("0 < e_RVel1 <= 10 and 0 < e_RVel2 <= 10 and abs(rv-rv2)>20").copy()
    g = x.center_of_mass_velocity
    x = x[(x.rv - g) * (x.rv2 - g) < 0].copy()
    g = x.center_of_mass_velocity
    for k in [0, 1, 2, 3, 4]:
        km = x.K + k * x.semi_amplitude_primary_error
        em = (x.eccentricity + k * x.eccentricity_error).clip(upper=1)
        limit = km * (1 + em) + k * x.center_of_mass_velocity_error
        x["margin_" + str(k)] = (
            np.minimum(abs(x.rv - g) - k * x.e_RVel1, abs(x.rv2 - g) - k * x.e_RVel2)
            - limit
        )
    d = x.sort_values("margin_3", ascending=False)
    out = d[
        [
            "source_id",
            "ID",
            "mjd",
            "center_of_mass_velocity",
            "K",
            "eccentricity",
            "rv",
            "e_RVel1",
            "rv2",
            "e_RVel2",
            "margin_0",
            "margin_1",
            "margin_2",
            "margin_3",
            "margin_4",
            "R",
            "Rmax",
            "rho",
        ]
    ]
    out.to_csv("margins.csv", index=False, float_format="%.8g")
    print(
        len(d),
        d.source_id.nunique(),
        len(d[d.margin_3 > 0]),
        d[d.margin_3 > 0].source_id.nunique(),
    )
    print(out.head(5).round(2).to_string(index=False))


if __name__ == "__main__":
    main()
