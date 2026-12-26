"""Optional full archive rebuild. Run in a copy of this directory."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import gzip
import hashlib

from astropy.io import fits
import numpy as np
import pandas as pd
import requests
from scipy.spatial import cKDTree

D = Path(__file__).resolve().parent
C, NU = 299792.458, 1420.40575177


def retrieve(entry):
    path = cache / ("N" if entry.name.isdigit() else "cat") / entry.name
    if path.exists():
        data = path.read_bytes()
    else:
        if args.offline:
            raise FileNotFoundError(path)
        req = requests.get(entry.url, timeout=180)
        req.raise_for_status()
        data = req.content
        if data[:2] == b"\x1f\x8b":
            data = gzip.decompress(data)
    if hashlib.sha256(data).hexdigest() != entry.sha256:
        raise ValueError("Inspect revised source " + entry.name)
    if not path.exists():
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(data)


def xyz(a, b):
    ra, dec = np.radians(a), np.radians(b)
    return np.c_[np.cos(ra) * np.cos(dec), np.sin(ra) * np.cos(dec), np.sin(dec)]


def select(a, v):
    f = pd.read_csv(cache / "cat" / f"fashi{v}.csv", skiprows=[1] if v == 1 else None)
    if v == 1:
        f = f.rename(columns={"ID_FASHI": "fashi_id", "cz": "v_opt", "SNR": "snr"})
        x, y = xyz(f.ra, f.dec), xyz(a.RAdeg_HI, a.DECdeg_HI)
        _, j = cKDTree(y).query(x)
        _, i = cKDTree(x).query(y)
        keep = i[j] == np.arange(len(x))
        t = pd.concat(
            [f[keep].reset_index(drop=True), a.iloc[j[keep]].reset_index(drop=True)],
            axis=1,
        )
    else:
        t = a.merge(f, left_on="FASHI_ID", right_on="fashi_id", validate="one_to_one")
        assert len(t) == 28352
    diff = xyz(t.ra, t.dec) - xyz(t.RAdeg_HI, t.DECdeg_HI)
    t["sep"] = np.degrees(2 * np.arcsin(np.linalg.norm(diff, axis=1) / 2)) * 3600
    dv = np.rint((t.v_opt - t.Vhelio) * 100).astype("int64")
    k = (
        (t.HIcode == 1)
        & (t.sep < 60)
        & (abs(dv) < 5000)
        & (t.SNR > 15)
        & (t.snr > 15)
        & (t.W50 > 200)
        & (10 * t.sigW < t.W50)
    )
    cols = (
        "AGCNr fashi_id ra dec sep Vhelio v_opt W50 sigW W20 W_50 W_50_err W_20 snr SNR"
    )
    print("DR", v, len(t), "before cuts,", k.sum(), "after")
    return t.loc[k, cols.split()].reset_index(drop=True)


def measure(row):
    """Read channel frequencies. Neither survey's width enters the edge finder."""
    with fits.open(cache / "N" / str(row.AGCNr)) as h:
        assert int(h[1].header["OBJECT"].split()[-1]) == row.AGCNr
        a = h[1].data
        freq, flux, weight, optical = [
            np.array(a[name][::-1], float)
            for name in ("FREQUENCY", "FLUX", "WEIGHT", "VHELIO")
        ]
    v = C * (NU / freq - 1)
    delta = max(abs(v - optical))
    assert delta < 0.003 and np.all(np.diff(v) > 0)
    return [
        cut(row, v, delta, freq, flux, weight, level, smooth)
        for level, smooth in (
            (0.5, [0.25, 0.5, 0.25]),
            (0.45, [0.25, 0.5, 0.25]),
            (0.55, [0.25, 0.5, 0.25]),
            (0.5, [0.0625, 0.25, 0.375, 0.25, 0.0625]),
        )
    ]


