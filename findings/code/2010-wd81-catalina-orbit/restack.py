#!/usr/bin/env python3
"""Restack the 32 Catalina frames on the refitted orbit, remeasure the eight positions, write the cutouts.

usage: python3 restack.py path/to/de440s.bsp [work_folder]
Downloads 5 arcmin FITS cutouts (3 MB in total) from the CATCH cutout service into work_folder. Also needs pillow.
"""
import json, re, sys, urllib.request, warnings
from pathlib import Path
HERE = Path(__file__).resolve().parent
work = Path(sys.argv[2] if len(sys.argv) > 2 else "restack_work"); work.mkdir(exist_ok=True)
exec((HERE / "refit.py").read_text().split("x0, out = start(), {}")[0])
from astropy.io import fits
from astropy.wcs import WCS
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
warnings.simplefilter("ignore")

x = fit(published + catalina, start())[0]
frames = json.loads((HERE / "frames.json").read_text())
PIX = 0.5; g = np.arange(-36, 37) * PIX; GX, GY = np.meshgrid(g, g); RAD = np.hypot(GX, GY)
for c in catalina:
    imgs, wts = [], []
    for h in (h for h in frames if h["date"] == c["date"]):
        fn = work / (re.sub(r"[^A-Za-z0-9_.-]", "_", h["product_id"].split(":")[-1]) + ".fits")
        if not fn.exists(): fn.write_bytes(urllib.request.urlopen(h["cutout_url"], timeout=80).read())
        o = observation("G96", Time(h["mjd_start"] + h["exposure"] / 172800, format="mjd", scale="utc").isot, 0, 0, 1, 1)
        ra, dec = predict(x, [o])[0]
        with fits.open(fn) as f: im, hd = f[0].data.astype(float), f[0].header
        k = 10 ** (-0.4 * (hd["MAGZP"] - 23.9)); sky = np.nanmedian(im); n = 1.4826 * np.nanmedian(abs(im - sky))
        px, py = WCS(hd).all_world2pix(ra + GX / 3600 / np.cos(np.radians(dec)), dec + GY / 3600, 0)
        imgs.append(map_coordinates(im - sky, [py, px], order=1, cval=np.nan) * k); wts.append(1 / (n * k) ** 2)
    s = np.tensordot(wts, np.array(imgs), 1) / sum(wts); s -= np.nanmedian(s[(RAD > 5) & (RAD < 17)])
    aper = lambda dx=0, dy=0: np.nansum(s[np.hypot(GX - dx, GY - dy) <= 2.3])
    ctl = np.array([aper(r * np.cos(a), r * np.sin(a)) for r in (7, 11) for a in np.linspace(0, 2 * np.pi, 18, endpoint=False)])
    snr = (aper() - np.median(ctl)) / (1.4826 * np.median(abs(ctl - np.median(ctl))))
    m = RAD < 4
    q = least_squares(lambda p: p[0] * np.exp(-((GX[m] - p[1]) ** 2 + (GY[m] - p[2]) ** 2) / (2 * p[3] ** 2)) + p[4] - s[m],
                      [max(s[m].max(), 1e-3), 0, 0, 1.1, 0], bounds=([0, -2.5, -2.5, 0.6, -5], [np.inf, 2.5, 2.5, 2.5, 5])).x
    sub = omc(x, [c])[0]
    print(f"{c['date']}  {len(imgs)} frames  S/N {snr:.1f}  remeasured minus submitted: E {q[1] - sub[0]:+.2f}  N {q[2] - sub[1]:+.2f} arcsec")
    v = gaussian_filter(s, 1.2); sd = 1.4826 * np.median(abs(v - np.median(v)))
    img = np.uint8(np.clip((v + 2.5 * sd) / (10 * sd), 0, 1) * 255)[::-1, ::-1]      # north up, east left
    Image.fromarray(img).resize((512, 512), Image.BICUBIC).save(work / f"css_{c['date']}.webp", quality=82, method=6)
