"""Test all four 2022 N708 exposures on displaced sky patches."""

from camera import load, stamp
from motion import *
from scipy.ndimage import maximum_filter


def controls(path=Path("cache")):
    z = dict(np.load(path / "tiles.npz"))
    # Match the actual 49x49 window, each displaced by 15 arcseconds per step.
    offsets = [(e, n) for e in range(-90, 91, 15) for n in range(-105, 1, 15)]
    patches = {k: {} for k in offsets}
    pt = x[x.band.eq("N708")][["ra", "dec"]].values.mean(0)
    for i, t in enumerate(x.itertuples(index=False)):
        if t.band != "N708":
            continue
        im, w, fw, ex = load(t, path)
        v = cal[["dx", "dy"]].values[i]
        for k in offsets:
            c = pt + np.array(k) / [3600 * np.cos(np.deg2rad(pt[1])), 3600]
            tile = stamp(im, w, v, c, 24)
            if tile is None:
                continue
            patches[k][f"d{i}_25"] = tile[0]
            patches[k][f"p{i}_25"] = z[f"p{i}_25"]
    rows = []
    for (e, n), p in patches.items():
        if len(p) < 8:
            continue
        idx, delta, a, ps, template, score = field(p, 25)
        rn = np.hypot(*np.mgrid[-24:25, -24:25]) * step
        mask = rn < 3.8
        p0 = q.loc[25, ["later_e", "later_n"]].values.astype(float)
        row = [e, n]
        for remove in (False, True):
            ar, _, _ = standard(*score(template(), remove), 4.7)
            row.extend(
                [
                    float(sample(ar, *p0)),
                    ar[mask].min(),
                    ar[mask].max(),
                    int(np.sum((ar > 6.0) & mask)),
                    int(np.sum((ar > 4.0) & mask)),
                ]
            )
        values = []
        for h in idx:
            _, _, _, _, T, S = field(p, 25, idx[idx != h])
            ar, _, _ = standard(*S(T()), 4.7)
            values.append(ar)
            row.append(float(sample(ar, *p0)))
        robust = np.min(values, axis=0)
        row.extend([robust[mask].max(), int((robust[mask] > 4.0).sum())])
        rows.append(row)
    result = pd.DataFrame(
        rows,
        columns="east north direct min_direct max_direct above6_direct above4_direct projected min_projected max_projected above6_projected above4_projected omit1 omit2 omit3 omit4 max_min min_above4".split(),
    )
    result.to_csv("patches.csv", index=False, float_format="%.10g")
    print("patches", len(result), mask.sum())
    print(result.nlargest(7, "max_min").round(2).to_string(index=False))


if __name__ == "__main__":
    controls()
