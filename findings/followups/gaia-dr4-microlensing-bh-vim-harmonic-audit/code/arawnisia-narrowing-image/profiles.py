import csv
import pathlib
import gzip
import numpy as np
import pandas as pd
from pathlib import Path
ids = [4511290951726598656, 1863548552693642496, 5254312773454650880]


def images(fn):
    def arr(s): return np.fromstring(s[1:-1], sep=',')
    o = gzip.open if str(fn).endswith('.gz') else open
    with o(fn, 'rt') as f:
        for r in csv.DictReader(f):
            if r['g_class'] != '3':
                continue
            n = arr(r['n_samp_al'])
            if len(n) != 10 or n[1] != 6 or not (n[2:9] == 12).all() or n[9] not in (0, 12):
                continue
            a = arr(r['af19_samples'])[6:]
            if len(a) != n[2:].sum():
                continue
            a = a.reshape(-1, 12)
            theta = arr(r['scan_pos_angle'])[2:2+len(a)]
            t = int(r['transit_id'])*1.80844588e-14+1396.846
            for j, flux in enumerate(a):
                if np.isfinite(theta[j]):
                    yield (r['source_id'], int(r['transit_id']), t, theta[j], int(r['ccd_row']), j+2), flux


def fit(im, beta=2., steps=6):
    n = len(im)
    x = np.arange(12)[None, :]
    delta = np.argmax(im, axis=1)[:, None]
    b = np.median(im[:, [0, 1, 10, 11]], axis=1)[:, None]
    amp = im.max(axis=1)[:, None]-b
    v = (.95*amp**0+np.zeros_like(b))  # Moffat alpha
    x0 = delta+np.zeros_like(b)
    for k in range(steps):
        dx = x-x0
        r = 1+(dx/v)**2
        m = amp*r**(-beta)
        dm = 2*beta*m/r/v**2
        a = np.stack([np.ones_like(m), m, dx*dm, dx**2*dm], axis=1)
        y = im-b-m
        wi = 1/np.maximum(150, m+b+35)
        bmat = wi[:, None, :]*a
        h = bmat@a.transpose((0, 2, 1))+np.eye(4)*1e-9
        t = np.linalg.solve(h, bmat@y[:, :, None])
        b += t[:, 0]
        amp *= 1+np.clip(t[:, 1], -.6, 1)
        x0 += np.clip(t[:, 2], -.5, .5)
        v = np.clip(v*(1+np.clip(t[:, 3], -.4, .4)), .4, 2.6)
    return np.hstack([amp, x0, v, b, np.sum(wi*y*y, axis=1)[:, None]])


def load(fn):
    t, im = zip(*images(fn))
    im = np.array(im)
    ok = (np.isfinite(im).all(axis=1)) & (im.max(axis=1) > 200) & (
        im.max(axis=1) < 50000) & (np.abs(im.argmax(axis=1)-5.5) <= 2.5)
    tab = pd.DataFrame(t, columns=['id', 'tid', 't', 'theta', 'row', 'ccd'])[
        ok].reset_index(drop=True)
    im = im[ok]
    tab[['amp', 'x', 'v', 'bg', 'chi']] = fit(im)
    return tab, im


def design(t):
    x = t.x.values
    b = t.bg.values
    a = t.amp.values
    ph = 2*np.pi*x
    terms = [np.ones(len(x)), np.sin(ph), np.cos(ph), np.cos(
        2*ph), np.sin(2*ph), x-5.5, (x-5.5)**2, np.log(np.maximum(10, b))]
    for key in ('row', 'ccd'):
        for j in sorted(t[key].unique())[1:]:
            terms.append((t[key].values == j).astype(float))
    return np.asarray(terms).T


def robust(X, y, steps=5):
    n = len(X)
    w = np.ones(n)
    for j in range(steps):
        param = np.linalg.lstsq(X*w[:, None], y*w, rcond=1e-8)[0]
        resid = y-X@param
        sig = np.median(abs(resid))*1.4826
        w = 1/np.sqrt(1+(resid/(2.5*sig))**2)
    return param, resid


root = Path(__file__).resolve().parent
pa = 36.431690  # Gaia DR4 ipd_gof_harmonic_phase, internal reference
peak = 58721.7613-55197.0  # ZTF timing proxy
SID = ids[1]


