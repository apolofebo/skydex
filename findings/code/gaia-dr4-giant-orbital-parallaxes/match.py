import pandas as pd, numpy as np
from scipy.spatial import cKDTree


def xyz(ra, dec):
    a, b = np.radians(ra), np.radians(dec)
    return np.c_[np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)]


def main(path):
    a = (
        pd.read_csv(path, sep="\t", comment="#", dtype="str", keep_default_na=False)
        .iloc[2:]
        .copy()
    )
    for col in [
        "RAJ2000",
        "DEJ2000",
        "HRV",
        "s_HRV",
        "Nvis",
        "SNR",
        "loggRV",
        "TeffRV",
        "FlRV",
    ]:
        a[col] = pd.to_numeric(a[col], errors="coerce")
    a.APOGEE = a.APOGEE.str.strip()
    a.Field = a.Field.str.strip()
    a = a.dropna(subset=["RAJ2000", "DEJ2000"])
    g = pd.read_csv("v.csv")
    g = g[(g.nplx < 0.30) | (g.v_raw > 500)]
    ra = g.ra - 17.5 * g.pmra / 3.6e6 / np.cos(np.deg2rad(g.dec))
    dec = g.dec - 17.5 * g.pmdec / 3.6e6
    t = cKDTree(xyz(ra, dec))
    dist, i = t.query(xyz(a.RAJ2000, a.DEJ2000), distance_upper_bound=1 / 206265)
    t1 = cKDTree(xyz(ra + 30 / 3600 / np.cos(np.deg2rad(dec)), dec))
    ctrl = t1.query(xyz(a.RAJ2000, a.DEJ2000), distance_upper_bound=1 / 206265)[0]
    print("Offset by 30 arcsec", np.isfinite(ctrl).sum())
    z = a[np.isfinite(dist)].copy()
    z["source_id"] = g.source_id.values[i[np.isfinite(dist)]]
    z["sep"] = dist[np.isfinite(dist)] * 206265
    z.to_csv("apo.csv", index=False)
    print(len(z), len(z[(z.Nvis >= 3) & (z.loggRV < 2)]))
    print(
        z.merge(g.query("v_raw>500"), on="source_id")[
            ["source_id", "Field", "SNR", "APOGEE", "Nvis"]
        ]
    )


if __name__ == "__main__":
    import sys

    main(sys.argv[1])
