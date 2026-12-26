"""LOFAR, 120 to 168 MHz: total light (I) and circular polarisation (V) at the dwarf's place in four images of LoTSS DR3.
usage: python3 measure_lofar.py FOLDER_OF_fetch_lofar.py     writes lofar_epochs.csv, lofar_tests.csv, lofar_stack.csv"""
import csv
import os
import sys
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, maximum_filter
from scipy.signal import fftconvolve
import track

HERE = os.path.dirname(os.path.abspath(__file__))
PIX, BEAM = 1.5, 6.0
g = np.arange(-5, 6) * PIX
yy, xx = np.meshgrid(g, g, indexing='ij')
K = np.exp(-4 * np.log(2) * (xx**2 + yy**2) / BEAM**2)


def smooth(z):                      # brightness of a point source at each pixel, weighted with the 6 arcsec beam
    return fftconvolve(np.nan_to_num(z), K[::-1, ::-1], mode='same') / (K**2).sum()


def noise(z):
    z = z[np.isfinite(z) & (z != 0)]
    for _ in range(4):
        m = np.median(z)
        s = 1.4826 * np.median(abs(z - m))
        z = z[abs(z - m) < 4 * s]
    return s


def val(A, x, y):
    return float(map_coordinates(np.nan_to_num(A), [[y], [x]], order=3)[0])


rows, VS, IS, W, WI, leak = [], 0, 0, 0, 0, []
for p in ('P078+64', 'P072+67', 'P072+64', 'P078+67'):
    q = np.load(os.path.join(sys.argv[1], 'lof_%s_corr.npz' % p))
    h = q['hdr']
    H = fits.Header.fromstring(bytes(h).decode() if h.dtype.kind == 'S' else str(h))
    w = WCS(H).celestial
    t = Time(H['DATE-OBS']).decimalyear
    x0, y0 = w.all_world2pix(74.72650, 64.58230, 0)
    xs, ys = w.all_world2pix(*track.position(t), 0)
    x, y = float(q['x']) + float(xs - x0), float(q['y']) + float(ys - y0)
    fI, fV = np.nan_to_num(q['p0']) * 1e3, np.nan_to_num(q['p1']) * 1e3
    top = maximum_filter(fI, 9)                          # peaks of bright unrelated sources along the whole strip
    yb, xb = np.nonzero((fI == top) & (fI > 40))
    ok = [(fV[a, c], fI[a, c]) for a, c in zip(yb, xb) if noise(fV[:, max(0, c - 60):c + 61]) < 0.004 * fI[a, c] and np.hypot(a - y, c - x) > 12]
    r_ = np.array([a / c for a, c in ok])
    x -= int(x) - 500
    I, V = (z[:, int(float(q['x'])) - 500:int(float(q['x'])) + 501] for z in (fI, fV))
    sI, sV = noise(I), noise(V)
    M, MI = smooth(V), smooth(I)
    sM, sMI = noise(M), noise(MI)
    leak += list(r_)
    rows.append([p, H['DATE-OBS'][:10], round(t, 3), *[round(v, 3) for v in (val(V, x, y), sV, val(M, x, y), sM, val(I, x, y), sI, val(MI, x, y), sMI)], round(float(np.median(abs(r_))), 4), len(r_)])
    print(rows[-1])
    G = np.meshgrid(np.arange(-50, 51) + y, np.arange(-350, 351) + x, indexing='ij')
    VS = VS + map_coordinates(np.nan_to_num(V), G, order=1) / sV**2
    IS = IS + map_coordinates(np.nan_to_num(I), G, order=1) / sI**2
    W, WI = W + 1 / sV**2, WI + 1 / sI**2
with open(os.path.join(HERE, 'lofar_epochs.csv'), 'w', newline='') as f:
    c = csv.writer(f)
    c.writerow('pointing date year V_pixel_mJy V_pixel_error V_beam_mJy V_beam_error I_pixel_mJy I_pixel_error I_beam_mJy I_beam_error leakage_median_absV_over_I leakage_sources'.split())
    c.writerows(rows)
VS, IS = VS / W, IS / WI
M, MI = smooth(VS), smooth(IS)
far = np.hypot(*np.meshgrid(np.arange(-350, 351), np.arange(-50, 51))) > 8
sM = noise(M)
j = np.unravel_index(np.argmin(np.where(~far, VS, 9)), VS.shape)
T = [('V_stack_beam_mJy', M[50, 350]), ('V_stack_beam_error', sM), ('V_stack_pixel_mJy', VS[50, 350]), ('V_stack_pixel_error', noise(VS)),
     ('pixels_elsewhere', int(far.sum())), ('lowest_elsewhere_sigma', np.where(far, M, 0).min() / sM), ('highest_elsewhere_sigma', np.where(far, M, 0).max() / sM),
     ('V_peak_minus_dwarf_east_arcsec', -(j[1] - 350) * PIX), ('V_peak_minus_dwarf_north_arcsec', (j[0] - 50) * PIX),
     ('I_stack_pixel_mJy', IS[50, 350]), ('I_stack_pixel_error', noise(IS)), ('I_stack_beam_mJy', MI[50, 350]), ('I_stack_beam_error', noise(MI)),
     ('leakage_sources', len(leak)), ('leakage_median_absV_over_I', np.median(np.abs(leak))), ('leakage_90_percent_below', np.percentile(np.abs(leak), 90))]
with open(os.path.join(HERE, 'lofar_tests.csv'), 'w', newline='') as f:
    c = csv.writer(f)
    c.writerow(['quantity', 'value'])
    for n, v in T:
        c.writerow([n, v if isinstance(v, int) else round(float(v), 4)])
        print(n, v)
with open(os.path.join(HERE, 'lofar_stack.csv'), 'w', newline='') as f:        # 60 arcsec around the dwarf, moved with it
    c = csv.writer(f)
    c.writerow(['east_arcsec', 'north_arcsec', 'V_mJy_per_beam', 'I_mJy_per_beam'])
    for i in range(30, 71):
        for k in range(330, 371):
            c.writerow([-(k - 350) * PIX, (i - 50) * PIX, round(VS[i, k], 4), round(IS[i, k], 4)])