def visits(tab):
    return tab.groupby(['id', 'epoch'], as_index=False).agg(width=('residual', 'mean'), theta=('theta', 'median'), n=('ccd', 'size'), t=('t', 'mean')).query('n>=4').copy()


def prepare(cache, refids, holdout=()):
    raw = []
    pixels = []
    for sid in [SID]+list(refids):
        f = cache/f'{sid}_EPOCH_IMAGE.csv.gz'
        if not f.exists():
            f = cache/f'{sid}_EPOCH_IMAGE.d'
        t, p = load(f)
        assert set(map(int, t.id)) == {sid}
        t['id'] = int(sid)
        raw.append(t)
        pixels.append(p)
    t = pd.concat(raw, ignore_index=True)
    p = np.concatenate(pixels)
    ok = t.v.between(.7, 1.8) & t.x.between(
        3, 8) & t.amp.between(300, 16500) & (t.chi < 700)
    t, p = t[ok].reset_index(drop=True), p[ok]
    t['epoch'] = ((t.t.sort_values().diff() > .02).cumsum()
                  ).sort_index().values
    pre = t.t < peak-200
    ref = t.id != SID
    X = design(t)
    coef, _ = robust(X[ref & pre], t.v.values[ref & pre])
    t['residual'] = t.v-X@coef
    g = visits(t)
    g.to_csv(root/'visits.csv', index=False, float_format='%.8f')
    target = t[~ref].copy()
    target[['p'+str(j) for j in range(12)]] = p[~ref]
    target.to_csv(root/'target_ccds.csv', index=False, float_format='%.7g')
    # Illustrative profile perturbations. Inject two copies of a Moffat
    # component into the SAME noisy baseline images, conserving flux.
    # This is a sensitivity test, not a calibrated binary PSF inversion.
    q = t[ref & pre].copy()
    im = p[ref & pre]
    # Limit cost by using the 8 closest reference ranks.
    keep = q.id.isin(refids[:8])
    q = q[keep].copy()
    im = im[keep]
    x = np.arange(12)[None, :]-q.x.values[:, None]

    def core(dx):
        return q.amp.values[:, None]*(1+(dx/q.v.values[:, None])**2)**-2
    out = []
    for sep in (20, 30, 40, 50, 60):
        for kind in ('fixed', 'closing'):
            f = .11
            delta = sep/58.932*np.cos(np.deg2rad(q.theta.values-pa))
            if kind == 'closing':
                delta = delta*(peak-q.t.values)/(4*365.25)
            delta = delta[:, None]
            synth = im+(1-f)*core(x+f*delta)+f*core(x-(1-f)*delta)-core(x)
            b = fit(synth)
            m = q.copy()
            m['amp'], m['x'], m['v'], m['bg'], m['chi'] = b.T
            # evaluate change of phase and background terms only, detector
            # indicators and centering basis are identical for each row.
            m['residual'] = m.v-q.v - \
                (design(m)[:, :8]-design(q)[:, :8])@coef[:8]
            v = visits(m)
            v['kind'] = kind
            v['sep'] = sep
            out.append(v)
    pd.concat(out).to_csv(root/'injections.csv',
                          index=False, float_format='%.7g')
    # Extra ranks, acquired later. This set contributes to neither the detector
    # regression nor the reference medians, just out-of-sample comparisons.
    if len(holdout):
        h = []
        for sid in holdout:
            d, _ = load(cache/f'{sid}_EPOCH_IMAGE.csv.gz')
            assert set(map(int, d.id)) == {sid}
            d['id'] = sid
            h.append(d)
        u = pd.concat(h, ignore_index=True)
        ok = u.v.between(.7, 1.8) & u.x.between(
            3, 8) & u.amp.between(300, 16500) & (u.chi < 700)
        u = u[ok].copy()
        u['residual'] = u.v-design(u)@coef
        clock = t.groupby('epoch').t.median().sort_values().reset_index()
        u = pd.merge_asof(u.sort_values('t'), clock, on='t',
                          direction='nearest', tolerance=.02)
        visits(u.dropna(subset=['epoch'])).to_csv(
            root/'holdout.csv', index=False, float_format='%.8f')
