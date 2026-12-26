"""Reconstruct offline or repeat from the public archive via retrieve.py."""

from pathlib import Path
import os, sys, shutil, tempfile
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parent


def unpack():
    Path("pixels").mkdir(exist_ok=True)
    seen = {}
    for batch in sorted(ROOT.glob("samples*.csv")):
        for line in batch.read_text().splitlines():
            key, row, values = line.split(",", 2)
            assert int(row) == len(seen.setdefault(key, []))
            seen[key].append(values)
    assert len(seen) == 102
    for key, z in seen.items():
        assert len(z) == 65
        Path("pixels", key + ".csv").write_text("\n".join(z) + "\n")


def audit():
    a = pd.read_csv("sensitivity.csv")
    for target in ["2003AZ84", "QUAOAR"]:
        for mode in ["direct", "prism"]:
            s = a[(a.channel == mode) & (a.target == target)].copy()
            assert len(s) == 15
            s["low"] = s[["clean1", "clean2"]].min(axis=1)
            assert s.field[s.low.idxmax()] == target
            print(
                target,
                mode,
                "clean",
                s.loc[s.field == target, ["clean1", "clean2"]].values[0],
                "max control",
                s[s.field != target].low.max(),
            )
    q = pd.read_csv("angles.csv")
    q["stat"] = q[["clean_a", "clean_b"]].min(axis=1)
    g = q.pivot(
        index=["field", "rotation"], columns="channel", values="stat"
    ).reset_index()
    ref = g.query("field=='2003AZ84' and rotation==0").iloc[0]
    t = g.query("field=='2003AZ84' and 30<=rotation<=330")
    print(
        "own rotations equalling or beating source",
        sum(t.direct >= ref.direct),
        sum(t.prism >= ref.prism),
        "of",
        len(t),
    )
    h = g.query("field!='2003AZ84'")
    good = h[(h.direct >= ref.direct) & (h.prism >= ref.prism)]
    print(
        "other joint exceedances",
        len(good),
        "of",
        len(h),
        "fields",
        good.field.unique(),
    )
    # Interpret the Orcus comparison in its own sky coordinates.
    from stat1 import matrix

    m = matrix(pd.read_csv("controls.csv").query("target=='2004DW'").iloc[0])
    pair = q[
        (q.field == "2004DW") & (q.channel == "direct") & q.rotation.isin(good.rotation)
    ]
    xy = m @ pair[["dx", "dy"]].values.T
    print("Orcus comparison PAs", np.degrees(np.arctan2(*xy)))
    z = pd.read_csv("inject.csv")
    for sep in [0.22, 0.42]:
        a = z[(z.sep == sep) & z.visit.str.startswith("u")]
        print("later WFPC2 injections", sep, sum(a.max_paired >= 4), "of", len(a))
    b = pd.read_csv("h-48.csv").iloc[:2]
    v = b[["x", "y", "z"]].values
    dv = v / np.linalg.norm(v, axis=1)[:, None]
    print(
        "minutes",
        np.diff(b.mjd)[0] * 1440,
        "arcsec moved",
        np.linalg.norm(np.diff(dv, axis=0)) * 206264.806,
    )


def run():
    from benchmark import summary
    from sensitivity import check
    from later import test, inject
    from negative import extended

    summary()
    check()
    test()
    if "--full" in sys.argv:
        from singles import independent

        independent()
        inject()
        extended()
    audit()
    if "--art" in sys.argv:
        import figures

        figures.draw(ROOT)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        old = Path.cwd()
        try:
            os.chdir(tmp)
            for p in ROOT.glob("*.csv"):
                if not p.name.startswith("samples"):
                    shutil.copy(p, p.name)
            unpack()
            if "--archive" in sys.argv:
                import retrieve

                retrieve.verify()
            run()
            if "--export" in sys.argv:
                for key in [
                    "screens",
                    "inject",
                    "fixed",
                    "rings",
                    "angles",
                    "singles",
                    "omit",
                    "mismatch",
                    "donors",
                    "sensitivity",
                    "position",
                ]:
                    shutil.copy(key + ".csv", ROOT)
        finally:
            os.chdir(old)


if __name__ == "__main__":
    main()
