#!/usr/bin/env python3
"""Flux at the eight Catalina positions in the PS1 r and i reference stacks (2010-2014, object elsewhere).

usage: python3 star_check.py      Needs numpy, astropy, fsspec, aiohttp. Reads public PS1 stacks by byte range.
"""
import urllib.request, warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.simplefilter("ignore")
BUCKET = "https://stpubdata.s3.amazonaws.com/panstarrs/ps1/public"
rows = [[v.strip() for v in l.split("|")] for l in open(Path(__file__).resolve().parent / "2010WD81_CSS_G96_MPC.psv") if l.startswith("2010 WD81|")]
N = 80                                                                  # half-width, 0.25 arcsec pixels

def check(c):
    ra, dec = float(c[4]), float(c[5]); out = []
    t = urllib.request.urlopen(f"https://ps1images.stsci.edu/cgi-bin/ps1filenames.py?ra={ra}&dec={dec}&filters=ri", timeout=60).read().decode().strip().split("\n")
    cols = t[0].split()
    for l in sorted(t[1:], key=lambda l: l.split()[4], reverse=True):
        f = dict(zip(cols, l.split()))
        with fits.open(BUCKET + f["filename"], use_fsspec=True, fsspec_kwargs={"block_size": 200000}) as hd:
            h = hd[1]; H = h.header; x, y = [float(v) for v in WCS(H).all_world2pix(ra, dec, 0)]; X, Y = round(x), round(y)
            im = np.array(h.section[Y - N:Y + N + 1, X - N:X + N + 1], float)
        if "BSOFTEN" in H: im = H["BOFFSET"] + H["BSOFTEN"] * 2 * np.sinh(im * np.log(10) / 2.5)
        im = (im - np.nanmedian(im)) * 10 ** (-0.4 * (25 + 2.5 * np.log10(H["EXPTIME"]) - 23.9))       # microjansky
        gy, gx = np.mgrid[-N:N + 1, -N:N + 1]
        ap = lambda dx, dy: np.nansum(im[np.hypot(gx - (x - X) - dx, gy - (y - Y) - dy) <= 4])         # 1 arcsec radius
        ctl = np.array([ap(r * np.cos(a), r * np.sin(a)) for r in (20, 28, 44) for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)])
        sd = 1.4826 * np.median(abs(ctl - np.median(ctl)))
        out.append(f"{f['filter']} {ap(0, 0) - np.median(ctl):+6.2f} +/- {sd:.2f} uJy")
    return f"{c[3][:10]}  " + "   ".join(out)

with ThreadPoolExecutor(4) as pool: print("\n".join(pool.map(check, rows)))
