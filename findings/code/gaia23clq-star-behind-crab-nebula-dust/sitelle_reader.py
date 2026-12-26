"""Reads the pixels around the star from the public CFHT SITELLE cube 2826976z (29 GB at CADC) without fetching the whole
file, sums the light within 1 arcsecond of the star and fits one velocity to H-alpha, [N II], He I and [S II].
Needs h5py, numpy, scipy.   python3 sitelle_reader.py cutout.npy   (a few minutes; the cutout is kept and used again)"""
import io, os, sys, time, urllib.request
import numpy as np
from scipy.optimize import curve_fit

URL = "https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/cadc:CFHT/2826976z.hdf5"
AGENT = {"User-Agent": "archive-client/1.0"}
X, Y, H = 1234, 998, 16                    # pixel of the star, half width of the cutout; 0.316 arcsec per pixel
AXIS0, AXIS_STEP = 14109.7384386376, 2.0823108675667754   # wavenumbers from the header of the cube, 1/cm


class Remote(io.RawIOBase):
    """A file on the server, read in blocks."""
    def __init__(self, url, block=1 << 17):
        self.url, self.block, self.pos, self.kept = url, block, 0, {}
        r = self.ask(0, 0); self.size = int(r.headers["Content-Range"].split("/")[1]); self.direct = r.geturl()
    def ask(self, a, b, url=None): return urllib.request.urlopen(urllib.request.Request(url or self.url, headers={**AGENT, "Range": "bytes=%d-%d" % (a, b)}), timeout=90)
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self, o, w=0): self.pos = {0: o, 1: self.pos + o, 2: self.size + o}[w]; return self.pos
    def fetch(self, a, b):
        for _ in range(5):
            try:
                d = self.ask(a, b - 1, self.direct).read()
                if len(d) == b - a: return d
            except Exception: time.sleep(3); self.direct = self.ask(0, 0).geturl()
        raise IOError("no answer")
    def readinto(self, out):
        n = min(len(out), self.size - self.pos)
        if n <= 0: return 0
        i, j = self.pos // self.block, (self.pos + n - 1) // self.block; miss = [k for k in range(i, j + 1) if k not in self.kept]
        if miss:
            a, b = miss[0], miss[-1]; d = self.fetch(a * self.block, min(self.size, (b + 1) * self.block))
            for k in range(a, b + 1): self.kept[k] = d[(k - a) * self.block:(k - a + 1) * self.block]
        s = b"".join(self.kept[k] for k in range(i, j + 1)); o = self.pos - i * self.block; out[:n] = s[o:o + n]; self.pos += n; return n


def cutout(path):
    if os.path.exists(path): return np.load(path)
    import h5py
    data = h5py.File(Remote(URL), "r")["data"]; n = data.shape[2]; c = np.zeros((2 * H + 1, 2 * H + 1, n), "float32")
    for z in range(0, n, 81): c[:, :, z:z + 81] = data[X - H:X + H + 1, Y - H:Y + H + 1, z:z + 81].real
    np.save(path, c); return c


LINES = (6549.86, 6564.61, 6585.27, 6679.99, 6718.29, 6732.67)     # vacuum, Angstrom
def model(s, v, w, *a):
    y = np.full(len(s), a[-1])
    for l, f in zip(LINES, a): y = y + f * np.sinc((s - 1e8 / l / (1 + v / 299792.458)) / w)
    return y


if __name__ == "__main__":
    d = cutout(sys.argv[1]).astype(float); s = AXIS0 + AXIS_STEP * np.arange(d.shape[2]); g, h = np.mgrid[-H:H + 1, -H:H + 1]; r = np.hypot(g + .30, h + .62)
    m = (s > 1e8 / 6860) & (s < 1e8 / 6480)
    for name, area in (("within 1.0 arcsec", r < 3.2), ("1.0 to 1.6 arcsec", (r > 3.2) & (r < 5)), ("1.6 to 2.8 arcsec", (r > 5) & (r < 9))):
        y = d[area].sum(0)[m]; best = None
        for v0 in range(-1500, 1501, 150):
            try: p, c = curve_fit(model, s[m], y, p0=[v0, 3.] + [y.max() / 3] * 6 + [np.median(y)], maxfev=40000)
            except RuntimeError: continue
            q = ((y - model(s[m], *p)) ** 2).sum()
            if best is None or q < best[0]: best = q, p, c
        print("%s: %.0f +- %.0f km/s" % (name, best[1][0], best[2][0, 0] ** .5))
