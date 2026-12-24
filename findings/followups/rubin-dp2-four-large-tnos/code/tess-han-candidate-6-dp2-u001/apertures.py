"""Independent photometry code for the 20 selected PS1 warp cutouts.
Run python apertures.py PATH_TO_FITS. No downloads or image registration.
Install numpy and astropy. See the accompanying note for the selection.
"""
import csv
import sys
import warnings
from pathlib import Path
import numpy as np
from astropy.wcs import WCS, FITSFixedWarning
from astropy.io import fits

HERE = Path(__file__).resolve().parent

def flux(image, x, y):
    """Sum within 0.75 arcsec, subtract median of 1.75 to 2.75 arcsec annulus."""
    off = np.arange(-12, 13)
    j, i = np.meshgrid(off, off)
    xx = np.rint(x).astype(int)[:, None] + j.ravel()
    yy = np.rint(y).astype(int)[:, None] + i.ravel()
    good = (xx >= 0) & (xx < image.shape[1]) & (yy >= 0) & (yy < image.shape[0])
    pix = np.where(good, image[yy.clip(0, image.shape[0]-1), xx.clip(0, image.shape[1]-1)], np.nan)
    rr = np.hypot(xx-x[:, None], yy-y[:, None])
    ap = rr <= 3
    ann = (rr >= 7) & (rr <= 11)
    ann_valid = ann & np.isfinite(pix)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', RuntimeWarning)
        sky = np.nanmedian(np.where(ann_valid, pix, np.nan), axis=1)
    result = np.sum(np.where(ap, pix-sky[:,None], 0), axis=1)
    result[(ann_valid.sum(1) < .8*ann.sum(1)) | (~np.isfinite(pix) & ap).any(1)] = np.nan
    return result

def measure(folder):
    with (HERE/'ps1_inputs.csv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    axis = np.arange(-64, 65, 2)
    x, y = np.meshgrid(axis, axis)
    ring = (np.hypot(x, y) >= 10) & (np.hypot(x, y) <= 64)
    dx = np.r_[0., x[ring]]
    dy = np.r_[0., y[ring]]
    z = []
    for r in rows:
        with fits.open(folder/(r['warp']+'.fits')) as hdus:
            img, hdr = hdus[0].data, hdus[0].header
            if abs(hdr['MJD-OBS']+hdr['EXPTIME']/172800.-float(r['mjd_mid_utc'])) > 1e-5:
                raise ValueError('Check FITS time for '+r['warp'])
            with warnings.catch_warnings():
                warnings.simplefilter('ignore', FITSFixedWarning)
                wcs = WCS(hdr)
            ra, dec = float(r['pred_ra_deg']), float(r['pred_dec_deg'])
            xx, yy = wcs.all_world2pix(ra+dx/3600/np.cos(np.deg2rad(dec)), dec+dy/3600, 0)
            raw = flux(img, xx, yy)
        med = np.nanmedian(raw[1:])
        scale = 1.4826 * np.nanmedian(np.abs(raw[1:]-med))
        if not scale > 0:
            raise ValueError('Unusable dispersion for '+r['warp'])
        z.append((raw-med)/scale)
    z = np.array(z)
    def score(sub):
        block = z[sub]
        n = np.isfinite(block).sum(axis=0)
        s = np.nansum(np.clip(block, -4, 4), axis=0)/np.sqrt(np.maximum(n,1))
        s[n < np.ceil(.8*len(block))] = np.nan
        ctrl = s[1:][np.isfinite(s[1:])]
        if not np.isfinite(s[0]):
            return dict(n=int(n[0]), T=None, n_controls=len(ctrl), ge=None)
        return dict(n=int(n[0]), T=float(s[0]), n_controls=len(ctrl), ge=int((ctrl>=s[0]).sum()))
    dates = np.array([r['date_utc'] for r in rows])
    summary = {k:score(np.char.startswith(dates, k)) for k in ('2010','2011','2012','')}
    summary['2010-2012'] = summary.pop('')
    summary['positive'] = int((z[:,0]>0).sum())
    summary['target_values'] = [float(a) if np.isfinite(a) else None for a in z[:,0]]
    return summary

if __name__ == '__main__':
    import json
    print(json.dumps(measure(Path(sys.argv[1])), indent=2, allow_nan=False))
