"""Read the rows around the dwarf from four public LoTSS DR3 images (total light and circular polarisation) without
downloading the whole archives.    usage: python3 fetch_lofar.py OUTPUT_FOLDER"""
import os
import sys
import time
import urllib.error
import urllib.request
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

UA = {'User-Agent': 'archive-client/1.0'}
# pointing: record at repository.surf.nl, first byte of the image inside stokes_small.tar
FILES = {'P072+64': ('w34n8-em398', 512),
         'P072+67': ('sdewy-e2y32', 512),
         'P078+64': ('0nx6e-58y83', 512),
         'P078+67': ('pss78-1hm55', 3150620672)}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


def location(record):
    u = 'https://repository.surf.nl/records/%s/files/stokes_small.tar?download=1' % record
    op = urllib.request.build_opener(NoRedirect)
    for _ in range(8):
        try:
            op.open(urllib.request.Request(u, headers=dict(UA, Range='bytes=0-10')), timeout=60)
            return u
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(int(e.headers.get('retry-after') or 10) + 1)
            elif e.code in (301, 302, 303, 307):
                u = e.headers['Location']
            else:
                raise


def read(u, a, b):
    for _ in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=dict(UA, Range='bytes=%d-%d' % (a, b))), timeout=180).read()
        except OSError as e:
            err = e
            time.sleep(4)
    raise err


for p, (rec, off) in FILES.items():
    u = location(rec)
    b = read(u, off, off + 28799)
    n = (b.find(b'END' + b' ' * 77) // 2880 + 1) * 2880
    H = fits.Header.fromstring(b[:n].decode('latin1'))
    x, y = (float(v) for v in WCS(H).celestial.all_world2pix(74.72650, 64.58230, 0))
    n1, n2, half, yi = H['NAXIS1'], H['NAXIS2'], 60, int(round(y))
    out = {}
    for k in range(2):
        a = off + n + (k * n1 * n2 + (yi - half) * n1) * 4
        out['p%d' % k] = np.frombuffer(read(u, a, a + (2 * half + 1) * n1 * 4 - 1), '>f4').reshape(2 * half + 1, n1).astype('f4')
    np.savez(os.path.join(sys.argv[1], 'lof_%s_corr.npz' % p), x=x, y=y - (yi - half), hdr=H.tostring(), **out)
    print(p, H['DATE-OBS'], out['p0'].shape, flush=True)
    time.sleep(1)
