"""Regenerate the matched filters from public detector and Gaia data."""

from pixels import *
from pathlib import Path
import requests, os

os.chdir(Path(__file__).resolve().parent)


def fetch(url, p):
    if not p.exists():
        x = requests.get(url, timeout=180)
        x.raise_for_status()
        p.write_bytes(x.content)


for folder in ["chips", "det", "refcat"]:
    Path(folder).mkdir(exist_ok=True)
for r in pd.read_csv("complete.csv").itertuples(index=False):
    if len(sys.argv) > 1 and r.file not in sys.argv:
        continue
    p = Path("chips", r.file + ".fits")
    fetch(
        "https://astroarchive.noirlab.edu/api/retrieve/"
        + r.md5
        + "/?hdus=0,"
        + r.file.split("-")[-1],
        p,
    )
    fetch(r.gaia, Path("refcat", r.name + "_" + r.key[:10] + ".tsv"))
    h = SimpleNamespace(**r._asdict())
    h.pta = r.pred_ra
    h.ptd = r.pred_dec
    h.exposure = r.exp
    m, im, t = get(p, h)
    k = SimpleNamespace(**dict(zip(names, m)))
    assert k.digest == r.digest
    np.savez(Path("det", r.file + ".npz"), stamp=im, tpl=t)
    value = evalstamp(k, directory="det")
    off = np.arange(-10, 11) * 1.8
    uv = (
        project(
            k,
            np.array(
                [[0, 0]] + [(i, j) for i in off for j in off if np.hypot(i, j) > 3.5]
            ),
        )
        + len(im) // 2
    )
    sc = scores(im, uv, t, np.zeros_like(im))[0]
    z = (sc[0] - np.nanmedian(sc[1:])) / mad(sc[1:])
    print(
        r.file,
        "measured and archived",
        np.round([*value[:3], z, r.east, r.north, r.sn, r.score], 4),
        flush=True,
    )
