"""Recreate compact tables with Gaia DataLink and the public IPAC light curves."""
from pathlib import Path
import sys
import hashlib
import gzip
import csv

import numpy as np
import pandas as pd
from astropy.coordinates import get_body_barycentric_posvel
from astropy.time import Time

HERE = Path(__file__).resolve().parent
EVENTS = dict(Arawnisia=(1863548552693642496, 3518.2),
              Izanamisia=(4511290951726598656, 2419.2))
STARS = [1863548552693642496, 1863548140376793984, 1863553775374273536,
         1863560647321625856, 1863548793211850496, 1863554290769917824]
BASE = 'https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+'
TAIL = '&FORMAT=csv&DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia+DR4'
ZTF = ('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?'
       'POS=CIRCLE%20309.0341143338267%2032.720900238180874%200.00042&FORMAT=csv')
raw = []


def retrieve(folder, name, url):
    import requests
    path = folder / name
    if not path.exists():
        r = requests.get(url, timeout=180)
        r.raise_for_status()
        if not r.content.startswith((b'solution_', b'oid,')):
            raise ValueError(r.content[:200])
        path.write_bytes(gzip.compress(r.content) if name.endswith('.gz') else r.content)
    b = path.read_bytes()
    if name.endswith('.gz'):
        b = gzip.decompress(b)
    raw.append((name, hashlib.sha256(b).hexdigest(), url))
    return path


def archive(folder, sid, what):
    return retrieve(folder, f'{sid}_{what}.csv.gz',
                    BASE+str(sid)+'&RETRIEVAL_TYPE='+what+TAIL)


def parallax(table, tref, ra, dec):
    a, d = np.deg2rad([ra, dec])
    basis = np.array([[-np.cos(a)*np.sin(d), -np.sin(a)*np.sin(d), np.cos(d)],
                      [-np.sin(a), np.cos(a), 0]])
    days = np.r_[tref, table.t.to_numpy()]
    r, v = get_body_barycentric_posvel('earth', Time(days+2455197.5, format='jd', scale='tdb'))
    du = r.xyz.value[:, :1]-r.xyz.value[:, 1:]+v.xyz.value[:, :1]*(days[1:]-tref)
    table['sN'], table['sE'] = basis @ du
    return table


def numbers(x):
    return np.fromstring(x[1:-1], sep=',')


def centroid(row):
    mask = np.array([x.strip() == 'true' for x in row.used_by_agis_al[1:-1].split(',')])
    mask[0] = False  # sky mapper
    if not mask.any():
        return
    y = numbers(row.centroid_pos_al)
    e = numbers(row.centroid_pos_error_al)
    a = numbers(row.scan_pos_angle)
    t = numbers(row.obs_time_tcb)/86400e9
    mask &= np.isfinite(y+e+a+t) & (e > 0)
    if mask.sum() < 4 or not np.isfinite(row.parallax_factor_al):
        return
    y, e, a, t = [x[mask] for x in (y, e, a, t)]
    w = e**-2
    c = np.average(y, weights=w)
    angle = np.rad2deg(np.angle(w@np.exp(1j*np.deg2rad(a))))
    return [row.transit_id, w@t/w.sum(), angle, row.parallax_factor_al, c,
            w.sum()**-.5, len(y), w@((y-c)**2)/(len(y)-1)]


def samples(path):
    with gzip.open(path, 'rt') as f:
        for r in csv.DictReader(f):
            if r['g_class'] != '3':
                continue
            n = numbers(r['n_samp_al'])
            if (len(n) != 10 or n[1] != 6 or not (n[2:9] == 12).all()
                    or n[9] not in (0, 12)):
                continue
            y = numbers(r['af19_samples'])[6:]
            if len(y) != n[2:].sum():
                continue
            theta = numbers(r['scan_pos_angle'])[2:]
            tid = int(r['transit_id'])
            time = tid*1.80844588e-14+1396.846
            for j, p in enumerate(y.reshape(-1, 12)):
                if (np.isfinite(theta[j]) and np.isfinite(p).all() and
                        time < 3524.76-200 and 200 < p.max() < 50000):
                    yield [tid, time, theta[j], j+2, *p]


def build(folder):
    folder.mkdir(exist_ok=True, parents=True)
    for name, (sid, tref) in EVENTS.items():
        a = pd.read_csv(archive(folder, sid, 'EPOCH_ASTROMETRY'))
        pos = [a.ra0.median(), a.dec0.median()]
        print(name, pos)
        rows = [centroid(r) for r in a.itertuples()]
        z = pd.DataFrame([r for r in rows if r], columns='tid t psi pf y e n chi'.split())
        parallax(z, tref, *pos).sort_values('t').to_csv(
            HERE/f'{name}_AL.csv', index=False, float_format='%.10g')
        b = pd.read_csv(archive(folder, sid, 'EPOCH_PHOTOMETRY'))
        h = b[['transit_id', 'g_obs_time', 'g_flux', 'g_flux_error']].dropna().copy()
        h.columns = ['tid', 't', 'flux', 'error']
        h = h[(h.flux > 0) & (h.error > 0)]
        parallax(h, tref, *pos).sort_values('t').to_csv(
            HERE/f'{name}_G.csv', index=False, float_format='%.10g')
        if name == 'Arawnisia':
            q = pd.read_csv(retrieve(folder, 'ztf.csv', ZTF))
            q = q[(q.catflags == 0) & q.magerr.between(.001, .12) & (q.field == 687)].copy()
            q['t'] = q.mjd-55197
            q['night'] = np.floor(q.mjd)
            b = q.groupby(['filtercode','night'], as_index=False)[['t','mag','magerr']].median()
            parallax(b, tref, *pos).to_csv(HERE/'ZTF.csv', index=False, float_format='%.10g')
    for i, sid in enumerate(STARS):
        d = pd.DataFrame(samples(archive(folder, sid, 'EPOCH_IMAGE')),
                         columns=['tid', 't', 'theta', 'ccd']+[f'p{k}' for k in range(12)])
        d.to_csv(HERE/f'windows_{i}.csv', index=False, float_format='%.9g')
    pd.DataFrame(raw, columns=['archive', 'sha256', 'url']).to_csv(HERE/'inputs.csv', index=False)


if __name__ == '__main__':
    build(Path(sys.argv[1]))