def cut(row, v, delta, freq, flux, weight, level, smooth):
    info = dict(AGCNr=row.AGCNr, channel_check=delta)
    x = v - row.Vhelio

    def fail(status):
        return dict(info, status=status), None

    if min(x) > -500 or max(x) < 500 or min(weight[abs(x) <= 500]) < 0.8:
        return fail("coverage")
    z = np.convolve(flux, smooth, mode="same")
    off = z[(abs(x) > 500) & (weight >= 0.8)]
    sky = np.median(off)
    rms = 1.4826 * np.median(abs(off - sky))
    z -= sky
    for sign, side in [(-1, "blue"), (1, "red")]:
        ix = np.where((abs(x) < 480) & (x * sign >= 0))[0][::sign]
        y = z[ix]
        half = max(y) * level
        if max(y) < 6 * rms:
            return fail("weak")
        above = y >= half
        hits = np.flatnonzero(above[:-1] & above[1:])
        if not len(hits) or hits[-1] + 2 >= len(y):
            return fail("edge")
        i = hits[-1] + 1
        info[side] = np.interp(half, y[i : i + 2][::-1], freq[ix[i : i + 2]][::-1])
        info[side + "_level"] = half
    view = abs(x) < 330
    example = pd.DataFrame(dict(MHz=freq[view], mJy=z[view]))
    return dict(info, status="ok"), example


def output(frame, name):
    path = D / name
    if args.write:
        frame.to_csv(path, index=False)
    else:
        pd.testing.assert_frame_equal(
            frame.reset_index(drop=True),
            pd.read_csv(path),
            rtol=1.0e-11,
            atol=1.0e-10,
            check_dtype=False,
        )


def run():
    with ThreadPoolExecutor(3) as pool:
        list(
            pool.map(
                retrieve,
                [
                    e
                    for e in pd.read_csv(D / "sources.csv").itertuples()
                    if not args.lines or e.name.isdigit()
                ],
            )
        )
    if args.lines:
        b = pd.read_csv(D / "dr2.csv")
    else:
        b = build_catalogs()
    profiles(b)


def build_catalogs():
    raw = pd.read_csv(cache / "cat" / "alfalfa.csv")
    a = pd.read_csv(cache / "cat" / "cross.csv")[["FASHI_ID", "AGCNr"]].merge(
        raw, on="AGCNr", validate="one_to_one"
    )
    assert len(a) == 28352
    b = select(a, 2)
    output(b, "dr2.csv")
    output(select(a, 1), "dr1.csv")
    return b


def profiles(b):
    rng = np.random.default_rng(20261225)
    ids = np.concatenate(
        [
            rng.choice(g.AGCNr, 80, replace=False)
            for g in (b[b.Vhelio < 6000], b[b.Vhelio >= 10000])
        ]
    )
    sel = b.set_index("AGCNr").loc[ids].reset_index()
    all_edges = [measure(r) for r in sel.itertuples()]
    lines, traces = zip(*(q[0] for q in all_edges))
    for key, i in [("level45", 1), ("level55", 2), ("double", 3)]:
        for line, extra in zip(lines, all_edges):
            diag = extra[i][0]
            line["blue_" + key] = (
                diag.get("blue", np.nan) if diag["status"] == "ok" else np.nan
            )
            line["red_" + key] = (
                diag.get("red", np.nan) if diag["status"] == "ok" else np.nan
            )
    tab = pd.DataFrame(lines)
    print(tab.status.value_counts())
    output(tab, "edges.csv")
    eligible = sel[(sel.Vhelio >= 10000) & (tab.status == "ok")]
    j = eligible.SNR.idxmax()
    assert sel.AGCNr[j] == 5632
    output(traces[j], "example.csv")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--lines",
        action="store_true",
        help="only verify spectra using the selected table",
    )
    ap.add_argument("--cache", type=Path, default=Path("catalog_cache"))
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--write", action="store_true", help="replace derived tables")
    args = ap.parse_args()
    cache = args.cache
    run()
