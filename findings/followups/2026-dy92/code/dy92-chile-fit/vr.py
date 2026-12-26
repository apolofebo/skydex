"""Separate repeat reduction of all five 2017 and 2024 DECam frames."""

from camera import np, pd, stars, stamp, scales, load, map_coordinates, Path
from motion import field, standard, sample
from stacks import maximize


def reduce(cache=Path("cache")):
    data = pd.read_csv("images_vr.csv", float_precision="round_trip")
    out = []
    sdata = []
    cals = []
    for key, rows in data.groupby(data.date.str[:4]):
        rows = rows.reset_index(drop=True)
        z = {}
        ss = []
        cal = []
        for i, t in enumerate(rows.itertuples(index=False)):
            im, w, fw, ex = load(t, cache)
            v, psf, s = stars(t, im, w, fw)
            ss.append(s)
            sdata.append(s)
            cal.append([t.key, fw, ex, *v, sum(s.weight > 0), s[s.weight > 0].loo_arcsec.median()])
            for j, r in enumerate(rows.itertuples(index=False)):
                px, mat = stamp(im, w, v, np.array([r.ra, r.dec]), 64)
                Y, X = np.mgrid[-13:14, -13:14]
                tpl = map_coordinates(
                    psf, (np.c_[X.ravel(), Y.ravel()] @ mat).T[::-1] + 14, order=3
                ).reshape(X.shape)
                z[f"d{i}_{j}"] = px
                z[f"p{i}_{j}"] = tpl / tpl.sum()
        c = pd.DataFrame(cal, columns="key fwhm exptime dx dy nstar loo_median".split())
        c["throughput"], c["ncal"] = scales(pd.concat(ss), rows)
        cals.append(c)
        for j, t in enumerate(rows.itertuples(index=False)):
            idx, d, a, p, T, S = field(z, j, x=rows, cal=c)
            for label, remove in [("direct", False), ("projected", True)]:
                arr, _, _ = standard(*S(T(j), remove), 12.0)
                pe, pn, pk = maximize(arr, [0.0, 0.0], 0.90)
                out.append([t.key, label, t.mjd, t.ra, t.dec, float(sample(arr, 0, 0)), pe, pn, pk])
    d = pd.DataFrame(out, columns="key mode mjd ra dec original east north peak".split())
    print(d.round(4).to_string(index=False))
    d.to_csv("reduction_vr.csv", index=False, float_format="%.14g")
    pd.concat(cals).to_csv("camera_vr.csv", index=False, float_format="%.11g")
    pd.concat(sdata).to_csv("stars_vr.csv", index=False, float_format="%.9g")


if __name__ == "__main__":
    reduce()
