"""Numerical replay using the bundled Gaia measurements, stamps and response maps."""

import os, json
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import stacks, injection, trail, fitting, uncertainty, predictions
from stacks import np, pd, read, at, maximize


def replay():
    d = pd.read_csv("images.csv")
    assert len(d) == 29 and d.key.nunique() == 29
    assert np.isclose(d.margin.min(), 33.55606738)
    assert len(pd.read_csv("images_vr.csv")) == 5
    assert len(json.load(open("current_mpc.json"))[0]["OBS80"].strip().splitlines()) == 17
    c = pd.read_csv("camera.csv")
    stars = pd.read_csv("stars.csv", dtype={"star": str})
    for t in c.itertuples():
        g = stars[(stars.key == t.key) & (stars.weight > 0)]
        assert len(g) == t.nstar
        assert np.allclose(
            np.average(g[["dx", "dy"]], axis=0, weights=g.weight), [t.dx, t.dy], atol=2e-7
        )
        assert abs(g.loo_arcsec.median() - t.loo_median) < 2e-6
    bench = pd.read_csv("benchmark.csv", dtype={"source": str})
    for b in bench.itertuples():
        y = stars[(stars.key == b.frame) & (stars.star == b.source)]
        assert len(y) == 1 and abs(y.iloc[0].loo_arcsec - b.radius) < 0.0001
    z = read()
    h = pd.read_csv("measures.csv")
    pr = predictions.predictions()
    stacks.writeorcheck(pr, "predictions", False)
    peaks = stacks.fitted(z, h)
    stacks.controls(z, h)
    injection.test(z, h, peaks)
    trail.fit(z)
    v = pd.read_csv("dropfields.csv")
    for j, a in enumerate(pd.read_csv("remove22.csv").itertuples()):
        y = v["drop" + str(25 + j)].values.reshape(49, 49)
        assert np.allclose(maximize(y, [0.0, 0.0], 1.25), [a.east, a.north, a.peak], atol=5e-5)
    v = pd.read_csv("remove14_fields.csv")
    for b in pd.read_csv("remove14.csv").itertuples():
        y = v["linear" + str(b.omit)].values.reshape(33, 33)
        assert np.allclose(
            maximize(y, [b.robust_e, b.robust_n], 0.48), [b.east, b.north, b.peak], atol=5e-5
        )
    p = pd.read_csv("patches.csv")
    w = p[(p.east == 0) & (p.north == 0)].iloc[0]
    other = p[(p.east != 0) | (p.north != 0)]
    assert len(other) == 103 and w.max_min > other.max_min.max()
    assert np.isclose(
        w.projected, peaks.query("subset=='joint25' and mode=='sub'").iloc[0].at_test, atol=0.001
    )
    print(
        "Four exposures, fixed forecast",
        w.projected,
        "minimum omitting one",
        w[["omit1", "omit2", "omit3", "omit4"]].min(),
    )
    print(
        "Projected score max over comparison fields",
        other.max_projected.max(),
        "best pointwise omission minimum",
        other.max_min.max(),
    )
    motion = pd.read_csv("motion22.csv")
    print(
        motion[
            (motion.idx == 25)
            & (motion["mode"] == "projected")
            & (motion.speed == 1)
            & motion.rotation.isin([0, 180])
        ].to_string(index=False)
    )
    x, r = fitting.run(h, peaks)
    uncertainty.run(h, peaks)
    v = r[(r.used == "2014 2017 2022 2024") & r.year.isin(["2016", "2019", "2026"])]
    assert not v.in_fit.any()
    print("WITHHELD SUBARU RADIAL RMS (arcseconds)")
    for k, y in v.groupby("year"):
        print(k, len(y), fitting.rms(y[["east", "north"]].values))
    print("All numerical replay checks passed.")


if __name__ == "__main__":
    replay()
