"""Test the 2022–26 orbit prediction against individual DECam CCDs and later fixed-sky templates."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pixels import *
import psf, requests, json

# All CCDs cover the same patch. Apply Gaia proper motions to each actual date.
read_gaia = psf.refs
psf.refs = lambda path: read_gaia(Path("ht28_gaia.txt"))
cache = Path("ht28_cache")
cache.mkdir(exist_ok=True)
Path("chips").mkdir(exist_ok=True)
records = []
for r in pd.read_csv("ht28_input.csv").itertuples(index=False):
    file = r.key + "-" + str(r.hdu)
    p = Path("chips", file + ".fits")
    f = cache / (file + ".npz")
    if not f.exists():
        if not p.exists():
            response = requests.get(
                f"https://astroarchive.noirlab.edu/api/retrieve/{r.md5sum}/?hdus=0,{r.hdu}",
                timeout=180,
            )
            response.raise_for_status()
            p.write_bytes(response.content)
        row, stamp, tpl = get(p, SimpleNamespace(**r._asdict()))
        np.savez(f, row=json.dumps(row, default=float), stamp=stamp, tpl=tpl)
    z = np.load(f)
    row = SimpleNamespace(**dict(zip(names, json.loads(str(z["row"])))))
    v = evalstamp(row, (r.east_new, r.north_new), directory=cache)
    rec = dict(vars(row))
    rec.update(
        dict(zip(cats, v)),
        ra_new=r.ra_new,
        de_new=r.de_new,
        ra=r.pta + v[0] / 3600 / np.cos(np.radians(r.ptd)),
        dec=r.ptd + v[1] / 3600,
        res_e=v[0] - r.east_new,
        res_n=v[1] - r.north_new,
    )
    records.append(rec)
    print(
        file,
        r.band,
        np.round([row.margin, row.num, row.scatter, *v[:6]], 3),
        flush=True,
    )
t = pd.DataFrame(records)
t["accepted"] = (
    (t.date == "2014-04-20")
    & (t.sn >= 5)
    & (t.gs >= 5)
    & t.width.between(0.7, 1.3)
    & (np.hypot(t.res_e, t.res_n) < 1.0)
)
t.to_csv("ht28_positions.csv", index=False)
