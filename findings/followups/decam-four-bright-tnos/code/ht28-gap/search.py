"""Optional replay of the survey pointing shortlist using live archive interfaces."""

from pathlib import Path
import requests, io, sys
from dynamics import *
from geom import sky

st = pd.read_csv("seed.csv", float_precision="round_trip").iloc[0, 1:7].to_numpy(float)


def direction(t, code):
    tm, ob, _, ok = sky(t, [code] * len(t))
    assert ok.all()
    return calc(st, tm, ob)


def decam():
    # Wide cone on the 2015 through 2021 section of the parent orbit.
    keys = [
        "archive_filename",
        "md5sum",
        "ifilter",
        "ra_center",
        "dec_center",
        "dateobs_center",
        "exposure",
    ]
    filters = [
        ["instrument", "decam"],
        ["obs_type", "object"],
        ["proc_type", "instcal"],
        ["prod_type", "image"],
        ["ra_center", 292, 305],
        ["dec_center", -11, -3],
        ["exposure", 35, 2000],
        ["dateobs_center", "2015-01-01", "2022-01-01"],
    ]
    a = requests.post(
        "https://astroarchive.noirlab.edu/api/adv_search/find/?limit=100000",
        json={"outfields": keys, "search": filters},
        timeout=120,
    )
    a.raise_for_status()
    d = pd.DataFrame(a.json()[1:])
    d["mjd"] = pd.to_datetime(d.dateobs_center, utc=True, format="mixed").map(
        lambda t: t.timestamp() / 86400 + 40587
    )
    d["key"] = d.archive_filename.str.split("/").str[-1].str[:17]
    d = d.sort_values("mjd").drop_duplicates("key")
    v = direction(d.mjd.values, "W84")
    d["pta"], d["ptd"] = ang(v)
    d["sep"] = norm(axes(d.ra_center.to_numpy(), d.dec_center.to_numpy())[0] - v) * sec
    d = d[d.sep < 4800]
    d.to_csv("live_decam.csv", index=False)


def panstarrs():
    grid = pd.read_csv("ps1_grid.csv")
    frames = []
    for k in range(0, len(grid), 25):
        pairs = "".join(
            f"{v.ra:.7f} {v.de:+.7f}\n" for v in grid.iloc[k : k + 25].itertuples()
        )
        z = requests.post(
            "https://ps1images.stsci.edu/cgi-bin/ps1filenames.py",
            files={"file": ("targets.dat", pairs)},
            data=dict(type="warp", format="txt"),
            timeout=100,
        )
        z.raise_for_status()
        frames.append(pd.read_csv(io.BytesIO(z.content), sep=" "))
    d = pd.concat(frames).drop_duplicates(["filename", "ra", "dec"]).copy()
    t, inv = np.unique(d.mjd.values, return_inverse=True)
    a, b = ang(direction(t, "F51"))
    d["pta"] = a[inv]
    d["ptd"] = b[inv]
    d["sep"] = norm(axes(d.pta, d.ptd)[0] - axes(d.ra, d.dec)[0]) * sec
    d = d.sort_values("sep").drop_duplicates("mjd")
    d = d[
        (d.sep < 580) & (d.mjd < 56700) & d["filter"].isin(["g", "r", "i"])
    ].sort_values("mjd")
    d.to_csv("live_ps1.csv", index=False)


if __name__ == "__main__":
    if "--ps1" in sys.argv:
        panstarrs()
    if "--decam" in sys.argv:
        decam()
