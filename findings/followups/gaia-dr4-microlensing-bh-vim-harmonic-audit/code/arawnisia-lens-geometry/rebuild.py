"""Rebuild the observational tables from the parent and three sibling releases."""

from pathlib import Path
from io import StringIO
import json, shutil, sys
import numpy as np
import pandas as pd
from pictures import read_pictures
from models import ROOT, basis

parent = "gaia-dr4-microlensing-bh-vim-harmonic-audit"
sid = 1863548552693642496


def main(repo, downloads):
    findings = repo / "findings"
    siblings = findings / "followups" / parent / "code"
    narrow = siblings / "arawnisia-narrowing-image"
    base = siblings / "arawnisia-moving-blend"
    images = siblings / "arawnisia-two-epochs"
    sys.path.extend([str(narrow), str(base), str(images)])
    from extract import parallax
    import analyze
    from injections import simulate

    for f, o in [
        ("Arawnisia_G.csv", "gaia_g.csv"),
        ("Arawnisia_AL.csv", "gaia_al.csv"),
        ("ZTF.csv", "ztf.csv"),
    ]:
        shutil.copyfile(base / f, ROOT / o)

    def eph(x):
        return parallax(x, 3518.2, 309.03411433, 32.7209002)

    epochs = np.array([2003.71663, 2011.63, 2026.98, 2028.5, 2030.5])
    eph(pd.DataFrame(dict(year=epochs, t=(epochs - 2010) * 365.25))).to_csv(
        ROOT / "epochs.csv", index=False
    )
    w = pd.read_csv(narrow / "wise_visits.csv")
    w.t -= 55197
    eph(w[["star", "t", "n", "w1", "w2"]].copy()).to_csv(ROOT / "wise.csv", index=False)
    v = pd.read_csv(narrow / "visits.csv")
    allstars = pd.concat([v, pd.read_csv(narrow / "holdout.csv")]).query("t<3324.76")
    vr = allstars[(allstars.id != sid) & allstars.id.isin(v.id)].copy()
    vr["net"] = vr.width - vr.groupby("id").width.transform("median")
    rows = []
    for j in allstars.id.unique():
        h = allstars[allstars.id == j].sort_values("t").copy()
        h["net"] = h.width - h.epoch.map(vr[vr.id != j].groupby("epoch").net.median())
        h = h.dropna()
        if j == sid:
            eph(h)[["t", "theta", "epoch", "n", "sE", "sN", "net"]].to_csv(ROOT / "scans.csv", index=False)
        else:
            rows.append([j, len(h), int(j not in v.id.values), *(basis(h, h.net.values) @ h.net.values)])
    pd.DataFrame(rows, columns=["source_id", "visits", "holdout", "constant", "sin", "cos"]).to_csv(
        ROOT / "width_controls.csv", index=False
    )
    rows = []
    for (kind, sep, j), h in pd.read_csv(narrow / "injections.csv").groupby(["kind", "sep", "id"]):
        rows.append([kind, sep, j, *(basis(h, h.width.values) @ h.width.values)])
    pd.DataFrame(rows, columns=["kind", "sep", "source_id", "constant", "sin", "cos"]).to_csv(
        ROOT / "calibration.csv", index=False
    )
    obj = json.loads((findings / "code" / parent / "gaia_dr4_bh_vim_audit_bundle.json").read_text())
    d = next(q for q in obj["deep_targets"] if q["name"] == "Arawnisia")
    z = pd.DataFrame(d["gaia_phot"], columns=obj["cols"]["gaia_phot"])
    z[["t_gaia_d", "g_mag", "bp_mag", "rp_mag"]].to_csv(ROOT / "colours.csv", index=False)
    field = pd.read_csv(downloads / "gaia-control.csv")
    field = field[
        (field.ruwe < 1.4)
        & field.phot_g_mean_mag.between(16.0, 20.5)
        & field.parallax.between(0.08, 0.68)
        & field.bp_rp.notna()
    ]
    field[["source_id", "phot_g_mean_mag", "bp_rp", "parallax"]].to_csv(ROOT / "field.csv", index=False)
    path = downloads / "Ar-dr3.txt"
    if not path.exists():
        import requests

        q = requests.get(
            "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I%2F355%2Fgaiadr3&-c=309.03411433+%2B32.7209002&-c.rs=15&-out.max=20&-out.all=1",
            timeout=90,
        )
        q.raise_for_status()
        path.write_bytes(q.content)
    rows = "".join(
        i for i in path.read_text().splitlines(keepends=True) if i.strip() and not i.startswith("#")
    )
    dr3 = pd.read_csv(
        StringIO(rows), sep="\t", skiprows=[1, 2], na_values=[" "], skipinitialspace=True
    ).nsmallest(3, "_r")
    dr3[["_r", "Source", "Gmag", "BPmag", "RPmag", "Plx", "e_Plx"]].to_csv(ROOT / "dr3.csv", index=False)
    refs = pd.read_csv(images / "stars.csv")
    rows = []
    for key in ["Bg", "Bi", "Br"]:
        f = next(f for f in pd.read_csv(images / "frames.csv").itertuples() if f.key == key)
        fac, t, rot = analyze.fitdata(f)
        d = np.load(downloads / (f.image + ".npz"))
        for z, j, xy in zip(d["stamps"], d["ii"], d["xy"]):
            if j in [1, 2] or not np.isfinite(z).all():
                continue
            c, b, r = fac.solve(z, fix=0, neighbors=j == 0, verbose=True)
            dif = rot @ (c - xy + xy.round()) * 1000
            rows.append(
                [
                    j,
                    key,
                    *xy,
                    *dif,
                    b[0],
                    np.std(r) / b[0],
                    refs.source_id[j],
                    refs.bp_rp[j],
                    refs.phot_g_mean_mag[j],
                ]
            )
    pd.DataFrame(rows, columns="j key x y e n amp rms source_id bp_rp phot_g_mean_mag".split()).to_csv(
        ROOT / "sloan.csv", index=False, float_format="%.10g"
    )
    read_pictures(downloads, narrow, ROOT)
    simulate(base).to_csv(ROOT / "exact_injections.csv", index=False)


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
