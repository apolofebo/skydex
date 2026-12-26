from psf import *
import requests, concurrent.futures as cf
from scipy.ndimage import gaussian_filter


def task(r):
    f = Path(f"bg-{r.key}.fits")
    try:
        if not f.exists():
            q = requests.get(
                "https://www.legacysurvey.org/viewer/fits-cutout",
                params={
                    "ra": r.a,
                    "dec": r.d,
                    "pixscale": 0.262,
                    "layer": "ls-dr10",
                    "size": 250,
                    "bands": "griz",
                },
                timeout=55,
            )
            q.raise_for_status()
            if not q.content.startswith(b"SIMPLE"):
                raise ValueError(q.text[:65])
            f.write_bytes(q.content)
        data, h = fits.getdata(f, header=True)
        w = WCS(h).celestial
        x, y = w.all_world2pix([[r.a, r.d]], 0)[0]
        Y, X = np.indices(data.shape[1:])
        dist = np.hypot(Y - y, X - x)
        rows = []
        for b, im in zip("griz", data):
            s = gaussian_filter(im, 1.7)
            mask = (dist > 20) & (dist < 120)
            bg = np.median(s[mask])
            err = mad(s[mask])
            if err <= 0:
                continue
            z = (s - bg) / err
            rows.append(
                dict(
                    date=r.key,
                    band=b,
                    at_prediction=map_coordinates(z, [[y], [x]], order=1)[0],
                    peak_1arcsec=z[dist <= 1 / 0.262].max(),
                    err=err,
                )
            )
        print(
            r.key, [(k["band"], round(k["at_prediction"], 2)) for k in rows], flush=True
        )
        return rows
    except Exception as e:
        print(r.key, str(e)[:90], flush=True)
        return []


if __name__ == "__main__":
    with cf.ThreadPoolExecutor(1) as pool:
        rows = list(
            pool.map(task, pd.read_csv("vst.csv").drop_duplicates("key").itertuples())
        )
    pd.DataFrame(sum(rows, [])).to_csv("static-check.csv", index=False)
