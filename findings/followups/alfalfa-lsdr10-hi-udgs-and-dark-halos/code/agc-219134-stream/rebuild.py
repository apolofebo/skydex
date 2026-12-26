"""Optional archive rebuild. Use a fresh output copy and an external cache."""

import csv
import gzip
import hashlib
import sys
from io import BytesIO
from pathlib import Path

import fitz
import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from PIL import Image
from scipy.ndimage import binary_fill_holes, label

D = Path(__file__).resolve().parent
cache = Path(sys.argv[1])
cache.mkdir(parents=True, exist_ok=True)


def records(path):
    return "\n".join(
        x.rstrip()
        for x in path.read_text().split("#Table")[1].splitlines()
        if x.startswith("J1")
    )


for f, url, h in list(csv.reader((D / "sources.csv").open()))[1:]:
    p = cache / f
    if not p.exists():
        response = requests.get(url, timeout=150)
        response.raise_for_status()
        raw = response.content
        if raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
        p.write_bytes(raw)
    payload = records(p).encode() if f.endswith(".tsv") else p.read_bytes()
    if hashlib.sha256(payload).hexdigest() != h:
        raise ValueError(f"Inspect changed archive file: {f}")


def save(table, name):
    table.to_csv(D / (name + ".csv"), index=False, float_format="%.14g")


# ALFALFA and FAST catalog rows
a = pd.read_csv(cache / "alfalfa.csv")
b = pd.read_csv(cache / "fashi2.csv")
# Approximate central rectangle of the first AGES field
sub = a[
    a.HIcode.eq(1)
    & a.RAdeg_HI.between(173.5, 178.5625)
    & a.DECdeg_HI.between(19.25, 20 + 1 / 3)
]
save(sub[["AGCNr", "RAdeg_HI", "DECdeg_HI", "Vhelio"]], "field_alpha")
grids = []
for year, key in [(2008, "A1367original.tsv"), (2022, "A1367.tsv")]:
    for row in records(cache / key).splitlines():
        z = row.split("\t")
        if year == 2022 and z[0] not in [
            "J113617+195839",
            "J113625+194823",
            "J113653+195943",
        ]:
            continue
        grids.append([year, z[0], z[1], z[3], int(z[5]), int(z[7])])
save(
    pd.DataFrame(grids, columns=["year", "id", "ra_hms", "dec_dms", "cz", "w50"]),
    "field_ages",
)
a = a[a.AGCNr == 219134]
b = b[b.fashi_id == 20260103623]
assert len(a) == len(b) == 1
save(
    a[
        [
            "AGCNr",
            "RAdeg_HI",
            "DECdeg_HI",
            "Vhelio",
            "W50",
            "HIflux",
            "Dist",
            "sigW",
            "sigflux",
        ]
    ],
    "alpha",
)
save(b[["fashi_id", "ra", "dec", "v_opt", "W_50", "S_bf"]], "fast")
h = fits.getdata(cache / "219134.fits")
assert (
    np.all(h["WEIGHT"] > 0)
    and np.all(h["FLUX"] != -999)
    and np.all(np.isfinite(h["FLUX"]))
)
save(
    pd.DataFrame(
        {"v": h["VHELIO"].astype(float), "mJy": h["FLUX"].astype(float)}
    ).sort_values("v"),
    "radio",
)

spec = []
for fib in [550, 559]:
    with fits.open(cache / f"spec-2502-54180-{fib:04}.fits") as h:
        p = h[2].data[0]
        s = h[1].data
        assert (p["FIBERID"], p["PLATE"], p["MJD"]) == (fib, 2502, 54180)
        wave = 10 ** s["loglam"].astype(float)
        m = (
            (np.abs(wave - 6564.614 * (1 + 6640 / 299792.458)) <= 13)
            & (s["ivar"] > 0)
            & (s["and_mask"] == 0)
        )
        spec.append(
            pd.DataFrame(
                {
                    "fiber": fib,
                    "ra": float(p["PLUG_RA"]),
                    "dec": float(p["PLUG_DEC"]),
                    "z": float(p["Z"]),
                    "wave": wave[m],
                    "flux": s["flux"][m].astype(float),
                    "sigma": 1 / np.sqrt(s["ivar"][m].astype(float)),
                }
            )
        )
save(pd.concat(spec), "optical")

# Quantized, binned DR10 context for the plot only
a, h = fits.getdata(cache / "ls.fits", header=True)
assert np.allclose(
    [
        h[k]
        for k in [
            "CRVAL1",
            "CRVAL2",
            "CRPIX1",
            "CRPIX2",
            "CD1_1",
            "CD1_2",
            "CD2_1",
            "CD2_2",
        ]
    ],
    [174.125, 19.927, 495.5, 495.5, -1.5 / 3600, 0, 0, 1.5 / 3600],
)
a = a.mean(0).reshape(330, 3, 330, 3).mean((1, 3))
np.savetxt(
    D / "sky.csv",
    np.rint(99 * np.arcsinh(np.clip(a, 0, 0.12) / 0.002) / np.arcsinh(60)),
    fmt="%d",
    delimiter=",",
)

# Seeded digitization on original 8-bit embedded raster
pdf = fitz.open(cache / "0711.0684.pdf")
# The electronic VizieR 2008 table lacks the integrated flux column.
# Extract both full records from the checksummed typeset Table 1.
rows = []
for ident in ["J113614 + 195910", "J113626 + 195102"]:
    fields = pdf[19].get_text().split("AGES " + ident + "\n")[1].splitlines()
    cz, err = fields[4].split(" ± ")
    flux, unc = fields[8].split(" ± ")
    rows.append(
        [
            ident.replace(" ", ""),
            fields[0].replace(" ", ""),
            "+" + fields[2].replace(" ", ""),
            cz,
            err,
            fields[5].split()[0],
            flux,
            unc,
        ]
    )
save(
    pd.DataFrame(
        rows, columns=["id", "ra_hms", "dec_dms", "cz", "dv", "w50", "S", "dS"]
    ),
    "ages",
)
assert 165 in [a[0] for a in pdf[18].get_images()]
im = np.asarray(Image.open(BytesIO(pdf.extract_image(165)["image"])).convert("L"))
assert im.shape == (277, 300)
runs = []


def record(mask, c, name):
    for y, row in enumerate(mask):
        d = np.diff(np.r_[0, row, 0])
        for x0, x1 in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
            runs.append([c, name, y, x0, x1])


for cut in range(150, 226):
    labs, n = label(im >= cut)
    j = labs[125, 233]
    a = labs == j
    if not j or np.any(a[[0, -1], :]) or np.any(a[:, [0, -1]]):
        continue
    b = binary_fill_holes(a)
    if b[111, 210]:
        continue
    record(b, cut, "middle")
    if cut == 195:
        for name, y, x in [("north", 117, 230), ("south", 199, 201)]:
            peak = labs == labs[y, x]
            assert np.all(b[peak]) and peak.sum() < 500
            record(peak, cut, name)
save(pd.DataFrame(runs, columns=["cut", "region", "row", "start", "stop"]), "outlines")
