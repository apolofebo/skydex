"""The glow test: what Chandra sees around the star, and what it would see for two arrangements of the same dust.

usage: python glow_frames.py DATA_DIR OUT_DIR
DATA_DIR holds photons.csv (offsets east and north of the star in arcsec, 1 to 2.6 keV, 2008 and 2021 exposures together)
and glow.json (expected counts per ring for each dust arrangement, background, other sources in the field).
The two "simulated" frames keep the star's own core photons and the other sources, and replace the rest by Poisson
draws of the predicted glow plus the measured background. All frames share one smoothing and one colour scale.
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
from style import font, heat, save_webp, INK, DIM

data, out = sys.argv[1], sys.argv[2]
G = json.load(open(f'{data}/glow.json'))
ph = np.loadtxt(f'{data}/photons.csv', delimiter=',', skiprows=1)
R, geo, bkg = np.array(G['R']), np.array(G['geo']), G['background_per_arcsec2']
HALF, N, SS = 72.0, 512, 2                 # half width of a frame in arcsec, pixels, oversampling
CORE = 4.0                                 # photons inside this radius are the star itself
r = np.hypot(ph[:, 0], ph[:, 1])
near = np.zeros(len(ph), bool)             # photons of other point sources in the field
for sx, sy, *_ in G['sources']:
    near |= np.hypot(ph[:, 0] - sx, ph[:, 1] - sy) < 3.0
core, stars, sky = ph[r < CORE], ph[near & (r >= CORE)], ph[~near & (r >= CORE)]


def grid(p, sigma):
    """photons on a fine grid, smoothed; result in counts per square arcsec (north up, east left)"""
    n = N * SS; e = np.linspace(-HALF, HALF, n + 1); px = 2 * HALF / n
    pad = 1.35; m = int(n * pad); L = HALF * pad
    h, _, _ = np.histogram2d(p[:, 1], p[:, 0], bins=[np.linspace(-L, L, m + 1)] * 2)
    h = gaussian_filter(h, sigma / px) / px ** 2; k = (m - n) // 2
    return h[k:k + n, k:k + n][::-1, ::-1]


def simulate(counts, rng):
    """Poisson photons for the predicted glow (counts per ring) on top of the measured background"""
    edges = R.copy(); mid = np.sqrt(np.maximum(edges[1:], 1) * np.maximum(edges[:-1], 1)); sb = np.log(np.array(counts) / geo)
    fine = np.arange(CORE, 130, 0.25); rho = np.exp(np.interp(np.log(fine + 0.125), np.log(mid), sb))
    n = rng.poisson(rho * np.pi * ((fine + 0.25) ** 2 - fine ** 2)); rad = np.concatenate([np.sqrt(rng.uniform(a ** 2, (a + 0.25) ** 2, k)) for a, k in zip(fine, n)])
    t = rng.uniform(0, 2 * np.pi, len(rad)); g = np.c_[rad * np.sin(t), rad * np.cos(t)]
    m = rng.poisson(bkg * (2 * 105) ** 2); return np.vstack([g, rng.uniform(-105, 105, (m, 2))])


def stretch(im):
    return np.arcsinh((im - 0.055) / 0.10) / np.arcsinh((3.2 - 0.055) / 0.10)


def frame(glow, title, note, name):
    im = grid(glow, 2.3) + grid(core, 0.75) + grid(stars, 0.95)
    rgb = heat(np.clip(stretch(im), 0, 1))
    pic = Image.fromarray(rgb).resize((N, N), Image.LANCZOS); d = ImageDraw.Draw(pic, 'RGBA'); s = N / (2 * HALF)
    d.rectangle([0, 0, N, 58], fill=(8, 6, 14, 165)); d.text((16, 10), title, font=font(19, 'SemiBold'), fill=INK); d.text((16, 35), note, font=font(13), fill=DIM)
    c = N / 2
    for a in range(0, 360, 4): d.arc([c - 50 * s, c - 50 * s, c + 50 * s, c + 50 * s], a, a + 2, fill=(243, 242, 238, 120), width=1)
    d.multiline_text((c, c + 50 * s - 40), '50" circle used\nin the 2022 paper', font=font(12), fill=(243, 242, 238, 190), anchor='ma', align='center', spacing=2)
    d.rectangle([0, N - 46, N, N], fill=(8, 6, 14, 165))
    d.text((c - 17.5 * s - 12, c + 15 * s + 9), 'neighbour star', font=font(12), fill=(243, 242, 238, 190), anchor='ra')
    x0, y0 = 16, N - 20; d.line([x0, y0, x0 + 30 * s, y0], fill=INK, width=2); d.text((x0, y0 - 20), '30"', font=font(13), fill=INK)
    w = 132; bar = heat(np.tile(np.linspace(0, 1, w), (7, 1))); pic.paste(Image.fromarray(bar), (N - 16 - w, N - 24))
    for t in (0.1, 0.3, 1, 3): x = N - 16 - w + stretch(t) * w; d.text((x, N - 27), f'{t:g}', font=font(11), fill=DIM, anchor='ms')
    d.text((N - 16, N - 4), 'photons per square arcsec', font=font(11), fill=DIM, anchor='rs')
    save_webp(pic, f'{out}/{name}.webp'); return im


rng = np.random.default_rng(7)
frame(sky, 'What Chandra sees', 'two exposures, 2008 and 2021, 1 to 2.6 keV', 'glow1_observed')
frame(simulate(G['rings']['paper'], rng), 'If the dust sat where the 2022 paper put it', 'simulated: one sheet, 88% of the way to the star', 'glow2_paper')
frame(simulate(G['rings']['even'], rng), 'If the same dust is spread along the way', 'simulated: evenly from us to the star', 'glow3_even')
