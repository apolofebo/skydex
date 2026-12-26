import requests, io, numpy as np, pandas as pd
from pathlib import Path

p = Path("work")


def horizons(times, center):
    q = dict(
        COMMAND="136472;",
        CENTER=center,
        EPHEM_TYPE="VECTORS",
        VEC_CORR="LT",
        REF_PLANE="FRAME",
        OUT_UNITS="AU-D",
        VEC_TABLE="1",
        CSV_FORMAT="YES",
        OBJ_DATA="NO",
        TIME_TYPE="UT",
        TLIST="\n".join(f"{2400000.5 + t:.8f}" for t in times),
    )
    r = requests.get(
        "https://ssd.jpl.nasa.gov/api/horizons.api",
        params={"format": "text", **{k: f"'{v}'" for k, v in q.items()}},
        timeout=48,
    )
    r.raise_for_status()
    seq = r.text.split("$$SOE")[-1].split("$$EOE")[0].strip()
    return np.loadtxt(io.StringIO(seq), delimiter=",", usecols=(2, 3, 4))


if __name__ == "__main__":
    e = pd.read_csv("exposures.csv")
    t = e.groupby("visit", sort=False).mjd.mean()
    ts = np.r_[57139.5736111111, t.values]
    for cen in ["500@399", "500@-48"]:
        try:
            a = horizons(ts, cen)
            pd.DataFrame(
                dict(
                    visit=["icoh03", *list(t.index)],
                    mjd=ts,
                    x=a[:, 0],
                    y=a[:, 1],
                    z=a[:, 2],
                )
            ).to_csv("vectors" + cen[-2:] + ".csv", index=False)
        except Exception as e:
            raise RuntimeError(cen) from e
