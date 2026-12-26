"""Run the frozen transfer test and all ten raw-frame controls without the archives."""

import os
from pathlib import Path
import numpy as np
import pandas as pd

os.chdir(Path(__file__).resolve().parent)
import orbit


def check_centroids():
    """Check the six free centers against the fixed astrometry used by the refits."""
    results = pd.read_csv("vst-results.csv", dtype={"date": str})
    fitted = results[results.band.isin(list("gri"))].set_index("date")
    stored = orbit.q[orbit.q.label.str.fullmatch(r"[0-9]{8}")].set_index("label")
    assert len(fitted) == len(stored) == 6
    assert fitted.index.equals(stored.index)
    predictions = orbit.q.set_index("label").loc[fitted.file]
    assert np.array_equal(predictions.mjd, stored.mjd)
    assert np.array_equal(fitted.band, stored.band)
    ra, dec = predictions.ra.to_numpy(), predictions.dec.to_numpy()
    east = 3600 * (stored.ra.to_numpy() - ra) * np.cos(np.deg2rad(dec))
    north = 3600 * (stored.dec.to_numpy() - dec)
    miss = np.hypot(fitted.dx - east, fitted.dy - north)
    if not (miss <= 0.001).all():
        raise ValueError(f"VST centroid disagreement in arcseconds:\n{miss}")
    print(f"VST centroid replay, maximum discrepancy {miss.max():.3g} arcsec")


def compare():
    v = pd.read_csv("shifts.csv").T
    s = pd.read_csv("vst-results.csv").dropna(subset=["z"])
    assert (v.index.astype(int) == s.date).all()
    assert np.allclose(v[0], s.z)
    raw = pd.read_csv("splits.csv").T
    r = pd.read_csv("raw-results.csv")
    assert (r.id == raw.index).all()
    assert np.allclose(raw[0], r.z)
    v.index = s.band
    rows = []

    def test(group, m, seed, lo, hi):
        z = np.clip(m, -4, 4).mean(axis=0)
        good = np.flatnonzero(np.isfinite(z[1:])) + 1
        rng = np.random.default_rng(seed)
        t = rng.uniform(0, 2 * np.pi, 4095)
        radius = np.sqrt(rng.uniform(lo**2, hi**2, 4095))
        xy = np.c_[np.cos(t) * radius, np.sin(t) * radius]
        keep = []
        for j in good:
            if (
                not keep
                or np.square(xy[np.array(keep) - 1] - xy[j - 1]).sum(1).min() >= 9
            ):
                keep.append(j)
        rows.append(
            dict(
                test=group,
                mean=z[0],
                controls=len(good),
                ge=sum(z[good] >= z[0]),
                maximum=z[good].max(),
                separated=len(keep),
                ge_separated=sum(z[keep] >= z[0]),
            )
        )

    for bands in ("gri", "gr", "ugriz"):
        m = v.index.isin(list(bands))
        test(bands, v.values[m], 91825, 5, 35)
        if bands == "gri":
            for date in s.date[m]:
                test("drop_" + str(date), v.values[m & (s.date != date)], 91825, 5, 35)
    pairs = raw.values.reshape(5, 2, -1)
    weak = pairs.min(1)
    for label, values in [
        ("weaker", weak),
        ("first", pairs[:, 0]),
        ("second", pairs[:, 1]),
        ("new_weaker", weak[[1, 3, 4]]),
        ("2019_weaker", weak[:4]),
    ]:
        test(label, values, 18515, 12, 28)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    check_centroids()
    fits = orbit.fits()
    pd.testing.assert_frame_equal(
        fits, pd.read_csv("orbits.csv"), atol=0.002, rtol=1e-6
    )
    print(fits.round(5).to_string(index=False))
    controls = compare()
    print(controls.round(4).to_string(index=False))
    pd.testing.assert_frame_equal(controls, pd.read_csv("controls.csv"))
