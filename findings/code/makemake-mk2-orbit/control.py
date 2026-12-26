"""Cross-check separated PSF references, sign-inverted detections, and post-subtraction injections."""

from find import *


def screen(z, cd, fast=False):
    sn, s1, s2 = [snr(i) for i in z]
    radii = np.hypot(cd[0, 0] * X + cd[0, 1] * Y, cd[1, 0] * X + cd[1, 1] * Y)
    peaks = np.argwhere(
        (maximum_filter(sn, 3) == sn)
        & (sn > 3.5)
        & (radii >= 0.21)
        & (radii <= 3.0)
        & (maximum_filter(s1, 3) > 5)
        & (maximum_filter(s2, 3) > 5)
    )
    if fast:
        return peaks[:, ::-1] - B
    hits = []
    for y, x in peaks:
        fits = np.array([measure(l, x - B, y - B) for l in z])
        dx, dy, amp, sig = fits[0]
        east, north = cd @ np.array([dx, dy]) * 1e3
        delta = np.linalg.norm(fits[1, :2] - fits[2, :2])
        hits.append(
            dict(x=dx, y=dy, east=east, north=north, peak=amp, sigma=sig, split=delta)
        )
    return hits


if __name__ == "__main__":
    e = pd.read_csv("exposures.csv")
    cube = np.load(p / "cube.npy")
    ok = (e.flux / e.groupby("visit").flux.transform("median")).between(0.94, 1.06)
    img = np.load(p / "res.npy")
    rows = []
    split = []
    inj = []
    indep = []
    det = pd.read_csv("peaks.csv").query("score>5 and split<.7")
    rng = np.random.default_rng(4843)
    for j, (v, g) in enumerate(e[ok].groupby("visit", sort=False)):
        ix = g.index
        cd = g[["xx", "xy", "yx", "yy"]].mean().values.reshape(2, 2)
        old = e.mjd < 60000
        mask = (e.visit != v) & ok & (old if g.mjd.mean() < 60000 else ~old)
        ref = np.median(cube[mask], axis=0)
        new = np.array([merge(cube[a]) - ref for a in [ix, ix[::2], ix[1::2]]])
        z = img[j]
        neg = screen(-z, cd)
        valid = screen(new, cd)
        rows.append(
            dict(
                visit=v,
                negative=len(neg),
                negative_matched=sum(k["split"] < 0.7 for k in neg),
                separate=len(valid),
                separate_matched=sum(k["split"] < 0.7 for k in valid),
            )
        )
        for hit in valid:
            indep.append(dict(visit=v, **hit))
        for k in det[det.visit == v].itertuples():
            for b in range(1, 3):
                x, y, a, s = measure(z[b], k.X, k.Y)
                east, north = cd @ [x, y] * np.float64(1e3)
                split.append(dict(visit=v, half=b, east=east, north=north))
        for flux in [200, 600]:
            test = z.copy()
            sources = []
            for radius in [1, 1.8, 2.6]:
                angles = np.arange(12) * np.pi / 6 + rng.uniform(0, np.pi / 6)
                for a in angles:
                    x, y = np.linalg.solve(
                        cd, radius * np.array([np.cos(a), np.sin(a)])
                    )
                    kernel = np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * 0.86**2))
                    test += flux * kernel / kernel.sum()
                    sources.append((x, y, radius))
            peaks = screen(test, cd, fast=True)
            for x, y, radius in sources:
                found = np.any(np.hypot(peaks[:, 0] - x, peaks[:, 1] - y) < 1.25)
                inj.append([v, flux, radius, x, y, int(found)])
    pd.DataFrame(split).to_csv("halves.csv", index=False)
    pd.DataFrame(indep).to_csv("separate.csv", index=False)
    pd.DataFrame(rows).to_csv("controls.csv", index=False)
    pd.DataFrame(
        inj, columns=["visit", "core_ppm", "arcsec", "x", "y", "passed_peaks"]
    ).to_csv("injections.csv", index=False)
