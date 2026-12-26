"""Recompute the ordinary DECam sample. See ht28/ for the April 2014 sequence."""

from pixels import *
from pathlib import Path
import json, requests


def cache(path, url):
    if not path.exists():
        response = requests.get(url, timeout=180)
        response.raise_for_status()
        path.write_bytes(response.content)
    return path


if __name__ == "__main__":
    for k in ["refcat", "chips", "measures"]:
        Path(k).mkdir(exist_ok=True)
    d = pd.read_csv("photometry.csv", float_precision="round_trip")
    a = pd.read_csv("manifest.csv", float_precision="round_trip")
    rows = []
    for r in a[a.file.notna()].itertuples(index=False):
        r = SimpleNamespace(**r._asdict())
        r.sy = r.sx / 2
        cache(Path("refcat", r.name + "_" + r.key[:10] + ".tsv"), r.refurl)
        path = cache(
            Path("chips", r.file + ".fits"),
            f"https://astroarchive.noirlab.edu/api/retrieve/{r.md5sum}/?hdus=0,{r.file.split('-')[-1]}",
        )
        row, stamp, template = get(path, r)
        p = SimpleNamespace(**dict(zip(names, row)))
        assert p.digest == d.loc[d.file == p.file, "digest"].item()
        np.savez(
            Path("measures", r.file + ".npz"),
            row=json.dumps(row, default=float),
            stamp=stamp,
            tpl=template,
        )
        v = evalstamp(p)
        rows.append([*row, *v])
    b = pd.DataFrame(rows, columns=names + cats)
    b["meas_ra"] = b.ra + b.east / 3600 / np.cos(np.radians(b.dec))
    b["meas_dec"] = b.dec + b.north / 3600
    b["point_cut"] = (
        (b.sn >= 4.5)
        & b.width.between(0.64, 1.35)
        & (b.med < 1.2)
        & (np.hypot(b.east, b.north) < 0.6)
    )
    b["use"] = b.point_cut & (b.key != "c4d_210423_083426")
    b.to_csv("remeasured.csv", index=False)
    print(b.groupby("name").use.agg(["size", "sum"]))
    k = b[b.use].merge(d[d.use], on="file", suffixes=("", "_old"))
    print("Matched and retained", len(k))
    print(
        "Largest coordinate change, arcsec",
        np.max(np.hypot(k.east - k.east_old, k.north - k.north_old)) * 1.0,
    )
