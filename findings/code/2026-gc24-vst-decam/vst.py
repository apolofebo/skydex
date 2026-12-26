from psf import *
from types import SimpleNamespace
import hashlib

rng = np.random.default_rng(91825)
a = rng.uniform(0, 2 * np.pi, 4095)
rad = np.sqrt(rng.uniform(5**2, 35**2, len(a)))
north, east = np.mgrid[-2:2.01:0.1, -2:2.01:0.1]
shifts = np.vstack(
    (
        [0.0, 0.0],
        np.c_[np.cos(a) * rad, np.sin(a) * rad],
        np.c_[east.ravel(), north.ravel()],
    )
)


def best(h, r):
    sky = np.array([r.a, r.d])
    options = []
    for i, z in enumerate(h[1:], 1):
        w = WCS(z.header)
        x, y = w.all_world2pix([sky], 0)[0]
        options.append((min(x, y, z.shape[0] - y, z.shape[1] - x), i, x, y))
    return max(options)


def one(row):
    f = Path("vst-" + row.dp_id + ".fits")
    h = fits.open(f)
    margin, i, x, y = best(h, row)
    z = h[i]
    r = SimpleNamespace(nm=str(row.key), mjd=row.mjd)
    out = dict(
        date=row.key,
        band=row.filter[0],
        file=row.dp_id,
        sha256=hashlib.sha256(f.read_bytes()).hexdigest(),
        chip=z.name,
        margin=margin,
        depth=z.header.get("ABMAGLIM"),
        fwhm=z.header.get("PSF_FWHM"),
    )
    if margin < 12:
        return out, None
    im = z.data
    w = WCS(z.header)
    fw = z.header["SEEING"]
    if fw < 1:
        fw = row.s_resolution / 0.214
    alf, tpl, ns, rms = prof(im, w, r, [x, y], fw)
    sky = np.array([row.a, row.d])
    pix = (
        w.all_world2pix(sky + shifts / [3600 * np.cos(np.radians(row.d)), 3600], 0)
        + alf[:2]
    )
    m = (~np.isfinite(im)) | (im < -1e5)
    amp, bad = scores(im, pix, tpl, m)
    noise = mad(amp[1:4096])
    bg = np.nanmedian(amp[1:4096])
    resp = (amp - bg) / noise
    obs = section(im, *pix[0])
    obs -= np.median(obs[R > 7])
    sig = mad(obs[R > 7])
    kernel = np.exp(-0.5 * R**2 / (fw * alf[2] / 2.355) ** 2)
    ag, _ = scores(im, pix, kernel / kernel.sum(), m)
    gz = (ag - np.nanmedian(ag[1:4096])) / mad(ag[1:4096])
    xx, yy, d, rel, pk, sn, sc = cent(im, *pix[0], fw)
    off = w.all_pix2world([[xx - alf[0], yy - alf[1]]], 0)[0] - sky
    out.update(
        nstar=ns,
        scatter=rms,
        regx=alf[0],
        regy=alf[1],
        x=pix[0, 0],
        y=pix[0, 1],
        z=resp[0],
        gaussian=gz[0],
        flux=amp[0] - bg,
        noise=noise,
        ge=np.sum(resp[1:4096] >= resp[0]),
        n=np.isfinite(resp[1:4096]).sum(),
        bad=bad,
        dx=off[0] * 3600 * np.cos(np.deg2rad(row.d)),
        dy=off[1] * 3600,
        shape=rel / alf[2],
        proxy=sn,
    )
    return out, dict(response=resp, gauss=gz, im=obs / sig, tpl=tpl, center=pix[0])


def run():
    out = []
    arrays = {}
    pos = []
    for row in pd.read_csv("vst.csv").sort_values("mjd").itertuples():
        res, q = one(row)
        out.append(res)
        print(
            row.key,
            res["band"],
            *[
                round(v, 3)
                for k, v in res.items()
                if k
                in [
                    "margin",
                    "nstar",
                    "scatter",
                    "z",
                    "gaussian",
                    "dx",
                    "dy",
                    "shape",
                    "proxy",
                ]
            ],
            flush=True
        )
        if q is not None:
            pos.append(res)
            for k, v in q.items():
                arrays[k + str(row.key)] = v
    pd.DataFrame(out).to_csv("vst-results.csv", index=False)
    np.savez_compressed("vst-measurements.npz", shifts=shifts, **arrays)
    pd.DataFrame(
        {str(r["date"]): arrays["response" + str(r["date"])][:4096] for r in pos}
    ).to_csv("shifts.csv", index=False, float_format="%.7f")
    rows = []
    for k in ["response", "gauss"]:
        for filt in ["gri", "ugriz", "r", "g", "gr"]:
            sel = [row for row in pos if row["band"] in filt]
            for drop in (
                [None] + [r["date"] for r in sel]
                if filt in ["gri", "ugriz"]
                else [None]
            ):
                names = [r["date"] for r in sel if r["date"] != drop]
                if not names:
                    continue
                t = np.clip([arrays[k + str(d)][:4096] for d in names], -4, 4).mean(0)
                good = np.isfinite(t[1:])
                ge = np.sum(t[1:] >= t[0])
                rows.append(
                    dict(
                        model=k,
                        bands=filt,
                        omit=drop or "none",
                        n=len(names),
                        score=t[0],
                        ge=ge,
                        valid=sum(good),
                    )
                )
    print(pd.DataFrame(rows).query("omit=='none'").to_string(index=False))
    pd.DataFrame(rows).to_csv("vst-controls.csv", index=False)


if __name__ == "__main__":
    run()
