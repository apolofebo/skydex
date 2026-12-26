"""Check the archived HST-relative vectors for (523794) 2015 RR245 against JPL."""

from archive import ROOT
import io, requests, numpy as np, pandas as pd


def fetch(t, target="523794;", center="500@-48"):
    p = dict(
        COMMAND=target,
        CENTER=center,
        EPHEM_TYPE="VECTORS",
        VEC_CORR="LT",
        REF_PLANE="FRAME",
        OUT_UNITS="AU-D",
        VEC_TABLE="1",
        CSV_FORMAT="YES",
        OBJ_DATA="NO",
        TIME_TYPE="UT",
        TLIST="\n".join(f"{2400000.5+x:.9f}" for x in t),
    )
    r = requests.get(
        "https://ssd.jpl.nasa.gov/api/horizons.api",
        params={"format": "text", **{k: "'" + v + "'" for k, v in p.items()}},
        timeout=60,
    )
    r.raise_for_status()
    if target == "523794;":
        assert "523794 (2015 RR245)" in r.text
    if center == "500@-48":
        assert "Hubble Space Telescope" in r.text
    return np.loadtxt(
        io.StringIO(r.text.split("$$SOE")[1].split("$$EOE")[0]),
        delimiter=",",
        usecols=(2, 3, 4),
    )


if __name__ == "__main__":
    h = pd.read_csv(ROOT / "horizons.csv")
    z = fetch(h.mjd)
    print("Maximum change in AU", np.max(abs(h[["x", "y", "z"]].values - z)))

    f = pd.read_csv(ROOT / "future.csv")
    v = fetch(f.mjd, "523794;", "500@399")
    sun = fetch(f.mjd, "10", "500@399")
    print(
        "Maximum geocentric changes in AU",
        np.max(abs(f[["x", "y", "z"]].values - v)),
        np.max(abs(f[["sx", "sy", "sz"]].values - sun)),
    )
