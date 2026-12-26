"""Offline replay. Pass --full to rebuild all artificial-companion tests as well."""

import argparse
import numpy as np, pandas as pd
from scene import ROOT, centres
from detection import get, LIMIT
from control import compare
from audit import maxima, masses, radial, check_projection
from geometry import envelope, display, report
from blindspots import ranges, examples
from inject import compute, summary
from physical import generate, run
from followup import future


def read(name):
    return pd.read_csv(ROOT / (name + ".csv"))


def verify(frame, name, tol=2e-6):
    expected = read(name)
    assert list(frame.columns) == list(expected.columns), (name, list(frame))
    for c in expected:
        if expected[c].dtype.kind == "O":
            assert list(expected[c]) == list(frame[c]), (name, c)
        else:
            np.testing.assert_allclose(
                frame[c],
                expected[c],
                rtol=tol,
                atol=tol * 0.05,
                equal_nan=True,
                err_msg=name + " " + c,
            )


def test(full=False):
    verify(centres(), "fits", 0.00015)
    assert len(read("exposures")) == 12 and len(read("varda")) == 8
    a = pd.concat([get(k)[0] for k in ("baseline", "keep", "fixed")], ignore_index=True)
    verify(a, "search")
    base = a[(a["filter"] == "both") & (a.outer == 1.05)]
    assert base.above.sum() == 0
    print(
        "Maximum joint residuals for 2015 RR245",
        base[base.method == "baseline"].peak.round(5).tolist(),
    )
    verify(maxima(), "maxima")
    verify(radial(), "radial")
    verify(masses(), "masses")
    v, _ = compare()
    verify(v, "positive")
    assert v.detected.sum() == 17
    print(
        "Varda control",
        round(v.score.iloc[0], 5),
        "offset (mas)",
        round(1000 * v.error.iloc[0], 2),
    )
    check_projection()
    box = envelope()
    verify(box, "limits")
    verify(display(), "examples")
    assert box.lower.min() > 0.12 and box.upper.max() < 0.80
    report(box)
    extra = ranges()
    verify(extra, "ranges")
    hidden = examples()
    verify(hidden, "hidden")
    print("Examples hidden at both visits")
    print(hidden.round(6).to_string(index=False))
    tables = []
    for visit in (1, 2):
        inj = read("inject" + str(visit))
        inj["visit"] = visit
        np.testing.assert_allclose(inj.joint, np.minimum(inj.F606W, inj.F814W))
        tables.append(inj)
    q = pd.concat(tables, ignore_index=True)
    verify(summary(q), "recovery", 0.0001)
    t = q[(q.series == "standard") & (q.dm <= 1.75) & (q.sep >= 0.12) & (q.sep <= 0.80)]
    assert len(t) == 4104 and np.all(t.joint >= LIMIT)
    print(
        "Grid recoveries",
        len(t),
        "of",
        len(t),
        "(0.12–0.80 arcsec, Δm 0.85, 1.30 and 1.75)",
    )
    orbit = read("orbits")
    assert (
        len(orbit) == 2048
        and orbit.found.sum() == len(orbit)
        and np.all(orbit.score >= LIMIT)
    )
    np.testing.assert_allclose(
        generate(len(orbit))[0], orbit.iloc[:, :7], rtol=2.0e-6, atol=2.0e-7
    )
    print(
        "Orbit recoveries",
        orbit.found.sum(),
        "of",
        len(orbit),
        "minimum score",
        round(orbit.score.min(), 5),
    )
    if full:
        campaign = future()
        verify(campaign, "proposed")
        print("Proposed 2027 geometric bounds")
        print(campaign.groupby("pmin").agg({"lower": "min", "upper": "max"}))
        print("Rebuilding injection experiments", flush=True)
        raw = compute()
        for i, d in raw.groupby("visit"):
            verify(d.drop(columns="visit"), "inject" + str(i), 0.00006)
        verify(summary(raw), "recovery")
        verify(run(), "orbits", 2.0e-6)
    print("PASS", "full" if full else "standard")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--full", action="store_true")
    test(p.parse_args().full)
